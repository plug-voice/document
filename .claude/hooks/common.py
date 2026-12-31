"""公開の前の確認に使う、共通の部品。"""
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path

SMALL_LINES = 50  # 足した行と消した行の合計

# 人の発言ではない入力の目印（通知、ほかのセッションからの連絡、要約の引き継ぎ）
AUTO_HEADS = ("<task-notification", "[SYSTEM NOTIFICATION", "<system-reminder", "<agent-message", "<wake ", "<event ",
              "<webhook-payload", "<child-session-event", "[Artifact comment", "This session is being continued",
              "Stop hook feedback", "<command-name>")
AUTO_MARKS = ("<task-notification>", "[Subagent hand-back]", "NOT USER INPUT")

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or subprocess.run(
    ["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip() or ".")


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True).stdout


def state_dir():
    d = git("rev-parse", "--git-dir").strip() or ".git"
    p = (ROOT / d if not os.path.isabs(d) else Path(d)) / "study-harness"
    p.mkdir(parents=True, exist_ok=True)
    return p


def load(name, default=None):
    try:
        return json.loads((state_dir() / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def save(name, data):
    (state_dir() / name).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def prompts():
    try:
        lines = (state_dir() / "prompts.jsonl").read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    out = []
    for line in lines:
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    return out


def base():
    """公開されている版（origin/main）。なければ main。"""
    for ref in ("origin/main", "main"):
        if git("rev-parse", "--verify", "-q", ref).strip():
            return ref
    return None


def start():
    """公開されている版と、今のブランチが分かれた所。"""
    b = base()
    if not b:
        return None
    return git("merge-base", b, "HEAD").strip() or b


def changes():
    """公開されている版と、今の作業フォルダの違い。コミットしていない変更と、新しいファイルも含む。

    見せるのはコミットの前、公開するのはコミットの後なので、どちらの時点でも同じ結果になるように、作業フォルダで比べる。
    [(状態, パス, 足した行数, 消した行数)] を返す。
    """
    s = start()
    if not s:
        return []
    q = ("-c", "core.quotepath=false")
    status = {}
    for line in git(*q, "diff", "--no-renames", "--name-status", s).splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            status[parts[-1]] = parts[0][0]
    out = []
    for line in git(*q, "diff", "--no-renames", "--numstat", s).splitlines():
        a, d, path = line.split("\t", 2)
        out.append((status.get(path, "M"), path, int(a) if a.isdigit() else 0, int(d) if d.isdigit() else 0))
    for path in git(*q, "ls-files", "-o", "--exclude-standard").splitlines():
        try:
            n = len((ROOT / path).read_text(encoding="utf-8", errors="replace").splitlines())
        except OSError:
            n = 0
        out.append(("A", path, n, 0))
    return out


def materials():
    return {p.parent.name for p in ROOT.glob("*/mkdocs.yml")}


def guarded(path):
    """公開の前に依頼者の確認が要るファイルかどうか。資料と、資料の作り方（スキル、決まり、公開の設定）。"""
    top = path.split("/", 1)[0]
    return top in materials() or top in (".claude", ".github") or path == "CLAUDE.md"


def published(path):
    """公開の前に、依頼者に見せる中身かどうか。資料の前提の記録（premises.md）は、見せた後にも書き足すので、数えない。"""
    return guarded(path) and not path.endswith("/premises.md")


def digest():
    """確認が要る変更の中身を表す値。変更が変われば、値も変わる。"""
    paths = sorted(p for _, p, _, _ in changes() if published(p))
    if not paths:
        return ""
    h = hashlib.sha256()
    for p in paths:
        f = ROOT / p
        h.update(p.encode() + b"\0")
        h.update(hashlib.sha256(f.read_bytes()).digest() if f.is_file() else b"deleted")
    return h.hexdigest()[:16]


def small():
    """小さな訂正かどうか。資料の50行以内の変更で、新しいファイルも新しい見出しもない。"""
    ch = [c for c in changes() if published(c[1])]
    if not ch:
        return True, "確認が要る変更はない"
    for st, path, a, d in ch:
        top = path.split("/", 1)[0]
        if top not in materials():
            return False, f"資料の作り方のファイルが変わっている：{path}"
        if st == "A":
            return False, f"新しいファイルがある：{path}"
    lines = sum(a + d for _, _, a, d in ch)
    if lines > SMALL_LINES:
        return False, f"変更が {lines} 行ある（小さな訂正は {SMALL_LINES} 行まで）"
    added = [l for l in git("diff", "--no-color", "--no-renames", "-U0", start(), "--", *[c[1] for c in ch]).splitlines()
             if l.startswith("+") and not l.startswith("+++")]
    if any(l[1:].lstrip().startswith("#") for l in added):
        return False, "新しい見出しがある"
    return True, f"変更は {lines} 行"


def note_read(path):
    """画面の画像を読んだことを、そのときの画像の更新時刻と一緒に控える。同時に呼ばれてもよいように、1行ずつ足す。"""
    p = Path(path)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    if p.suffix == ".png" and p.parent.name == ".preview" and p.is_file():
        with open(state_dir() / "read.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"p": str(p), "m": p.stat().st_mtime_ns}, ensure_ascii=False) + "\n")


def unread(preview):
    """プレビューと同じフォルダにある画面の画像のうち、まだ読んでいないもの。読んだ後に作り直した画像も、含める。"""
    d = Path(preview)
    d = (d if d.is_absolute() else ROOT / d).resolve().parent
    if d.name != ".preview":
        return []
    seen = {}
    try:
        for line in (state_dir() / "read.jsonl").read_text(encoding="utf-8").splitlines():
            e = json.loads(line)
            seen[e["p"]] = e["m"]
    except (OSError, ValueError, KeyError):
        pass
    return [f for f in sorted(d.glob("*.png")) if seen.get(str(f)) != f.stat().st_mtime_ns]


def now():
    return time.time()
