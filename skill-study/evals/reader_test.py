#!/usr/bin/env python3
"""資料だけを読んだ人が、質問に答えられるかどうかを確認する。

資料の docs を別のフォルダに複製し、Claude Code を別プロセスとして起動して、
資料の記述だけで質問に答えさせる。このリポジトリの CLAUDE.md や、資料の外の知識を
使わせないためである。

使い方:
    python reader_test.py <資料の docs のフォルダ> <質問のファイル> <出力先のフォルダ>

出力先には、answers.md（質問ごとの答えと引用）を保存する。
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

if len(sys.argv) != 4:
    sys.exit(__doc__)
docs, questions, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()

work = out / "reader"
if work.exists():
    shutil.rmtree(work)
work.mkdir(parents=True)
subprocess.run(["git", "init", "-q", "."], cwd=work, check=True)
shutil.copytree(docs, work / "docs", ignore=shutil.ignore_patterns("stylesheets", "javascripts"))

prompt = (
    "docs フォルダの資料だけを読んで、次の質問に答えて。画像のファイルも読んでよい。"
    "資料の外の知識は使わない。Web も検索しない。\n"
    "質問ごとに、次の3行で答える。\n"
    "- 答え：資料の記述だけでわかること。資料に書かれていなければ「資料に書かれていない」\n"
    "- 引用：根拠にした記述を、ファイル名と行番号を付けて原文のまま\n"
    "- 判定：「答えられる」「一部だけ答えられる」「答えられない」のどれか\n"
    "推測で補わない。操作の質問は、資料の記述だけで実際に操作できるかどうかで判定する。\n\n"
    + questions.read_text(encoding="utf-8")
)
env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
result = subprocess.run(
    ["claude", "-p", prompt, "--model", "sonnet", "--allowedTools", "Read", "Glob", "Grep"],
    cwd=work, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=900)
(out / "answers.md").write_text(result.stdout, encoding="utf-8")
print(result.stdout)
