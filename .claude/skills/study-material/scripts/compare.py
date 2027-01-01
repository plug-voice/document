#!/usr/bin/env python3
"""修正した資料を、修正前と比較する。修正の経緯を知らない別の AI に、修正前と修正後を読ませる。

使い方:
    python compare.py <資料のフォルダ> [--base <比較元>]

- 比較元は、Git のコミットかブランチで指定する。省略した場合は、origin/main から分岐した時点（なければ HEAD）とする
- 比較の対象は、<資料のフォルダ>/docs/ で変更された Markdown である。コミットしていない変更も含む
- 次の2種類の候補を表示する。資料は変更しない
    消えた：修正前にあった主語、対象、条件、理由、数値、例が、修正後にない
    読みにくくなった：修正後のほうが、意味を理解しにくい

候補は、当たっているとは限らない。1件ずつ、修正前と修正後を読んで確認する。
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import roles  # noqa: E402

PROMPT = """material フォルダの before には勉強会資料の修正前の章、after には修正後の章が入っている。同じ名前のファイルを段落ごとに比較する。after にしかないファイルは新しく書かれた章であるため、比較しない。

読む人：{reader}

次のどちらかに該当する箇所だけを挙げる。
- 消えた：修正前にあった主語、対象、条件、理由、数値、例が修正後になく、だれが何をするのか、いつ成り立つのか、なぜそうするのかを、読む人が読み取れなくなった
- 読みにくくなった：修正後のほうが意味を理解しにくい。日本語として不自然になった。前後の文とつながらなくなった

次の箇所は挙げない。
- 言い回しが変わっただけで、同じ内容を読み取れる箇所
- 節や話題の全体が削除された箇所（意図した削除として扱う）。ただし、削除された節で説明していた用語が、後の章で説明なしに使用されている場合は、「消えた」として挙げる
- 修正後のほうが良くなった箇所

該当する箇所がなければ、空のリストを返す。before には修正前の文を、after には修正後の文をそのまま写す（修正後に対応する文がなければ「なし」とする）。note には、何が読み取れなくなったのか、何が読みにくいのかを1文で書く。"""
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
        print("修正前から変更された章はない")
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
            print("比較する章はない（変更されたのは、追加した章か削除した章だけである）")
            return
        m2 = get_reader(folder)
        ans = roles.ask(PROMPT.format(reader=m2), SCHEMA, m, "opus", timeout=2400)
    if ans is None:
        sys.exit("回答を得られなかった。もう一度実行する")
    for i, it in enumerate(ans["items"], 1):
        print(f"{i}. {it['file']}（{it['kind']}）：{it['note']}\n   - 前：{it['before']}\n   - 後：{it['after']}")
    print(f"\n候補は {len(ans['items'])} 件（{pairs} 章を比較した）。1件ずつ、修正前と修正後を読んで確認する。")


def get_reader(folder):
    """premises.md に「読む人」の行があれば、それを使用する。"""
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
