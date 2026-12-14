# 4. AUMOVIO（旧 Continental の車載事業）

AUMOVIO は、AI が生成したコードの規則違反数が人のコードより少なくても、品質が高いとは判定しなかった。

## 4.1 品質指標

AUMOVIO[^1] は、AI が生成した車載ソフトウェアのコードの品質を、見つかった件数を規模で割る、レビュー指摘率と同じ形の指標で測った[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/metric-form-narrow.png 2x">
  <img src="img/metric-form.png" alt="ゾーン分析のレビュー指摘率は、指摘件数を規模で割る。AUMOVIO の関数あたりの規則違反数は、規則違反数を関数の数で割る。どちらも、見つかった件数を規模で割る">
</picture>

## 4.2 基準

比べた相手は、同社の技術者が書き、量産車に搭載されているコードである[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/violations-narrow.png 2x">
  <img src="img/violations.png" alt="C のコーディング規則の関数あたりの規則違反数は、AI が生成したコードが 1.22〜1.80、人が書いた量産コードが 2.45">
</picture>

## 4.3 判定

同社は、違反数の差は検査が数える書き方の違いによるもので、AI のコードのほうが規則に合っているとは言えないと判定した[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/violation-count-narrow.png 2x">
  <img src="img/violation-count.png" alt="人が書いたコードは、NULL でないことを呼び出し元で保証し、関数の中では確認しない。検査はこれを違反と数える。AI が生成したコードは、関数ごとに NULL かどうかを確認する。検査はこれを違反と数えない">
</picture>

<div class="supplement" markdown>

論文は、関数ごとに重複した確認は、組み込みではコードサイズを増やし、タイミングの解析を難しくすると指摘している。試行に参加した9人の開発者も、良い数値を信頼には結びつけなかった[^2]。

</div>

違反数は commit の前のふるい分けに使い、commit の可否は、人のレビュー、要求へのトレース、コーディング標準への適合の確認で判定する[^2]。

<div class="key-message" markdown>

AUMOVIO は、規模あたりの件数が**人のコードより良い値**でも、それだけでは**品質が高いと判定しない**。

</div>

[^1]: [Spin-off Automotive（Continental）](https://www.continental.com/en/investors/events/spin-off-automotive/)。AUMOVIO は、Continental の車載事業が分離した会社で、2025年9月18日に上場した
[^2]: [Generation and Verification: Human-Agent Collaboration for Safety-Critical Automotive Software Engineering（REALM 2026、2026年10月）](https://aclanthology.org/2026.realm-1.38/)。AWS と AUMOVIO の研究者の論文。違反数は、同社の規則をパターンで照合する検査で数えたもので、MISRA・AUTOSAR への適合そのものではない。図の値は、C の 574個の関数を、モデルと調整の方法を変えた5通りで生成したときのもの。C++ の 248個の関数では、人が書いたコードのほうが違反数が少なかった
