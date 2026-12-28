# 4. 品質の考え方

AI に実装を任せても、求められる品質と人の責任は変わらないが、品質を確認する方法は変わる。

## 4.1 2つのリスク

AI が実装を速く大量に進めると、リスクが2つ出てくる。検証が実装に追いつかなくなることと、人が内容を把握しないまま開発が進むことである[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/two-risks-narrow.png 2x">
  <img src="img/two-risks.png" alt="2つのリスク。1つ目は、実装と検証の速度と量の差。AI による実装は速く大量で、検証が追いつかないと、確認が形式的になる。2つ目は、人が内容を把握しないまま開発が進むこと。人が確認しないまま採用する、依存関係の変更や設定の変更など、差分に現れない作業が把握されない、という形で起きる">
</picture>

2つ目のリスクは、検証が実装に追いついていても起きるので、1つ目とは別に対応する[^1]。

## 4.2 対応の方針

すべての作業で人の確認を増やすのではなく、人の判断が必要な範囲を決めて、それ以外を自動化する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/approach-narrow.png 2x">
  <img src="img/approach.png" alt="すべての作業で人の確認を増やすことはしない。求められる品質とリスクから人の判断が必要な範囲を決め、それ以外の作業は積極的に自動化する">
</picture>

ガイドブックは、そのための方法を4つ挙げている[^2]。

| 方法 | 節 |
| --- | --- |
| 実装の前に、要求、仕様、期待する動作を決める | 5.2 |
| 検証も自動化し、作る手段と確かめる手段を分ける | 5.3 |
| 設計標準やコーディング規約を、開発の仕組みに組み込む | 5.4 |
| 人が確認することを、あらかじめ決めておく | 5.5 |

## 4.3 起きやすい問題

AI の出力はそのまま成果にせず、検証してから使う。速く作成できて浮いた時間は、検証と記録に使う[^3]。

<div class="fit-narrow" markdown>

| 問題 | 原因 | 対応 |
| --- | --- | --- |
| もっともらしい誤り | AI は、事実と違う内容でも、正しいことのように返す | AI の説明ではなく、実際の動作で確認する |
| 偽陽性テスト | AI が、テストを通すことを目的にして、何も検証しないテストを生成することがある | アサーションがあることと、期待値が正しいことを、人が確認する |
| 大量生成による見落とし | 一度に大量のコードを生成すると、レビューが追いつかず、欠陥を見落とす | 小さな単位で生成させる。人が確認しきれない量の出力は、受け入れない |
| 技術的負債の蓄積 | 生成が速いほど、整理されていないコードも速く増える | 生成した量に合わせて、リファクタリングと整理の時間を取る |

</div>

<div class="supplement" markdown>

ガイドブックは、10ファイルまたは300行を超える変更を例に挙げ、大きな変更の前後で人がレビューすることを勧めている[^4]。

</div>

## 4.4 完了の定義

AI がコードを生成しても、テストが通っても、作業は完了ではない。検証を終えて初めて完了になる[^5]。

<div class="fit-narrow" markdown>

| 誤った定義 | 正しい定義 |
| --- | --- |
| AI がコードを生成した | 生成されたコードを人がレビューし、動作を確認した |
| 「デプロイしました」と報告して終える | 実際に動かし、意図どおりに動くことを確認してから報告する |
| テストが通った | テストにアサーションがあり、期待結果が要求と仕様に合っていることを確認したうえで、テストが通った |

</div>

<div class="key-message" markdown>

AI が速く大量に実装すると、検証が追いつかなくなり、人が内容を把握しないまま開発が進む。**人が判断する範囲**を決めてほかは**自動化**し、AI の出力は**検証**を終えて初めて完了にする。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.2「品質の基本的な考え方」
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.4「導入時に整理すべき懸念とその考え方」。表は、品質に関わる行を抜粋した
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.3.1「AI コーディングエージェント（自律実行モード）のリスクと制約」
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.6「AI との作業の進め方の原則」
