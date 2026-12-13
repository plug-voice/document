# 3. SKILL.md の書き方

SKILL.md には、スキルを選ぶための name と description を書き、その下に作業の手順を書く[^1]。

```markdown title="code-review/SKILL.md"
---
name: code-review
description: C のソースコードの変更を、プロジェクトのレビュー観点で確認する。コードのレビューを依頼されたときや、変更をコミットする前に使う。
---

# コードレビュー

1. 変更したファイルと行を、差分で確認する
2. 変更した行を、次の観点で確認する
    - 待ちループ：ハードウェアを待つループに、タイムアウトがあるか
    - 割り込み：割り込み処理と共有する変数に `volatile` が付いているか
    - 戻り値：関数の戻り値を確認しているか
    - バッファ：配列の範囲外を参照していないか
    - 数値：マジックナンバーを使わず、マクロで定義しているか
3. 指摘を、次の形式の表で出力する

| ファイル:行 | 重要度 | 指摘 | 修正案 |
| --- | --- | --- | --- |
| uart.c:42 | 高 | 受信待ちのループにタイムアウトがない | 経過時間が上限を超えたらループを抜ける |

指摘は、変更した行だけを対象にする。
```

## 3.1 name と description

先頭の `---` で囲んだ部分に、name と description を書く[^1]。

| 項目 | 書く内容 | 制約 |
| --- | --- | --- |
| name | スキルの名前。`/code-review` のように、人がスキルを指定するときに使う[^2] | 小文字の英数字とハイフン、64文字まで。フォルダ名と同じにする |
| description | 何をするかと、どんな依頼のときに使うか | 1,024文字まで |

Copilot は description でスキルを選ぶ（2章）。そのため、使う場面を、依頼で使われる語で description に書く[^3]。

<div class="compare" markdown>

| 悪い例 | 良い例 |
| --- | --- |
| レビューする。 | C のソースコードの変更を、プロジェクトのレビュー観点で確認する。**コードのレビューを依頼されたとき**や、**変更をコミットする前**に使う。 |

</div>

## 3.2 本文

本文には、プロジェクトで決めた作業の手順を短く書く[^4]。

| 項目 | 書き方 | code-review の例 |
| --- | --- | --- |
| 書くこと | 一般的なレビューのしかたは書かず、プロジェクトで決めた観点を書く[^4] | 手順 2 の観点（待ちループのタイムアウト、`volatile` など） |
| 手順 | 作業の順に書く[^4] | 差分の確認 → 観点での確認 → 指摘の出力 |
| 出力の形式 | 文章で説明せず、例で示す[^4] | 手順 3 の表の例 |
| 長さ | 500行以内にする。長くなる資料は別のファイルに分ける[^1] | 16行 |

[^1]: [Specification（Agent Skills）](https://agentskills.io/specification)
[^2]: [GitHub Copilot CLI のスキルを追加する（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
[^3]: [Optimizing skill descriptions（Agent Skills）](https://agentskills.io/skill-creation/optimizing-descriptions)
[^4]: [Best practices for skill creators（Agent Skills）](https://agentskills.io/skill-creation/best-practices)
