# 3. ゾーン分析の課題

ゾーン分析は、規模、レビューと試験の量、基準値が人の作業の実績であることを前提にしており、AI 駆動開発では、過去の基準値と比べる判定が難しくなる。

## 3.1 前提

品質指標の分子、分母、比べる基準値は、どれも人の作業の実績である。

<picture>
  <source media="(max-width: 600px)" srcset="img/premises-narrow.png 2x">
  <img src="img/premises.png" alt="品質指標は、レビュー・試験の量と誤りの件数を規模で割り、基準値と比べる。これまでは、量と件数は人のレビュー・試験、規模は人が作成した成果物、基準値は人の開発の実績だった。AI 駆動開発では、量と件数は AI のレビュー・試験、規模は AI が作成した成果物になり、基準値にする実績はまだない">
</picture>

## 3.2 規模

AI が出力するコードの量は毎回異なるので、規模で割った値を、過去のプロジェクトの指標値と比べにくくなる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/density-example-narrow.png 2x">
  <img src="img/density-example.png" alt="同じ機能で同じ指摘が 10件の例。人が 1,000行で作成すると、レビュー指摘率は 10件/KLOC で範囲内。AI が 2,000行で作成すると 5件/KLOC になり、下限の 8件/KLOC を下回る">
</picture>

<div class="supplement" markdown>

AI エージェントを導入したオープンソースのリポジトリでは、設計上の問題の件数はほぼ変わらず、コードの行数が **12.8%** 増えたので、規模あたりの件数は **6.7%** 下がった。論文は、これを品質の向上ではなく、分母が増えた効果としている[^2]。

</div>

## 3.3 レビュー

レビューを AI エージェントが行うと、人のレビュー工数は減る。AI のレビューの時間や指摘を数えても、時間はツールが決め、指摘の件数はツールで大きく変わる[^3]ので、品質指標も斜めの線の傾きも、過去の基準値とは比べにくい。

<picture>
  <source media="(max-width: 600px)" srcset="img/zone-shift-review-narrow.png 2x">
  <img src="img/zone-shift-review.png" alt="レビュー密度とレビュー指摘率で分けたゾーンの例。これまでは中央のゾーンにあった点が、人のレビュー工数だけを数えると、レビュー密度が下限を下回って左へ動く。AI のレビューの指摘も数えると、レビュー指摘率が上限を超えて上へ動く">
</picture>

<div class="supplement" markdown>

Anthropic の社内では、レビューで実質的な指摘が付いたコードの変更の割合が、AI のレビューを導入する前の **16%** から、導入後は **54%** になった[^3]。

</div>

## 3.4 試験

試験項目を AI エージェントが作成すると、件数は人が作成したときより大きく増えるので、試験密度は過去の基準値と比べにくい。

<picture>
  <source media="(max-width: 600px)" srcset="img/zone-shift-test-narrow.png 2x">
  <img src="img/zone-shift-test.png" alt="試験密度と試験誤り検出率で分けたゾーンの例。これまでは中央のゾーンにあった点が、AI エージェントが試験項目を作成すると、試験密度が上限を超えて右へ動く">
</picture>

<div class="supplement" markdown>

日立システムズでは、試験項目の作成に AI を使うと、試験項目の密度が約2.9倍になった（6章）。

</div>

## 3.5 基準値

AI が作成した成果物にどの程度の誤りが含まれるかは事前に予測しにくく、AI 駆動開発に合う新しい基準値を決めることも難しい[^1]。

<div class="key-message" markdown>

AI 駆動開発では、**作業者と作業方法が過去の実績とそろわなくなる**ので、規模、レビュー、試験の測定値を、過去の基準値と比べる判定が難しくなる。

</div>

[^1]: [生成AIを使って開発したソフトウェアの品質保証（NTTデータ、2025年10月16日）](https://www.nttdata.com/jp/ja/trends/data-insight/2025/1016/)。原文は「生成AIは出力するソースコードの量や構造が毎回異なるため、ソースコードの量に依存する指標の場合、類似プロジェクト等の統計から求めた指標値との比較がしにくくなります」「生成AIを活用した開発に対応した指標値を設定するのも容易ではありません」
[^2]: [Mining Architectural Quality Under Agentic AI Adoption: A Causal Study of Java Repositories（arXiv、2026年6月11日）](https://arxiv.org/abs/2606.13298)。SEAA 2026（2026年9月）で発表された論文。Java のリポジトリのうち、AI エージェントを導入した 74 と、導入していない 77 を、13か月にわたって比べた。件数は、アーキテクチャスメルと呼ばれる設計上の問題の数
[^3]: [Bringing Code Review to Claude Code（Anthropic、2026年3月9日）](https://claude.com/resources/articles/code-review)。Anthropic の AI のレビューは、変更が大きいほど多くの AI エージェントで深く読み、1回のレビューに平均で約20分かかる
