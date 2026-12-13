# 9. 事例の比較

各社は、規模あたりの量を過去の実績と比べる代わりに、変更ごとにリスクと検査で判定し、その基準を取り込んだ後の結果で調整している。

## 9.1 判定の基準

各社は、人のレビューの量と判断に頼っていた判定を、人の作業の量に左右されない基準に置き換えている。

<picture>
  <source media="(max-width: 600px)" srcset="img/criteria-map-narrow.png 2x">
  <img src="img/criteria-map.png" alt="人がすべての変更をレビューする代わりに、Meta はリスクで人が見る変更を選ぶ。指摘の件数の代わりに、Uber は修正されたかどうかと既知の不具合を見つけたかで評価する。人の判断の代わりに、OpenAI と AUMOVIO は毎回同じ結果を出す検査を使う">
</picture>

## 9.2 判定の時点

判定は工程の終わりにまとめて行わず、変更ごとに行い、変更ごとには判断できない観点だけを後で見る。

<picture>
  <source media="(max-width: 600px)" srcset="img/timing-narrow.png 2x">
  <img src="img/timing.png" alt="ゾーン分析は、設計、実装、試験の各工程の終わりに判定する。各社は変更ごとに判定し、変更がたまった変更静止点で構造を見て、出荷の前に製品検査を行う">
</picture>

## 9.3 基準の調整

判定のしきい値は、過去の実績から一度決めるのではなく、取り込んだ後の取り消しや障害を見て調整する。

<picture>
  <source media="(max-width: 600px)" srcset="img/calibration-narrow.png 2x">
  <img src="img/calibration.png" alt="しきい値で判定して取り込み、取り消しや障害を測り、その結果を見てしきい値を調整する">
</picture>

<div class="supplement" markdown>

- Meta は、RADAR で取り込む対象を、リスクの低い 25% の変更から 50% に広げた。広げた後も、取り込んだ変更の取り消しと障害の割合は、ほかの変更より低かった[^1]
- Uber は、uReview の確信度のしきい値を、開発者の評価と、指摘が修正されたかどうかの評価で調整している[^2]

</div>

<div class="key-message" markdown>

各社は、工程の終わりに量を基準値と比べるのではなく、**変更ごとにリスクと検査で判定**し、その基準を**取り消しや障害で調整**している。

</div>

[^1]: [Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency（arXiv、2026年5月28日）](https://arxiv.org/abs/2605.30208)
[^2]: [uReview: Scalable, Trustworthy GenAI for Code Review at Uber（Uber、2025年8月12日）](https://www.uber.com/jp/en/blog/ureview/)
