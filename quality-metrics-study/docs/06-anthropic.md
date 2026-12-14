# 6. Anthropic

Anthropic は、マージした後の結果を毎日確認し、変更の量が増えても品質が下がっていないことを確かめている。

## 6.1 品質指標

Anthropic は、変更の品質を、レビューの指摘ではなく、障害、不具合、取り消しなど、マージした後に利用者へ影響した結果で測る[^1]。

## 6.2 基準

取り消しは、マージした変更 1,000件あたりの件数にして、自社の以前の値と比べる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/revert-trend-narrow.png 2x">
  <img src="img/revert-trend.png" alt="マージした変更 1,000件あたりの取り消しの件数は、2026年6月の 4.9件から、2026年10月は 1.6件に減った。この間に、マージした変更の件数は 7倍超に増えた">
</picture>

## 6.3 判定

測った結果は毎日確認し、基準値から外れたときは原因を調べて、変更の承認の方法を見直す[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/outcome-loop-narrow.png 2x">
  <img src="img/outcome-loop.png" alt="マージした後の結果（障害、不具合、取り消し）を測り、毎日、基準値と比べる。基準値から外れたときは原因を調べ、変更の承認の方法を見直して、次の変更に反映する">
</picture>

<div class="key-message" markdown>

Anthropic は、**マージした後の結果**を自社の以前の値と比べ、変更が増えても**品質が下がっていないこと**を確かめている。

</div>

[^1]: [Our PRs doubled every 45 days. Here's how code review kept up.（claude.dev Blog、2026年12月8日）](https://claude.dev/blog/our-prs-doubled-every-45-days/)。Claude Code と Claude アプリのリポジトリを合わせた値。不具合を後から別の変更で修正したものは、取り消しに数えていない
