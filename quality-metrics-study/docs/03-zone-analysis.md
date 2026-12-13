# 3. ゾーン分析の課題

ゾーン分析は、人が作成とレビューを行い、その実績を基準値にする前提で成り立っており、AI 駆動開発ではこの前提が当てはまらなくなる。

## 3.1 前提

レビュー指摘率を例にとると、分子の指摘件数、分母の規模、比べる基準値のすべてが、人の作業を前提にしている。

<picture>
  <source media="(max-width: 600px)" srcset="img/premises-narrow.png 2x">
  <img src="img/premises.png" alt="レビュー指摘率は、指摘件数を規模で割り、基準値と比べる。これまでは、指摘件数は人のレビュー、規模は人が作成したコード、基準値は人の開発の実績だった。AI 駆動開発では、指摘件数は AI のレビュー、規模は AI が作成したコードになり、基準値にする実績はまだない">
</picture>

## 3.2 規模

AI が出力するコードの量は毎回異なるので、規模で割った値を、過去のプロジェクトの指標値と比べにくくなる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/density-example-narrow.png 2x">
  <img src="img/density-example.png" alt="同じ機能で同じ指摘が 10件の例。人が 1,000行で作成すると、レビュー指摘率は 10件/KLOC で範囲内。AI が 2,000行で作成すると 5件/KLOC になり、下限の 8件/KLOC を下回る">
</picture>

<div class="supplement" markdown>

Meta では、人が取り込んだ変更1件あたりの行数が、1年で **105.9%** 増えた。増加の 80% 超は、AI エージェントの支援によるものだった[^2]。

</div>

## 3.3 レビューの時間と指摘

AI のレビューの時間は変更の大きさに合わせてツールが決め、指摘の件数は導入したツールで大きく変わる[^3]。このため、AI のレビューの時間や指摘を取り込んでも、品質指標も斜めの線の傾きも、過去の基準値とは比べにくい。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-findings-narrow.png 2x">
  <img src="img/review-findings.png" alt="Anthropic では、実質的な指摘が付いたプルリクエストの割合が、AI のレビューの導入前の 16% から、導入後は 54% になった">
</picture>

<div class="supplement" markdown>

Anthropic は、レビューの指摘は主観的で、一貫せず、網羅的でもないので、安全な変更を見分ける評価の基準にできないと判断した。代わりに、障害や取り消しなど、取り込んだ後の結果を基準にした[^4]。

</div>

## 3.4 基準値

AI が作成したコードにどの程度の誤りが含まれるかは事前に予測しにくく、AI 駆動開発に合う新しい基準値を決めることも難しい[^1]。

## 3.5 人のレビュー

変更の量が人のレビューできる量を超え、すべての変更を人がレビューする進め方では追いつかなくなっている[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-bottleneck-narrow.png 2x">
  <img src="img/review-bottleneck.png" alt="AI エージェントが作成した変更が、人のレビューを待ってたまる">
</picture>

<div class="supplement" markdown>

- Meta では、24時間以内にレビューされる変更の割合が下がり、大きな組織では数千件の変更がレビューを待った[^2]
- Anthropic では、すべての変更をレビューし続けたチームに、数週間分のレビュー待ちがたまった[^4]

</div>

<div class="key-message" markdown>

AI 駆動開発では、**規模あたりの量を過去の実績と比べる判定**も、**人がすべての変更をレビューする進め方**も、難しくなる。

</div>

[^1]: [生成AIを使って開発したソフトウェアの品質保証（NTTデータ、2025年10月16日）](https://www.nttdata.com/jp/ja/trends/data-insight/2025/1016/)。原文は「生成AIは出力するソースコードの量や構造が毎回異なるため、ソースコードの量に依存する指標の場合、類似プロジェクト等の統計から求めた指標値との比較がしにくくなります」「生成AIを活用した開発に対応した指標値を設定するのも容易ではありません」
[^2]: [Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency（arXiv、2026年5月28日）](https://arxiv.org/abs/2605.30208)。Meta の研究者の論文。変更1件あたりの行数は、意味のある行だけを数えたもの
[^3]: [Bringing Code Review to Claude Code（Anthropic、2026年3月9日）](https://claude.com/resources/articles/code-review)。Anthropic の AI のレビューは、変更が大きいほど多くの AI エージェントで深く読み、1回のレビューに平均で約20分かかる。16% と 54% は、Anthropic の社内のプルリクエストの割合
[^4]: [Our PRs doubled every 45 days. Here's how code review kept up.（claude.dev Blog、2026年12月8日）](https://claude.dev/blog/our-prs-doubled-every-45-days/)
