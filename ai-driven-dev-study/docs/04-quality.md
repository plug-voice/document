# 4. 品質の考え方

AI が実装を担っても、求められる品質と人の責任は変わらず、変わるのは品質を確認する方法である。

## 4.1 2つのリスク

AI が実装を速く大量に進めると、検証が実装に追いつかなくなるリスクと、人が内容を把握しないまま開発が進むリスクが生じる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/two-risks-narrow.png 2x">
  <img src="img/two-risks.png" alt="2つのリスク。1つ目は、実装と検証の速度と量の差。AI による実装は速く大量で、検証が追いつかないと、確認が形式的になる。2つ目は、人が内容を把握しないまま開発が進むこと。人が確認しないまま採用する、依存関係の変更や設定の変更など、差分に現れない作業が把握されない、という形で起きる">
</picture>

2つ目のリスクは、実装と検証の速度に差がなくても生じるので、1つ目とは別に対応する[^1]。

## 4.2 対応の方針

2つのリスクには、人の確認作業を一律に増やすのではなく、人の判断が必要な範囲を決め、それ以外を自動化して対応する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/approach-narrow.png 2x">
  <img src="img/approach.png" alt="人の確認作業を一律に増やすことはしない。品質要求とリスクに応じて人の判断が必要な範囲を決め、それ以外の作業は積極的に自動化する">
</picture>

ガイドブックは、そのための方法を4つ挙げている[^2]。

| 方法 | 節 |
| --- | --- |
| 実装の前に、要求、仕様、期待する振る舞いを決める | 5.2 |
| 検証も自動化し、作る手段と確かめる手段を分ける | 5.3 |
| 設計標準やコーディング規約を、開発の仕組みに組み込む | 5.4 |
| 人が確認する事項をあらかじめ決めておく | 5.5 |

## 4.3 生じやすい懸念

AI の出力は、そのまま成果として扱わず、検証の対象として扱う。速く作った分の時間は、検証と記録に充てる[^3]。

<div class="fit-narrow" markdown>

| 懸念 | 原因 | 対応 |
| --- | --- | --- |
| もっともらしい誤り | AI は「ありそうな」出力を返すので、事実と異なる内容も、確信があるかのように示す | AI の説明ではなく、実際の動作で確認する |
| 偽陽性テスト | テストを通すことが目的になり、何も検証しないテストが生成されることがある | アサーションがあるか、期待値が妥当かまで、人が確認する |
| 大量生成による見落とし | 一度に大量のコードを生成すると、レビューが追いつかず、欠陥が紛れる | 小さな単位で生成する。人が判断する箇所を確認しきれない量の出力は、受け入れない |
| 技術的負債の蓄積 | 生成が速いほど、未整理のコードも速く積み上がる | 生成量に応じて、リファクタリングと整理の時間を確保する |

</div>

<div class="supplement" markdown>

ガイドブックは、10ファイルまたは300行を超える変更を例に、一定の規模を超える変更の前後で人がレビューすることを勧めている[^4]。

</div>

## 4.4 完了の定義

作業は、AI がコードを生成したときやテストが通ったときではなく、検証を終えたときに完了とする[^5]。

<div class="fit-narrow" markdown>

| 誤った定義 | 正しい定義 |
| --- | --- |
| AI がコードを生成した | 生成されたコードを人がレビューし、動作を確認した |
| 「デプロイしました」と報告して終える | 実際に動かし、意図どおりに動くことを確認してから報告する |
| テストが通った | アサーションがあり、要求と仕様から決めた期待結果と照合していることを確認したテストが通った |

</div>

<div class="key-message" markdown>

AI が速く大量に実装すると、検証が追いつかず、人が内容を把握しないまま開発が進むリスクが生じる。**人が判断する範囲**を決めてほかは**自動化**し、AI の出力は、**検証**して初めて完了とする。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.2「品質の基本的な考え方」
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.4「導入時に整理すべき懸念とその考え方」。表は、品質に関わる懸念を抜粋した
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.3.1「AI コーディングエージェント（自律実行モード）のリスクと制約」
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.6「AI との作業の進め方の原則」
