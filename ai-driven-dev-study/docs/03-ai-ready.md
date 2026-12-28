# 3. AI-Ready

仕様書や設計書などの成果物を AI が正確に理解できる形で書くほど、AI の作業の品質が上がる。

## 3.1 AI-Ready

AI が成果物を正確に理解できる状態を、ガイドブックは AI-Ready と呼んでいる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ai-ready-narrow.png 2x">
  <img src="img/ai-ready.png" alt="AI は、仕様書、設計書、コードなどの成果物を読み取って、生成、レビュー、保守を進める。成果物が AI-Ready であるほど、生成、レビュー、保守の品質が上がる">
</picture>

## 3.2 4つの原則

成果物を AI-Ready にするための原則は4つある[^1]。

| 原則 | 意味 |
| --- | --- |
| 構造化 | 見出しや表など、機械が解釈できる構造で書く |
| 文脈の明示 | 何を、なぜ、いつ行うのかを成果物の中に書く。対象外のことも書く |
| トレーサビリティ | 要件、設計、実装、テストのつながりを追えるようにする |
| 機械可読性 | 曖昧な語を避け、意味のわかる名前とラベルを付ける |

<picture>
  <source media="(max-width: 600px)" srcset="img/principles-example-narrow.png 2x">
  <img src="img/principles-example.png" alt="警告表示の設計書の例。①構造化：見出しと表で書いている。②文脈の明示：目的（複数の警告が同時に発生したときに、対応を急ぐ警告を見落とさないようにする）と対象外（警告の履歴の表示）を書いている。③トレーサビリティ：要件の ID（REQ-021）とテストの ID（TC-021）を書いている。④機械可読性：「すぐに表示する」ではなく、「発生から 200 ms 以内に表示する」と書いている">
</picture>

この4つを満たした成果物は、人にとっても理解しやすい[^1]。

## 3.3 ファイル形式

成果物は、Office 文書か Markdown などのテキスト形式で書く。どちらも AI-Ready にできるので、文書の用途に合わせて使い分ける[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/formats-narrow.png 2x">
  <img src="img/formats.png" alt="Office 文書（Word、Excel、PowerPoint）は、人が読んで理解し、合意するための文書に使う。例は、企画、業務要件。Markdown などのテキスト形式は、差分の管理やレビュー、機械的な検証が必要な文書に使う。例は、詳細設計、設計判断の記録（ADR）。どちらの形式でも、AI-Ready の4つの原則を満たすようにする">
</picture>

## 3.4 正本

同じ情報の正本は1つにし、Office 文書を正本にするなら、AI 用に変換したファイルは派生物として管理する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ssot-narrow.png 2x">
  <img src="img/ssot.png" alt="正本の Office 文書を変換して、派生物の Markdown、CSV、JSON を作成し、AI は派生物を読み取る。派生物は、変換元、版、確認者、原本との対応関係を管理する。派生物を手作業で修正すると正本と食い違うので、修正しない">
</picture>

## 3.5 Office 文書

Office 文書は、次のように書くと AI-Ready になる[^1]。

- 標準の見出しスタイルを使う
- 表は1行に1件のデータを書き、不要なセルの結合をしない
- 色や配置だけで意味を表さない
- 図にしか書いていない重要な内容は、文章でも書く
- 決まっていないことは、未確定と書く

<picture>
  <source media="(max-width: 600px)" srcset="img/office-example-narrow.png 2x">
  <img src="img/office-example.png" alt="Excel で書いた警告の一覧の例。悪い例は、区分のセルを結合し、優先度をセルの色だけで表している。良い例は、1行に1件を書き、ID、警告、優先度、表示色の列に分けて、優先度を値で書いている">
</picture>

AI が Office 文書をどこまで正確に読み取れるかは、使う環境によって違うので、実際の環境で確認する[^1]。

<div class="key-message" markdown>

AI-Ready の**4つの原則**を満たすほど、AI は成果物を正確に理解できる。形式は Office 文書でもテキスト形式でもよく、同じ情報の**正本は1つ**にする。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」
