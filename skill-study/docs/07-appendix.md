# 付録 勉強会資料のスキル

この資料を含む勉強会資料の作成手順と書き方を、作成のスキル `study-material`、レビューのスキル `study-material-review`、更新のスキル `study-material-update` にまとめた。

<picture>
  <source media="(max-width: 600px)" srcset="img/study-material-tree-narrow.png 2x">
  <img src="img/study-material-tree.png" alt="3つのスキルのフォルダツリー。study-material は、手順の SKILL.md、資料のフォルダを作成する scripts/new_material.py、別の AI に下書きを作成させる scripts/draft.py、依頼者の評価を基準に文体を判定する scripts/gate.py、別の AI を役として実行する部品の scripts/roles.py、ビルド、英語、表示、文章量を確認する scripts/check.py、説明のない英語を探す scripts/find_english.py、リンクを検証する scripts/check_links.py、画面の画像を保存する scripts/shots.js、依頼者に見せるページを作成する scripts/preview.py、修正前と修正後を比較させる scripts/compare.py、資料に図の部品を追加する scripts/add_parts.py、書き手への依頼書の references/brief.md、新しい資料の設計の references/design.md、調査と材料の references/research.md、図の部品の references/figures.md、指摘の受け方の references/feedback.md、文の修正例の references/writing.md、文体の手本の assets/example/、依頼者の評価（判定の基準）の assets/judge/、資料のひな形の assets/template/、調査エージェントのひな形の assets/researcher.agent.md。study-material-review は、手順の SKILL.md、別の AI に読ませ、候補を表示する scripts/review.py。study-material-update は、手順の SKILL.md、出典と本文の行を一覧にする scripts/list_claims.py">
</picture>

## 作成のスキル

````markdown title="study-material/SKILL.md"
--8<-- "skills/study-material/SKILL.md"
````

## レビューのスキル

レビューのスキルは、資料を修正せず、指摘だけを報告する。

````markdown title="study-material-review/SKILL.md"
--8<-- "skills/study-material-review/SKILL.md"
````

## 更新のスキル

更新のスキルは、作成済みの資料の記述が今も成り立つかどうかを調査し、古くなった記述を修正する。

````markdown title="study-material-update/SKILL.md"
--8<-- "skills/study-material-update/SKILL.md"
````

## 使い方

スキルのファイルは、[skill-study/skills](https://github.com/plug-voice/document/tree/main/skill-study/skills) にある。3つのフォルダを 1.2 の置き場所にコピーし、依頼に `/study-material` を書いて指定する。

作成のスキルは、下書きを別の AI に書かせるのに、Claude Code の `claude` コマンドを使う。`claude` コマンドがない環境では、スキルの最後の節の手順で、サブエージェントに書かせる。

``` { .text .no-copy title="依頼の例" }
/study-material Git のブランチ運用の勉強会資料を作成して。
読む人は、SVN を使ってきた開発者。
```
