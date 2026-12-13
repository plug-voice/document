---
name: study-material
description: 技術勉強会の資料を、MkDocs の Web サイトとして作成する。勉強会の資料や、技術の説明資料の作成を依頼されたときに使う。
compatibility: Python 3 と mkdocs-material が必要
---

# 勉強会資料の作成

1. 依頼から、資料の目的（読んだ人にどうなってほしいか）と読む人を確認する。依頼に書かれていなければ、質問する
2. 題材を一次情報（公式ドキュメント、仕様、公式の発表）で調査する。資料に書く事実ごとに、出典の URL、題名、公表日を控え、脚注に使う
3. [資料の書き方](references/writing-rules.md)の「構成」に従って構成を決め、次の形式で提示する。承認を得てから 4 に進む

| 章 | 伝えたいこと |
| --- | --- |
| 1. Git と GitHub | Git は履歴を管理するツールで、GitHub はそのリポジトリを共有するサービスである |
| 2. SVN との違い | commit は手元への記録で、push して初めて共有される |

4. `python scripts/new_material.py <フォルダ名> "<資料の題名>"` を実行し、資料のフォルダを作成する
5. 章ごとに、`docs/01-git.md` のように章番号を付けた Markdown のファイルを作成し、`mkdocs.yml` の `nav` と `docs/index.md` の目次に追加する。本文は[資料の書き方](references/writing-rules.md)に従って書く
6. `mkdocs build --strict -f <フォルダ名>/mkdocs.yml` を実行し、警告がなくなるまで修正する
7. [資料の書き方](references/writing-rules.md)の「提出前の確認」を1項目ずつ確認し、合わない箇所を修正する
