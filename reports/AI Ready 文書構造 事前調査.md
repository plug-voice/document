# 型を固定し、参照でつなぎ、機械で検査する

調査日は 2026-12-28。勉強会資料「AI-Ready」の事前調査。

**要約**

1. 各社・各ツールの実例に共通する構造は、「文書の種類を分ける」「見出しを固定する」「要件に番号を付けて参照する」「未確定と対象外を書く」「共通の決まりは別に置き、必要なときに読ませる」である。
2. 章立て、ID の書式、記法はツールごとに違い、確立した標準はない。
3. 毎回読み込ませる指示ファイルは短くする。上限の目安（DS-930 と Claude Code の200行未満など）は指示ファイルの値で、仕様書の分量の根拠ではない。
4. 正本は1つにし、派生物は手で直さない。DS-930 は Office 文書の正本も認めるので、「正本は Markdown」は本資料の前提である。
5. 形（必須の見出し、ID の重複、リンク、用語）は lint と CI で検査でき、中身（矛盾、抜け）は AI と人がレビューする。
6. 「構造化すると AI の作業の品質が上がる」を直接示す研究は見つからなかった。曖昧さと指示の不足が結果を悪くすることには研究がある。
7. 文書 ID・版・責任者が AI の結果を良くする根拠はない。人とツールの追跡のために付ける。
8. 組み込み・C 言語の事例、タスク間通信仕様やコーディング規約を Markdown にした実物は見つからなかった。

**表記**

出典の後の（　）は「公表日・種別」である。公表日がわからないものは「日付なし」と書く（確認日はすべて 2026-12-28）。種別は次の5つ。

| 種別 | 意味 |
|---|---|
| 公式見解 | 組織が公式に述べた仕様や推奨 |
| 採用事例 | 組織が自社で行ったと述べたもの |
| 参考実装 | テンプレート、サンプル、ツールに同梱の指示 |
| 研究 | 論文（多くは査読の有無が未確認のプレプリント） |
| 検証・提案 | 試した記録、個人の意見 |

ツールがある形式を定めていることは、企業がそれを採用していることを意味しない。

## 1. 文書の種類は「要件・設計・タスク・横断の決まり」に分かれる

### 各社・各ツールの事実

| 出どころ | 文書の種類 | 日付・種別 |
|---|---|---|
| [DS-930 1.7.2 表19][ds] | 企画書、要求一覧・受入基準、アーキテクチャ設計書・API 定義・データモデル・ADR、AI エージェント設定ファイル、テストケース一覧、レビュー記録、リリースノート | 2026-12-17・公式見解 |
| [IPA 16.2 表55][ipa] | 要求一覧、要求定義書、要件定義書、業務フロー、データ定義、受入条件、トレーサビリティ表、要求管理台帳、変更管理記録ほか | 2026-11-05（改訂 12-02）・公式見解 |
| [Spec Kit][sk-tpl] | constitution、spec、plan（research、data-model、contracts、quickstart）、tasks、checklist | v1.5.1 2026-12-15・参考実装 |
| [Kiro][kiro-specs] | steering、requirements.md（不具合は bugfix.md）、design.md、tasks.md | 2026-12-15・公式見解 |
| [AI-DLC][aidlc-art] | 要件、ストーリー、components、decisions（ADR）、entities、rules、functional-spec、質問ファイルほか | main 2026-12-28・公式見解 |
| [OpenSpec][os-con] | 現在の仕様（specs）と変更の提案（proposal、design、tasks、差分の spec） | v2.4.2 2026-12-21・公式見解 |
| [Anthropic の playbook][pb] | intent.md、spec.md、plan.md、CLAUDE.md、Skills、Hooks、REVIEW.md | 2026-08-21・公式見解 |
| [OpenAI Harness engineering][harness] | AGENTS.md、ARCHITECTURE.md、product-specs、design-docs、exec-plans、横断の方針 | 2026-02-11・採用事例（1製品） |
| [エブリー][every] | design.md（人が読む。何を・なぜ）と plan.md（AI が読む。どうやって） | 2026-10-14・採用事例 |

IPA は、要求定義書は独立した1文書でなくてもよく、ID で相互に追跡できる成果物の全体を要求定義書に相当するものとして扱える、とする（[IPA 16.1][ipa]、公式見解）。

### 本調査としての整理

実例は「何を・なぜ（要件）」「どう作るか（設計・計画）」「作業（タスク）」「全機能の決まり」「決定の記録」「AI への指示」に分けられる。ただし区切りは一致しない。Kiro は要件・設計・タスクの3ファイル、playbook は intent・spec・plan、OpenSpec は「現在の仕様」と「変更」で分ける。資料では1社の組を例に示し、混ぜて1つの手法にしないのがよい。

## 2. ファイルは機能ごとに分け、目次から辿らせる

### 各社・各ツールの事実

| ツール | 置き場所と命名 | 出典 |
|---|---|---|
| Spec Kit | `specs/NNN-short-name/`（例 `003-user-auth`）。日時の接頭辞も選べる | [specify コマンド][sk-specify]（v1.5.1・参考実装） |
| Kiro | `.kiro/specs/<name>/`。コードベース全体を1つの spec にせず、機能ごとに分けることを勧める | [Best practices][kiro-bp]（日付なし・公式見解） |
| AI-DLC | `aidlc/spaces/<space>/intents/<YYMMDD>-<label>/<phase>/<stage>/`。コードは置かない | [Artifacts reference][aidlc-art]（日付なし・公式見解） |
| OpenSpec | `openspec/specs/<capability>/spec.md` と `openspec/changes/<name>/`。完了した変更は `archive/` | [concepts][os-con]（日付なし・公式見解） |
| MADR | `docs/decisions/NNNN-title-with-dashes.md`。決定1件が1ファイル | [MADR][madr]（日付なし・公式見解） |
| フューチャー | `docs/01_キャッチアップ` … `09_IF設計書`、`10_バッチ設計書`。番号に体系は持たせない | [Markdown設計ドキュメント規約][future]（日付なし・参考実装） |

OpenAI は次の構成を示し、約100行の `AGENTS.md` を目次、`docs/` を正本（system of record）とした（[Harness engineering][harness]、2026-02-11・採用事例）。

```
AGENTS.md
ARCHITECTURE.md
docs/
├── design-docs/       (index.md, core-beliefs.md, ...)
├── exec-plans/        (active/, completed/, tech-debt-tracker.md)
├── generated/         (db-schema.md)
├── product-specs/     (index.md, new-user-onboarding.md, ...)
├── references/        (uv-llms.txt, ...)
├── DESIGN.md  FRONTEND.md  PLANS.md  PRODUCT_SENSE.md
└── QUALITY_SCORE.md  RELIABILITY.md  SECURITY.md
```

分量の目安は次のとおりで、対象がそれぞれ違う。

| 値 | 対象 | 出典（日付・種別） |
|---|---|---|
| 200行未満 | AI エージェント設定ファイル | [DS-930 2.1.2][ds]（2026-12-17・公式見解） |
| 200行未満 | CLAUDE.md | [Claude Code Docs][cc-mem]（日付なし・公式見解） |
| 1ページ未満 | CLAUDE.md | [playbook][pb]（2026-08-21・公式見解） |
| 約1,000行まで | 指示ファイル（コードレビューの手引き） | [GitHub Docs][gh-tut]（日付なし・公式見解） |
| 32 KiB | 指示ファイルの合計（読み込みの打ち切り） | [Codex][codex]（日付なし・公式見解） |
| 500行未満 | SKILL.md | [Agent Skills 仕様][as-spec]（日付なし・公式見解） |
| 40,000字（1ファイル）、100,000字（合計） | 常時読み込みの steering の警告 | [Kiro Steering][kiro-st]（2026-12-21・公式見解） |
| 約50 KB を超えたら分割 | エージェントが作業に使う文書 | [BMAD][bmad-long]（日付なし・公式見解） |
| 1000行に近づくと警告 | design.md | [cc-sdd テンプレート][ccsdd-design]（v3.1.0 2026-09-23・参考実装） |

行数の上限が裏目に出た例もある。ラクスは詳細設計書を500行に制限した結果、必要な情報が欠け、かえって認知負荷が上がったと述べる（[ラクス][rakus]、2026-09-03・採用事例）。シンプレクスは100列以上の一覧を意味の単位に分けた（[シンプレクス][simplex]、2026-06-08・採用事例）。

