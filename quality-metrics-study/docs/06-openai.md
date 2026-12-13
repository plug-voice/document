# 6. OpenAI

OpenAI は、人がレビューする代わりに、lint などの機械的な検査で、すべての変更を判定している。

## 6.1 人がコードを書かない開発

OpenAI のチームは、5か月間、人がコードを1行も書かずに、約 **100万行**のプロダクトを開発した[^1]。3人で約1,500件のプルリクエストを取り込み、人の QA の能力がボトルネックになった[^1]。

## 6.2 機械的な判定

AI エージェントの変更は、lint と、レイヤー間の依存の方向などを検証する構造テストで判定する[^1]。不合格なら、エラーメッセージで修正の方法を伝え、AI エージェントが直す。

<picture>
  <source media="(max-width: 600px)" srcset="img/harness-loop-narrow.png 2x">
  <img src="img/harness-loop.png" alt="AI エージェントの変更を lint と構造テストで判定する。不合格なら修正の方法をエラーメッセージで返し、AI エージェントが直す。合格した変更は AI エージェントがレビューしてマージする。人のレビューは任意">
</picture>

<div class="supplement" markdown>

OpenAI は、2026年11月に公表した Git のサーバー Pando も AI エージェントのチームで実装し、Git の標準の動作と比べるテスト、シミュレーションによるテスト、AI エージェントが書いた形式検証で検証した[^2]。

</div>

## 6.3 人の判断の取り込み

レビューの指摘や不具合は、その変更で直すだけでなく、文書か lint などのツールに取り込み、以降のすべての変更に適用する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/rule-capture-narrow.png 2x">
  <img src="img/rule-capture.png" alt="人のレビューでは、人の指摘でその変更だけが直る。OpenAI では、人の指摘や不具合を lint、構造テスト、文書に取り込み、すべての変更に毎回適用する">
</picture>

<div class="key-message" markdown>

OpenAI は、人の判断を **lint と構造テスト**に取り込み、すべての変更を毎回同じ基準で判定する。

</div>

[^1]: [ハーネスエンジニアリング：エージェントファーストの世界における Codex の活用（OpenAI、2026年2月11日）](https://openai.com/ja-JP/index/harness-engineering/)
[^2]: [Scaling Git at OpenAI（OpenAI、2026年11月2日）](https://openai.com/index/scaling-git-at-openai/)。1人のエンジニアが設計し、AI エージェントのチームが実装して、10週間で本番に移した
