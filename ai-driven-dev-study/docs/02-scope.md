# 2. AI の作業の範囲

AI 駆動開発では、AI が作業を進め、人が判断して責任を負う。

## 2.1 AI と人の分担

調査や生成などの作業は AI に任せ、利用者との対話と最終判断は人が行う[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/scope-narrow.png 2x">
  <img src="img/scope.png" alt="AI に任せる作業は、調査・整理（類似事例の調査、要件の曖昧な点の洗い出し、既存コードと影響範囲の調査）、生成（繰り返しの多い定型的なコーディング、テスト・ドキュメント・仕様書の草案、リファクタリング）、比較・提案（複数の設計案の比較、トレードオフの整理）、検証の支援（コードレビュー、テストケースとエッジケースの洗い出し、実装とは別の立場での検証）、運用・保守の支援（変更の影響の要約、障害や問い合わせへの対応案の作成）。人が行うことは、利用者・ステークホルダーとの対話、セキュリティ、法令を守ること、倫理的な判断の責任、アーキテクチャ設計の最終判断、成果物の品質の説明責任、AI の成果の確認と採用するかどうかの判断">
</picture>

図にない作業を AI に任せるかどうかは、成果物への影響とリスクをもとに PM が判断する[^1]。

## 2.2 工程

AI に任せる作業は、実装だけではない。企画からリリースまでのどの工程にも AI の作業があり、成果物を受け入れるかどうかは人が判断する[^2]。

| 工程 | AI の作業 |
| --- | --- |
| 企画 | 類似事例の調査、問題の整理、選択肢の提示 |
| 要件定義 | ユースケースの作成、要求の整理、曖昧な点の洗い出し |
| 設計 | 設計案の提示、トレードオフの列挙、セキュリティの観点での指摘 |
| 実装 | コードの補完と生成、リファクタリング |
| テスト | テストケースの設計、テストコードの生成、エッジケースの発見 |
| 品質確認 | セキュリティの静的解析、差分のレビュー、脆弱性の指摘 |
| リリース | リリースノートの生成、変更の影響の要約 |

## 2.3 作業の進め方

AI に作業を任せるときは、すぐに実装させない。先に AI が調査して方針を示し、人がその方針を承認してから実装に進む[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/steps-narrow.png 2x">
  <img src="img/steps.png" alt="作業の進め方。①調査：AI が、変更対象と影響範囲を調査する。目的は、手戻りの原因になる見落としを、着手前に洗い出すこと。②方針確認：AI が、どう実装し、どう検証するかを提示し、人が承認する。目的は、想定と違う方向へ進むのを防ぐこと。③実装：AI が、承認された方針に沿って実装する。目的は、合意済みの範囲に作業を限定すること。④検証：別の AI エージェントなどが、①〜③の出力が指示どおりかどうかを検証する。目的は、意図しない文脈の混入、省略、偽陽性などを検知すること">
</picture>

同じ修正方針で2回失敗したら、3回目は試さない。作業を止めて調査に戻るか、人に判断を求める[^3]。

## 2.4 説明責任

AI を使っても、成果物の責任を持つ人はこれまでの開発と変わらない。AI が生成したコードでも、その品質やセキュリティを説明する責任は、採用した開発者と PM にある[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/accountability-narrow.png 2x">
  <img src="img/accountability.png" alt="「AI が生成したから確認していない」「AI が正しいと言ったから」は、責任を免れる理由にならない。AI が生成したコードを採用した開発者と PM が、品質、セキュリティ、機能を説明する">
</picture>

<div class="key-message" markdown>

AI には、企画からリリースまでの各工程の**作業**を任せる。人は、方針と成果物を確認して採用を**判断**し、その成果物の**説明責任**を負う。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.2.1「AI 駆動開発とは」
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.1「開発工程の定義」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.6「AI との作業の進め方の原則」
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.4.1「誰が何に責任を持つか」