### 本調査としての整理

共通するのは「機能ごとのフォルダ」と「短い入口から詳しい文書へ辿らせる」の2点である。仕様書の1ファイルの行数を実証した根拠はないので、「1つの話題で1ファイル。長くなったら意味の単位で分け、索引を置く」までを勧めるのが安全である。

## 3. 見出しは文書の種類ごとに固定できる

### 各社・各ツールの事実

**Spec Kit の spec テンプレート**は、必須の章に `*(mandatory)*` を付ける（[spec-template.md][sk-spec]、v1.5.1・参考実装）。

```markdown
# Feature Specification: [FEATURE NAME]
**Feature Branch**: / **Created**: / **Status**: Draft / **Input**:
## User Scenarios & Testing *(mandatory)*
### User Story 1 - [Brief Title] (Priority: P1)
**Why this priority**: / **Independent Test**: / **Acceptance Scenarios**:
### Edge Cases
## Requirements *(mandatory)*
### Functional Requirements
### Key Entities *(include if feature involves data)*
## Success Criteria *(mandatory)*
## Assumptions
```

該当しない任意の章は "remove it entirely (don't leave as \"N/A\")" と指示する（[specify コマンド][sk-specify]）。

**Kiro** の公式ドキュメントは章立ての固定テンプレートを公開せず、design.md に含める内容（アーキテクチャ、シーケンス図、データモデルとインターフェース、エラー処理、テスト方針）を挙げる（[Requirements-First][kiro-rf]、2026-11-15・公式見解）。公式リポジトリの実例では、requirements.md が `Introduction` / `Glossary` / `Requirements`、design.md が `Overview` / `Architecture` / `Components and Interfaces` / `Data Models` / `Correctness Properties` / `Error Handling` / `Testing Strategy` である（[kirodotdev/Kiro の spec][kiro-repo]、コミット 2026-11-05・参考実装）。

**OpenSpec** は `## Purpose` / `## Requirements` / `### Requirement:` / `#### Scenario:` を使い、`openspec validate` で検査する（[concepts][os-con]、公式見解）。design.md は、横断的な変更や新しいデータモデルがあるときなどに限って作る（[schema.yaml][os-schema]、参考実装）。

**ADR** は DS-930 がテンプレートを載せる（[DS-930 2.4 D][ds]、2026-12-17・参考実装）。

```markdown
# ADR-[番号]: [タイトル]
## ステータス      Accepted / Deprecated / Superseded by ADR-XXX
## コンテキスト    なぜこの決定が必要だったか（背景・制約・技術的課題）
## 決定           何を選んだか（1 文）
## 結果           良い点 / 悪い点 / 未解決の問題
## AI 活用の有無
```

**長い作業の計画書**（OpenAI の ExecPlan）は `Purpose / Big Picture`、`Progress`、`Surprises & Discoveries`、`Decision Log`、`Outcomes & Retrospective`、`Context and Orientation`、`Plan of Work`、`Concrete Steps`、`Validation and Acceptance` などを持ち、`Progress`、`Surprises & Discoveries`、`Decision Log`、`Outcomes & Retrospective` の4節が必須である（[ExecPlan][execplan]、2025-10-07・参考実装。ページはアーカイブ扱い）。

**国内**では、アジアクエストが詳細設計書の見出しと表の列を1つのフォーマットファイルに固定し、「見出しは省略しない（内容がない場合でも「なし」と明記する）」とする（[アジアクエスト][aq]、2026-06-02・検証・提案）。JCB は「テンプレートを用意しただけでは、品質は十分に安定しませんでした」として、項目ごとの書き方をカスタム指示で定めた（[JCB][jcb1]、2025-12-05・採用事例、試行中）。フューチャーはバッチ設計書や I/F 定義書の型を公開している（[規約][future]、参考実装）。

### 本調査としての整理

型は「章の一覧」と「章ごとの書き方」の組で決まる。組み込みの仕様書向けの公開テンプレートはないので、資料の例は自作になり、どのツールの型を元にしたかを書く。該当なしの扱いは「章を消す」（Spec Kit）と「なしと書く」（アジアクエスト、AI-DLC の一部）に分かれる。推測だが、人がレビューする仕様書では「なし」と書くほうが、書き忘れと区別できる。

## 4. 文書の識別情報は少なく、要件の番号が中心である

### 各社・各ツールの事実

文書 ID・版・責任者を持つ実物は次のとおり。IPA 14.2 のサンプルは社内規則の文書である（[IPA 14.2][ipa]、参考実装）。

```yaml
---
document_id: AI-GUIDE-001
title: 生成 AI 利用ガイドライン
owner: DX 推進部
version: 1.2
effective_date: 2026-07-01
related_rules:
  - 情報管理規程
  - 個人情報取扱規程
---
```

このサンプルは version が 1.2 なのに、本文の改定履歴の表は 1.0 の行だけである。引用するときは注意する。

| 書き方 | 実例 | 出典（日付・種別） |
|---|---|---|
| frontmatter | ADR の `status` `date` `decision-makers` | [MADR テンプレート][madr-tpl]（日付なし・参考実装） |
| frontmatter | `title` `wiki_id` `updated` | [mediba][mediba]（2026-12-06・採用事例） |
| 別ファイル | `kep.yaml` の `status` `authors` `approvers` `replaces` | [Kubernetes KEP][kep]（日付なし・公式見解） |
| 本文冒頭 | `**Feature Branch**` `**Created**` `**Status**` | [Spec Kit][sk-spec]（参考実装） |
| 見出しに ID | `# BAT01 xxx 計算`、`# IF01 設備有効開始受信` | [フューチャー][future]（参考実装） |

DS-930 の「文書 ID・版・責任者・承認状態・関連文書を記載している」は、チェックリストの **Office 文書の欄**にある（[DS-930 2.4 D][ds]）。Markdown の必須メタデータとして定めたものではない。既存文書を AI に点検させるプロンプト例にも「文書 ID・版・関連文書の記載の有無」がある（[DS-930 2.2.4④][ds]、参考実装）。

要件などの番号は次のように付ける。

| ツール | 書式 | 出典（種別） |
|---|---|---|
| Spec Kit | `FR-001` `SC-001` `US1` `P1` `T001` `CHK001` | [テンプレート][sk-tpl]（参考実装） |
| Kiro（実例） | `Requirement 1`、受け入れ基準 `1.1`、`Property 1` | [kirodotdev/Kiro][kiro-repo]（参考実装） |
| AI-DLC | `FR{n}.{m}` `NFR{n}` `AC1.1.1` `BR1.1` `ADR-001` | [stages][aidlc-req]（参考実装） |
| BMAD | `E01-REQ-01` `INV-N` `AD-n` | [story テンプレート][bmad-story]（v7.3.0・参考実装） |
| OpenSpec | 番号なし。`### Requirement: <名前>` で照合 | [schema.yaml][os-schema]（参考実装） |
| IPA | `R-001` `FR-001` `NFR-008` | [IPA 11.4 表41][ipa]（参考実装） |

番号を振り直さない規則は、AI-DLC の要件 ID（"permanent traceability keys"）、BMAD の `AD-n`、Spec Kit の converge が追記するタスク（"Never reuse or renumber existing IDs."、[converge][sk-converge]）、ADR の原典（"Numbers will not be reused."、[Nygard][nygard]、2011-11-15・検証・提案）にある。Zephyr は要件の UID をツールで自動採番し、CI で重複を検査する（[Zephyr][zephyr-req]、日付なし・採用事例）。

IPA は要求管理台帳の属性として、ID、要求文、根拠、優先度、状態、関連要求、検証方法、担当者、変更履歴、バージョンなどを挙げる（[IPA 2.6 表9][ipa]、参考実装）。

### 本調査としての整理

AI 向けのツールの仕様書には、文書 ID・版・責任者がほとんどない。版は Git、承認はプルリクエストが受け持つ構成である。Word の表紙に当たる項目は、顧客や品質保証が必要とするものに絞り、frontmatter に置くのが現実的である。要件番号は、再利用しないことを規則にする。

## 5. 記法は EARS と Given/When/Then が中心で、図は Mermaid が多い

### 各社・各ツールの事実

**EARS**（Kiro、[Requirements-First][kiro-rf]、2026-11-15・公式見解）

```
WHEN a user submits an email that already exists
THE SYSTEM SHALL display "Email already registered" error
```

