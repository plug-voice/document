# 9. 使い分け

使う機能は、何を毎回同じにしたいかで決まる。

## 9.1 選び方

チャットで繰り返し指定しているものを、対応する機能に移す。

<picture>
  <source media="(max-width: 600px)" srcset="img/choose-narrow.png 2x">
  <img src="img/choose.png" alt="毎回同じにしたいものと、使う機能の対応。資料はスペース（3章）、作業の手順はスキル（5章）、役割はエージェント（6章）、ステップはフロー（7章）、実行する時刻はルーチン（7章）">
</picture>

## 9.2 スキルとフロー

スキルとフローは、進め方を誰が決めるかが違う[^1]。進め方が毎回変わる作業はスキルに、ステップが決まっていて毎回同じに進めたい作業はフローにする。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-vs-flow-narrow.png 2x">
  <img src="img/skill-vs-flow.png" alt="スキルとフローの違い。スキルでは、エージェントが手順を読んで、集め方や書き方をその場で判断する。フローでは、人が、集める、集計する、書くのステップを事前に決める">
</picture>

## 9.3 組み合わせ

機能は、組み合わせて使う。週報の作成では、ルーチンがフローを実行し、フローのステップがエージェントのスキル、スペース、コネクタを使う。届いた下書きは、人が Word の拡張機能で仕上げる。

<picture>
  <source media="(max-width: 600px)" srcset="img/combined-narrow.png 2x">
  <img src="img/combined.png" alt="週報の作成での機能の組み合わせ。ルーチン（毎週金曜の 16 時）がフロー「週報の作成」（集める、集計する、書く）を実行する。フローのステップは、エージェント「PM-200 アシスタント」のスキル（weekly-report）、スペース（PM-200 開発）、コネクタ（Teams、Outlook）を使う。週報の下書きがフィードに届き、拡張機能を使って Word で仕上げる">
</picture>

<div class="key-message" markdown>

チャットでの依頼から始め、**繰り返すようになった部分**を、スペース、スキル、エージェント、フローに移す。

</div>

[^1]: [Flows（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)。「When to use a flow」の節
