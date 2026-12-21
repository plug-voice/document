# 3. AI-Ready

仕様書、設計書、コードが、AI に正確に理解できる形になっているほど、AI の作業の品質が上がる。

## 3.1 AI-Ready

ガイドブックは、成果物が、AI に正確に理解できる形になっている性質を、AI-Ready（AI 可読）と呼んでいる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ai-ready-narrow.png 2x">
  <img src="img/ai-ready.png" alt="AI は、仕様書、設計書、コードなどの成果物を読み取って、生成、レビュー、保守を行う。成果物が、AI に正確に理解できる形（AI-Ready）になっているほど、生成、レビュー、保守の品質が上がる">
</picture>

## 3.2 4つの原則

AI-Ready な成果物は、次の4つの原則を満たす[^1]。

| 原則 | 意味 |
| --- | --- |
| 構造化 | 見出し、表、型など、機械が解釈できる構造を持つ |
| 文脈の明示 | 「何を、なぜ、いつ」を成果物自体に書く。「何でないか」を書くことも重要である |
| トレーサビリティ | 要件、設計、実装、テストのつながりを追える |
| 機械可読性 | 曖昧語を避け、意味の読み取れる命名とラベルを使う |

機器の画面に警告を表示する機能の設計書では、4つの原則は次のように表れる。

<picture>
  <source media="(max-width: 600px)" srcset="img/principles-example-narrow.png 2x">
  <img src="img/principles-example.png" alt="警告表示の設計書の例。①構造化：見出しと表で書いている。②文脈の明示：目的（複数の警告が同時に発生したときに、対応を急ぐ警告を見落とさないようにする）と、対象外（警告の履歴の表示）を書いている。③トレーサビリティ：要件の ID（REQ-021）とテストの ID（TC-021）を書いている。④機械可読性：「すぐに表示する」ではなく、「発生から 200 ms 以内に表示する」と書いている">
</picture>

この4つは、人にとっても理解しやすい成果物の条件である[^1]。

## 3.3 ファイル形式

AI-Ready は特定のファイル形式を指すものではなく、Office 文書と Markdown などのテキスト形式を、情報の性質と用途に応じて併用する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/formats-narrow.png 2x">
  <img src="img/formats.png" alt="Office 文書（Word、Excel、PowerPoint）は、人による理解と合意形成が中心になる文書に使う。例は、企画、業務要件。Markdown などのテキスト形式は、差分管理、レビュー、機械的な検証が重要になる文書に使う。例は、詳細設計、設計判断の記録（ADR）。どちらの形式でも、AI-Ready の4つの原則を満たすようにする">
</picture>

## 3.4 正本

同じ情報の正本は1つにし、Office 文書を正本とするときは、AI に読み取らせるための Markdown、CSV、JSON を、派生物として管理する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ssot-narrow.png 2x">
  <img src="img/ssot.png" alt="正本の Office 文書を変換して、派生物の Markdown、CSV、JSON を作成し、AI は派生物を読み取る。派生物は、変換元、版、確認者、原本との対応関係を管理する。派生物を手作業で修正して、正本と食い違わせない">
</picture>

## 3.5 Office 文書

Office 文書は、次の点に留意すると、AI-Ready になる[^1]。

- 標準の見出しスタイルを使う
- データの表は1行に1件を書き、不要なセルの結合を避ける
- 色や配置だけに意味を持たせない
- 図にしかない重要な事項は、文章でも補う
- 未確定の事項は、未確定と明記する

<picture>
  <source media="(max-width: 600px)" srcset="img/office-example-narrow.png 2x">
  <img src="img/office-example.png" alt="Excel で書いた警告の一覧の例。悪い例は、区分のセルを結合し、優先度をセルの色だけで表している。良い例は、1行に1件を書き、ID、警告、優先度、表示色の列を設けて、優先度を値で書いている">
</picture>

AI が Office 文書をどこまで正確に読み取れるかは、利用する環境によって異なるので、実際の環境で確認する[^1]。

<div class="key-message" markdown>

成果物は、**構造化、文脈の明示、トレーサビリティ、機械可読性**を満たすほど、AI が正確に理解できる。形式は Office 文書でもテキスト形式でもよく、同じ情報の**正本は1つ**にする。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」