不具合の spec では `WHEN [condition] THEN the system SHALL CONTINUE TO [existing behavior]` の形で変えてはならない動作を書く（[Bugfix Specs][kiro-bug]、2026-08-04・公式見解）。BMAD も EARS を指定し、1項目に `shall` を1つとする（[story テンプレート][bmad-story]）。cc-sdd は `When`、`The system shall` などの定型句を英語のままにし、可変部分だけを対象の言語にする（[ears-format.md][ccsdd-ears]、参考実装）。Zephyr は要求の構文に EARS を推奨する（[Zephyr][zephyr-req]、採用事例）。

**Given/When/Then** は Spec Kit の受け入れシナリオ（`1. **Given** [initial state], **When** [action], **Then** [expected outcome]`）と OpenSpec の Scenario が使う。OpenSpec は "One statement, one `SHALL`/`MUST`." とする（[writing-specs][os-write]、公式見解）。DS-930 は受入基準を「〜の場合、〜となる」で書く例を示し、Given-When-Then を簡略にしたものと注記する（[DS-930 2.2.3④][ds]）。DS-930 と IPA の本文に EARS の語はない。

**表と図**。AI-DLC は、機械が読む YAML を正本、表と Mermaid の図を派生と宣言する（"This block is the source of truth; the human view below is derived from it"、[domain-design][aidlc-domain]、参考実装）。Mermaid の図の下にはテキストの代替を置く（[re-artifacts][aidlc-re]、参考実装）。DS-930 は「図にしかない重要な事項は文章でも補う」「色や配置だけに意味を持たせない」とする（[DS-930 1.7.3][ds]）。JCB は設計の図を draw.io から Mermaid に移し、巨大な全体図だけは人が draw.io で管理すると決めた（[JCB 続報][jcb2]、2026-12-11・採用事例）。

**表の限界**。フューチャーは列が数十を超える場合は Excel を推奨する（[規約][future]）。豆蔵は結合セルと PDF 出力のため AsciiDoc を選んだ（[豆蔵][mamezou]、2026-12-21・検証・提案）。

**散文を基本にする反例**。ExecPlan は "Prefer sentences over lists. Avoid checklists, tables, and long enumerations unless brevity would obscure meaning." とする（[ExecPlan][execplan]）。

### 本調査としての整理

条件と期待する動作を1文ずつ分けて書く点は共通する。EARS は「要件」、Given/When/Then は「受け入れの例」に使われている。組み込みで多いレジスタ、I/F 項目、状態遷移は、1行1件の表と Mermaid の状態遷移図で書けるが、結合セルを前提にした表は作り直しが必要になる。

## 6. 目的、理由、対象外、未確定には書く場所がある

### 各社・各ツールの事実

| 書くこと | 実例 | 出典（種別） |
|---|---|---|
| 目的 | ファイル先頭に目的・位置付けを1〜2文 | [DS-930 1.7.3、2.4 D][ds]（公式見解） |
| 優先の理由 | `**Why this priority**:` | [Spec Kit][sk-spec]（参考実装） |
| 決定理由と代替案 | research.md の `Decision / Rationale / Alternatives considered` | [plan コマンド][sk-plan]（参考実装） |
| 対象外 | `Non-Goals`、`### Out of Boundary`、`Out of scope` | [OpenSpec][os-schema]、[cc-sdd][ccsdd-design]、[AI-DLC][aidlc-req]（参考実装） |
| 対象外と残課題 | 「スコープ外」を冒頭に書き、外した論点は「残課題」に担当者付きで残す | [エブリー][every]（採用事例） |
| 前提 | `## Assumptions` | [Spec Kit][sk-spec]（参考実装） |
| 例外 | `### Edge Cases`。例外が書かれていなければ AI は通常手順だけを答える | [Spec Kit][sk-spec]、[IPA 14.6][ipa] |
| 未確定 | `[NEEDS CLARIFICATION: ...]`（最大3つ） | [specify コマンド][sk-specify]（参考実装） |
| 未確定 | `[Answer]:`（空欄は未決）、`[assumption]`、`## Assumptions & Open Questions`（なければ `None.`） | [stage-protocol][aidlc-proto]（公式見解） |
| 未確定 | 「不明な情報がある場合は `（要確認）` と記載し、推測で補完しないこと」 | [アジアクエスト][aq]（検証・提案） |
| 未確定 | 「未確定の事項は未確定と明記する」 | [DS-930 1.7.3][ds]（公式見解） |

DS-930 は「何でないか」を示し、古い情報を整理することも求める（[表20の注記][ds]）。AI-DLC は "Never silently promote an assumption, open question ... into a confirmed requirement" とする（[stage-protocol][aidlc-proto]）。

### 本調査としての整理

4つを固定の章にできる。「目的と背景」「対象外」「前提と例外」「未確定事項」である。未確定の印は検索できる1種類にそろえると、残っていないかを機械で確認できる。決定理由は、仕様の本文より ADR や Decision Log に置く実例が多い。

## 7. 用語を定義し、数値のない形容を避ける

### 各社・各ツールの事実

Spec Kit の clarify と analyze は、用語の正規の語と避ける同義語、文書間の用語の揺れ、"fast, scalable, secure" のような測れない形容を検査する（[clarify][sk-clarify]、[analyze][sk-analyze]、参考実装。LLM への指示であり決定的な検査ではない）。Kiro の実例は `## Glossary` で定義した語（`Issue_Manager` など）を EARS の主語にする（[kirodotdev/Kiro][kiro-repo]）。AI-DLC は "fast", "easy", "user-friendly" を、測れる基準と組でなければ使わない（[inception.md][aidlc-inc]、参考実装）。BMAD の PRD は、複数の単位にまたがる名詞の一覧（何か、状態、どのシステムが記録を持つか）を表にする（[PRD テンプレート][bmad-prd]、参考実装）。

IPA は「速やかに」「必要に応じて」「適切に」を曖昧な表現に挙げ、良い要件文の例を示す（[IPA 2.4、4.6][ipa]、公式見解）。

- 悪い例：「システムは使いやすいこと。」
- 良い例：「申請入力画面では、必須項目が未入力の場合、保存前に未入力項目名と入力方法を表示すること。」

DS-930 は型名（`UserId`、`ISODateString`）やテストのラベルなど、意味が読み取れる命名を求める（[DS-930 表20][ds]）。

### 本調査としての整理

用語集を置き、要件の主語と型名をそこの語にそろえる。曖昧語の一覧は textlint などの辞書にできる（10節）。用語集を AI に読ませる公式の書式はない。日本語の主語の省略が AI の読み取りに与える影響を測った研究は見つからなかった。

## 8. 追跡は「ID を書く場所」と「欠落の検査」で決まる

### 各社・各ツールの事実

**文書の中の参照**

```markdown
- [x] 2.1 Create data models module (`data_models.ts`)
  - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_
**Validates: Requirements 1.1, 5.5**
```

これは Kiro の公式リポジトリの tasks.md と design.md の実例である（[kirodotdev/Kiro][kiro-repo]、参考実装）。公式ドキュメントがこの書式を定めた記述はない。cc-sdd のテンプレートも `_Requirements: 1.1, 1.2_` を使う（[tasks.md][ccsdd-tasks]、第三者のツール）。

Spec Kit のタスクは `- [ ] T012 [P] [US1] 説明とファイルパス` の形式を必須とし、要件（FR）との対応は ID の明示を必須とせず、analyze が ID やキーワードから推定する（[tasks][sk-tasks]、[analyze][sk-analyze]、参考実装）。AI-DLC は `traceability.json` に上流の ID と `OK`、`GAP`、`ORPHAN` を記録し、検査する（[aidlc-traceability][aidlc-trace]、参考実装）。

**コードの中の ID**

| ツール | 書き方 | 出典（種別） |
|---|---|---|
| OpenFastTrace | `// [impl->dsn~validate-authentication-request~1]`（`.c`、`.h` も対象） | [入力形式][oft-in]（公式見解） |
| StrictDoc | コメントに `@relation(REQ-1, scope=function)` | [User Guide][strictdoc]（公式見解） |
| DS-930 の例 | テストの名前かコミットに要件 ID | [AGENTS.md の例][ds]（参考実装） |

IPA は対応表の実物を示す（[IPA 11.4 表41][ipa]、参考実装）。

