# 1. AI-Ready

AI-Ready は、AI が成果物を正確に理解できる状態である。仕様書と設計書を AI-Ready にするには、必要なことを曖昧さなく書き、必要な箇所だけを読める構造にする。

## 1.1 4つの原則

AI-Ready には、4つの原則がある。デジタル庁の「DS-930 AI 駆動開発実践ガイドブック」が示している[^1]。

<div class="fit-narrow" markdown>

| 原則 | 意味 |
| --- | --- |
| 構造化 | 見出しや表など、機械が解釈できる構造で書く |
| 文脈の明示 | 何を、なぜ、いつ行うのかを成果物の中に書く |
| トレーサビリティ | 要件、設計、実装、テストのつながりを追えるようにする |
| 機械可読性 | 曖昧な語を避け、意味のわかる名前とラベルを付ける |

</div>

<div class="supplement" markdown>

DS-930 は、Office 文書も Markdown も AI-Ready にできるとしている。この資料は、Markdown で書く仕様書と設計書を扱う。

</div>

## 1.2 AI の推測

仕様に抜けや曖昧な記述があると、AI は人に確認せずに推測で作業を進める。

<picture>
  <source media="(max-width: 600px)" srcset="img/guess-narrow.png 2x">
  <img src="img/guess.png" alt="仕様「水位が低いときは、ポンプを停止する。」には、何 mm 以下で停止するか、どれだけ続いたら停止するか、どうなれば運転に戻すかが書かれていない。AI は、100 mm 以下で、すぐに停止し、水位が戻ったら自動で運転する、と推測して実装する">
</picture>

<div class="supplement" markdown>

指示の一部を省いた研究では、AI エージェントが確認せずに操作した実行の 55.8〜67.8% で、対象か範囲が意図と違っていた[^2]。要件に曖昧な記述を入れた研究では、評価したすべてのモデルでコード生成の性能が下がった[^3]。

</div>

## 1.3 大きなファイル

必要なことをすべて書いても、1つの大きなファイルにまとめて読ませると、AI は必要な記述を見落とす。

OpenAI は、プロジェクトの決まりを1つの大きなファイルにまとめる方法がうまくいかなかった理由を、4つ挙げている[^4]。

- 大きなファイルが AI の読み込める量を占め、コードや関連する文書の入る余地が減る
- すべてが重要と書かれていると、どれも重要でなくなる
- 内容がすぐに古くなり、どの決まりが今も正しいかを AI が判断できない
- 1つのかたまりになった文書は、機械で検査しにくい

## 1.4 本資料の整理

推測と見落としを減らすために、この資料では文書の構造を決める。

<picture>
  <source media="(max-width: 600px)" srcset="img/structure-roles-narrow.png 2x">
  <img src="img/structure-roles.png" alt="構造の3つの役割。書く場所を決めると、書かれていないことに気づける（3章、5章）。文書を分けると、必要な箇所だけを AI に読ませられる（2章、6章、7章）。形をそろえると、抜けと食い違いを機械で検査できる（4章、8章）">
</picture>

<div class="supplement" markdown>

見出しや番号を付けた文書と付けていない文書で AI の作業の結果を比べた研究は、見つかっていない。

</div>

<div class="key-message" markdown>

AI は、書かれていないことを**推測**で補い、大きなファイルでは必要な記述を見落とす。AI-Ready にするには、必要なことを曖昧さなく書き、**必要な箇所だけを読める構造**にする。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」の表20。2026年12月17日に、初版が公開された
[^2]: [Coding Agents Are Guessing: Measuring Action-Boundary Violations in Underspecified DevOps Instructions（arXiv 2607.02294）](https://arxiv.org/abs/2607.02294)。2026年7月。69の作業の指示から、対象や範囲の記述を省いた2,208通りの指示で、Claude Code、Codex、OpenCode を評価した
[^3]: [Clarity Is Not Assumed: Understanding LLM-Based Code Generation under Ambiguous Requirements（arXiv 2604.21505）](https://arxiv.org/abs/2604.21505)。2026年9月の第3版。1,304の関数の要件に、曖昧な記述を入れて評価した
[^4]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月。1つの製品の開発での報告
