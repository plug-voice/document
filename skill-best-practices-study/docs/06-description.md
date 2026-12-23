# 6. description

AI は description を読んで使うスキルを選ぶので、何をするかといつ使うかを、依頼で使う語で書く。

## 6.1 書く内容

description は、「何をするか」と「いつ使うか」の順に書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/desc-parts-narrow.png 2x">
  <img src="img/desc-parts.png" alt="fix-static-analysis の description。「何をするか」は「C のソースコードを cppcheck で静的解析し、指摘を修正する。修正しない指摘は逸脱として記録する。」、「いつ使うか」は「静的解析や cppcheck の指摘の修正、警告の解消、逸脱の記録を依頼されたときに使う。」">
</picture>

## 6.2 依頼で使う語

「いつ使うか」には、人が実際に依頼で使う語を書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/desc-words-narrow.png 2x">
  <img src="img/desc-words.png" alt="人が依頼で使う文と、description に書く語の対応。「静的解析の指摘を修正して。」には「静的解析、指摘の修正」、「cppcheck の警告を消して。」には「cppcheck、警告の解消」、「この指摘は直さないので、記録しておいて。」には「逸脱の記録」を書く">
</picture>

## 6.3 ほかのスキルとの境界

似たスキルがあるときは、作業の違いがわかるように、それぞれのスキルが何をするかを具体的に書く[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/boundary-narrow.png 2x">
  <img src="img/boundary.png" alt="2つのスキルの書き分け。「cppcheck の警告を消して。」という依頼では、「静的解析の指摘を修正する。修正しない指摘は逸脱として記録する。」と書いた fix-static-analysis が選ばれる。「battery.c をレビューして。」という依頼では、「C のコードをレビューし、指摘を表で報告する。」と書いた code-review が選ばれる">
</picture>

## 6.4 name

name もスキルを選ぶ手がかりになるので、作業の内容がわかる名前にする[^1]。

<div class="compare" markdown>

| 悪い例 | 良い例 |
| --- | --- |
| `helper`、`tools`、`code-helper` | `fix-static-analysis` |

</div>

## 6.5 選ばれるかどうかの確認

description を書いたら、選ばれてほしい依頼と、選ばれてほしくない依頼の両方で、スキルが選ばれるかどうかを確認する[^2][^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/trigger-narrow.png 2x">
  <img src="img/trigger.png" alt="3回の実行のうち、スキルが選ばれた回数。description が「コードの品質を改善する。」のとき、選ばれてほしい4つの依頼では、「静的解析の指摘を修正して。」が1回、「cppcheck の警告を消して。」が3回、「battery_log.c の警告を直して。」が1回、「…の指摘は、直さないことにした。記録しておいて。」が0回。選ばれてほしくない依頼では、「battery.c の処理を読みやすくして。」が2回、「battery_log.c に、ログを消す関数を追加して。」が3回。何をするかと、いつ使うかを書いた description では、選ばれてほしい依頼はすべて3回、選ばれてほしくない依頼はすべて0回">
</picture>

選ばれてほしくない依頼には、同じファイル名や似た語を含む、別の作業の依頼を使う[^2]。

<div class="supplement" markdown>

図は、どちらも name を `code-helper` にして比べた結果である。name を `fix-static-analysis` にすると、「コードの品質を改善する。」でも、選ばれてほしい4つの依頼で毎回選ばれた。

</div>

<div class="key-message" markdown>

name と description には、**何をするかといつ使うか**を、依頼で使う語で書く。書いた後は、選ばれてほしくない依頼も使って確認する。

</div>

[^1]: [スキル作成のベストプラクティス（Claude Platform Docs）](https://platform.claude.com/docs/ja/agents-and-tools/agent-skills/best-practices)
[^2]: [Optimizing skill descriptions（Agent Skills）](https://agentskills.io/skill-creation/optimizing-descriptions)
[^3]: 図は、2026年12月に、Claude Code で3回ずつ実行した結果
