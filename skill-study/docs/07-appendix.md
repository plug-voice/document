# 付録 勉強会資料を作成するスキル

この資料を含む勉強会資料の作成手順と書き方を、スキル `study-material` にまとめた。6章と同じく、SKILL.md 以外のファイルを役割ごとのフォルダに置いている。

<picture>
  <source media="(max-width: 600px)" srcset="img/study-material-tree-narrow.png 2x">
  <img src="img/study-material-tree.png" alt="study-material スキルのフォルダツリー。SKILL.md は手順。scripts/ の new_material.py は資料のフォルダを作成するスクリプト。references/ の writing-rules.md は資料の書き方。assets/ の template/ は資料のひな形">
</picture>

## SKILL.md

```markdown title="study-material/SKILL.md"
--8<-- "skills/study-material/SKILL.md"
```

## 使い方

スキルのファイルは、[skill-study/skills/study-material](https://github.com/xclang-brain/document/tree/main/skill-study/skills/study-material) にある。フォルダごと 1.2 の置き場所にコピーし、依頼に `/study-material` を書いて指定する。

``` { .text .no-copy title="依頼の例" }
/study-material Git のブランチ運用の勉強会資料を作成して。
読む人は、SVN を使ってきた開発者。
```