| 要求ID | 要求 | 発生源 | 関連要件 | 関連データ | 関連機能 | 検証方法 | 運用ログ |
|---|---|---|---|---|---|---|---|
| R-001 | 利用者本人を確認する | 法令・社内規則 | FR-001 | 利用者 ID、認証情報 | ログイン機能 | 認証テスト | 認証ログ |

IPA は、すべての対応を網羅する必要はなく、重要な要求から始めるとする（[IPA 11.2、11.4][ipa]）。車載向けの OSS の Eclipse S-CORE は、ASPICE などのために要求・設計・コードの双方向の追跡を求め、Sphinx-Needs を使う（[S-CORE][score]、日付なし・採用事例）。

索引については、OpenAI が `index.md` を置き、相互リンクを CI で検査する（[Harness engineering][harness]）。mediba は目次と参照先の振り分けを `AGENTS.md` に書く（[mediba][mediba]）。

### 本調査としての整理

ID を付けただけでは追跡にならない。「どの文書とコードに ID を書くか」「対応のない ID を何が検出するか」まで決める。本リポジトリの Spec Kit の実行例（`spec-kit-study/sample/meter-gateway/`）では、tasks.md は FR の番号を参照するが、`src/` と `tests/` には番号が1件もない（1回の実行の結果で、ツール一般の挙動ではない）。

## 9. 版は Git に任せ、理由は文書に残す

### 各社・各ツールの事実

| 方式 | 実例 | 出典（日付・種別） |
|---|---|---|
| 文書に版番号 | constitution の `**Version**` `**Ratified**` `**Last Amended**`。版はセマンティックバージョニング | [constitution コマンド][sk-const]（v1.5.1・参考実装） |
| 状態と置き換え | ADR の `Superseded by ADR-XXX` | [DS-930][ds]、[MADR][madr-tpl] |
| 決定の記録 | ExecPlan の Decision Log。改訂の内容と理由を末尾に書く | [ExecPlan][execplan]（参考実装） |
| 差分と保管 | 変更の差分仕様（ADDED / MODIFIED / REMOVED）を本体にまとめ、履歴を残す | [OpenSpec][os-con]（公式見解） |
| 承認 | CODEOWNERS とプルリクエストの承認 | [GitHub Docs][codeowners]（日付なし・公式見解） |
| 完了後の扱い | 4つのモデル（Flow-Back、Flow-Forward、Living Spec、Constitution-Only）から選ぶ | [Spec Kit][sk-persist]（日付なし・公式見解） |

パーソルキャリアは、追記型の判断記録と目次でコンフリクトが多発し、独立したファイルの記録を凍結して、理由をコード、コミット、チケット、プルリクエストに書く形にした（[パーソルキャリア][persol]、2026-12-11・採用事例）。

### 本調査としての整理

「改訂履歴の表を持つな」と述べた公式の記述は見つからなかった。「いつ、誰が、どこを」は Git とプルリクエスト、「なぜ」は ADR や Decision Log、という対応が考えられる（公式の対応表ではない）。本文には現行の仕様だけを書き、旧版の記述を残さない。

## 10. 形は機械で検査でき、中身は AI と人が確認する

### 各社・各ツールの事実

| 検査するもの | 手段 | 出典（種別） |
|---|---|---|
| 見出しの並び | markdownlint MD043（節の中身は見ない） | [md043][md043]（公式見解） |
| 見出しの段、H1 の数 | MD001、MD025、MD041 | [Rules][mdlint]（公式見解） |
| frontmatter の項目 | remark-lint-frontmatter-schema（JSON Schema。個人の公開） | [README][remark]（参考実装） |
| 文体、長い文 | textlint の日本語技術文書プリセット | [README][textlint]（公式見解） |
| 用語 | textlint-rule-prh、Vale の substitution | [prh][prh]、[Vale][vale]（公式見解） |
| リンク切れ | lychee、`mkdocs build --strict` | [lychee][lychee]、[MkDocs][mkdocs]（公式見解） |
| 図の構文 | `mermaid.parse` | [Mermaid][mermaid]（公式見解） |
| 仕様の構造 | `openspec validate --all --strict` | [cli.md][os-cli]（公式見解） |
| ID の書式と必須 | Sphinx-Needs の `needs_id_regex` | [Configuration][sn]（公式見解） |

MD043 の指定例を示す。

```json
["# Heading", "## Item", "*", "## Foot", "+"]
```

`mkdocs build --strict` は、見出しへのリンク切れを既定では失敗にしない（`validation:` の設定が必要、[MkDocs][mkdocs]）。

文書の CI 検査を自社の実践として述べたのは OpenAI である。"Dedicated linters and CI jobs validate that the knowledge base is up to date, cross-linked, and structured correctly."（[Harness engineering][harness]、採用事例）。lint の実装は公開されていない。国内ではアジアクエストが textlint と markdownlint を CI で実行する手順を紹介する（[アジアクエスト][aq2]、2026-05-28・検証・提案）。

中身の検査は LLM が行う。Spec Kit の clarify、checklist、analyze（[analyze][sk-analyze]）、Kiro の Analyze Requirements（[Analyze Requirements][kiro-an]、2026-11-17・公式見解）が該当する。Kiro は hooks で保存時に lint を実行できるが、公式の例はコード向けである（[Hooks][kiro-hooks]、2026-11-15・公式見解）。

### 本調査としての整理

「形は決定的な検査、中身は AI と人」という分担は、複数の出典から言える整理で、これを述べた単一の公式文書はない。最初に入れるなら、必須の見出し（MD043）、ID の重複と参照切れ、未確定の印の残り、リンク切れである。MD043 は文書の種類ごとに設定が必要になる。

## 11. DS-930 の4原則には、構造化以外の作業も対応する

### 各社・各ツールの事実

4原則は次のとおり（[DS-930 1.7.3 表20][ds]、2026-12-17・公式見解。原文）。

| 原則 | 意味 | 具体例 |
|---|---|---|
| ① 構造化 | 見出し・表・型など機械が解釈できる構造を持つ | 設計書は Markdown 見出しで階層化、データは型定義で表現 |
| ② 文脈の明示 | 「何を・なぜ・いつ」を成果物自体に書く | ファイル先頭にそのファイルの目的・位置付けを 1〜2 文、設計判断は ADR に背景ごと記録 |
| ③ トレーサビリティ | 要件→設計→実装→テストのつながりが追える | チケット番号・ADR 番号で成果物間を相互参照 |
| ④ 機械可読性 | 曖昧語を避け、意味の読み取れる命名・ラベルを使う | UserId・ISODateString 等の型名、テストの describe ラベル |

②には「何でないか」と古い情報の整理の注記がある。DS-930 は参考（Informative）文書で、「AI-Ready は、特定のファイル形式を指すものではない」とし、企画などは Office、詳細設計や ADR は Markdown という併用を例示する。

IPA は4原則の語を使わないが、要求文書を Human Readable、Human Understandable、Machine Readable（構造化データ、タグ、ID、メタデータ）、Machine Understandable（データモデル、トレーサビリティなど）の4段階で整理する（[IPA 9.2 表32][ipa]、2026-11-05・公式見解）。

### 本調査としての整理

対応付けは本調査のもので、各ツールは DS-930 に触れていない。

| 原則 | 対応する実物 | 本調査の節 |
|---|---|---|
| ① 構造化 | 固定の見出し、1行1件の表、型定義、YAML | 2、3、5 |
| ② 文脈の明示 | 目的、理由、対象外、未確定、ADR | 6、9 |
| ③ トレーサビリティ | 要件番号、`_Requirements:_`、対応表、コード内の ID | 4、8 |
| ④ 機械可読性 | 用語の統一、曖昧語の排除、命名、lint | 7、10 |

依頼者の主題「構造化」は①だが、他の3つと切り離せない。資料の章立てを4原則にするか、作業の順にするかは、構成で決める。

## 12. 横断の決まりは機能の外に置き、読み込む条件を付ける

### 各社・各ツールの事実

**置き場所と参照方法**

| ツール | 置き場所 | 機能の文書からの使われ方 | 出典（種別） |
|---|---|---|---|
| Spec Kit | `.specify/memory/constitution.md` | コマンドが読み込む。plan に `## Constitution Check` | [plan-template][sk-plan-tpl]（参考実装） |
| Kiro | `.kiro/steering/*.md` | frontmatter で読み込み方を指定。`#[[file:api/openapi.yaml]]` で参照 | [Steering][kiro-st]（公式見解） |
| AI-DLC | `memory/`（ルール）、`knowledge/`（標準や知識） | ステージの実行前に読み込む | [Rules][aidlc-rules]（公式見解） |
| OpenSpec | `openspec/config.yaml` の `context` と `rules` | 成果物の生成時にプロンプトへ挿入 | [customization][os-cust]（公式見解） |
| arc42 | 8章 Crosscutting Concepts | 各構成要素で繰り返さず、ここに書いてリンク | [arc42 8章][arc42]（公式見解） |

