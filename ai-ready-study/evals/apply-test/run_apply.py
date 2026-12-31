#!/usr/bin/env python3
"""資料だけを読んだ別の AI に、別の題材で文書の構造を決めさせる。
使い方: run_apply.py <資料の docs> <brief.md> <出力先>"""
import os, shutil, subprocess, sys
from pathlib import Path
docs, brief, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]).resolve()
if out.exists(): shutil.rmtree(out)
(out / "material").mkdir(parents=True)
for f in sorted(docs.glob("*.md")): shutil.copy(f, out / "material" / f.name)
shutil.copy(brief, out / "brief.md")
prompt = """あなたは、組み込み機器のソフトウェア開発部門の開発者です。仕様書と設計書を書いています。勉強会で、material フォルダの資料の説明を受けました。

まず、material フォルダの資料を、index.md から順に、最後まで読んでください。
次に、brief.md を読んでください。あなたが担当しているプロジェクトの状況です。

勉強会で学んだことだけを使って、brief.md のプロジェクトで、AI に実装を任せるための文書を用意してください。work フォルダを作り、その中に、実際のフォルダ構成で、必要だと判断した文書のファイルを作成してください（コードは書かなくてよい）。資料のサンプルのファイルを写すのではなく、自分のプロジェクトの内容で書いてください。

最後に、work/decisions.md に、次の3つを日本語で書いてください。

1. 決めたこと：何をどう決めたか（フォルダ、ファイル、見出し、番号、書き方、既存の Word の文書の扱い、など）を1つずつ。それぞれ、そう決めた理由を、自分の言葉で書いてください
2. 資料を読んでも決められなかったこと：どうすればよいのかが資料からはわからず、自分の考えで決めたこと、または決められなかったこと。それぞれ、資料のどこを読んで、何がわからなかったのかを書いてください
3. 資料のやり方のうち、自分のプロジェクトでは使わなかったことと、その理由

わからなかったことは、隠さずに 2 に書いてください。資料の知識以外で補った箇所も 2 に書いてください。"""
env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
subprocess.run(["git", "init", "-q", "."], cwd=out, check=True)
r = subprocess.run(["claude", "-p", prompt, "--model", "sonnet", "--permission-mode", "acceptEdits",
    "--allowedTools", "Read", "Write", "Glob", "Grep", "--output-format", "text"],
    cwd=out, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=1700)
(out / "stdout.txt").write_text(r.stdout + r.stderr)
print(out, "decisions:", (out / "work/decisions.md").exists())
