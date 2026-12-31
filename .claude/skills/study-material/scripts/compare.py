#!/usr/bin/env python3
"""資料を直した後に、直す前と比べる。直した経緯を知らない別の AI に、前と後を読ませる。

使い方:
    python compare.py <資料のフォルダ> [--base <比べる元>]

- 比べる元は、Git のコミットかブランチ。省くと、origin/main と分かれた所（なければ HEAD）
- 比べるのは、<資料のフォルダ>/docs/ の、変わった Markdown。コミットしていない変更も含む
- 出るのは、次の2つの候補である。資料は変えない
    消えた：直す前にあった主語、対象、条件、理由、数値、例が、直した後にない
    読みにくくなった：直した後のほうが、意味を取りにくい

候補は、当たっているとは限らない。1件ずつ、直す前と後を読んで確かめる。
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import roles  # noqa: E402

PROMPT = """material フォルダの before と after には、勉強会の資料の同じ章の、直す前と、直した後が入っています。同じ名前のファイルを、段落ごとに見比べてください。after にしかないファイルは、新しく書かれた章なので、比べません。

読む人：{reader}

次のどちらかに当たる所だけを、挙げてください。
- 消えた：直す前にあった主語、対象、条件、理由、数値、例が、直した後にはなく、そのために、読む人が、だれが何をするのか、いつ成り立つのか、なぜそうするのかを、読み取れなくなった
- 読みにくくなった：直した後のほうが、意味を取りにくい。日本語として不自然になった。前後の文とつながらなくなった

次のものは、挙げません。
- 言い回しが変わっただけで、同じことが読み取れる所
- 節や話題が、まるごと消えた所（意図して消したものとして扱う）。ただし、消えた節で説明していた言葉が、後の章で説明なしに使われているときは、「消えた」として挙げる
- 直した後のほうが良くなった所

当たる所がなければ、空のままで構いません。before には直す前の文を、after には直した後の文を、そのまま写します（直した後に対応する文がなければ「なし」）。note には、何が読み取れなくなったか、何が読みにくいかを、1文で書きます。"""
SCHEMA = roles.obj({"items": {"type": "array", "items": roles.obj({
    "file": roles.STR, "kind": {"type": "string", "enum": ["消えた", "読みにくくなった"]},
    "before": roles.STR, "after": roles.STR, "note": roles.STR})}})


def git(args, cwd):
    return subprocess.run(["git", "-c", "core.quotepath=false"] + args, cwd=cwd, capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--base")
    a = ap.parse_args()
    roles.need_claude()
    folder = Path(a.folder).resolve()
    top = Path(git(["rev-parse", "--show-toplevel"], folder).stdout.strip())
    base = a.base
    if not base:
        for ref in ("origin/main", "main"):
            mb = git(["merge-base", "HEAD", ref], top)
            if mb.returncode == 0 and mb.stdout.strip():
                base = mb.stdout.strip()
                break
        else:
            base = "HEAD"
    docs = (folder / "docs").relative_to(top)
    names = [l for l in git(["diff", "--name-only", base, "--", str(docs)], top).stdout.splitlines() if l.endswith(".md")]
    if not names:
        print("直す前と変わった章はない")
        return
    with tempfile.TemporaryDirectory() as tmp:
        m = Path(tmp)
        (m / "before").mkdir()
        (m / "after").mkdir()
        pairs = 0
        for rel in names:
            name = Path(rel).name
            old = git(["show", f"{base}:{rel}"], top)
            new = top / rel
            if new.is_file():
                (m / "after" / name).write_text(roles.clean(new.read_text(encoding="utf-8")), encoding="utf-8")
            if old.returncode == 0:
                (m / "before" / name).write_text(roles.clean(old.stdout), encoding="utf-8")
                pairs += new.is_file()
        if not pairs:
            print("比べる章はない（変わったのは、新しい章か、消した章だけである）")
            return
        m2 = get_reader(folder)
        ans = roles.ask(PROMPT.format(reader=m2), SCHEMA, m, "opus", timeout=2400)
    if ans is None:
        sys.exit("答えを得られなかった。もう一度実行する")
    for i, it in enumerate(ans["items"], 1):
        print(f"{i}. {it['file']}（{it['kind']}）：{it['note']}\n   - 前：{it['before']}\n   - 後：{it['after']}")
    print(f"\n候補は {len(ans['items'])} 件（{pairs} 章を比べた）。1件ずつ、直す前と後を読んで確かめる。")


def get_reader(folder):
    """premises.md に「読む人」の行があれば、それを使う。"""
    p = folder / "premises.md"
    if p.is_file():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.lstrip("-* ").strip()
            for head in ("読む人：", "読む人は、"):
                if line.startswith(head) and len(line) > len(head) + 5:
                    return line[len(head):].strip()
    return roles.READER


if __name__ == "__main__":
    main()