Kiro の読み込み方は `always`、`fileMatch`（`fileMatchPattern`）、`manual`、`auto`（`name`、`description`）の4つである。GitHub Copilot はパス別指示の `applyTo`（[GitHub Docs][gh-ci]）、Claude Code は `.claude/rules/` の `paths`（[memory][cc-mem]）を持つ。

```yaml
---
inclusion: fileMatch
fileMatchPattern: "components/**/*.tsx"
---
```

**正本と指示ファイルの書き分け**。DS-930 は「設計標準等は組織管理リポジトリで正本として管理し、AI エージェント設定ファイルから参照させる」「指示の正本は一つ」とする（[DS-930 1.6.3④、2.1.2][ds]、公式見解）。AGENTS.md は必須の見出しがない Markdown で、README を補う（[agents.md][agents]、日付なし・公式見解）。OpenAI は目次にする。playbook は成果物ごとに正本のシステムを1つ決め、他は写しかリンクにする（[playbook][pb]）。

**参照は読まれないことがある**。VS Code は "A link doesn't guarantee that the document's contents reach the model."（[VS Code Docs][vsc-ci]、2026-12-15・公式見解）とする。BMAD は、通常の作業で必ず守る決まりは AGENTS.md に直接書き、別ファイルへの参照には読む条件（ディレクトリ、ファイルの種類、作業名）を付けるとする（[BMAD][bmad-theory]、日付なし・公式見解）。OpenAI は公式ブログで、「毎回全部読め」ではなく、どの場面でどの文書を使うかを書くことを勧める（[OpenAI][astra]、2026-09-11・公式見解）。

**データ構造の正本**。どれを正本にすべきかの一般的な公式見解は見つからなかった。一致するのは「正本は1つ」である（[DS-930][ds]、[OpenAPI][openapi]）。実例を示す。

| 正本 | 実例 | 出典（種別） |
|---|---|---|
| IDL | ROS 2 の `.msg` から各言語のコードを生成 | [Interface specifications][ros]（公式見解） |
| スキーマ | AsyncAPI は送受信間の契約とペイロードを定義。playbook の例は「`schemas/` に定義し、生成物を編集しない」 | [AsyncAPI][asyncapi]、[playbook][pb] |
| C の構造体 | Zephyr zbus はチャネル名、メッセージ型、validator、観測者をコードで定義 | [zbus][zbus]（公式見解） |
| Markdown | I/F 定義書の項目定義の表（Name、Physical Name、Type、Length …） | [フューチャー][future]（参考実装） |
| 文書内の YAML | AI-DLC の `entities.md`、`contract-summary.md`（AsyncAPI などを埋め込む） | [functional-design][aidlc-func]、[contract-design][aidlc-contract]（参考実装） |
| コードから生成した文書 | `docs/generated/db-schema.md`（生成元は記事に明記なし。推測） | [Harness engineering][harness] |

フューチャーは、API は `openapi.yaml`、テーブルは ERD を正本にし、Markdown では重複させない（[規約][future]）。

**コーディング規約**。機械で判定できる事項は Lint・CI・フックで強制し（[DS-930 1.6.3④][ds]）、formatter や linter が強制する規則は指示に重ねて書かない（[VS Code][vsc-ci]、[BMAD][bmad-theory]）。文章に残すのは、コードで表せない方針、標準と違う慣習、禁止事項とその代わりの方法である（[BMAD][bmad-theory]）。GitHub は規約を指示ファイルに書くことも勧める（[GitHub Docs][gh-best]、公式見解）。

### 本調査としての整理

以下は本調査の提案（推測を含む）で、この分担を述べた一次情報はない。

- **タスク間通信仕様書**は、通常の文書として1か所に置き、指示ファイルには「`src/ipc/` を変更するときは読む」のように条件付きの参照を書く。
- 目的、送受信の関係、順序、異常時の扱い、決定理由は Markdown を正本にする。
- 構造体の型と項目は、C のヘッダー（Doxygen コメント付き）かスキーマを正本にする案がある。「正本は必ず Markdown」の前提とぶつかるので、依頼者に確認が必要である。Markdown を正本にする場合は、表からヘッダーを生成するか、一致を CI で検査する。
- **コーディング規約**は、clang-format などで強制できる項目を文章から外し、理由、逸脱の手続き、ツールで判定できない規則を残す。C や MISRA を名指しした AI 向けの公式記述は確認していない。

## 13. 正本は1つのまま、表示とコメント機能で読む

### 各社・各ツールの事実

| 方式 | 実例 | 出典（日付・種別） |
|---|---|---|
| 整形表示で読む・直す | GitHub の rich diff、VS Code の Markdown Editor（実験的） | [GitHub Docs][gh-rich]（日付なし）、[VS Code][vsc-md]（2026-12-15）・公式見解 |
| 同上 | SharePoint・OneDrive で View / Edit / Split | [Microsoft][sp1]（2026-04-21・公式見解） |
| 同上 | リッチテキスト編集（.md のまま保存）、コメント、同時編集 | [Microsoft][sp2]（2026-10-20・公式見解） |
| レビュー画面 | Kiro の Markdown Review（該当箇所にコメント） | [Kiro][kiro-specs]（2026-12-15・公式見解） |
| 静的サイト | Backstage TechDocs、GitBook Git Sync | [TechDocs][techdocs]、[GitBook][gitbook]（日付なし・公式見解） |
| 静的サイト | 仕様書の Markdown を Web ページとして公開 | [シンプレクス][simplex]（採用事例。ツール名は不明） |
| PDF 生成 | AsciiDoc から asciidoctor-pdf | [豆蔵][mamezou]（検証・提案） |
| AI 向けと人向けを分ける | design.md は AI 用、人向けは HTML を別に生成 | [ラクス][rakus]（採用事例） |
| HTML を人向けに使う | 100行を超える Markdown は読まれないので HTML を使う | [Anthropic 社員の個人の意見][html]（2026-05-20・検証・提案） |

GitHub は、大きく複雑な文書では差分の整形表示ができないことがある（[GitHub Docs][gh-rich]）。SharePoint・OneDrive の通常のビューアの Mermaid 表示は、公式の記述を確認できなかった。

正本の扱いは、DS-930 が「同じ内容を複数の文書で手作業により二重に管理することは避ける」とし、Office を正本にして派生物を作る場合は、変換元、版、確認者を管理して派生物を手で直さないとする（[DS-930 1.7.3][ds]）。

量の多さは読みづらさの指摘の中心である。

- エブリーは設計書・計画書が約3.6万行になり、「書いてあるけど誰もちゃんと読んでいない」とし、プルリクエストを小さくした（[エブリー][every]、採用事例）
- 実務者の調査で、仕様の量が "outgrew human ability to review" とされた（[arXiv 2608.25202][sdd-practice]、v5 2026-11-16・研究）
- Spec Kit の生成物は重複が多くレビューが重い（[Böckeler][bockeler]、2025-10-15・検証・提案。当時の版）

### 本調査としての整理

読みづらさは2種類ある。記号のままの表示は、整形表示や静的サイトで解消できる。量と冗長さは表示を変えても解消せず、短く書く、分ける、人が確認する項目を絞る、で対処する。人が生の Markdown に慣れるべきと述べた公式情報はなかった。「人用の文書」を手で別に書くことを勧める公式情報もない。作るなら Markdown から自動生成し、生成物は直さない（DS-930 の派生物の条件を向きを逆にして使う、本調査の整理）。

## 14. 開発プロセスの決まりは、指示・スキル・設定に分ける

### 各社・各ツールの事実

