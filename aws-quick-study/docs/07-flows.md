# 7. フロー

手順が決まっている作業は、フローにして、同じステップで繰り返し実行する。

## 7.1 フロー

フローは、決めたステップを順に実行する仕組みである[^1]。入力を受け取り、各ステップが前のステップの結果を使って、出力を作成する。

<picture>
  <source media="(max-width: 600px)" srcset="img/flow-example-narrow.png 2x">
  <img src="img/flow-example.png" alt="フロー「週報の作成」。入力（対象の週）を受け取り、ステップ 1 のエージェントステップ（Teams とメールから今週の動きを集める）、ステップ 2 の決定論的ステップ（不具合管理表の件数を集計する）、ステップ 3 のエージェントステップ（ひな形に沿って週報の下書きを書く）を順に実行し、週報を出力する。ステップは、前のステップの結果を使う">
</picture>

## 7.2 ステップの種類

ステップには、エージェントステップと決定論的ステップがある[^1]。判断が要る作業はエージェントステップに、集計や計算のように毎回同じ処理が要る作業は決定論的ステップにする。

<picture>
  <source media="(max-width: 600px)" srcset="img/step-types-narrow.png 2x">
  <img src="img/step-types.png" alt="ステップの種類。エージェントステップは、指示を読んだエージェントが進め方を判断する。要約、文章の作成、分類に向く。決定論的ステップは、Quick が書いたコードを実行するので、毎回同じ処理になる。集計、計算、データの整形に向く">
</picture>

<div class="supplement" markdown>

請求書を照合するフローの検証では、エージェントステップが合計について誤った記述をし、決定論的ステップは正しく計算した[^2]。

</div>

## 7.3 作成と公開

フローは、作業の進め方をチャットで説明して作成する[^1]。実行して結果を確認し、公開すると、メンバーと共有でき、ルーチンから実行できる。

```text
週報を作成するフローを作成して。
1. Teams のチャネルと受信したメールから、PM-200 の今週の動きを集める
2. 不具合管理表から、新規、解決済み、未解決の件数を集計する
3. 週報のひな形に沿って、週報の下書きを書く
```

<picture>
  <source media="(max-width: 600px)" srcset="img/flow-lifecycle-narrow.png 2x">
  <img src="img/flow-lifecycle.png" alt="フローの作成から共有まで。作成（チャットで手順を説明する）、確認（実行して結果を見る。チャットで直す）、公開（公開版が実行に使われる）、共有とルーチン（メンバーに渡す。決めた時刻に実行する）の順に進む">
</picture>

## 7.4 バリデーション

バリデーションは、エージェントステップの出力が満たすべきルールである[^1]。出力がルールを満たさないときは、ステップを再実行する。

<picture>
  <source media="(max-width: 600px)" srcset="img/validation-narrow.png 2x">
  <img src="img/validation.png" alt="バリデーションの流れ。エージェントステップ（週報の下書きを書く）の出力を、ルール「進捗、不具合、来週の予定の 3 つの見出しがある」で確認する。満たすときは次のステップへ進み、満たさないときはステップを再実行する">
</picture>

## 7.5 ルーチン

ルーチンは、フローやエージェントを、決めたきっかけで自動的に実行する[^3]。クラウドで実行されるので、PC の電源が切れていても動き、結果はフィードに届く。

<picture>
  <source media="(max-width: 600px)" srcset="img/routine-narrow.png 2x">
  <img src="img/routine.png" alt="ルーチンの流れ。きっかけは、スケジュール（毎週金曜の 16 時）、メールの受信（専用のアドレスに届いたとき）、Quick のイベント（スペースへのアップロードなど）の3つ。ルーチンがフロー「週報の作成」をクラウドで実行し、実行の結果がフィードに届く">
</picture>

スケジュールは、チャットで依頼して作成する[^3]。

```text
毎週金曜の 16 時に、フロー「週報の作成」を実行して、結果をフィードに届けて。
```

<div class="key-message" markdown>

作業をフローにしてルーチンで実行すると、**依頼しなくても**、決めた時刻に同じステップの結果が届く。

</div>

[^1]: [Flows（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)
[^2]: [[アップデート] 新しくなった AWS Quick の Flows で、決定論的ステップとバリデーションを試してみた（DevelopersIO、2026年11月26日）](https://dev.classmethod.jp/articles/20261125-aws-quick-flows-chat/)
[^3]: [Routines（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-routines.html)
