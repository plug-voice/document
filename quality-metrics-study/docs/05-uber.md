# 5. Uber

Uber は、AI のレビューの指摘を、件数ではなく、修正されたかどうかと、既知の不具合を見つけたかどうかで評価している。

## 5.1 uReview

Uber は、指摘の量より質がはるかに重要だとして、AI のレビュー uReview で、確信度の低い指摘を除いてから投稿する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ureview-flow-narrow.png 2x">
  <img src="img/ureview-flow.png" alt="uReview は、変更に対して指摘を生成し、別のプロンプトで確信度を採点し、しきい値未満の指摘を除いて投稿する。開発者は、指摘が役に立ったかどうかを評価する">
</picture>

## 5.2 修正された割合

uReview の指摘は、同じ変更の中で修正された割合で評価し、AI の指摘は 65%、人の指摘は 51% だった[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/addressed-rate-narrow.png 2x">
  <img src="img/addressed-rate.png" alt="同じ変更の中で修正された指摘の割合は、AI の指摘が 65%、人の指摘が 51%">
</picture>

<div class="supplement" markdown>

修正されたかどうかは、最後のコミットに uReview を5回実行し、同じ指摘が1回も出なければ修正されたとみなす[^1]。

</div>

## 5.3 既知の不具合での評価

uReview の能力は、既知の不具合を含む実際のプルリクエストで、適合率と再現率を測って評価する[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/precision-recall-narrow.png 2x">
  <img src="img/precision-recall.png" alt="例として、既知の不具合 10件のうち AI が 6件を見つけると、再現率は 60%。AI の指摘 8件のうち 6件が既知の不具合なら、適合率は 75%。F1 は再現率と適合率の調和平均">
</picture>

<div class="key-message" markdown>

Uber は、AI の指摘を件数で数えず、**修正されたかどうか**と、**既知の不具合に対する適合率と再現率**で評価する。

</div>

[^1]: [uReview: Scalable, Trustworthy GenAI for Code Review at Uber（Uber、2025年8月12日）](https://www.uber.com/jp/en/blog/ureview/)。人の指摘の 51% は、Uber の社内の監査による
[^2]: [Running a Software Factory Efficiently at Uber Scale（Uber、2026年8月27日）](https://www.uber.com/jp/en/blog/efficient-software-factory/)。uReview は、Uber のすべてのプルリクエストをレビューしている