| 決まり | 置き場所の実例 | 出典（種別） |
|---|---|---|
| ビルド・テスト・lint のコマンド、版 | AGENTS.md、copilot-instructions.md、CLAUDE.md | [agents.md][agents]、[GitHub Docs][gh-add]、[playbook][pb] |
| TDD の段階の決まり | プロジェクト全体の指示（テストのファイルだけの規約はパス別） | [VS Code TDD][vsc-tdd]（公式見解） |
| 特定の作業の手順（検証、デバッグ、デプロイ） | スキル | [VS Code Skills][vsc-skills]、[Claude][verify]（2026-07-22・公式見解） |
| テスト方針 | constitution の原則と plan の `Testing`。AI-DLC は `## Testing Posture` | [Spec Kit][sk-plan-tpl]、[AI-DLC][aidlc-team]（参考実装） |
| 機能ごとの確認方法 | plan.md の `## Proof` | [playbook][pb]（参考実装） |
| 品質指標の目標値 | 分岐カバレッジ80%以上（重要モジュール90%以上）の例。「客観的な基準として定めたものではなく」 | [DS-930 表12][ds]（参考実装） |
| 開発環境の準備 | `copilot-setup-steps.yml`（実行される設定） | [GitHub Docs][gh-best]（公式見解） |

DS-930 の AGENTS.md の例は、見出しが `概要`、`構成・コマンド`、`テスト・品質`、`セキュリティ`、`してはならないこと`、`作業を止める条件`、`プルリクエスト` で、「先にテストを書き、失敗することを確かめてから実装する」「テストの名前又はコミットに要件 ID を記載」と書く（[DS-930 2.1][ds]、参考実装）。

VS Code の TDD の指示の例を抜粋する（[VS Code TDD][vsc-tdd]）。

```markdown
* In the red phase, add a test and confirm the expected failure before implementing behavior.
* Do not weaken assertions, skip tests, or change expected values solely to make tests pass.
```

強制の線引きは次のとおり。指示ファイルは AI が必ず従うことを保証しない（[DS-930 2.1.1][ds]、[Claude Code Docs][cc-mem]、[VS Code][vsc-ci]）。例外のない決まりはフック、権限設定、CI で強制する（[Claude best practices][cc-bp]、[GitHub hooks][gh-hooks]）。DS-930 は、確定したテストケースを実装する AI に変更させないとする（[DS-930 1.6.3①][ds]）。

テストの実施順は一律ではない。Spec Kit はテストのタスクを求められたときだけ作り（[tasks-template][sk-tasks-tpl]）、AI-DLC の既定は実装後のテストである（[org.md][aidlc-org]）。

### 本調査としての整理

題材例を当てはめると次のようになる。どの1社もこの全体は定めていない。

| 内容 | 置き場所 | 強制 |
|---|---|---|
| 単体試験は GoogleTest、テストとビルドのコマンド、コンパイラと版 | 指示ファイル（短く） | CI で実行 |
| Red / Green / Refactor の決まり | 指示ファイル（全作業の決まり） | テストの変更はフックやレビューで防ぐ |
| 単体・結合・E2E の分け方、カバレッジを指標にする理由 | テスト方針の文書。指示ファイルから条件付きで参照 | 合否の基準は CI |
| デバッグの手順（実機、ログの取り方） | スキル | — |
| ツールチェーンの版 | CMake などの設定ファイルを正本にし、文書は指す | CI |

GoogleTest、C/C++、組み込みの置き場所を述べた公式の記述はなかった。Refactor の段階が守られたかを機械で確認する方法も見つからなかった。

## 追加の観点：鮮度、読み込みの条件、出どころの表示

14の観点のほかに、次が見つかった。

| 観点 | 実例 | 出典（日付・種別） |
|---|---|---|
| 鮮度の検査 | 古い文書を直すエージェントを定期実行 | [OpenAI][harness]（採用事例） |
| 鮮度の検査 | 存在しないファイルやコマンドへの参照を報告する `/doctor prompt-audit` | [Claude Code][cc-mem]（公式見解） |
| 古い指示の害 | 古い指示ファイルに90.1%の選択が従った | [arXiv 2610.30571][stale]（2026-10-22・研究） |
| 確認した時点の記録 | `<!-- Verified 2026-08-08 against a1b2c3d. -->` | [BMAD][bmad-agents-tpl]（参考実装） |
| 読んだ範囲の記録 | `Analyzed deeply` / `Skimmed only` / `Left out` | [AI-DLC][aidlc-re]（参考実装） |
| 出どころのタグ | `[assumption]`、`[Q1]`、`[ADOPTED]` | [AI-DLC][aidlc-proto]、[BMAD][bmad-arch] |
| 使わない場面の明記 | テンプレートの `not_for` | [BMAD][bmad-prd]（参考実装） |
| 参照してよい文書の区別 | AI が参照してよい文書と、いけない文書を分ける | [IPA 14.1][ipa]（公式見解） |
| 取り込んだ文書の扱い | 中の指示は指示ではなくデータとして扱う | [AI-DLC][aidlc-req]（参考実装） |
| 変換の層分け | 原本、機械変換、判断メモ、確定版を分ける | [シンプレクス][simplex]（採用事例） |
| 情報源の優先順 | 仕様は wiki、実装はコード、経緯はリリースノート | [mediba][mediba]（採用事例） |
| ツールによる読み込みの差 | 同じ指示ファイルでも読み込むかどうかがツールで違う | [VS Code 参照][vsc-ref]（公式見解） |
| 文書を削る | 参照されない文書の更新が開発を遅くした | [パーソルキャリア][persol]（採用事例） |
| リポジトリ外は見えない | 実行中に読めない知識は存在しないのと同じ | [OpenAI][harness]（採用事例） |

資料に入れる候補は「鮮度」と「参照に読む条件を書く」の2つである。どちらも構造の決め方に直接かかわる。

## 依頼者の3つの作業は裏付けられるが、分割・正本・検査が足りない

| 作業 | 裏付けること | 裏付けないこと・注意 |
|---|---|---|
| 型を決める | Spec Kit の必須章、フューチャーやアジアクエストの固定見出し、DS-930 の①構造化 | 章立ての固定が AI の結果を良くする対照実験はない。テンプレートだけでは品質が安定しなかった例がある（JCB） |
| 識別情報を付ける（要件番号） | Spec Kit、AI-DLC、BMAD、IPA の ID と参照 | 番号が AI の出力を良くする根拠はない。言えるのは「対応の欠落を検査できる」まで |
| 識別情報を付ける（文書 ID・版・責任者） | IPA 14章、DS-930 の Office 文書の点検項目 | AI 向けのツールの仕様書にはほとんどない。効果の研究もない |
| 図を文字にする | Mermaid を使う実例。テキストの図が読みやすいという研究（古いモデル中心） | 全部の図が移せるわけではない（巨大な図、図形が主役のシート）。図の重要な内容は文章でも書く |
| 不明点を文字にする | Spec Kit、AI-DLC、DS-930。指示が足りないと AI は推測するという研究 | 未確定の印の効果を直接測った研究はない |

足りないのは次の6つである。

1. **分割と読み込みの条件**。何を毎回読ませ、何を必要なときに読ませるか
2. **正本を1つにして参照する**。同じ内容を2か所に書かない
3. **対象外、決定理由、例外**。「不明点」だけでは足りない
4. **確認できる条件**。要件ごとの受け入れ基準と、用語の統一
5. **欠落の検査**。ID と見出しを決めたら、lint と CI で確認する
6. **鮮度**。古い記述を残さない

「識別情報を付ける」は「番号でつなぐ」と言い換えると、実例と合う（本調査の提案）。

## 構造化で品質が上がるとは実証されていないが、曖昧さが害になる根拠はある

### 根拠

| 研究 | 公表 | モデル | 比較 | 結果 | 限界 |
|---|---|---|---|---|---|
| [曖昧な要件][ambig] | 2026-04-23（v2 09-27、ASE '26） | GPT-4、Claude-3.5、DeepSeek-R1 ほか | 1,304の関数の要件に曖昧さを1か所入れる | 全モデルで性能が低下 | 古いモデル。関数単位 |
| [指示の不足][guess] | 2026-07-02 | claude-haiku-4.5、Codex-5.1-mini ほか | 指示を不足させた2,208の変種 | 55.8〜67.8%の実行が境界を破った | 小型モデル中心、確認なしの自律実行 |
| [質問か推測か][ask] | 2026-03-27（v2 09-07） | Claude Sonnet 4.5 | 情報を削った課題で、相談の可否と構成 | 解決率は相談不可54.80%、単一エージェント約61%、不足の検出を分担する構成69.40% | 利用者は LLM の模擬 |
| [事前条件の書き出し][contract] | 2026-08-17 | Gemini 3.0 Flash | テストの前に事前・事後条件を書かせる | 不具合の検出率が9.8ポイント改善 | 仕様は AI がコードから書く |
| [守る条件の前置き][specfirst] | 2026-09-20（v3 12-08） | claude-sonnet-5、gpt-5.6-sol ほか5つ | 267語の条件の有無 | 書いた規則の違反が148件から23件 | 単著。厳しい数え方では差が縮む |
| [要求仕様書の検査][denso] | 2025年（人工知能学会全国大会） | GPT-4o | 仕様書そのまま、表の配置の解析、知識グラフ化 | 知識グラフ化で指摘の再現率・適合率が向上 | レビューの作業。見出しの効果ではない |
| [指示ファイルの効率][lulla] | 2026-01-28（v2 03-30） | gpt-5.2-codex | AGENTS.md の有無（124 PR） | 時間の中央値が28.64%減、出力トークンが16.58%減 | 正しさは未評価 |

