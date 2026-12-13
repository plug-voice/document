# 4. Meta

Meta は、人がレビューする変更を、規模ではなく、変更ごとに予測した障害のリスクで選んでいる。

## 4.1 Diff Risk Score

Diff Risk Score は、変更が本番の障害を起こす確率を予測するモデルで、リスクの高い変更だけを止めるために使う[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/drs-freeze-narrow.png 2x">
  <img src="img/drs-freeze.png" alt="これまでは、コードフリーズの間、すべての変更を止めていた。Diff Risk Score を使うと、変更ごとに障害の確率を予測し、リスクが高い変更だけを止め、ほかは出荷する">
</picture>

<div class="supplement" markdown>

2023年冬のコードフリーズでは、止めた変更は全体の **16%** だった。取り込んだ変更は前年より 42% 多かったが、障害は **52%** 減った[^2]。

</div>

## 4.2 RADAR

RADAR は、AI エージェントやボットが作成した変更のうち、Diff Risk Score でリスクが低く、AI のレビューにも合格した変更を、人のレビューなしで取り込む[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/radar-flow-narrow.png 2x">
  <img src="img/radar-flow.png" alt="変更は、対象外のコードでないかの確認、Diff Risk Score でリスクが低いかの確認、AI のレビューで人の判断が要らないかの確認を順に受ける。すべてに合格すると人のレビューなしで取り込み、どこかで不合格になれば人のレビューに回す">
</picture>

<div class="supplement" markdown>

RADAR は、53万件超の変更をレビューし、33万件超を取り込んだ。RADAR で取り込んだ変更が取り消される割合は、ほかの変更の **1/3**、障害を起こす割合は **1/50** だった[^3]。

</div>

## 4.3 JiTTest

JiTTest は、Diff Risk Score に似た仕組みで選んだリスクの高い変更に対して、誤りを見つけるテストを AI が生成するもので、開発者は意図した変更かどうかだけを確認する[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/jit-flow-narrow.png 2x">
  <img src="img/jit-flow.png" alt="リスクが高い変更を選び、AI が変更の意図とリスクを推定し、失敗するテストを生成し、誤検出を除いてから、開発者に意図した変更かどうかを確認する">
</picture>

<div class="supplement" markdown>

JiTTest は、2026年上半期に、重大なプライバシーの不具合 **74件**を、取り込む前に見つけた。開発者は、検出の 60% が本物の不具合だったと報告している[^4]。

</div>

<div class="key-message" markdown>

Meta は、規模あたりの量ではなく、**変更ごとのリスク**で、人のレビューと追加の試験が要る変更を選ぶ。

</div>

[^1]: [Diff Risk Score: AI-driven risk-aware software development（Engineering at Meta、2025年8月6日）](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/)
[^2]: [Leveraging Risk Models to Improve Productivity for Effective Code Un-Freeze at Scale（ACM、2025年）](https://mockus.us/papers/UnfreezeMeta.pdf)。Meta の研究者の論文
[^3]: [Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency（arXiv、2026年5月28日）](https://arxiv.org/abs/2605.30208)
[^4]: [Catching Bugs Before They Land: JiTTesting's Human-on-the-Loop Approach at Full Scale（Engineering at Meta、2026年10月29日）](https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/)
