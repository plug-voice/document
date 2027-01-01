#!/usr/bin/env python3
"""書き手、編集者、判定などの役を、作業中の会話から独立した別の Claude Code として実行するモジュール。

- 役は、リポジトリの外の一時フォルダで実行する。作業中の会話、CLAUDE.md、スキル、フックは読み込まれない
- 役が読めるのは、渡した資料だけである
- 資料を読む役には、読む人が画面で見る表示に近い形で資料を渡す（図は画像で見せ、図の説明文は渡さない）
"""
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

READER = "GitHub Copilot を使用する、組み込み機器のソフトウェア開発部門の開発者。開発経験は長いが、題材は名前を聞いたことがある程度である。日本人で、英語を読むには時間がかかる。"


_spent = [0.0]
_lock = threading.Lock()


def _add_cost(out):
    with _lock:
        _spent[0] += out.get("total_cost_usd") or 0


def spent():
    """このプロセスで実行した役の費用の合計（米ドル）。"""
    return _spent[0]


def need_claude():
    if shutil.which("claude") is None:
        raise SystemExit("claude コマンドがない。SKILL.md の「claude コマンドが使用できない場合」の手順で進める")


def _env():
    env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    env["NO_MKDOCS_2_WARNING"] = "1"
    return env


def clean(text):
    """Markdown を、読む人が画面で見る表示に近い形に変換する。"""
    def pic(m):
        src = re.search(r'<img[^>]*src="([^"]+)"', m.group(0))
        return f"［図：{src.group(1)}］" if src else ""
    text = re.sub(r"<picture>.*?</picture>", pic, text, flags=re.S)
    text = re.sub(r'<img[^>]*src="([^"]+)"[^>]*>', lambda m: f"［図：{m.group(1)}］", text)
    text = re.sub(r"!\[[^\]]*\]\(([^)\s]+)[^)]*\)(\{[^}]*\})?", lambda m: f"［図：{m.group(1)}］", text)
    text = re.sub(r"^\[\^[^\]]+\]:.*$", "", text, flags=re.M)
    text = re.sub(r"\[\^[^\]]+\]", "", text)
    return re.sub(r"\n{3,}", "\n\n", text)


def package(docs, dest):
    """docs フォルダから、役に渡す資料（Markdown と、本文で使用する画像）を dest に作成する。"""
    docs, dest = Path(docs), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    names = sorted(p.name for p in docs.glob("*.md"))
    for name in names:
        text = clean((docs / name).read_text(encoding="utf-8"))
        (dest / name).write_text(text, encoding="utf-8")
        for img in re.findall(r"［図：([^］]+)］", text):
            if img.startswith("http") or img.endswith("-narrow.png"):
                continue
            src = (docs / img).resolve()
            if src.is_file():
                (dest / img).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, dest / img)
    return names


def ask(prompt, schema, material=None, model="opus", timeout=1500, tries=2):
    """読み取りだけを行う役。prompt を渡し、schema の形式の回答を返す。失敗した場合は None を返す。"""
    for _ in range(tries):
        work = tempfile.mkdtemp(prefix="role_")
        try:
            if material:
                shutil.copytree(material, Path(work) / "material")
            subprocess.run(["git", "init", "-q", "."], cwd=work, check=True)
            cmd = ["claude", "-p", prompt, "--model", model, "--tools", "Read,Glob",
                   "--setting-sources", "project", "--json-schema", json.dumps(schema, ensure_ascii=False),
                   "--output-format", "json", "--no-session-persistence", "--strict-mcp-config",
                   "--disable-slash-commands"]
            r = subprocess.run(cmd, cwd=work, env=_env(), stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
            out = json.loads(r.stdout)
            _add_cost(out)
            if not out.get("is_error") and out.get("structured_output") is not None:
                return out["structured_output"]
        except (subprocess.TimeoutExpired, json.JSONDecodeError, OSError):
            pass
        finally:
            shutil.rmtree(work, ignore_errors=True)
    return None


def ask_many(jobs, workers=8):
    """jobs: [(prompt, schema, material, model)]。同じ順序で回答のリストを返す。"""
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda j: ask(*j), jobs))


def work(prompt, cwd, model="opus", timeout=4200):
    """ファイルを読み書きする役（書き手、編集者）。cwd の中で作業させ、最後の報告、所要時間（分）、費用を返す。"""
    cmd = ["claude", "-p", prompt, "--model", model, "--permission-mode", "acceptEdits",
           "--allowedTools", "Bash", "Read", "Write", "Edit", "Glob", "Grep",
           "--disallowedTools", "WebSearch", "WebFetch",
           "--setting-sources", "project", "--output-format", "json",
           "--strict-mcp-config", "--no-session-persistence"]
    try:
        r = subprocess.run(cmd, cwd=cwd, env=_env(), stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
        out = json.loads(r.stdout)
        _add_cost(out)
        return {"ok": not out.get("is_error"), "report": out.get("result") or "",
                "minutes": round((out.get("duration_ms") or 0) / 60000, 1), "cost": out.get("total_cost_usd") or 0}
    except (subprocess.TimeoutExpired, json.JSONDecodeError, OSError) as e:
        return {"ok": False, "report": repr(e)[:300], "minutes": 0, "cost": 0}


def relabel(text, a, b):
    """判定役の文に含まれる「A」「B」を、実際の版の名前に置き換える。"""
    return re.sub(r"(?<![A-Za-z])[AB](?![A-Za-z])", lambda m: a if m.group(0) == "A" else b, text or "")


def obj(props, required=None):
    return {"type": "object", "properties": props, "required": required or list(props)}


STR = {"type": "string"}