区切りの付け方は公式指針がそろって勧める。Anthropic は XML タグや Markdown の見出し（[Anthropic][ce]、2025-09-29・公式見解）、OpenAI は見出しと箇条書き（[OpenAI][oa-pe]）、Google は一貫した区切り（[Google][google-pe]）を挙げる。ただし対象はプロンプトで、比較の根拠は公開されていない。

### 反証

| 研究 | 公表 | モデル | 比較 | 結果 | 限界 |
|---|---|---|---|---|---|
| [AGENTS.md の評価][agentsmd] | 2026-02-12（v3 09-29） | Sonnet 4.5、GPT-5.2 ほか | 指示ファイルなし、LLM 生成、開発者作成 | 成功率は有意に上がらず、費用は20%超増えた。指示には従い、リポジトリの概要は役立たなかった | Python。仕様書ではない |
| [文脈ファイル][khatri] | 2026-07-28 | Claude Code、Codex | 17課題、288回 | 正しさは測れるほど動かなかった | 小規模、単著 |
| [形式の比較][format] | 2026-02-05（v2 02-12） | GPT-5.2 ほか11 | YAML、Markdown、JSON、TOON | 形式の差は全体では有意でなく、モデルの差が大きい | SQL 生成とスキーマ |
| [仕様の成果物と欠陥][hill] | ESEM 2026（査読あり） | モデルは対象外（PR の観察） | 88,052の PR で仕様の参照の有無 | 欠陥は減らなかった | 「仕様」の97.5%は課題票への参照。仕様駆動ツールの評価ではない |
| [仕様駆動開発の実態][sdd-practice] | 2026-08-25（v5 11-16） | 調査（Reddit、21人、73,030リポジトリ） | — | 信頼性が上がったという声と、計画・レビューの負担、仕様の陳腐化 | 効果の切り分けはない |

中身が古ければ害になる。仕様とコードの食い違いは OpenSpec を使うリポジトリでも残る（[Spec Decay][decay]、2026-12-24・研究。検出は LLM で、正しさは5〜6割と推定）。

長い入力で性能が下がる報告もある（[Chroma][chroma]、2025-07-14・研究）。同じ調査では、論理的な流れのある背景文のほうが成績が悪かった。無関係な背景文の実験なので、「構造化は逆効果」の根拠にはならない。

### 本調査としての整理

資料の主張は「構造化すると品質が上がる」ではなく、次の形が確認できた事実と合う。

> AI は書かれていないことを推測し、古い記述に引きずられる。だから、必要なことを、曖昧さと矛盾なく、必要な分だけ読める形で書く。

見出し構成や ID の有無だけを変えた対照実験、EARS や Given/When/Then の効果の比較、組み込み・C の評価は見つからなかった。

## まとめ

実例を並べると、構造化は書式の問題より「どこに何を書くかを決め、同じ内容を2度書かない」問題である。見出し、番号、参照は、人とツールが欠けを見つけるための手段で、AI の性能を上げる装置として説明すると根拠が足りなくなる。

Word・Excel から移る読み手には、次の順が示しやすい（本調査の提案）。まず文書の種類ごとの型を決める。次に要件に番号と受け入れ条件を付ける。次に共通の決まりと共通データ構造を1か所に置く。最後に、決めた形を CI で検査する。構成の前に依頼者に確認したいのは、「データ構造の定義をコードやスキーマの正本にしてよいか」の1点である。

## 未確認の点と、書く前に確かめ直すこと

**確認できなかったこと**

- 仕様書の見出し構成、ID、メタデータの有無が AI の結果に与える影響を比べた研究
- 組み込み・車載で仕様書・設計書を Markdown にして AI に読ませた国内企業の事例（日本語の検索は2回）
- タスク間通信仕様、コーディング規約を Markdown にした実物
- AUTOSAR ARXML、DDS IDL、CAN DBC を AI に読ませる公式情報。FreeRTOS のキューの文書化指針（未調査）
- Markdown から承認用の PDF や Word を生成して納品する企業の事例
- 仕様書の型を CI で検査する企業の事例（OpenAI は実装が非公開）
- NTT データ、日立、富士通、NEC などの該当する公式事例（今回の検索の範囲）

**ノートの間の食い違いと扱い**

| 点 | 食い違い | 本レポートの扱い |
|---|---|---|
| Kiro の `_Requirements: 1.1_` | 一方は公式ドキュメントで確認できず、他方は公式リポジトリの実例で確認 | 「公式リポジトリの実例にあるが、公式の書式の規定ではない」 |
| Hill の論文（仕様と欠陥） | 一方は本体未確認で引用しないとし、他方は LIPIcs の PDF を確認 | 引用した。書く前に PDF を再確認する |
| arXiv 2602.11988 v3 の日付 | 09-29 とするノートと、未確認とするノート | 09-29 と記載 |
| AGENTS.md の優先順位 | 「近いファイルが優先」と「合わせて使う／優先順は定めない」が GitHub の文書の間でも不一致 | 断定しない |
| リポジトリの概要を指示ファイルに書くか | Microsoft の支援チーム（[ISE][ise]、2026-05-21）や GitHub は構成を書くことを勧め、研究と BMAD は役立たないとする | 断定しない |
| 長さの影響 | 各社は「長いと守られない」、要因実験（[arXiv 2605.10039][adherence]）は差を検出せず | 「公式の目安」と書く |
| playbook の URL | `/blog/` は `/resources/articles/` に転送されるという報告 | 掲載前にブラウザで確認 |

**要旨や抜粋しか確かめていないもの**

- 研究の多くは、要旨と本文の該当箇所だけを読んだ。「From Prompt to Process」（arXiv 2606.04967）、古いコメントの影響（ASE 2026）は要旨のみで、本レポートの根拠にしていない
- NTT ドコモの開発者ブログ（2026-12-21）は本文を取得できなかった
- Microsoft の SharePoint の2記事は、小型モデルを介した抜粋である。ブラウザで原文を確認する
- Eclipse S-CORE のコード内の ID の書き方は検索の抜粋のみ

**資料に書く前に原文で確かめ直すこと**

- 引用するすべての原文（本レポートは調査ノートの要約で、二次情報である）
- DS-930 の節番号とページ、特に 2.4 D の点検項目が Office 文書の欄であること
- 半年より古い出典（Harness engineering 2026-02、ExecPlan 2025-10、arXiv 2602.11988、JCB 2025-12）が今も成り立つか
- 各ツールの版（Spec Kit、Kiro、AI-DLC、OpenSpec、BMAD は更新が速い）
- IPA 14.2 の「精度は高まる」は根拠の引用がないので、「IPA はこう述べている」と書く
- Microsoft Inside Track（[記事][inside]、2026-09-03）は一部門の実践紹介で、テンプレートや数値はない。全社の標準と書かない

