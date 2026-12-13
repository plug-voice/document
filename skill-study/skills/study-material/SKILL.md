---
name: study-material
description: 技術勉強会の資料を、MkDocs の Web サイトとして作成する。勉強会の資料や、技術の説明資料の作成を依頼されたときに使う。
compatibility: Python 3 と mkdocs-material が必要
---

# 勉強会資料の作成

わかりやすく自然な日本語で書くことを、最優先にする。

1. 依頼者と、勉強会の目的、ゴール、読む人を擦り合わせる。依頼に書かれていない項目は質問し、次の形式で提示する。合意を得てから 2 に進む

| 項目 | 内容 |
| --- | --- |
| 目的 | SVN を使ってきた開発者に、Git・GitHub での作業の流れを理解してもらう |
| ゴール | 読んだ人が、ブランチの作成からマージまでを自分で操作できる |
| 読む人 | 組み込み機器のソフトウェア開発者。SVN を使ってきた |

2. [調査の進め方](references/research.md)に従い、題材を複数の調査エージェントで調査する
3. [資料の書き方](references/writing-rules.md)の「構成」に従って構成を決め、次の形式で提示する。承認を得てから 4 に進む

| 章 | 伝えたいこと |
| --- | --- |
| 1. Git と GitHub | Git は履歴を管理するツールで、GitHub はそのリポジトリを共有するサービスである |
| 2. SVN との違い | commit は手元への記録で、push して初めて共有される |

4. `python scripts/new_material.py <フォルダ名> "<資料の題名>"` を実行し、資料のフォルダを作成する
5. 章ごとに、`docs/01-git.md` のように章番号を付けた Markdown のファイルを作成し、`mkdocs.yml` の `nav` と `docs/index.md` の目次に追加する。本文は[資料の書き方](references/writing-rules.md)に従って書き、図は Mermaid か SVG で作成する
6. `mkdocs build --strict -f <フォルダ名>/mkdocs.yml` を実行し、警告がなくなるまで修正する
7. `python scripts/check_links.py <フォルダ名>` を実行し、資料のすべてのリンクを検証する。`NG` と `REDIRECT` のリンクを修正し、`OK` のリンクも、リンクの文字がページの題名と合っているかどうかを確認する
8. `python scripts/count_ratio.py <フォルダ名>` を実行し、図と文章の比率を確認する。図1枚あたりの字数が目安を大きく超える章は、文を図に置き換える
9. [資料の書き方](references/writing-rules.md)の「提出前の確認」を1項目ずつ確認し、合わない箇所を修正する
