# GitHub Spec Kit と Kiro が定めている文書構造の実物

確認日はすべて 2026-12-28。事実の種類は次の印で示す。
- 【公式見解】公式ドキュメント、公式ブログの説明
- 【参考実装】テンプレート、コマンド定義、公式リポジトリ内の実ファイル
- 【研究】第三者の論文・評価

どちらのツールの事実も「そのツールがそう定めている」ことを示すだけで、企業が採用していることは示さない。

観点の番号（1〜14）は依頼の調査観点の番号。最後の節に、観点ごとの両ツールの対照をまとめた。

## Q1. Spec Kit の版と、5つのテンプレートの見出し構成（観点 1, 2, 3, 6）

### Takeaway
最新版は v1.5.1（2026-12-15）。spec テンプレートは見出しに `*(mandatory)*` を付けて必須を示し、書き方の指示を HTML コメントで埋め込んでいる。main のテンプレートは 1.5.1 の実行結果と、コマンド名の置換前後の差を除いて同じ。

### Cited Findings

- 【公式見解】CHANGELOG の先頭は `## [1.5.1] - 2026-12-15`。main の pyproject は `1.5.2.dev0`。 — [spec-kit CHANGELOG.md](https://raw.githubusercontent.com/github/spec-kit/main/CHANGELOG.md)
- 【参考実装】main のテンプレートと、本リポジトリの 1.5.1 実行結果（`/home/user/document/spec-kit-study/sample/meter-gateway/.specify/templates/`）を diff した。spec と constitution は同一。plan、tasks、checklist の差は `__SPECKIT_COMMAND_PLAN__` などの置換前後と、tasks の `**Input**` のパス表記だけ。 — [templates/](https://github.com/github/spec-kit/tree/main/templates)

#### spec-template.md（原文の骨組み） — [spec-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md)

```markdown
# Feature Specification: [FEATURE NAME]
**Feature Branch**: `[###-feature-name]`
**Created**: [DATE]
**Status**: Draft
**Input**: User description: "$ARGUMENTS"
## User Scenarios & Testing *(mandatory)*
### User Story 1 - [Brief Title] (Priority: P1)
[Describe this user journey in plain language]
**Why this priority**: [...]
**Independent Test**: [...]
**Acceptance Scenarios**:
1. **Given** [initial state], **When** [action], **Then** [expected outcome]
---
### Edge Cases
- What happens when [boundary condition]?
- How does system handle [error scenario]?
## Requirements *(mandatory)*
### Functional Requirements
- **FR-001**: System MUST [specific capability, e.g., "allow users to create accounts"]
*Example of marking unclear requirements:*
- **FR-006**: System MUST authenticate users via [NEEDS CLARIFICATION: auth method not specified - email/password, SSO, OAuth?]
### Key Entities *(include if feature involves data)*
- **[Entity 1]**: [What it represents, key attributes without implementation]
## Success Criteria *(mandatory)*
### Measurable Outcomes
- **SC-001**: [Measurable metric, e.g., "Users can complete account creation in under 2 minutes"]
## Assumptions
- [Assumption about scope boundaries, e.g., "Mobile support is out of scope for v1"]
- [Dependency on existing system/service, e.g., "Requires access to the existing user profile API"]
```

コメントの指示（原文）:
- `IMPORTANT: User stories should be PRIORITIZED as user journeys ordered by importance. Each user story/journey must be INDEPENDENTLY TESTABLE`
- `ACTION REQUIRED: Define measurable success criteria. These must be technology-agnostic and measurable.`
- 対象外の専用の章はない。例では `Assumptions` の中に scope boundaries（`out of scope for v1`）を書く。

#### specify コマンドの指示 — [commands/specify.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md)
- 【参考実装】"**Mandatory sections**: Must be completed for every feature" / "**Optional sections**: Include only when relevant to the feature" / "When a section doesn't apply, remove it entirely (don't leave as \"N/A\")"
- 【参考実装】"preserving section order and headings."
- 【参考実装】"Focus on **WHAT** users need and **WHY**." / "Avoid HOW to implement (no tech stack, APIs, code structure)."
- 【参考実装】成功基準は "Measurable / Technology-agnostic / User-focused / Verifiable"。

#### plan-template.md — [plan-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/plan-template.md)

```markdown
# Implementation Plan: [FEATURE]
**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [spec.md](./spec.md)
## Summary
## Technical Context
**Language/Version**: [e.g., ... or NEEDS CLARIFICATION]
**Primary Dependencies**: / **Storage**: / **Testing**: / **Target Platform**: / **Project Type**:
**Performance Goals**: / **Constraints**: / **Scale/Scope**:
## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*
## Project Structure
### Documentation (this feature)
### Source Code (repository root)
**Structure Decision**: [...]
## Complexity Tracking
> **Fill ONLY if Constitution Check has violations that must be justified**
| Violation | Why Needed | Simpler Alternative Rejected Because |
```

#### tasks-template.md — [tasks-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/tasks-template.md)

```markdown
---
description: "Task list template for feature implementation"
---
# Tasks: [FEATURE NAME]
**Input**: [Design documents](./)
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/
**Tests**: ... Tests are OPTIONAL - only include them if explicitly requested in the feature specification.
**Organization**: Tasks are grouped by user story ...
## Format: `[ID] [P?] [Story] Description`
## Path Conventions
## Phase 1: Setup (Shared Infrastructure)
## Phase 2: Foundational (Blocking Prerequisites)
## Phase 3: User Story 1 - [Title] (Priority: P1) 🎯 MVP
**Goal**: / **Independent Test**:
### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️
### Implementation for User Story 1
**Checkpoint**: ...
## Phase N: Polish & Cross-Cutting Concerns
## Dependencies & Execution Order
## Parallel Example: User Story 1
## Implementation Strategy
## Notes
```

#### constitution-template.md — [constitution-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/constitution-template.md)

```markdown
# [PROJECT_NAME] Constitution
## Core Principles
### [PRINCIPLE_1_NAME]      <!-- Example: I. Library-First -->
[PRINCIPLE_1_DESCRIPTION]
(… PRINCIPLE_5 まで)
## [SECTION_2_NAME]         <!-- Example: Additional Constraints, Security Requirements, ... -->
## [SECTION_3_NAME]         <!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->
## Governance
**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]
```

#### checklist-template.md — [checklist-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/checklist-template.md)

```markdown
# [CHECKLIST TYPE] Checklist: [FEATURE NAME]
**Purpose**: / **Created**: / **Feature**: [Link to spec.md or relevant documentation]
**Review Ownership**: ... Mark an item `[x]` only when the reviewer determines the requirements-quality criterion is satisfied.
**Marker Semantics**: ... It does not mean implementation work is complete.
## [Category 1]
- [ ] CHK001 First checklist item with clear action
## Notes
```

### Inferences
- 必須の表示があるのは spec の3章（User Scenarios & Testing、Requirements、Success Criteria）。plan、tasks、constitution には同じ形の表示はない。
- 「決定理由」を書く場所は、`Why this priority`（spec）、research.md の Rationale（plan）、Complexity Tracking（plan）の3か所。独立した決定記録（ADR）のテンプレートは、コアのテンプレートには見当たらなかった。

### Gaps
- 公式が、各文書の行数や分量の上限を定めた記述は見つからなかった。

## Q2. Spec Kit の ID・印・記法・フォルダ採番（観点 4, 5, 8）

### Takeaway
ID は FR-、SC-、T、CHK の連番で、タスクは `- [ ] T012 [P] [US1] 説明＋ファイルパス` の形式を必須としている。要件（FR）からタスクへの対応は ID の明示を必須とせず、analyze がキーワードと ID から推定する。

### Cited Findings

| 対象 | 書式 | 出典 |
| --- | --- | --- |
| 機能要件 | `**FR-001**: System MUST ...` | spec-template |
| 成功基準 | `**SC-001**: ...` | spec-template |
| ユーザーストーリー | `### User Story 1 - [Brief Title] (Priority: P1)` | spec-template |
| 受け入れシナリオ | `1. **Given** [initial state], **When** [action], **Then** [expected outcome]` | spec-template |
| 未確定事項 | `[NEEDS CLARIFICATION: specific question]` | specify コマンド |
| タスク | `- [ ] [TaskID] [P?] [Story?] Description with file path` | tasks コマンド |
| チェック項目 | `CHK001`（ファイル内で通し番号、追記は続きから） | checklist コマンド |

- 【参考実装】タスクの形式（原文）。 — [commands/tasks.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/tasks.md)

```text
- ✅ CORRECT: `- [ ] T012 [P] [US1] Create User model in src/models/user.py`
- ❌ WRONG: `- [ ] Create User model` (missing ID and Story label)
- ❌ WRONG: `- [ ] T001 [US1] Create model` (missing file path)
```
  "Every task MUST strictly follow this format" / "[P] marker: Include ONLY if task is parallelizable (different files, no dependencies on incomplete tasks)" / "[Story] label: REQUIRED for user story phase tasks only"
- 【参考実装】NEEDS CLARIFICATION の条件と上限。"Only mark with [NEEDS CLARIFICATION: specific question] if: The choice significantly impacts feature scope or user experience / Multiple reasonable interpretations exist with different implications / No reasonable default exists" / "**LIMIT: Maximum 3 [NEEDS CLARIFICATION] markers total**"。それ以外は推測して埋め、"Document assumptions in Assumptions section"。 — [commands/specify.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md)
- 【参考実装】フォルダ名。"If `\"sequential\"` or absent: prefix is `NNN` (next available 3-digit number after scanning existing directories in `specs/`)" / "`\"timestamp\"`: prefix is `YYYYMMDD-HHMMSS`" / "Construct the directory name: `<prefix>-<short-name>` (e.g., `003-user-auth` or `20260319-143022-user-auth`)"。1回の specify で作る機能は1つ。対象フォルダは `.specify/feature.json` に保存し、"without relying on git branch name conventions"。 — [commands/specify.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md)
- 【参考実装】converge が追記するタスク。`- [ ] T042 <imperative description> per <source-ref> (<gap-type>)`。source-ref は `FR-003`, `SC-002`, `US1/AC2`, `plan: storage decision`, `Constitution II`、gap-type は `missing`, `partial`, `contradicts`, `unrequested`。 — [commands/converge.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/converge.md)
- 【参考実装】実例（1.5.1 の実行結果、AI が生成した日本語の文書）。
  - `- [X] T001 \`src/tcp_port.h\` に ... の宣言を追加する（単調増加のミリ秒。契約: contracts/modbus_client_api.md「抽象層への追加」）`
  - research.md の見出し `## D3. 無応答の判定（FR-010、FR-012、Edge Cases）`
  - チェック項目の末尾 `[Completeness, Spec §FR-011, Key Entities]`
  — パス: `/home/user/document/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/`

### Inferences
- 図の記法（Mermaid など）は、コアの5テンプレートに指定がない。ディレクトリ構成は ```` ```text ```` のツリーで書く。

### Gaps
- EARS を使う指定は、コアのテンプレートには見当たらなかった。

## Q3. plan が作る research.md、data-model.md、contracts/、quickstart.md（観点 1, 2, 12）

### Takeaway
plan コマンドが4種類の文書の中身を指示している。data-model.md はエンティティ、フィールド、関係、検証規則、状態遷移を書く。contracts/ は形式を固定せず、プロジェクトの種類に合う形式を選ばせる。

### Cited Findings
出典はいずれも [commands/plan.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/plan.md)【参考実装】。

- research.md: "Consolidate findings in `research.md` using format: Decision: [what was chosen] / Rationale: [why chosen] / Alternatives considered: [what else evaluated]"。NEEDS CLARIFICATION をすべて解決してから設計に進む。
- data-model.md: "Extract entities from feature spec → `data-model.md`: Entity name, fields, relationships / Validation rules from requirements / State transitions if applicable"
- contracts/: "**Define interface contracts** (if project has external interfaces) → `/contracts/`" / "Document the contract format appropriate for the project type" / "Examples: public APIs for libraries, command schemas for CLI tools, endpoints for web services, grammars for parsers, UI contracts for applications" / "Skip if project is purely internal"
- quickstart.md: "Document runnable validation scenarios that prove the feature works end-to-end" / "Use links or references to contracts and data model details instead of duplicating them" / "Do not include full implementation code ..."
- パスの書き方: "Use absolute paths for filesystem operations; use project-relative paths for references in documentation"
- 置き場所（plan テンプレートの原文）:

```text
specs/[###-feature]/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output
```

- 【参考実装】analyze は data-model.md を正として扱う。"Record each canonical `Entity.field`, its constraints, and its location in data-model.md"。制約のある各フィールドは、少なくとも1つの実装タスクが `data-model.md` + `Entity.field` を明記していないと Coverage の指摘になる。"Generic document/entity references, bare field names, and test-only references do not count" / タスクに書いた制約が data-model.md と食い違うと指摘する。 — [commands/analyze.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md)
- 【参考実装】実例の data-model.md は、見出し（`## 計測値 \`mb_measurements_t\``）＋表（`| フィールド | 型 | 単位 | 元のレジスタ |`）＋状態遷移のテキスト図。contracts/modbus_client_api.md は定数の表と C の関数宣言（コメント付き）。 — `/home/user/document/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/`

### Inferences
- data-model.md は `specs/NNN-.../` の下にでき、機能ごとの文書になる。機能をまたぐ共通データ構造の正本の置き場所は、コアのテンプレートとコマンドには定められていない（観点12。自社の「タスク間通信仕様書」に当たる文書の置き場所は、Spec Kit の標準にはない）。
- JSON Schema などの機械検証できるスキーマ形式は指定されていない。

### Gaps
- 共通データ構造の正本をコードと文書のどちらに置くかを述べた公式の記述は、確認できなかった。

## Q4. constitution と Constitution Check（観点 4, 9, 12, 14）

### Takeaway
機能横断の決まりは `.specify/memory/constitution.md` の1ファイルに置き、各コマンドが実行時に読み込む。版は意味的バージョニングで、改訂時に Sync Impact Report を作る。plan の Constitution Check と analyze が違反を検査する。

### Cited Findings
- 【参考実装】版の規則。"`CONSTITUTION_VERSION` must increment according to semantic versioning rules: MAJOR: Backward incompatible governance/principle removals or redefinitions. MINOR: New principle/section added or materially expanded guidance. PATCH: Clarifications, wording, typo fixes"。日付は "Dates ISO format YYYY-MM-DD."。 — [commands/constitution.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/constitution.md)
- 【参考実装】曖昧語の扱い。"Principles are declarative, testable, and free of vague language (\"should\" → replace with MUST/SHOULD rationale where appropriate)." 原則は "succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious"。 — 同上
- 【参考実装】Sync Impact Report はファイル先頭の HTML コメント（Version change、Modified principles、Added/Removed sections、Follow-up TODOs）。"This report is temporary scratch material for human review of the amendment, not governance content; it is expected to be removed before the amended constitution file is committed." — 同上（1.5.1 の実例にはコメントが残っている: `.specify/memory/constitution.md`）
- 【参考実装】参照のしかた。"Dependent templates and commands read the constitution at runtime and are not modified here." specify、plan、clarify、checklist、implement が "IF EXISTS: Load `/memory/constitution.md`"。機能ごとの文書にリンクを書くのではなく、コマンドが読み込む。 — 同上、[commands/implement.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/implement.md)
- 【参考実装】plan の `## Constitution Check` は "*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*"。"ERROR if violations unjustified"。正当化は Complexity Tracking の表に書く。 — [commands/plan.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/plan.md)
- 【参考実装】analyze では "Constitution conflicts are automatically CRITICAL and require adjustment of the spec, plan, or tasks"。 — [commands/analyze.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md)
- 【公式見解】AI 向け指示ファイルとの分担。agent-context 拡張の README: "Spec Kit itself never touches your agent context file. This extension is the only thing that does, and it's opt-in"。管理する区画は `<!-- SPECKIT START -->` / `<!-- SPECKIT END -->`。 — [extensions/agent-context/README.md](https://raw.githubusercontent.com/github/spec-kit/main/extensions/agent-context/README.md)
- 【公式見解】"Run `/speckit-constitution` with principles that are already true for the repository or that the team has explicitly agreed to adopt" / "Use the repository's README, architecture decisions, contribution guide, and CI configuration as evidence. Do not invent standards merely to fill the constitution template. ... unrealistic rules create noise instead of useful constraints." — [Adopting Spec Kit in an existing project](https://github.github.io/spec-kit/how-to/existing-projects.html)

### Inferences
- 観点14（テスト方針、品質指標、開発手法）は、constitution の SECTION_2/3（`Development Workflow, Review Process, Quality Gates`）と plan の `Testing` に書く構造。コンパイラの設定などを「文書で書くか、CI で強制するか」の線引きを定めた公式の記述は、確認できなかった。

### Gaps
- constitution と AGENTS.md に何を書き分けるかの公式の指針は、確認できなかった。

## Q5. clarify、checklist、analyze が検査するもの（観点 7, 10）

### Takeaway
3つとも LLM に指示する自然言語の検査で、lint やスキーマ検証のような決定論的な構造検査ではない。clarify は曖昧さと抜け、checklist は要件の書き方の品質、analyze は文書間の重複・矛盾・未対応を見る。

### Cited Findings
- 【参考実装】clarify: "Detect and reduce ambiguity or missing decision points in the active feature specification"。分類は Functional Scope & Behavior（"Explicit out-of-scope declarations" を含む）、Domain & Data Model、Interaction & UX Flow、Non-Functional、Integration、Edge Cases、Constraints & Tradeoffs、**Terminology & Consistency（"Canonical glossary terms" "Avoided synonyms / deprecated terms"）**、Completion Signals、Misc（"Ambiguous adjectives (\"robust\", \"intuitive\") lacking quantification"）。質問は最大5つ。回答は spec に `## Clarifications` → `### Session YYYY-MM-DD` → `- Q: <question> → A: <final answer>` で記録し、"replace that statement instead of duplicating"。 — [commands/clarify.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md)
- 【参考実装】checklist: "Checklists are **UNIT TESTS FOR REQUIREMENTS WRITING**"。例 "Is 'prominent display' quantified with specific sizing/positioning?"。"MINIMUM: ≥80% of items MUST include at least one traceability reference"（`[Spec §X.Y]`、`[Gap]`、`[Ambiguity]`、`[Conflict]`、`[Assumption]`）。 — [commands/checklist.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/checklist.md)
- 【参考実装】analyze: 読み取り専用。検出は Duplication、Ambiguity（"Flag vague adjectives (fast, scalable, secure, intuitive, robust) lacking measurable criteria" / "unresolved placeholders (TODO, TKTK, ???)"）、Underspecification、Constitution Alignment、Coverage Gaps（"Requirements with zero associated tasks" / "Tasks with no mapped requirement/story"）、Inconsistency（"Terminology drift (same concept named differently across files)"）。出力は指摘の表と Coverage Summary Table（`| Requirement Key | Has Task? | Task IDs | Notes |`）、重大度 CRITICAL/HIGH/MEDIUM/LOW、指摘は最大50件。対応付けは "inference by keyword / explicit reference patterns like IDs or key phrases"。 — [commands/analyze.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md)
- 【参考実装】specify は `checklists/requirements.md` を自動で作る。項目例 "No [NEEDS CLARIFICATION] markers remain" / "Requirements are testable and unambiguous" / "Scope is clearly bounded"。 — [commands/specify.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md)
- 【公式見解】"The clarify, checklist, and analyze commands are quality gates you add for anything with meaningful ambiguity."（必須は specify → plan の順だけ） — [Agentic SDD reference](https://github.github.io/spec-kit/reference/agentic-sdd.html)
- 【参考実装】1.5.1 には、preset が見出しを指定して節を置き換える処理があり、見出しが1つに特定できないとエラーにする（`.specify/scripts/bash/markdown_sections.py`）。生成された仕様の検査ではない。

### Inferences
- 「構造を CI で機械的に検査する仕組み」は、コアにはない。タスクの形式の確認も、tasks コマンドが AI 自身に確認させる（"Format validation: Confirm ALL tasks follow the checklist format"）。

### Gaps
- 仕様の Markdown を CI で lint する公式の手順は確認できなかった。

## Q6. Kiro の spec の3ファイル（観点 1, 2, 3, 4, 5, 8）

### Takeaway
`.kiro/specs/<name>/` に requirements.md（不具合は bugfix.md）、design.md、tasks.md を置く。公式ドキュメントは章立ての固定テンプレートを公開していない。番号と参照の実物は、Kiro の公式リポジトリの spec で確認できる（`Requirement 1` → 受け入れ基準 `1.1` → `_Requirements: 1.1_` / `**Validates: Requirements 1.1**`）。

### Cited Findings
- 【公式見解】"Every spec generates three key files": requirements.md（or bugfix.md）"Captures user stories, acceptance criteria, or bug analysis in structured notation"、design.md "Documents technical architecture, sequence diagrams, and implementation considerations"、tasks.md "Provides a detailed implementation plan with discrete, trackable tasks"。最終更新 2026-12-15。 — [Specs](https://kiro.dev/docs/specs.md)
- 【公式見解】公式ドキュメントの EARS の例（原文）。最終更新 2026-11-15。 — [Requirements-First Workflow](https://kiro.dev/docs/specs/feature-specs/requirements-first.md)

```markdown
## User Authentication
### User Registration
WHEN a user submits valid registration data
THE SYSTEM SHALL create a new user account

WHEN a user submits an email that already exists
THE SYSTEM SHALL display "Email already registered" error
```
  EARS を使う理由（原文）: "Unambiguous and testable / Easy to translate into test cases / Traceable through implementation / Clear for both technical and non-technical stakeholders"
- 【公式見解】design.md の内容: "System architecture and components / Sequence diagrams showing interactions / Data models and interfaces / Technology stack recommendations / Error handling approach / Testing strategy"。tasks.md: "Discrete, trackable tasks / Clear descriptions and expected outcomes / Dependencies between tasks / Optional vs required tasks"。 — 同上
- 【公式見解】任意のサブタスクは `*`。"A task with sub-tasks completes only when its required sub-tasks are complete. Optional sub-tasks, marked with `*`, don't count." タスクの依存関係を解析し、独立したタスクを "waves" で並列実行する。 — [Specs](https://kiro.dev/docs/specs.md)
- 【公式見解】Requirements-First と Design-First。順序が違い、Design-First は design.md から要件を導く。詳細度は High Level Design と Low Level Design。"No, you must choose a workflow when creating the spec."（後から切り替えられない）。最終更新 2026-08-04 と 2026-09-25。 — [Design-First](https://kiro.dev/docs/specs/feature-specs/tech-design-first.md)、[Best practices](https://kiro.dev/docs/specs/best-practices.md)
- 【公式見解】Bugfix Spec は bugfix.md に3区分を書く（原文）。最終更新 2026-08-04。 — [Bugfix Specs](https://kiro.dev/docs/specs/bugfix-specs.md)

```markdown
**Current Behavior (Defect)**
- WHEN [condition] THEN the system [incorrect behavior]
**Expected Behavior (Correct)**
- WHEN [condition] THEN the system SHALL [correct behavior]
**Unchanged Behavior (Regression Prevention)**
- WHEN [condition] THEN the system SHALL CONTINUE TO [existing behavior]
```
- 【公式見解】Quick Spec は3ファイルを承認なしで一度に生成する。"requirements.md - user stories and acceptance criteria in EARS notation" — [Quick Spec](https://kiro.dev/docs/specs/quick-spec.md)

#### 実物: kirodotdev/Kiro の `.kiro/specs/github-issue-automation/`
【参考実装】Kiro 公式リポジトリ（コミット efac9e3、2026-11-05。浅い clone のため spec の作成日は不明）。 — [requirements.md](https://github.com/kirodotdev/Kiro/blob/main/.kiro/specs/github-issue-automation/requirements.md)、[design.md](https://github.com/kirodotdev/Kiro/blob/main/.kiro/specs/github-issue-automation/design.md)、[tasks.md](https://github.com/kirodotdev/Kiro/blob/main/.kiro/specs/github-issue-automation/tasks.md)。分量は 116行、645行、327行。

requirements.md:

```markdown
# Requirements Document
## Introduction
This specification defines an automated GitHub issue management system ...
## Glossary
- **Issue_Manager**: The automated system that processes GitHub issues (implemented in TypeScript)
- **Duplicate_Closer**: The component that closes duplicate issues after a waiting period
## Requirements
### Requirement 1: Automatic Label Assignment
**User Story:** As a repository maintainer, I want issues to be automatically labeled when created, so that I can ...
#### Acceptance Criteria
1. WHEN a new issue is created, THE Issue_Manager SHALL analyze the issue title and body using Bedrock_Classifier
6. WHEN label assignment fails, THE Issue_Manager SHALL log the error and continue without blocking issue creation
```
- Requirement 1〜8。受け入れ基準は30行すべて `WHEN ... THE <用語> SHALL ...`（IF/WHILE/WHERE で始まる基準はない）。主語は Glossary で定義した語。

design.md の見出し:

```markdown
# Design Document: GitHub Issue Automation
## Overview
## Architecture            （### High-Level Architecture に mermaid 図、### Component Architecture）
## Components and Interfaces  （### 1. Issue Triage Workflow … **File:** `scripts/classify_issue.ts`、**Interface:** に TypeScript の関数定義）
## Data Models             （### ClassificationResult … TypeScript の interface）
## Correctness Properties  （### Property 1〜22）
## Error Handling
## Testing Strategy        （Unit / Property-Based / Integration / CI/CD / Manual Testing Checklist）
```

```markdown
### Property 1: Bedrock API Invocation
*For any* new issue, when the Issue_Manager processes it, the Bedrock_Classifier should be called with ...
**Validates: Requirements 1.1, 5.5**
```

tasks.md:

```markdown
# Implementation Plan: GitHub Issue Automation
## Overview
## Tasks
- [x] 1. Set up project structure and dependencies
  - Create `scripts/` directory for TypeScript modules
  - _Requirements: 5.1, 5.2_

- [ ] 2. Implement core data models
  - [x] 2.1 Create data models module (`data_models.ts`)
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_
  - [ ]* 2.2 Write unit tests for data models
  - [ ]* 3.4 Write property test for Bedrock API invocation
    - **Property 1: Bedrock API Invocation**
    - **Validates: Requirements 1.1, 5.5**
- [ ] 5. Checkpoint - Core classification working
  - Ensure all tests pass, ask the user if questions arise.
## Notes
- Tasks marked with `*` are optional and can be skipped for faster MVP
- Each task references specific requirements for traceability
```

### Inferences
- Kiro の参照は「要件番号.基準番号」（1.1）で、design と tasks の両方から要件へ戻れる。Spec Kit は FR-001 の形で、tasks はユーザーストーリー（US1）単位の印が必須、FR の明記は必須ではない。
- この実物には、版、日付、状態、対象外、未確定事項の章がない。

### Gaps
- 公式ドキュメントには、`_Requirements:` の書式や番号の振り方の規定は見つからなかった。上の書式は公式リポジトリの1例から確認した。
- `https://kiro.dev/docs/specs/concepts` は 2026-12-28 も curl で 404。現在の入口は https://kiro.dev/docs/specs.md （`/docs/specs`）。全ページの一覧は https://kiro.dev/llms.txt 。各ページは `.md` を付けると Markdown で取得できる。

## Q7. Kiro の steering（観点 2, 7, 12, 14）

### Takeaway
steering は `.kiro/steering/` の Markdown で、frontmatter の `inclusion` で always / fileMatch / manual / auto を指定する。機能横断の決まりは、1ファイル1分野に分け、読み込むタイミングをファイルごとに決める構造。

### Cited Findings
出典は [Steering](https://kiro.dev/docs/steering.md)（最終更新 2026-12-21）【公式見解】。

- 範囲: workspace（`.kiro/steering/`）と global（`~/.kiro/steering/`）。"In case of conflicting instructions between global and workspace steering, Kiro will prioritize the workspace steering instructions."
- 基本の3ファイル: `product.md`（"product's purpose, target users, key features, and business objectives"）、`tech.md`（"frameworks, libraries, development tools, and technical constraints"）、`structure.md`（"file organization, naming conventions, import patterns, and architectural decisions"）。"These foundation files are included in every interaction by default"
- frontmatter（原文）。"The inclusion configuration must be the first content in the file"

```yaml
---
inclusion: always
---
```
```yaml
---
inclusion: fileMatch
fileMatchPattern: "components/**/*.tsx"
---
```
```yaml
---
inclusion: manual
---
```
```yaml
---
inclusion: auto
name: api-design
description: REST API design patterns and conventions. Use when creating or modifying API endpoints.
---
```
  - `fileMatchPattern` は配列も可。manual はチャットで `#ファイル名` か `/` で呼ぶ。auto は `name` と `description` が必須で、依頼が description に合うと読み込む。
- 分量: "Always-included files use context in every interaction, so keep them short." IDE と VS Code 版は、常時読み込みの1ファイルが 40,000 文字超、または合計 100,000 文字超で警告する。
- ファイル参照: `#[[file:<relative_file_name>]]`、行指定 `#[[file:docs/api-guidelines.md:12-28]]`、`#[[folder:config]]`（行指定とフォルダは IDE と CLI V3）。例 `#[[file:api/openapi.yaml]]`。解決できないと "leaves a visible unresolved-reference marker"。
- 公式が挙げる内容の例: `api-standards.md`、`testing-standards.md`（"unit test patterns ... coverage expectations"）、`code-conventions.md`、`security-policies.md`、`deployment-workflow.md`（"build procedures ... CI/CD pipeline details"）
- 書き方: "**Keep Files Focused** - One domain per file" / "**Use Clear Names**" / "**Include Context** - Explain why decisions were made, not just what the standards are." / "**Provide Examples**" / "Treat steering changes like code changes - require reviews"
- AGENTS.md: "AGENTS.md files do not support inclusion modes and are always included." ルート、global の steering の場所、サブディレクトリの AGENTS.md を自動で読む。
- カスタムエージェントには steering は自動で含まれず、`"resources": ["file://.kiro/steering/**/*.md"]` を書く。
- CLI の V1/V2 は `always` のみ自動で読み込む。

### Inferences
- 観点12の「常時読み込み／対象パス指定／必要時の参照」が、1つの frontmatter の値として揃っている。
- コードやスキーマ（openapi.yaml）を正本にして、steering から `#[[file:]]` で参照する書き方を公式が例示している。

### Gaps
- steering に見出し構成のテンプレートを定めた記述は見つからなかった。

## Q8. Kiro の hooks と、要件の検査（観点 8, 10, 11, 14）

### Takeaway
hooks は、ファイル保存やタスク完了などのイベントでコマンドかプロンプトを実行する仕組みで、lint の実行やテスト・文書の生成を公式が用途に挙げる。要件の論理検査は Analyze Requirements、要件と実装の一致は property-based testing で行う。

### Cited Findings
- 【公式見解】hooks の用途: "**Enforce standards** - run linters, formatters, or type checks automatically after agent file changes" / "**Gate dangerous operations**" / "**Generate companion files** - auto-create tests, docs, or translations when new source files appear" / "**Validate before commit**"。定義は `.kiro/hooks/<id>.json`。最終更新 2026-11-15。 — [Hooks](https://kiro.dev/docs/hooks.md)

```json
{ "version": "v1",
  "hooks": [{ "name": "Lint on save", "trigger": "PostFileSave",
    "matcher": "\\.(ts|tsx)$",
    "action": { "type": "command", "command": "npx eslint --fix" } }] }
```
- 【公式見解】spec のタスクの前後で実行するトリガーがあり、後処理の用途に "Run linting or formatting on changed files" "Generate documentation for completed work" を挙げる。 — [Hook types](https://kiro.dev/docs/hooks/types.md)
- 【公式見解・古い】2025-07-14 の発表記事: "When you modify API endpoints, hooks refresh README files."。用途としての文書生成は現行の Hooks ページにも残る。 — [Introducing Kiro](https://kiro.dev/blog/introducing-kiro.md)
- 【公式見解】Analyze Requirements（最終更新 2026-11-17）は "Logical inconsistencies / Ambiguities - language like \"large files\" or \"fast response times\" / Conflicting constraints / Unstated assumptions - references to undefined concepts / Missing edge cases" を検出し、質問と修正案を出して requirements.md を更新する。IDE と CLI のみ。 — [Analyze Requirements](https://kiro.dev/docs/specs/analyze-requirements.md)
- 【公式見解】"Kiro extracts properties from your EARS-formatted requirements ... then generates hundreds or thousands of random test cases"。限界として "It provides evidence of correctness, not a proof." "Not every requirement maps cleanly to a property."。IDE のみ。最終更新 2026-08-04。 — [Correctness](https://kiro.dev/docs/specs/correctness.md)
- 【公式見解】validation サブエージェント（2026-12-17 発表、順次提供）は、依頼を "claims"（要件ごと）に分けて証拠つきで確認する。Spec のエージェントでは使わない（"The Plan, Spec, Quick Spec, and Bug Fix agents do not use it."）。 — [ブログ](https://kiro.dev/blog/validation-agent.md)、[Built-in agents](https://kiro.dev/docs/custom-agents/built-in.md)

### Inferences
- requirements.md / design.md / tasks.md の見出しや ID の形式を検査する lint やスキーマは、公式ドキュメントに見当たらなかった。

### Gaps
- spec の形式を CI で検査する公式手順は確認できなかった。

## Q9. 版・変更の扱いと、文書の分量・分割・命名（観点 2, 9, 12）

### Takeaway
版番号を持つのは Spec Kit の constitution だけで、機能の文書は Git で管理する。完了後に仕様をどう残すかは、Spec Kit は4つのモデルから選ばせ、Kiro は requirements.md を直して設計とタスクを同期させる。どちらも「機能ごとに分ける」ことを勧める。

### Cited Findings
- 【公式見解】Spec Kit: "Spec Kit intentionally leaves teams in control of what happens to spec.md, plan.md, and tasks.md after a feature is delivered." モデルは4つ（Flow-Back、Flow-Forward、Living Spec、Constitution-Only）。Flow-Back の危険は "silent divergence"、Flow-Forward は "completed artifacts are treated as immutable"、Living Spec は "maintain spec.md as the contract, updating it first"。Constitution-Only は完了後に機能の文書を退役させる。"Spec Kit's own repository illustrates this choice: it tracks .specify/memory/constitution.md, while specs/ is gitignored"。"All four retain the constitution as the project's overarching specification" — [How to persist specifications after delivery](https://github.github.io/spec-kit/how-to/persisting-specs.html)
- 【公式見解】"Core has no dedicated command that automatically reconciles differences among spec.md, plan.md, and tasks.md." — [How to evolve specifications](https://github.github.io/spec-kit/how-to/evolving-specs.html)
- 【公式見解】Spec Kit: "Start with a feature or modernization slice that can be reviewed independently. Do not make \"document the entire existing system\" your first feature" / "The new spec.md defines the change you intend to make, not a retroactive specification of every existing behavior." — [existing-projects](https://github.github.io/spec-kit/how-to/existing-projects.html)
- 【公式見解】Spec Kit の設計思想: "**IMPORTANT**: This implementation plan should remain high-level and readable. Any code samples, detailed algorithms, or extensive technical specifications must be placed in the appropriate `implementation-details/` file" — [spec-driven.md](https://raw.githubusercontent.com/github/spec-kit/main/spec-driven.md)。ただし現行の plan テンプレートに `implementation-details/` はなく、この文書の "Phase -1: Pre-Implementation Gates" も現行テンプレートにない（文書とテンプレートの不一致）。
- 【公式見解】Kiro: "We recommend creating multiple specs for different features for your project rather than attempting to just have a single one for your entire codebase."（例 `.kiro/specs/user-authentication/`、`product-catalog/`） / チームをまたぐ共有は central specs repository と Git submodules。更新は requirements.md を直し、設計を更新させ、tasks.md の **Sync Files**。 — [Best practices](https://kiro.dev/docs/specs/best-practices.md)
- 【公式見解】Kiro でのチャットからの参照: `#spec:user-authentication implement task 2.3`（3ファイルを読み込む）。 — 同上

### Inferences
- 文書ID、版、責任者を持つ frontmatter は、どちらの spec にもない（Spec Kit の spec にあるのは Feature Branch、Created、Status、Input）。関連文書の明示は、plan の `**Spec**: [spec.md](./spec.md)` と tasks の `**Prerequisites**` 程度。

### Gaps
- 1ファイルの推奨行数を数値で定めた記述は、spec については両ツールとも見つからなかった（数値があるのは Kiro の常時読み込み steering の警告値だけ）。

## Q10. 人の閲覧との両立、批判と限界、反証（観点 13、反証）

### Takeaway
生成される Markdown が多く冗長でレビューが重いという批判があり、仕様の成果物が欠陥を減らすという主張を支持しない研究もある。ただしその研究は Spec Kit や Kiro の出力そのものを測っていない。

### Cited Findings
- 【研究・古い（2025-10-15）】Böckeler（Thoughtworks）: "spec-kit created a LOT of markdown files for me to review. They were repetitive, both with each other, and with the code that already existed. ... very verbose and tedious to review. In Kiro it was a little easier, as you only get 3 files" / "To be honest, I'd rather review code than all these markdown files." / Kiro に小さな不具合を直させると "4 \"user stories\" with a total of 16 acceptance criteria"。 — [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)。当時の版の評価。その後 Kiro に Bugfix Spec と Quick Spec が追加されているが、文書の量の問題が解消したかは確認していない。
- 【研究（2026-08-25）】"participants described ... reported more reliable agent behavior alongside greater planning and review costs" / "implementation detail may help agents while making specs prone to decay" / "Practitioners agreed that specs should capture intent, but many also included implementation details"（Reddit の分析、21人のインタビュー、266リポジトリ） — [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202)
- 【研究（ESEM 2026）】119リポジトリの 88,052 件のPRで "None of the five hypotheses are supported." "Specification artifacts proxy for task complexity, not quality improvement." **限界**: 測った「仕様」の 97.5% は Issue やチケットの参照で、"no repository in the sample commits such output"（SDD ツールの出力は未検証）。 — [Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84)（著者 Brenn Hill、独立研究者）
- 【公式見解】人のレビューの支援: Kiro IDE は各段階の文書に Review ボタンがあり、Markdown Review で "comment on exact passages and send your comments to Kiro at once"。CLI は `Ctrl+X` で行コメント。Web は `.md` をダウンロードできる。 — [Specs](https://kiro.dev/docs/specs.md)
- 【公式見解】"The design document opens in preview mode by default for better readability." — [Design-First](https://kiro.dev/docs/specs/feature-specs/tech-design-first.md)
- 【参考実装】Spec Kit の spec は非技術者向けに書く指示（"Written for business stakeholders, not developers."）。 — [commands/specify.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/specify.md)

### Inferences
- 「構造化すれば AI の結果がよくなる」は、この2ツールについては公式の主張であり、独立した定量データでは確かめられていない。資料では断定しないのがよい。

### Gaps
- Spec Kit や Kiro の文書構造を、構造化なしと比べて効果を測った独立研究は見つからなかった。

## まとめ: 観点ごとの対照、DS-930 の4原則との対応、追加の観点

### Takeaway
両ツールの共通点は、機能ごとのフォルダ、要件・設計・タスクの3層、番号による参照、機能横断の決まりの分離。違いは、要件の記法（Given/When/Then と EARS）、必須章を固定するテンプレートの公開の有無、横断の決まりの読み込み方。

### Cited Findings
この表は上の各節の事実を並べ直したもの（出典は各節）。 — [spec-kit templates](https://github.com/github/spec-kit/tree/main/templates)、[Kiro docs](https://kiro.dev/llms.txt)

| 観点 | Spec Kit 1.5.1 | Kiro |
| --- | --- | --- |
| 1 文書の種類 | constitution / spec / plan（research, data-model, contracts, quickstart） / tasks / checklist | steering / requirements か bugfix / design / tasks |
| 2 ファイル構成 | `specs/NNN-short-name/` | `.kiro/specs/<name>/` |
| 3 見出し | 公開テンプレート。spec の3章が mandatory | 固定テンプレートは公開されていない。内容の一覧と実例 |
| 4 ID | FR-001, SC-001, US1, P1, T001, CHK001 | Requirement 1、基準 1.1、タスク 1 / 2.1、Property 1 |
| 5 記法 | Given/When/Then、MUST、表 | EARS（WHEN … THE SYSTEM SHALL …）、Mermaid、コードの型定義 |
| 6 文脈 | Why this priority、Assumptions、Edge Cases、research の Decision/Rationale/Alternatives、NEEDS CLARIFICATION | Introduction、User Story の so that、Bugfix の Unchanged Behavior |
| 7 用語 | clarify / analyze が用語の揺れを検査 | 実例の Glossary、Analyze Requirements |
| 8 追跡 | [US1]、ファイルパス、analyze の Coverage 表 | `_Requirements: 1.1_`、`**Validates: Requirements 1.1**` |
| 9 版 | constitution のみ Version / Ratified / Last Amended | spec、steering に版の項目なし（確認できた範囲） |
| 10 機械検査 | LLM による clarify / checklist / analyze | LLM の Analyze Requirements、PBT、hooks で lint |
| 12 横断 | constitution 1ファイル。コマンドが読み込む | steering 複数ファイル。inclusion で指定、`#[[file:]]` |
| 13 人の閲覧 | 素の Markdown | Markdown Review、プレビュー |
| 14 開発プロセス | constitution の原則、plan の Testing | testing-standards.md などの steering、design の Testing Strategy、hooks |

### Inferences
DS-930 の4原則との対応（本調査の整理。両ツールの公式は DS-930 に触れていない。DS-930 の原文は本調査の範囲外で未確認）。

| 原則 | Spec Kit の例 | Kiro の例 |
| --- | --- | --- |
| 構造化 | 見出しを固定したテンプレート | 3ファイルの分割、Requirement ごとの節 |
| 文脈の明示 | Assumptions、NEEDS CLARIFICATION、Rationale | steering の "Include Context"、Introduction |
| トレーサビリティ | FR/SC/US/T の ID、source-ref | `_Requirements:_`、Validates |
| 機械可読性 | チェックボックス形式の固定、`.specify/feature.json` | YAML frontmatter、JSON の hooks、EARS からの性質抽出 |

追加の観点（依頼の一覧にないもの）:
- **推測させないための指示と、質問数の上限**: Spec Kit は NEEDS CLARIFICATION を3件まで、残りは Assumptions に書く。
- **常時読み込みの分量の上限**: Kiro の 40,000 / 100,000 文字の警告。
- **「該当しない章は消す」**: "don't leave as \"N/A\""（Spec Kit）。
- **用語を定義して主語に使う**: Kiro の実例は Glossary の語（`Issue_Manager` など）を EARS の主語にしている。
- **実装タスクにファイルパスと正本の項目名を書く**: `data-model.md` + `Entity.field`（Spec Kit の analyze）。組み込みの構造体やレジスタの定義に応用できる形（これは推論）。
- **正本は1つにして、重複させず参照する**: quickstart の "instead of duplicating them"、clarify の "replace that statement instead of duplicating"。

### Gaps
- DS-930 の原文との照合は行っていない（担当外）。
- どちらの文書構造も、企業が採用して効果を公表した事例は、本調査では集めていない（担当外）。
