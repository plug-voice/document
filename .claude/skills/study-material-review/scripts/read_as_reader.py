#!/usr/bin/env python3
"""資料を、作成の経緯も書き方の決まりも知らない別の AI に、読む人として読ませる。

書いた本人は、何を言いたかったのかを知っているので、不自然な箇所に気づきにくい。
このスクリプトは、資料の Markdown と読む人の説明だけを別の AI に渡し、読んだ感想を
report.md に書かせる。合否の判定はしない。感想を読んで直すのは、書いた本人である。

リポジトリの外のフォルダで Claude Code を別プロセスとして起動するので、リポジトリの
指示ファイルとスキルは読み込まれない。Claude Code がないときは、--print-prompt で
依頼の文を表示し、資料の docs だけを置いたフォルダで、使っている AI ツールの
新しいセッションに渡す。

使い方:
    python read_as_reader.py <資料の docs フォルダ> "<読む人の説明>" <出力先のフォルダ> [手本の docs フォルダ]
    python read_as_reader.py --print-prompt "<読む人の説明>"

出力先は、リポジトリの外のフォルダにする。中身は実行のたびに作り直す。
"""
import os
import shutil
import subprocess
import sys
from pathlib import Path


def build_prompt(reader, with_example):
    first = (
        "まず example フォルダの資料を読んでください。これは、同じ職場で「わかりやすい」と評価された別の題材の資料です。\n"
        "次に、material フォルダの資料を、index.md から章の順に、先頭から最後まで読んでください。飛ばし読みはしないでください。"
        if with_example else
        "material フォルダの資料を、index.md から章の順に、先頭から最後まで読んでください。飛ばし読みはしないでください。"
    )
    compare = "example の資料と比べて、読みやすさはどうでしたか。" if with_example else ""
    return f"""あなたは、{reader}です。勉強会に参加して、material フォルダの資料で説明を受けます。

{first}

読み終えたら、読んだ人の感想として、次を report.md に日本語で書いてください。資料を直す必要はありません。

1. 全体の感想：この資料は、読んで自然に理解できましたか。{compare}なぜそう感じたかを、率直に書いてください
2. 章ごとの感想：章ごとに、何がわかったか、どこで引っかかったか
3. 引っかかった箇所の一覧：読んでいて、意味がとれなかった文、日本語として不自然な文、唐突な文、何のために書かれているのかわからない文や表やコードを、ファイル名と、その文の引用とともに、すべて挙げてください。それぞれ、なぜ引っかかったかを一言で書いてください

お世辞は不要です。引っかからなかった箇所を無理に挙げる必要もありません。"""


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--print-prompt":
        print(build_prompt(args[1], False))
        return
    if len(args) not in (3, 4):
        sys.exit(__doc__)
    docs, reader, out = Path(args[0]), args[1], Path(args[2]).resolve()
    example = Path(args[3]) if len(args) == 4 else Path(__file__).resolve().parent.parent / "assets/example/markdown-study/docs"
    with_example = example.is_dir()
    if out.exists():
        shutil.rmtree(out)
    for src, name in ((docs, "material"), (example, "example")):
        if name == "example" and not with_example:
            continue
        (out / name).mkdir(parents=True)
        for f in sorted(src.glob("*.md")):
            shutil.copy(f, out / name / f.name)
    env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    subprocess.run(["git", "init", "-q", "."], cwd=out, check=True)
    cmd = ["claude", "-p", build_prompt(reader, with_example), "--model", "sonnet",
           "--permission-mode", "acceptEdits", "--allowedTools", "Read", "Write", "Glob", "Grep",
           "--output-format", "text"]
    r = subprocess.run(cmd, cwd=out, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=1500)
    (out / "stdout.txt").write_text(r.stdout + r.stderr, encoding="utf-8")
    report = out / "report.md"
    print(report, "を作成した" if report.exists() else "が作成されなかった。stdout.txt を確認する")


if __name__ == "__main__":
    main()
