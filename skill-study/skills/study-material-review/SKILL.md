---
name: study-material-review
description: MkDocs で作成した技術勉強会の資料をレビューし、指摘を表で報告する。勉強会の資料のレビューや、公開前の確認を依頼されたときに使う。
compatibility: Python 3 と mkdocs-material が必要
---

# 勉強会資料のレビュー

資料は修正せず、指摘だけを報告する。

1. `mkdocs build --strict -f <フォルダ名>/mkdocs.yml` を実行し、警告を指摘に加える
2. `python scripts/check_links.py <フォルダ名>` を実行し、資料のすべてのリンクを検証する。`NG` と `REDIRECT` のリンクを指摘に加える。`OK` のリンクも開き、リンクの文字がページの題名と合っているかどうかを確認する
3. `python scripts/count_ratio.py <フォルダ名>` を実行する。図1枚あたりの字数が約200字を大きく超える章を、指摘に加える
4. `python scripts/check_japanese.py <フォルダ名>` を実行する。本文、表のセル、図の語、画像の alt から、不自然な文と無駄な文の候補が出力される
    - 「直す」の候補は、すべて指摘に加える
    - 「確かめる」の候補は、[日本語の型](references/japanese-patterns.md)の同じ記号の例と比べ、当てはまるものを指摘に加える
5. `python scripts/check_japanese.py <フォルダ名> --sentences` を実行し、1文1行で出力された本文を、[日本語の型](references/japanese-patterns.md)の検出が「目」の型で1文ずつ確認する。表のセル、図の語、画像の alt も同じ型で確認する
6. 資料を先頭から読み、[レビューの観点](references/review-points.md)で1項目ずつ確認する
7. 指摘を、次の形式の表で出力する。行番号は、手順 4 と 5 の出力にあるファイルごとの行番号を使う。指摘がないときは「指摘なし」と出力する

| ファイル:行 | 観点 | 指摘 | 修正案 |
| --- | --- | --- | --- |
| 02-svn.md:12 | 日本語（C3） | 「AI が自分で修正する」が直訳調である | 「AI が自律的に修正する」と書く |
| 02-svn.md:20 | 無駄（E1） | 「フォルダ構成の例を示す。」は前置きである | 消す |
| 03-flow.md:8 | 図と文章 | 表の直前の文が、表と同じことを述べている | 表から読み取ってほしい結論の1文に置き換える |
