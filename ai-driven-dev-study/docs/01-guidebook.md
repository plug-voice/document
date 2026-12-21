# 1. AI 駆動開発実践ガイドブック

政府は、作業の多くを AI に任せる開発を AI 駆動開発と定義し、その基本方針を示している。

## 1.1 ガイドブック

「AI 駆動開発実践ガイドブック」は、政府職員が AI をソフトウェア開発に活用するための指針として、デジタル庁が2026年12月に公開した文書である[^1]。遵守を求める規範ではなく、実践上の考え方と参考例を示す参考文書に位置付けられている[^2]。この資料では、ガイドブックと呼ぶ。

<picture>
  <source media="(max-width: 600px)" srcset="img/guidebook-map-narrow.png 2x">
  <img src="img/guidebook-map.png" alt="ガイドブックの構成と、この資料の章の対応。ガイドブックの1章「考え方とルール」のうち、1.1 はじめには、この資料の1章。1.2 目的と基本原則は、1章と2章。1.4 責任体制とガバナンスは、2章。1.6 セキュリティ・品質・倫理の考え方は、4章、5章、6章。1.7 開発工程と AI 活用の考え方は、2章、3章、4章。ガイドブックの2章「実践のための参考例とチェックリスト」のうち、2.1 AI エージェント設定ファイルの考え方は、7章。2.2 工程別 AI 活用とプロンプト例は、5章。2.3 セキュリティ・CI/CD の設定の考え方は、5章と7章。2.4 チェックリストは、3章と6章。1.3 利用できる AI ツールと入力する情報、1.5 成果物管理、1.8 ツールの選定・調達の考え方は、この資料では扱わない">
</picture>

## 1.2 AI 駆動開発

AI コーディングエージェントは、開発者の指示を受けて作業の手順を計画し、ファイルの読み書きやコマンドの実行を自律的に行う AI ツールである[^3]。ガイドブックは、作業の実行の多くを AI コーディングエージェントなどの AI に任せ、人がその成果を確認・判断しながら進める開発の進め方を、AI 駆動開発と定義している[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/definition-narrow.png 2x">
  <img src="img/definition.png" alt="コード補完やチャットを部分的に使うだけの開発では、人が作業を実行し、AI は補完や質問への回答で補助する。ガイドブックは、これを AI 駆動開発の中心ではないとしている。AI 駆動開発では、AI コーディングエージェントが作業の多くを実行し、人はその成果を確認して、採用、修正、却下を判断する">
</picture>

AI に任せるのはコードの生成だけではなく、企画からリリースまでの工程全体である。ただし、任せきりにはせず、AI が生成したコードや提案は必ず検証し、その結果をもとに、人が責任をもって採用、修正、却下を判断する[^4]。

## 1.3 4つの基本方針

ガイドブックは、AI 駆動開発の基本方針として、次の4つを挙げている[^5]。

| 方針 | 内容 |
| --- | --- |
| 安全第一 | セキュリティとプライバシーの確保、法令遵守を最優先とする |
| 人間中心 | AI は作業を担うが、人が検証の結果と重要な事項を確認し、最終判断と責任は常に人が負う |
| 品質志向 | AI を活用する場合も、求められる品質を維持する |
| 継続改善 | 知見と事例を組織的に蓄積・共有し、継続的に改善する |

<div class="key-message" markdown>

ガイドブックは、作業の多くを AI に任せ、人が成果を**確認・判断**する進め方を AI 駆動開発と定義し、**安全第一、人間中心、品質志向、継続改善**を基本方針としている。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)。2026年12月17日に、初版が公開された
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.1.2「本書の位置付け」
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.1.1「背景と目的」
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.2.1「AI 駆動開発とは」
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.2.2「4 つの基本方針」
