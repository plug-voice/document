# 付録 勉強会資料のスキル

この資料を含む勉強会資料の作成手順と書き方を、作成のスキル `study-material`、レビューのスキル `study-material-review`、更新のスキル `study-material-update` にまとめた。

<picture>
  <source media="(max-width: 600px)" srcset="img/study-material-tree-narrow.png 2x">
  <img src="img/study-material-tree.png" alt="3つのスキルのフォルダツリー。study-material は、手順の SKILL.md、資料のフォルダを作成する scripts/new_material.py、構成と図の不備を探す scripts/check_structure.py、不自然な文と無駄な文を探す scripts/check_japanese.py、調査の進め方の references/research.md、資料の書き方の references/writing-rules.md、構成と図の型の references/structure-patterns.md、日本語の型の references/japanese-patterns.md、資料のひな形の assets/template/、手本の資料の assets/example/、調査エージェントのひな形の assets/researcher.agent.md。study-material-review は、手順の SKILL.md、リンクを検証する scripts/check_links.py、図と文章の比率を数える scripts/count_ratio.py、構成と図の不備を探す scripts/check_structure.py、不自然な文と無駄な文を探す scripts/check_japanese.py、レビューの観点の references/review-points.md、構成と図の型の references/structure-patterns.md、日本語の型の references/japanese-patterns.md。study-material-update は、手順の SKILL.md、出典と本文の行を一覧にする scripts/list_claims.py、調査の進め方の references/research.md">
</picture>

## 作成のスキル

```markdown title="study-material/SKILL.md"
--8<-- "skills/study-material/SKILL.md"
```

## レビューのスキル

作成のスキルは、手順の最後でレビューのスキルを使う。レビューのスキルは資料を修正せず、指摘だけを報告する。

```markdown title="study-material-review/SKILL.md"
--8<-- "skills/study-material-review/SKILL.md"
```

## 更新のスキル

更新のスキルは、作成済みの資料の記述が今も成り立つかどうかを調査し、古くなった記述を修正する。

```markdown title="study-material-update/SKILL.md"
--8<-- "skills/study-material-update/SKILL.md"
```

## 使い方

スキルのファイルは、[skill-study/skills](https://github.com/plug-voice/document/tree/main/skill-study/skills) にある。3つのフォルダを 1.2 の置き場所にコピーし、依頼に `/study-material` を書いて指定する。

``` { .text .no-copy title="依頼の例" }
/study-material Git のブランチ運用の勉強会資料を作成して。
読む人は、SVN を使ってきた開発者。
```
