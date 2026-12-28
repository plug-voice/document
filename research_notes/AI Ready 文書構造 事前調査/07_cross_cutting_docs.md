# 機能横断の文書：置き場所、参照、AI への読ませ方、正本

- 調査日・確認日：2026-12-28。以下で公表日が「不明」のものは、この日に取得して確認した。
- 区別の表記：【公式見解】=開発元・標準団体・企業が自社の公式文書で述べた推奨や仕様。【採用事例】=組織が自社で実際に行っていると述べたもの。【参考実装】=テンプレート、サンプル、コード例。【研究】=論文。【ベンダーの主張】=製品を持つ企業のブログ。
- 引用は原語のまま。テンプレートは原文から抜き出した。

## 1. 仕様駆動開発のツール：置き場所、機能ごとの文書からの参照、読み込むとき

### Takeaway
調べた範囲で、ツールは機能横断の決まりを機能フォルダの外の共通の場所（Spec Kit の `.specify/memory/constitution.md`、Kiro の `.kiro/steering/`、OpenSpec の `config.yaml`、AI-DLC の `memory/` と `knowledge/`、BMAD の `AGENTS.md`）に置く。参照は、機能の文書にリンクを書くより「コマンドやツールが共通ファイルを読み込む」方式が中心である。共通のデータ構造を置く専用の文書を定めたツールは、確認できなかった。

### Cited Findings

#### GitHub Spec Kit
- 【参考実装】constitution のテンプレートの見出し（原文）。末尾に版と日付の行がある。 — [constitution-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/constitution-template.md)（公表日不明、main を確認）

```markdown
# [PROJECT_NAME] Constitution
## Core Principles
### [PRINCIPLE_1_NAME]
…（PRINCIPLE_5 まで。例: "III. Test-First (NON-NEGOTIABLE)"）
## [SECTION_2_NAME]
<!-- Example: Additional Constraints, Security Requirements, Performance Standards, etc. -->
## [SECTION_3_NAME]
<!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->
## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->
**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]
```

