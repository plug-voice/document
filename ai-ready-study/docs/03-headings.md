# 3. 文書の型

見出しの構成は、文書の種類ごとに固定し、目的、対象外、前提、未確定事項を書く場所を決めておく。

## 3.1 要件

Spec Kit は、要件の文書の見出しをテンプレートで固定し、必須の章に `(mandatory)` の印を付けている[^1]。

```markdown
# Feature Specification: [FEATURE NAME]

## User Scenarios & Testing *(mandatory)*
### User Story 1 - [Brief Title] (Priority: P1)
### Edge Cases

## Requirements *(mandatory)*
### Functional Requirements
### Key Entities *(include if feature involves data)*

## Success Criteria *(mandatory)*
### Measurable Outcomes

## Assumptions
```

## 3.2 設計

Kiro の公式リポジトリは、設計の文書を次の見出しで書いている[^2]。

```markdown
# Design Document: GitHub Issue Automation

## Overview
## Architecture
## Components and Interfaces
## Data Models
## Correctness Properties
## Error Handling
## Testing Strategy
```

## 3.3 決定記録

DS-930 は、決定記録のテンプレートを示している[^3]。

```markdown
# ADR-[番号]: [タイトル]

## ステータス
Accepted / Deprecated / Superseded by ADR-XXX

## コンテキスト
なぜこの決定が必要だったか（背景・制約・技術的課題）

## 決定
何を選んだか（1 文）

## 結果
- 良い点: ...
- 悪い点: ...
- 未解決の問題: ...

## AI 活用の有無
（AI への指示・設計判断を含む場合は明記）
```

## 3.4 書く場所

各社の型は、目的、対象外、前提、未確定事項を書く場所を決めている。

<div class="wrap-first" markdown>

| 書くこと | 書く場所 | 出どころ |
| --- | --- | --- |
| 目的 | ファイルの先頭に、目的と位置付けを1〜2文で書く | DS-930[^4] |
| 対象外 | 設計書の冒頭に「スコープ外」を書き、外した論点は「残課題」の節に担当者を付けて残す | エブリー[^5] |
| 前提 | `## Assumptions` の章に書く | Spec Kit[^1] |
| 未確定事項 | 設計書に「未確定事項」の節を設け、確定していないことをそこに書く | エブリー[^5] |

</div>

DS-930 は、「何でないか」を書くことも重要としている[^4]。

## 3.5 内容のない章

内容のない章の扱いは、章を消す方法[^6]と、「なし」と書いて残す方法[^7]に分かれている。

<picture>
  <source media="(max-width: 600px)" srcset="img/empty-section-narrow.png 2x">
  <img src="img/empty-section.png" alt="章を消す方法と「なし」と書く方法。Spec Kit は、データを扱わない機能の spec.md から、Key Entities の章を章ごと消す。アジアクエストは、詳細設計書の備考の章に内容がなくても、見出しを残して「なし」と書く">
</picture>

## 3.6 本資料の整理

例の `spec.md` は、見出しを次の7つに固定している。

<picture>
  <source media="(max-width: 600px)" srcset="img/spec-headings-narrow.png 2x">
  <img src="img/spec-headings.png" alt="例の spec.md の見出しと、書くこと、参考にした実例。目的：なぜ必要か、何を実現するか（DS-930）。対象外：この機能で扱わないこと（エブリー）。要件：番号を付けた要件（Spec Kit）。受け入れ基準：要件ごとに確認する条件（DS-930）。前提：ほかの文書や機能で決まっていること（Spec Kit）。未確定事項：決まっていないこと、決める人、期限（エブリー）。関連文書：用語集、共通の仕様、設計の場所">
</picture>

内容のない章は消さずに、「なし」と書く。書き忘れと区別でき、見出しの並びを機械で検査できる。

<div class="key-message" markdown>

見出しの構成は、**文書の種類ごとに固定**する。目的、対象外、前提、未確定事項は、**書く場所**を決めておく。

</div>

[^1]: [spec-template.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)。2026年12月の v1.5.1。見出しを抜き出し、User Story 2 と 3 は省略した
[^2]: [kirodotdev/Kiro の .kiro/specs/github-issue-automation/design.md（GitHub）](https://github.com/kirodotdev/Kiro/blob/main/.kiro/specs/github-issue-automation/design.md)。レベル2までの見出しを抜き出した
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.4「チェックリスト」の D の「ADR テンプレート」
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」の表20
[^5]: [Claude Code ぶん回して仕様駆動開発を実践してみた 〜 設計書3.6万行と6つの落とし穴 〜（every Tech Blog）](https://tech.every.tv/entry/2026/10/14/120000)。2026年10月
[^6]: [specify.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)。「When a section doesn't apply, remove it entirely (don't leave as "N/A")」。Key Entities の見出しには、`(include if feature involves data)` の印がある
[^7]: [脱Excel！生成AI(Github Copilot)を活用した詳細設計の効率化術（アジアクエスト Tech Blog）](https://techblog.asia-quest.jp/202605/excel-to-markdown-detailed-design-with-githubcopilot)。2026年6月。AI に詳細設計書を作成させるフォーマットの「作成ルール」
