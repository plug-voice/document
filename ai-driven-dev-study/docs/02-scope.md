# 2. AI の作業の範囲

AI 駆動開発では、作業の実行は AI が担い、判断と責任は人が担う。

## 2.1 担う領域

AI が担うのは、調査、生成、検証の支援などの作業の実行で、人が担うのは、利用者との対話、最終判断、説明責任である[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/scope-narrow.png 2x">
  <img src="img/scope.png" alt="AI が担う領域は、調査・整理（類似事例の調査、要件の曖昧さの洗い出し、既存コードと影響範囲の調査）、生成（反復的・定型的なコーディング、テスト・ドキュメント・仕様書の草案、リファクタリング）、比較・提案（複数の設計案の比較、トレードオフの整理）、検証の支援（コードレビュー、テストケースとエッジケースの洗い出し、実装とは別の立場での検証）、運用・保守の支援（変更の影響の要約、障害や問い合わせへの対応案の作成）。人が担う領域は、利用者・ステークホルダーとの対話、セキュリティ・法令遵守・倫理的判断の責任、アーキテクチャ設計の最終判断、成果物の品質に対する説明責任、AI が担った作業の成果の確認と採否の判断">
</picture>

どちらも例示で、例示にない作業を AI に任せるかどうかは、成果物への影響とリスクを踏まえて、PM が判断する[^1]。

## 2.2 工程

AI は、実装だけでなく、企画からリリースまでのすべての工程に関与し、どの工程でも、成果物を受け入れるかどうかは人が判断する[^2]。

| 工程 | AI の主な関与 |
| --- | --- |
| 企画 | 類似事例の調査、問題の整理、選択肢の提示 |
| 要件定義 | ユースケースの作成、要求の構造化、曖昧さの洗い出し |
| 設計 | 設計案の提示、トレードオフの列挙、セキュリティ観点の指摘 |
| 実装 | コードの補完と生成、リファクタリング |
| テスト | テストケースの設計、テストコードの生成、エッジケースの発見 |
| 品質確認 | セキュリティの静的解析、差分のレビュー、脆弱性の指摘 |
| リリース | リリースノートの生成、変更の影響の要約 |

## 2.3 作業の進め方

AI に作業を任せるときは、調査、方針確認、実装、検証の順に進め、実装の前に、人が方針を承認する[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/steps-narrow.png 2x">
  <img src="img/steps.png" alt="作業の進め方。①調査：AI が、変更対象と影響範囲を調査する。目的は、手戻りの原因になる見落としを、着手前に洗い出すこと。②方針確認：AI が、どう実装し、どう検証するかを提示し、人が承認する。目的は、想定と違う方向へ進むのを防ぐこと。③実装：AI が、承認された方針に沿って実装する。目的は、合意済みの範囲に作業を限定すること。④検証：別の AI エージェントなどが、①〜③の出力が指示どおりかどうかを検証する。目的は、意図しない文脈の混入、省略、偽陽性などを検知すること">
</picture>

同じ修正方針で2回失敗したときは、同じ方針で3回目を試さず、作業を止めて、調査に戻るか、人の判断を仰ぐ[^3]。

## 2.4 説明責任

成果物に対する責任の所在は、AI を活用しても、従来の開発と変わらない。AI が生成したコードでも、採用した開発者と PM が、品質、セキュリティ、機能について説明責任を負う[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/accountability-narrow.png 2x">
  <img src="img/accountability.png" alt="「AI が生成したから確認していない」「AI が正しいと言ったから」は、免責の理由にならない。AI が生成したコードを採用した開発者と PM が、品質、セキュリティ、機能を説明する">
</picture>

<div class="key-message" markdown>

AI は、企画からリリースまでの工程で、調査、生成、検証などの**作業の実行**を担う。人は、方針の承認と成果物の採否を**判断**し、採用した生成物の**説明責任**を負う。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.2.1「AI 駆動開発とは」
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.1「開発工程の定義」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.6「AI との作業の進め方の原則」
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.4.1「誰が何に責任を持つか」