- 【参考実装】constitution の置き場所は `.specify/memory/constitution.md`。版はセマンティックバージョニングで上げる（"`CONSTITUTION_VERSION` must increment according to semantic versioning rules"）。依存するコマンドは実行時に読む（"Dependent templates and commands read the constitution at runtime and are not modified here."）。 — [commands/constitution.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/constitution.md)
- 【参考実装】plan コマンドは "**Load context**: Read FEATURE_SPEC and `/memory/constitution.md`." と指示する。 — [commands/plan.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/plan.md)
- 【参考実装】plan テンプレートには機能横断の決まりとの照合欄がある："## Constitution Check / *GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.* / [Gates determined based on constitution file]"。冒頭の参照は "**Spec**: [spec.md](./spec.md)" で、constitution への相対リンクは書かれていない。 — [plan-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/plan-template.md)
- 【公式見解】"All four retain the constitution as the project's overarching specification: the principles, constraints, and quality expectations that govern every feature." 完了後の機能の文書の扱いは4つ（Flow-Back Spec、Living Spec、Constitution-Only など）で、"None is the default, and none is required by Spec Kit." 長く残る知識は design documents にも置かれうる（"Constitution-only does not mean that the constitution is the project's only lasting documentation."）。 — [Persisting Specifications](https://github.github.io/spec-kit/how-to/persisting-specs.html)（公表日不明）
- 【公式見解】既存プロジェクトでは、constitution には "principles that are already true for the repository or that the team has explicitly agreed to adopt" を書く。"Use the repository's README, architecture decisions, contribution guide, and CI configuration as evidence. Do not invent standards merely to fill the constitution template. The constitution governs later planning and analysis, so unrealistic rules create noise instead of useful constraints." — [Adopting Spec Kit in an Existing Project](https://github.github.io/spec-kit/how-to/existing-projects.html)

#### Kiro
- 【公式見解】"Steering gives Kiro persistent knowledge about your project through markdown files." 置き場所は `.kiro/steering/`（ワークスペース）と `~/.kiro/steering/`（全体）。基本の3ファイルは `product.md`、`tech.md`、`structure.md`（"Outlines file organization, naming conventions, import patterns, and architectural decisions."）で、"These foundation files are included in every interaction by default"。 — [Kiro Docs: Steering](https://kiro.dev/docs/steering/)（Page updated: 2026-12-21）
- 【公式見解】読み込み方は4つ。frontmatter はファイルの先頭に置く。 — 同上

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

- 【公式見解】常時読み込みは短くする："Always-included files use context in every interaction, so keep them short." 1ファイル40,000文字超、合計100,000文字超で警告を出す。 — 同上
- 【公式見解】他のファイルは `#[[file:<relative_file_name>]]` で参照する。例："API specs on any surface: #[[file:api/openapi.yaml]]" "Selected rules: #[[file:docs/api-guidelines.md:12-28]]"。行範囲の指定は IDE と CLI V3 のみ。 — 同上
- 【公式見解】書き方："One domain per file"、"Include Context - Explain why decisions were made, not just what the standards are."、ファイル名の例 `api-rest-conventions.md`、`testing-unit-patterns.md`。AGENTS.md は inclusion モードに対応せず常時読み込まれる。 — 同上
- 【公式見解】機能ごとの design.md は "documents technical architecture, sequence diagrams, and implementation considerations"。design フェーズの生成物に "Data models and interfaces" がある。 — [Feature Specs](https://kiro.dev/docs/specs/feature-specs/)、[Requirements-First](https://kiro.dev/docs/specs/feature-specs/requirements-first/)

#### OpenSpec
- 【公式見解】`openspec/specs/` が "**Specs** are the source of truth — they describe how your system currently behaves."、`openspec/changes/` が変更案。specs は領域ごとのフォルダ（`auth/spec.md`、`payments/spec.md` など）。分け方の例は "By feature area / By component / By bounded context"。 — [docs/concepts.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/concepts.md)（公表日不明）
- 【参考実装】spec の見出しは `# Auth Specification` → `## Purpose` → `## Requirements` → `### Requirement:` → `#### Scenario:`（GIVEN/WHEN/THEN）。spec は "A spec is a **behavior contract**, not an implementation plan." — 同上
- 【公式見解】機能横断の文脈は `openspec/config.yaml` の `context` に書き、すべての成果物の生成時にプロンプトへ挿入される（"**Context** appears in ALL artifacts"、"**Rules** ONLY appear for the matching artifact"）。長い方針は別の文書に置いてパスを書く例がある。 — [docs/customization.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/customization.md)

```yaml
# openspec/config.yaml
schema: spec-driven

context: |
  Tech stack: TypeScript, React, Node.js, PostgreSQL
  API style: RESTful, documented in docs/api.md
  Testing: Jest + React Testing Library
  We value backwards compatibility for all public APIs

rules:
  proposal:
    - Include rollback plan
    - Identify affected teams
  specs:
    - Use Given/When/Then format
    - Reference existing patterns before inventing new ones
```

#### BMAD-METHOD
- 【公式見解】`bmad-project-context` スキルは "a lean, verified AGENTS.md (~60–120 lines)" を作成、維持する。既存の標準文書（`CODING_STANDARDS.md`、`ARCHITECTURE.md`、`DESIGN.md`、`GLOSSARY.md`、`docs/adr/` or `docs/decisions/` など）は写さず、"Instead of duplicating their prose into AGENTS.md, it adds one-line trigger-gated pointers under ## Where things are"。旧 `project-context.md` を作るスキルは削除され、置き換えられた。 — [Set and Maintain Project Context](https://docs.bmad-method.org/existing-codebases/set-and-maintain-project-context/)（公表日不明。旧 `/explanation/project-context/` から転送）
- 【公式見解】文脈を2種類に分ける。実装の文脈（コマンド、規約、触ってはいけないパス、落とし穴）はリポジトリの `AGENTS.md`、計画の文脈（"product rationale, rejected options, domain definitions, and long-term goals"）は `_bmad-output/` に置き、"consulted during planning and spec work rather than loaded into every minor coding session."。用語の定義（domain definitions）は後者。 — [The Theory of Project Context](https://docs.bmad-method.org/existing-codebases/theory-of-project-context/)

#### AWS AI-DLC
- 【公式見解】2系統ある。(a) ルール：`aidlc/spaces/<space>/memory/` の `org.md`、`team.md`、`project.md`、`phases/`。"Rules resolve through a five-layer chain at the start of every workflow: org → team → project → phase → stage"。"The model is strict-additive. Every applicable rule appears in the agent's context"。見出しは "## Way of Working, ## Testing Posture, ## Deployment, ## Code Style" など。 — [Rules and the Learning Loop](https://awslabs.github.io/aidlc-workflows/guide/09-rules-and-the-learning-loop/)（公表日不明）
- 【公式見解】(b) チームの知識：`aidlc/spaces/<space>/knowledge/`。"Contains your company-specific standards, policies, and conventions." "there is no fixed file set and no mandated structure"。エージェントごとに読み込む。 — [Knowledge](https://awslabs.github.io/aidlc-workflows/guide/08-knowledge/)

```
aidlc/spaces/<space>/knowledge/
├── aidlc-shared/                 # if present, loaded by every agent
│   ├── company-coding-standards.md
│   └── company-architecture-principles.md
├── aidlc-architect-agent/
│   └── company-architecture-patterns.md
├── aidlc-developer-agent/
│   └── company-coding-conventions.md
…
```

### Inferences
- 「機能ごとの spec / plan / tasks から機能横断の文書をどう参照するか」の実物は、(a) ツールが自動で読み込む（constitution、steering、config の context、rules）、(b) 指示ファイルや設定に相対パスの参照を書く（`docs/api.md`、`#[[file:…]]`、`## Where things are`）、(c) 機能の plan に照合欄を置く（Constitution Check）の3つに整理できる。これは本調査の整理で、どの出典もこの3分類を述べていない。
- タスク間通信仕様書のような文書は、constitution（原則を書く場所）や常時読み込みのファイルには入れず、通常の文書かヘッダーに置いて参照させる形が、各ツールの方針と合う。

### Gaps
- Spec Kit、Kiro、OpenSpec の公式文書に、複数の機能で共有するデータモデルの専用の置き場所は確認できなかった。
- 機能の spec.md から constitution や共通仕様へ、ID で相互参照する公式の書式は確認できなかった。
- OpenSpec の `context` の文字数の上限は確認できなかった。

## 2. OpenAI、Anthropic、GitHub ほか：指示ファイル本体か、別の文書か

### Takeaway
OpenAI、Anthropic、VS Code、BMAD、DS-930 はいずれも、指示ファイルを短くし、詳細は別の文書やパス別ルール、スキルに分ける。ただし「リンクを書けば読まれる」とは限らないという反対側の注意（VS Code、BMAD、Claude Code、Copilot コードレビュー）もある。

### Cited Findings
- 【採用事例】OpenAI："give Codex a map, not a 1,000-page instruction manual."／"So instead of treating AGENTS.md as the encyclopedia, we treat it as the table of contents."／"The repository's knowledge base lives in a structured docs/ directory treated as the system of record. A short AGENTS.md (roughly 100 lines) is injected into context and serves primarily as a map, with pointers to deeper sources of truth elsewhere." — [Harness engineering](https://openai.com/index/harness-engineering/)（2026-02-11。半年より古い。2026-12-28 時点で公開を確認。後継の記事の有無は未確認）
- 【採用事例】同記事の docs/ 構成（原文。図の題は "In-repository knowledge store layout."）： — 同上

```
AGENTS.md
ARCHITECTURE.md
docs/
├── design-docs/
│   ├── index.md
│   ├── core-beliefs.md
│   └── ...
├── exec-plans/
│   ├── active/
│   ├── completed/
│   └── tech-debt-tracker.md
├── generated/
│   └── db-schema.md
├── product-specs/
│   ├── index.md
│   ├── new-user-onboarding.md
│   └── ...
├── references/
│   ├── design-system-reference-llms.txt
│   ├── nixpacks-llms.txt
│   ├── uv-llms.txt
│   └── ...
├── DESIGN.md
├── FRONTEND.md
├── PLANS.md
├── PRODUCT_SENSE.md
├── QUALITY_SCORE.md
├── RELIABILITY.md
└── SECURITY.md
```

- 【採用事例】大きな指示ファイルの失敗の理由（原文）："Context is a scarce resource. A giant instruction file crowds out the task, the code, and the relevant docs"／"Too much guidance becomes non-guidance."／"It rots instantly."／"It's hard to verify." 知識の置き場はリポジトリ内："Knowledge that lives in Google Docs, chat threads, or people's heads are not accessible to the system." 文書は機械で検査する："Dedicated linters and CI jobs validate that the knowledge base is up to date, cross-linked, and structured correctly." — 同上
- 【公式見解】Anthropic（Claude Code）：CLAUDE.md は "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence. Move instructions that matter for only part of the codebase into path-scoped rules"。"[Imports] help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them." 常時持つのは "build commands, conventions, project layout, 'always do X' rules"、手順や一部にしか関係しない内容は skill かパス別ルールへ。 — [How Claude remembers your project](https://code.claude.com/docs/en/memory.md)
- 【公式見解】パス別ルールは `.claude/rules/*.md`。"Each file should cover one topic, with a descriptive filename like `testing.md` or `api-design.md`." frontmatter： — 同上

```markdown
---
paths:
  - "src/api/**/*.ts"
---
```

- 【公式見解】"Claude treats CLAUDE.md files and auto memory as context. They aren't enforced configuration." "A `CLAUDE.md` that tells Claude in words to read `AGENTS.md`: Claude sees `AGENTS.md` only if it decides to open the file."（言葉で書いた参照は、AI が開くと決めたときだけ読まれる。`@AGENTS.md` の import を使う） — 同上
- 【公式見解】スキル："`SKILL.md` serves as an overview that points Claude to detailed materials as needed, like a table of contents"。"Keep the `SKILL.md` body under 500 lines"。"**Keep references one level deep from `SKILL.md`**"。"For reference files longer than 100 lines, include a table of contents at the top." — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md)
- 【公式見解】VS Code："Reference supporting documentation carefully. Use Markdown links with relative paths and / separators. A link doesn't guarantee that the document's contents reach the model."／"Avoid unnecessary context. Don't duplicate rules enforced by formatters or linters. Move specialized guidance out of the project-wide file."／"Keep rules concise. Use a short statement for each requirement and explain non-obvious constraints."／"Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls." パス別は `.instructions.md` の `applyTo: 'tests/**/*.py'`。 — [VS Code: Custom instructions](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 【公式見解】GitHub Docs：`.github/copilot-instructions.md` には "information about your project, such as how to build and test it, and any coding standards or conventions you want Copilot to follow" を書く。例には "- `docs/`: Documentation" "- `proto/`: Protocol buffer definitions. Run `make proto` after making updates here." "Document public APIs and complex logic. Suggest changes to the `docs/` folder when appropriate" がある。 — [Get the best results](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results)
- 【公式見解】GitHub Docs のパス別指示は `.github/instructions` の `NAME.instructions.md`（`applyTo`）。指示ファイルを生成させるプロンプト例の制約は "Instructions must be no longer than 2 pages." "Instructions must not be task specific."。 — [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
- 【公式見解・反対側の注意】Copilot コードレビュー向けの指示："Including external links. Copilot won't follow them. You should copy relevant info into your instructions files instead." 長いファイル（"over ~1,000 lines"）は "can lead to inconsistent behavior"。 — [GitHub Blog: Master your instructions files](https://github.blog/ai-and-ml/unlocking-the-full-power-of-copilot-code-review-master-your-instructions-files/)（2025-11-14。ページに 2026-04-17 の日付もある。半年より古く、外部リンクの扱いが今も同じかは確認できなかった。対象はコードレビュー）
- 【公式見解・反対側の注意】BMAD："Agents reliably follow short rules that are already loaded in their context, whereas they frequently skip external documentation or optional tools when they have to decide on their own whether to fetch them." 対処："Anything an agent must follow on ordinary tasks belongs directly inside the AGENTS.md block." "Any pointer to a separate file must state an observable trigger (such as a specific directory path, file type, or named task)"。 — [The Theory of Project Context](https://docs.bmad-method.org/existing-codebases/theory-of-project-context/)
- 【公式見解】AGENTS.md："Large monorepo? Use nested AGENTS.md files for subprojects … the closest one takes precedence"。OpenAI のメインリポジトリは "has 88 AGENTS.md files"（"at time of writing"、時点は不明）。 — [agents.md](https://agents.md/)
- 【公式見解】DS-930："設計標準等は組織管理リポジトリで正本として管理し、AI エージェント設定ファイルから参照させる"（1.6 の「既存の品質確保策の位置付け」）。2.1.2："記載は 200 行未満を目安に絞る。…特定のディレクトリだけに関わる指示はパス別のルールに、複数の手順からなる作業は Skills 等の必要な時だけ読み込まれる手順書に分ける。" — [DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)（2026-12-17、1.0版）

### Inferences
- 参照を使うなら「いつ読むか」を具体的な条件で書く（例：`src/ipc/` を変更するときは `docs/ipc.md` を読む）のが、BMAD の注意と VS Code の注意の両方への対処になる。この例文は本調査の作例である。

### Gaps
- 「アーキテクチャの方針は本体に書くな」と一律に述べた公式の記述は確認できなかった。GitHub Docs は構成と主な要素を指示ファイルに書くことを勧めており、BMAD は概要（repo overviews）を入れないとしている。各社で分かれる。
- VS Code と Copilot CLI が、指示ファイル内の Markdown リンクをどの条件で読むかは確認できなかった。

## 3. アーキテクチャ文書の型（arc42、C4、ADR/MADR、Diátaxis）と AI との組み合わせ

### Takeaway
arc42 は機能横断の内容を「8. Crosscutting Concepts」にまとめ、ADR/MADR は決定を1件1ファイルで残す。arc42 の作者らは req42/arc42 を Markdown にして AI エージェントに読ませる systems42 を公開している。C4 と Diátaxis を AI と組み合わせる公式情報は確認できなかった。

### Cited Findings
- 【公式見解】arc42 8章："This section describes crosscutting concepts (practices, patterns, regulations or solution ideas). Such concepts are often related to multiple building blocks." 理由："instead of repeating them in the description of the concerned building blocks"。書き方："Pick only the most-needed topics for your system and assign each a level-2 heading in this section (e.g. 8.1, 8.2 etc)." "DO NOT ATTEMPT to cover all of the topics"。 — [arc42 Documentation 8. Crosscutting Concepts](https://docs.arc42.org/section-8/)（公表日不明）
- 【公式見解】同ページの Tips の題："Explain HOW it works!"、"Document business or domain models!"、"Combine business or domain models with the glossary!"、"Document (at least) the (business or domain) data model!"、"Document concepts with source code!"、"Document decisions instead of concepts!"、"(Hyper)Link between Building Blocks and Concepts!"。 — 同上
- 【公式見解】systems42："Requirements and architecture in one spec of seventeen sections, kept as a markdown wiki that AI agents read, fill, check and implement. By the makers of req42 and arc42." "The spec is a set of plain markdown files, structured by the req42 and arc42 templates and versioned in git. Agents read it before they generate and test code, so code can be traced back to a requirement or an architecture decision." — [systems42.org](https://systems42.org/)（公表日不明。採用事例の数は未確認）
- 【公式見解】C4 model は "A set of hierarchical abstractions - software systems, containers, components, and code."、"Notation independent. Tooling independent." 機能横断の文書の置き場所は定めていない（トップページの範囲）。 — [c4model.com](https://c4model.com/)
- 【参考実装】MADR テンプレート（原文から抜粋。`…` は省略。HTML コメントと各節の説明文は省いた）。frontmatter は任意。 — [adr-template.md](https://raw.githubusercontent.com/adr/madr/main/template/adr-template.md)

```markdown
---
# These are optional metadata elements. Feel free to remove any of them.
status: "{proposed | rejected | accepted | deprecated | … | superseded by ADR-0123}"
date: {YYYY-MM-DD when the decision was last updated}
decision-makers: {list everyone involved in the decision}
consulted: {…}
informed: {…}
type: "{classification of decision, …}"
tags:
  - "{tag 1}"
---

# {short title, representative of solved problem and found solution}

## Context and Problem Statement
## Decision Drivers
## Considered Options
## Decision Outcome
### Consequences
### Confirmation
## Pros and Cons of the Options
## More Information
```

- 【参考実装】"Confirmation" は "Describe how the implementation / compliance of the ADR can/will be confirmed. Is there any automated or manual fitness function?"。 — 同上
- 【公式見解】置き場所と命名：`docs/decisions`、`NNNN-title-with-dashes.md`、"NNNN is a consecutive number and we assume that there won't be more than 9,999 ADRs in one repository."、"The title is stored using dashes and lowercase"。MADR は "Markdown Any Decision Records"。 — [adr.github.io/madr](https://adr.github.io/madr/)
- 【公式見解】Diátaxis は文書を "tutorials, how-to guides, technical reference and explanation" の4つに分ける。 — [diataxis.fr](https://diataxis.fr/)
- 【公式見解】DS-930 は設計の成果物に "アーキテクチャ設計書・API 定義・データモデル・ADR（設計決定記録）"、形式の例に "Markdown・OpenAPI・スキーマ定義" を挙げる。"設計判断は ADR に背景ごと記録"。 — [DS-930 表19、表20](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)

### Inferences
- タスク間通信仕様書は、arc42 の型では 8章の1項目（例：8.x タスク間通信）に当たる。これは本調査の当てはめである。

### Gaps
- Anthropic、OpenAI、GitHub の公式文書に、ADR の形式（MADR など）を AI エージェント向けに指定した記述は、検索の範囲で確認できなかった。実務者の記事（例：[O'Reilly Radar: Coding agents love decision records](https://oreilly.com/radar/coding-agents-love-decision-records/)）はあるが、原文は未確認。
- arc42、C4、Diátaxis を AI と組み合わせた企業の採用事例は確認できなかった。

## 4. データ構造・インターフェース定義の正本

### Takeaway
「AI 駆動開発で、データ構造の正本を文書、コード、スキーマのどれにすべきか」を一般論として定めた公式の見解は見つからなかった。一致しているのは「正本は1つ、派生物は手で直さない」で、機械が読める定義（スキーマ、IDL、型）からコードや文書を生成する方式に公式の仕様や実例がある。

### Cited Findings

#### 「正本は1つ」
- 【公式見解】DS-930 1.7.3："いずれの形式を用いる場合も、同一の情報についての正本は一つとする（Single Source of Truth）。"派生物を作る場合は "変換元、版、確認者及び原本との対応関係を管理し、派生物を手作業で修正して正本と食い違わせないことが望ましい。同じ内容を複数の文書で手作業により二重に管理することは避ける。" — [DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)（2026-12-17）
- 【公式見解】DS-930 1.7.3（データ項目）："データ項目の名称、意味、データ型、単位、識別子、コード体系及び項目間の関係を明確にすることが望ましい。…既存のシステムのデータ定義がある場合はこれを AI に参照させ、項目の意味や関係を AI の推測で決めさせない。" — 同上
- 【公式見解】DS-930 2.1.2："指示の正本は一つとする。…AGENTS.md を正本とし、ツール固有のファイル…からは読込み（import）の機能で参照する。同じ内容を複数のファイルに書き写さない" — 同上
- 【公式見解】OpenAPI Initiative："Regardless of your design approach (design-first or code-first) always keep a single source of truth, i.e., information should not be duplicated in different places." 生成物をコミットする場合の混乱にも触れ、"Alternatively, you can use a Continuous Integration test to ensure that the two sources stay consistent." 同ページは "Use a Design-First Approach" を勧める。 — [OpenAPI Best Practices](https://learn.openapis.org/best-practices.html)（公表日不明。AI 向けの記述ではない）

#### Spec Kit の data-model.md と contracts/
- 【参考実装】plan の Phase 1："**Extract entities from feature spec** → `data-model.md`: Entity name, fields, relationships / Validation rules from requirements / State transitions if applicable"。"**Define interface contracts** (if project has external interfaces) → `/contracts/` … Skip if project is purely internal"。重複させず "Use links or references to contracts and data model details instead of duplicating them"。 — [commands/plan.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/plan.md)
- 【参考実装】どちらも機能フォルダ `specs/[###-feature]/` の中に作られる。 — [plan-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/plan-template.md)
- 【公式見解】Spec Kit は、発見がどの文書やコードから出ても、"Its origin does not determine which artifact is authoritative." "The implementation is evidence for the discussion, not a replacement source of requirements."。 — [Evolving Specs](https://github.github.io/spec-kit/how-to/evolving-specs.html)

#### スキーマを正本にする方式
- 【公式見解】AsyncAPI："The AsyncAPI document is a communication contract between senders and receivers within an event-driven system. It specifies the payload content required for a service to send a message" 参照ファイルを持てるが "typically serves as a single, primary document"。 — [AsyncAPI document](https://www.asyncapi.com/docs/concepts/asyncapi-document)
- 【ベンダーの主張】Buf："these schemas become the canonical source of truth for the shape and behavior of APIs"、`buf breaking` で互換性を壊す変更を止める。 — [The real reason to use Protobuf is not performance](https://buf.build/blog/the-real-reason-to-use-protobuf)（2023-11-15。古い。AI 向けではない）
- 【ベンダーの主張】Prisma（AI エージェント向けの文脈）：スキーマは "one canonical artifact: the same file feeds the client, the migration drafts, and the agent."。限界として、CHECK 制約、トリガー、行レベルのセキュリティは SQL 側に残り、生成後に手を入れたマイグレーションは別に渡す必要がある。 — [Why Your Agent Reads a Prisma Schema Better Than Your Codebase](https://www.prisma.io/blog/prisma-schema-as-llm-context)（2026-08-06。自社製品の記事）
- 【採用事例】OpenAI は `docs/generated/db-schema.md` のように、生成した文書を docs/ の `generated/` に分けて置く。命名もlintで強制："we statically enforce structured logging, naming conventions for schemas and types, file size limits"。 — [Harness engineering](https://openai.com/index/harness-engineering/)

#### 組み込み・通信の定義をテキストで管理する実例
- 【公式見解】ROS 2：".msg files are simple text files that describe the fields of a ROS message. They are used to generate source code for messages in different languages." 構成は "fields and constants"。フィールド名は小文字とアンダースコア、定数名は大文字。 — [Interface specifications (Lyrical)](https://docs.ros.org/en/lyrical/ROS-Framework/interfaces/Working-with-interfaces/Interface-specifications.html)（公表日不明。AI 向けの記述ではない）

```
fieldtype1 fieldname1
constanttype CONSTANTNAME=constantvalue
```

- 【参考実装】Zephyr のメッセージキューは固定サイズの項目をコピーで渡し、"the size of the data area being sent must equal the message queue's data item size"。型は C の構造体で定義する。 — [Message Queues](https://docs.zephyrproject.org/latest/kernel/services/data_passing/message_queues.html)、[原文 rst](https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/doc/kernel/services/data_passing/message_queues.rst)

```c
    struct data_item_type {
        uint32_t field1;
        uint32_t field2;
        uint32_t field3;
    };
    K_MSGQ_DEFINE_TYPE(my_msgq, struct data_item_type, 10);
```

- 【参考実装】Zephyr zbus は「チャネル名、メッセージ型、validator、観測者」をコードで1か所に定義する。"A message is a regular C struct"、"Optional validators can be used to enforce message format accuracy"。 — [zbus](https://docs.zephyrproject.org/latest/services/zbus/index.html)

```c
ZBUS_CHAN_DEFINE(acc_chan,                           /* Name */
         struct acc_msg,                             /* Message type */
         NULL,                                       /* Validator */
         NULL,                                       /* User Data */
         ZBUS_OBSERVERS(my_listener, my_subscriber,
                        my_msg_subscriber),          /* observers */
```

- 【公式見解】Doxygen はコメント内の `\defgroup`、`\struct` で構造体やグループを文書化し、ヘッダーから文書を生成できる。 — [Doxygen Special Commands](https://www.doxygen.nl/manual/commands.html)

### Inferences
- C/C++ の組み込みで、送受信の両側が同じリポジトリのタスク間通信なら、構造体の定義（ヘッダーと Doxygen コメント）を型と項目の正本にし、Markdown には目的、送受信の関係、順序、例外、決定理由を書いてヘッダーを参照する、という分担が考えられる。これは「正本は1つ」（DS-930、OpenAPI）と ROS 2・zbus の実例からの本調査の推論で、この分担を述べた一次情報はない。「正本は Markdown」という資料の前提との整合（型定義だけはコードを正本にするのか）は、依頼者と決める必要がある。
- DS-930 の「正本は Office でもよい」という記述は、依頼者の前提（正本は Markdown）より広い。資料で引用するときは注意が要る。

### Gaps
- AI 駆動開発でデータ構造の正本の置き場所（文書／コード／スキーマ）を比較して推奨した公式見解や企業の事例は、見つからなかった。
- AUTOSAR ARXML、DDS IDL、Franca IDL、CAN DBC を AI エージェントに読ませる公式情報や事例は確認できなかった（DBC や ARXML から C を生成するツールはあるが、公式の一次情報は本調査で原文確認していない）。
- Interface Control Document を Markdown や YAML で書く事例は、確認できるものがなかった（専用の検索はしていない）。
- FreeRTOS のキューで渡す構造体の文書化の公式指針は未調査。
- Kiro の design.md の Data Models の見出し構成の実物は確認できなかった（項目名 "Data models and interfaces" のみ）。

## 5. コーディング規約：文書、指示ファイル、linter の線引き

### Takeaway
「機械で判定できる決まりは linter、フック、CI に任せ、指示ファイルに重ねて書かない」という点は、DS-930、VS Code、BMAD、Anthropic、OpenAI で方向が同じ。文章に残すのは、ツールが強制できない方針、理由、標準と違う慣習である。

### Cited Findings
- 【公式見解】DS-930："機械的に判定できる事項は、Lint・CI・フック等により自動で強制する（AI の判断に委ねない）"。コーディング規約は人が読むものから "開発の仕組みに組み込むものと位置付けることが望ましい"。 — [DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- 【公式見解】VS Code："Don't duplicate rules enforced by formatters or linters." — [VS Code Docs](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 【公式見解】BMAD：書かないもの "Style rules an agent should self-enforce｜Formatting and mechanical style belong in a formatter, linter, hook, or CI check; once a check lands, delete the prose line."。書くもの "Policy the code cannot express" "Conventions that differ from typical language or framework defaults" "Clear prohibitions paired with the permitted alternative"。 — [The Theory of Project Context](https://docs.bmad-method.org/existing-codebases/theory-of-project-context/)
- 【公式見解】Anthropic："For a rule you don't want left to Claude's judgment, use a hook, a deny rule, or a managed setting. CLAUDE.md is for guidelines, and Claude is allowed to decide a guideline doesn't apply." "If Claude keeps ignoring a line that is in CLAUDE.md, adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions, in which case it belongs in a hook." — [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices.md)
- 【採用事例】OpenAI："By enforcing invariants, not micromanaging implementations…"。"These constraints are enforced mechanically via custom linters … and structural tests."。"Because the lints are custom, we write the error messages to inject remediation instructions into agent context." 横断的な関心事（認証、テレメトリなど）は "enter through a single explicit interface: Providers"。 — [Harness engineering](https://openai.com/index/harness-engineering/)
- 【公式見解】GitHub は、コーディング規約を `copilot-instructions.md` やパス別の指示に書くことも勧める（"any coding standards or conventions you want Copilot to follow"）。 — [Get the best results](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results)

### Inferences
- C/C++ では、書式は clang-format、静的に判定できる規則は clang-tidy や MISRA チェッカー、文書には理由、逸脱の手続き、ツールで判定できない規則、という分担になる。上の出典の一般原則の当てはめで、C/C++ や MISRA を名指しした AI 向けの公式記述は確認していない。

### Gaps
- clang-format、clang-tidy、MISRA と AI 向け指示ファイルの分担を述べた公式情報は、本調査では確認できなかった（専用の一次情報の確認はしていない）。

## 6. 用語集（glossary、ubiquitous language）

### Takeaway
用語集を独立したファイルにする例はあるが、AI 向けの書式を定めた公式の仕様は見つからなかった。

### Cited Findings
- 【公式見解】BMAD は `GLOSSARY.md` を既存の標準文書の1つとして扱い、`AGENTS.md` からは写さずに参照する。 — [Set and Maintain Project Context](https://docs.bmad-method.org/existing-codebases/set-and-maintain-project-context/)
- 【公式見解】arc42："Combine business or domain models with the glossary!"（用語集は arc42 の別の章にもある）。 — [arc42 section 8](https://docs.arc42.org/section-8/)
- 【公式見解】Anthropic のスキルの指針に "Use consistent terminology" の節がある。 — [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices.md)
- 【参考実装】AI-DLC では、直しを保存すると "Call a stock item a SKU in every document, never a product." のような用語の決まりが `memory/project.md` の `## Corrections` に追記される。 — [Rules and the Learning Loop](https://awslabs.github.io/aidlc-workflows/guide/09-rules-and-the-learning-loop/)

### Gaps
- 個人が公開するスキル集（Matt Pocock の `GLOSSARY.md`、旧 `CONTEXT.md`）が検索で出たが、原文は確認していない。大手の公式仕様ではない。
- DS-930 には付録の用語集があるが、開発プロジェクトの用語集を AI に読ませる方法の記述は確認できなかった。

## 7. 常時読み込みの弊害と対処（反証を含む）

### Takeaway
長い常時読み込みは、コンテキストを圧迫し、守られにくくなる（各社の公式見解）。研究では、リポジトリの指示ファイルは平均的には成功率を上げず、費用を20%超増やした。

### Cited Findings
- 【研究】"providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average." "while instructions in the context files are well followed by coding agents, repository overviews, although popular and recommended by model providers, are not helpful. We conclude that while context files are useful for specifying non-standard coding practices, any attempts to improve performance should be rigorously evaluated before deployment." — [Evaluating AGENTS.md (arXiv:2602.11988v3)](https://arxiv.org/abs/2602.11988)（初版 2026-02。v3 の日付は未確認。SWE-bench と開発者作成の指示ファイルを持つリポジトリの課題が対象。組み込みの事例ではない）
- 【公式見解】BMAD："As the always-loaded rule set grows, models follow individual instructions less reliably" "Long documentation written for AI coding agents often hurts more than it helps." — [The Theory of Project Context](https://docs.bmad-method.org/existing-codebases/theory-of-project-context/)
- 対処（出典は上の節）：目次だけを常時読み込む（OpenAI）、パスで絞る（Claude の `paths`、VS Code の `applyTo`、Kiro の `fileMatch`）、必要時に読み込む（スキル、Kiro の `auto` / `manual`）、200行未満（Claude Code、DS-930）。
- 対処の限界：パス別や参照は「読まれない」場合がある（VS Code、BMAD、Claude Code の上記引用）。import は整理にはなるが、コンテキストは減らない（Claude Code）。

### Inferences
- 「目次方式が良い」と「必須の決まりは本体に」は矛盾ではなく、毎回守る短い決まりは本体、量のある仕様は条件を付けた参照、という分担で両立する。本調査の整理。

### Gaps
- 目次方式（短い AGENTS.md ＋ docs/）の効果を定量的に比較した研究や実測は確認できなかった。OpenAI の記事は経験の報告で、比較の数値はない。
- 半年より古い出典：Harness engineering（2026-02）、arXiv 2602.11988（2026-02）、GitHub Blog（2025-11）、Buf（2023-11）。前の2つは、現在の公式ドキュメント（Claude Code、VS Code、BMAD、DS-930）が同じ方向の記述をしていることを確認した。