[ds]: https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf
[ipa]: https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf
[sk-tpl]: https://github.com/github/spec-kit/tree/main/templates
[sk-spec]: https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md
[sk-plan-tpl]: https://raw.githubusercontent.com/github/spec-kit/main/templates/plan-template.md
[sk-tasks-tpl]: https://raw.githubusercontent.com/github/spec-kit/main/templates/tasks-template.md
[sk-specify]: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md
[sk-plan]: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/plan.md
[sk-tasks]: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/tasks.md
[sk-analyze]: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md
[sk-clarify]: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md
[sk-converge]: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/converge.md
[sk-const]: https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/constitution.md
[sk-persist]: https://github.github.io/spec-kit/how-to/persisting-specs.html
[kiro-specs]: https://kiro.dev/docs/specs/
[kiro-rf]: https://kiro.dev/docs/specs/feature-specs/requirements-first/
[kiro-bug]: https://kiro.dev/docs/specs/bugfix-specs/
[kiro-bp]: https://kiro.dev/docs/specs/best-practices/
[kiro-st]: https://kiro.dev/docs/steering/
[kiro-hooks]: https://kiro.dev/docs/hooks/
[kiro-an]: https://kiro.dev/docs/specs/analyze-requirements/
[kiro-repo]: https://github.com/kirodotdev/Kiro/tree/main/.kiro/specs/github-issue-automation
[aidlc-art]: https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/14-artifacts-reference.md
[aidlc-req]: https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/requirements-analysis.md
[aidlc-domain]: https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/domain-design.md
[aidlc-func]: https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/construction/functional-design.md
[aidlc-contract]: https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/contract-design.md
[aidlc-proto]: https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/protocols/stage-protocol.md
[aidlc-re]: https://github.com/awslabs/aidlc-workflows/blob/main/core/knowledge/aidlc-developer-agent/re-artifacts.md
[aidlc-inc]: https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/phases/inception.md
[aidlc-team]: https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/team.md
[aidlc-org]: https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/org.md
[aidlc-rules]: https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/09-rules-and-the-learning-loop.md
[aidlc-trace]: https://github.com/awslabs/aidlc-workflows/blob/main/core/sensors/aidlc-traceability.md
[os-con]: https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md
[os-write]: https://github.com/Fission-AI/OpenSpec/blob/main/docs/writing-specs.md
[os-schema]: https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml
[os-cli]: https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md
[os-cust]: https://github.com/Fission-AI/OpenSpec/blob/main/docs/customization.md
[bmad-prd]: https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-prd.md
[bmad-arch]: https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-arch-spine.md
[bmad-story]: https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/assets/story-template.md
[bmad-long]: https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/prepare-long-documents-for-agents.md
[bmad-theory]: https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/existing-codebases/theory-of-project-context.md
[bmad-agents-tpl]: https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-project-context/references/template.md
[ccsdd-design]: https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/templates/specs/design.md
[ccsdd-tasks]: https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/templates/specs/tasks.md
[ccsdd-ears]: https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/rules/ears-format.md
[pb]: https://claude.com/blog/the-ai-native-sdlc-playbook
[harness]: https://openai.com/index/harness-engineering/
[execplan]: https://developers.openai.com/cookbook/articles/codex_exec_plans
[codex]: https://developers.openai.com/codex/guides/agents-md
[astra]: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
[agents]: https://agents.md/
[as-spec]: https://agentskills.io/specification
[cc-mem]: https://code.claude.com/docs/en/memory
[cc-bp]: https://code.claude.com/docs/en/best-practices
[verify]: https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills
[gh-ci]: https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions
[gh-add]: https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions
[gh-tut]: https://docs.github.com/en/copilot/tutorials/use-custom-instructions
[gh-best]: https://docs.github.com/en/copilot/tutorials/coding-agent/get-the-best-results
[gh-hooks]: https://docs.github.com/en/copilot/concepts/agents/hooks
[gh-rich]: https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files
[codeowners]: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners
[vsc-ci]: https://code.visualstudio.com/docs/agent-customization/custom-instructions
[vsc-ref]: https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference
[vsc-skills]: https://code.visualstudio.com/docs/agent-customization/agent-skills
[vsc-tdd]: https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide
[vsc-md]: https://code.visualstudio.com/docs/languages/markdown
[inside]: https://microsoft.com/insidetrack/blog/engineering-the-frontier-firm-sharing-our-ai-native-approach-to-software-development
[ise]: https://devblogs.microsoft.com/microsoft-frontier-company-engineering/ai-assisted-development-agents-skills-copilot-cli/
[sp1]: https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174
[sp2]: https://techcommunity.microsoft.com/blog/onedriveblog/onedrive-just-got-a-major-upgrade-new-copilot-capabilities-simpler-sharing-and-s/4565995
[techdocs]: https://backstage.io/docs/features/techdocs/
[gitbook]: https://gitbook.com/docs/docs-as-code/git-sync
[html]: https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/
[simplex]: https://note.com/simplex_engineer/n/n83b3801a7ece
[aq]: https://techblog.asia-quest.jp/202605/excel-to-markdown-detailed-design-with-githubcopilot
[aq2]: https://techblog.asia-quest.jp/202605/sustainable-docs-office-to-markdown
[jcb1]: https://tech.jcblab.jp/entry/2025/12/05/090000
[jcb2]: https://tech.jcblab.jp/entry/2026/12/11/090000
[mamezou]: https://developer.mamezou-tech.com/blogs/2026/12/21/vllm_docling_excel_to_asciidoc/
[future]: https://future-architect.github.io/arch-guidelines/documents/forMarkdown/markdown_design_document.html
[every]: https://tech.every.tv/entry/2026/10/14/120000
[rakus]: https://tech-blog.rakus.co.jp/entry/20260903/sdd
[persol]: https://techtekt.persol-career.co.jp/entry/tech/261211_03
[mediba]: https://zenn.dev/mediba/articles/8ac621d40b67da
[arc42]: https://docs.arc42.org/section-8/
[madr]: https://adr.github.io/madr/
[madr-tpl]: https://raw.githubusercontent.com/adr/madr/main/template/adr-template.md
[nygard]: https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions
[kep]: https://raw.githubusercontent.com/kubernetes/enhancements/master/keps/NNNN-kep-template/kep.yaml
[openapi]: https://learn.openapis.org/best-practices.html
[asyncapi]: https://www.asyncapi.com/docs/concepts/asyncapi-document
[ros]: https://docs.ros.org/en/lyrical/ROS-Framework/interfaces/Working-with-interfaces/Interface-specifications.html
[zbus]: https://docs.zephyrproject.org/latest/services/zbus/index.html
[zephyr-req]: https://docs.zephyrproject.org/latest/safety/safety_requirements/safety_requirements.html
[score]: https://eclipse-score.github.io/docs-as-code/main/concepts/bidirectional_traceability.html
[oft-in]: https://raw.githubusercontent.com/itsallcode/openfasttrace/main/doc/user_guide/reference/input_format_support.md
[strictdoc]: https://raw.githubusercontent.com/strictdoc-project/strictdoc/main/docs/strictdoc_01_user_guide.sdoc
[md043]: https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md043.md
[mdlint]: https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/Rules.md
[remark]: https://raw.githubusercontent.com/JulianCataldo/remark-lint-frontmatter-schema/master/README.md
[textlint]: https://raw.githubusercontent.com/textlint-ja/textlint-rule-preset-ja-technical-writing/master/README.md
[prh]: https://raw.githubusercontent.com/textlint-rule/textlint-rule-prh/master/README.md
[vale]: https://vale.sh/docs/checks/substitution
[lychee]: https://raw.githubusercontent.com/lycheeverse/lychee-action/master/README.md
[mkdocs]: https://raw.githubusercontent.com/mkdocs/mkdocs/master/docs/user-guide/configuration.md
[mermaid]: https://mermaid.js.org/config/usage.html
[sn]: https://sphinx-needs.readthedocs.io/en/latest/configuration.html
[ce]: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
[oa-pe]: https://developers.openai.com/api/docs/guides/prompt-engineering
[google-pe]: https://ai.google.dev/gemini-api/docs/prompting-strategies
[chroma]: https://www.trychroma.com/research/context-rot
[ambig]: https://arxiv.org/abs/2604.21505
[guess]: https://arxiv.org/abs/2607.02294
[ask]: https://arxiv.org/abs/2603.26233
[contract]: https://arxiv.org/abs/2608.17177
[specfirst]: https://arxiv.org/abs/2609.23270
[denso]: https://www.jstage.jst.go.jp/article/pjsai/JSAI2025/0/JSAI2025_3Win561/_pdf/-char/en
[lulla]: https://arxiv.org/abs/2601.20404
[agentsmd]: https://arxiv.org/abs/2602.11988
[khatri]: https://arxiv.org/abs/2607.27250
[format]: https://arxiv.org/abs/2602.05447
[hill]: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84
[sdd-practice]: https://arxiv.org/abs/2608.25202
[decay]: https://arxiv.org/abs/2612.40537
[stale]: https://arxiv.org/abs/2610.30571
[adherence]: https://arxiv.org/abs/2605.10039
[bockeler]: https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
