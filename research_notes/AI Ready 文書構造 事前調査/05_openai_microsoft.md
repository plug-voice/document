# OpenAI と Microsoft の公式記事が示す、リポジトリ内の文書の構成と構造

調査日・確認日：2026-12-28。区分の表記：【実践】自社での実践の報告、【推奨】読者への推奨、【仕様】製品の動作の公式ドキュメント、【参考実装】テンプレートやサンプル。

## 1. OpenAI「Harness engineering」の文書構成（ディレクトリ、AGENTS.md、ARCHITECTURE.md、品質、計画）

### Takeaway
約100行の `AGENTS.md` を目次にし、構造化した `docs/` を正本（system of record）にした、1つの社内プロダクトでの【実践】報告である。記事はテンプレートや見出し構成は示しておらず、実物はディレクトリのツリーだけである。

### Cited Findings
出典はすべて [Harness engineering: leveraging Codex in an agent-first world](https://openai.com/index/harness-engineering/)（OpenAI、2026-02-11、Ryan Lopopolo, Member of the Technical Staff）。
- 前提：手書きコード0行の社内ベータ製品。"Five months later, the repository contains on the order of a million lines of code"。約1,500件のプルリクエスト、当初3人、のち7人。
- 目次としての AGENTS.md："So instead of treating AGENTS.md as the encyclopedia, we treat it as the table of contents." / "The repository’s knowledge base lives in a structured docs/ directory treated as the system of record. A short AGENTS.md (roughly 100 lines) is injected into context and serves primarily as a map, with pointers to deeper sources of truth elsewhere."
- ツリー（原文のまま。キャプション "In-repository knowledge store layout."）：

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
- 索引・検証状態・品質："Design documentation is catalogued and indexed, including verification status and a set of core beliefs that define agent-first operating principles. Architecture documentation provides a top-level map of domains and package layering. A quality document grades each product domain and architectural layer, tracking gaps over time."（"Architecture documentation" のリンク先は matklad の ARCHITECTURE.md の記事）
- 計画："Plans are treated as first-class artifacts. Ephemeral lightweight plans are used for small changes, while complex work is captured in execution plans with progress and decision logs that are checked into the repository. Active plans, completed plans, and known technical debt are all versioned and co-located, allowing agents to operate without relying on external context."
- 段階的開示："This enables progressive disclosure: agents start with a small, stable entry point and are taught where to look next, rather than being overwhelmed up front."

### Inferences
- ツリー上の役割分担は、製品仕様（product-specs）、設計（design-docs、ARCHITECTURE.md）、計画（exec-plans）、生成物（generated/db-schema.md）、外部ライブラリなどの参照資料（references/*-llms.txt）、横断の方針（FRONTEND、RELIABILITY、SECURITY など）と読める。ファイル名からの解釈で、記事は各ファイルの中身を説明していない。
- `generated/db-schema.md` は、ディレクトリ名から、DB スキーマの正本は文書ではなく別（コードや DB）にあり、文書は生成物だと解釈できる。記事に明記はない。

### Gaps
- 各ファイルの見出し構成、必須/任意、ID、メタデータ、1ファイルの分量（AGENTS.md 以外）は記事にない。
- "verification status" の書式は不明。

## 2. 1つの大きな AGENTS.md が失敗した理由と、機械的な検査

### Takeaway
理由は「コンテキストの圧迫」「全部が重要だと指示にならない」「すぐ古くなる」「機械的に検査できない」の4つ。対策は専用の lint と CI、定期実行の手入れエージェント、構造テストで、lint のエラーメッセージに修正方法を書く。

### Cited Findings
出典はすべて [Harness engineering](https://openai.com/index/harness-engineering/)（【実践】）。
- "We tried the “one big AGENTS.md” approach. It failed in predictable ways:"
  - "Context is a scarce resource. A giant instruction file crowds out the task, the code, and the relevant docs—so the agent either misses key constraints or starts optimizing for the wrong ones."
  - "Too much guidance becomes non-guidance. When everything is “important,” nothing is. Agents end up pattern-matching locally instead of navigating intentionally."
  - "It rots instantly. A monolithic manual turns into a graveyard of stale rules. Agents can’t tell what’s still true, humans stop maintaining it, and the file quietly becomes an attractive nuisance."
  - "It’s hard to verify. A single blob doesn’t lend itself to mechanical checks (coverage, freshness, ownership, cross-links), so drift is inevitable."
- 文書の検査："We enforce this mechanically. Dedicated linters and CI jobs validate that the knowledge base is up to date, cross-linked, and structured correctly. A recurring “doc-gardening” agent scans for stale or obsolete documentation that does not reflect the real code behavior and opens fix-up pull requests."
- コードの構造の検査："Each business domain is divided into a fixed set of layers, with strictly validated dependency directions and a limited set of permissible edges. These constraints are enforced mechanically via custom linters (Codex-generated, of course!) and structural tests."
- lint の対象と修正方法："we statically enforce structured logging, naming conventions for schemas and types, file size limits, and platform-specific reliability requirements with custom lints. Because the lints are custom, we write the error messages to inject remediation instructions into agent context."
- 定期的な掃除："golden principles" をリポジトリに書き、"On a regular cadence, we have a set of background Codex tasks that scan for deviations, update quality grades, and open targeted refactoring pull requests."

### Inferences
- 文書の検査項目として記事が挙げるのは、網羅（coverage）、鮮度（freshness）、所有者（ownership）、相互リンク（cross-links）、構造。分割は読みやすさだけでなく、検査できるようにするためでもある。

### Gaps
- 文書用 lint の具体的な規則、CI の設定、エラーメッセージの実例は公開されていない。

## 3. リポジトリの外の知識と、文書と lint の線引き

### Takeaway
実行中のエージェントがコンテキストで読めないものは「存在しない」のと同じなので、Google Docs やチャットの知識もリポジトリに書く。守らせたい決まりは lint や構造テストにし、文書で足りないときはコードに昇格させる。

### Cited Findings
出典は [Harness engineering](https://openai.com/index/harness-engineering/)（【実践】）。
- "From the agent’s point of view, anything it can’t access in-context while running effectively doesn’t exist. Knowledge that lives in Google Docs, chat threads, or people’s heads are not accessible to the system. Repository-local, versioned artifacts (e.g., code, markdown, schemas, executable plans) are all it can see."
- "That Slack discussion that aligned the team on an architectural pattern? If it isn’t discoverable to the agent, it’s illegible in the same way it would be unknown to a new hire joining three months later."
- "Documentation alone doesn’t keep a fully agent-generated codebase coherent. By enforcing invariants, not micromanaging implementations, we let agents ship fast without undermining the foundation."
- 層の依存の向き："code can only depend “forward” through a fixed set of layers (Types → Config → Repo → Service → Runtime → UI). Cross-cutting concerns (auth, connectors, telemetry, feature flags) enter through a single explicit interface: Providers. Anything else is disallowed and enforced mechanically."
- 昇格："Review comments, refactoring pull requests, and user-facing bugs are captured as documentation updates or encoded directly into tooling. When documentation falls short, we promote the rule into code"
- データの形："we require Codex to parse data shapes at the boundary, but are not prescriptive on how that happens"
- 人間の読みやすさ："it’s optimized first for Codex’s legibility." / "The resulting code does not always match human stylistic preferences, and that’s okay."

### Inferences
- 線引きは「不変条件（依存の向き、境界でのデータ検証、命名、ファイルの大きさ、ログ形式）は機械で強制し、実装の仕方は任せる」。アーキテクチャの決まりは ARCHITECTURE.md に地図として書き、強制は lint で行う二段構え。

### Gaps
- 記事は、人が読むための別の版や閲覧の仕組みに触れていない。

## 4. Codex の ExecPlan（PLANS.md）

### Takeaway
ExecPlan は、その1ファイルと作業ツリーだけで初心者が実装できる「自己完結の設計・実行計画書」で、4つの節（Progress、Surprises & Discoveries、Decision Log、Outcomes & Retrospective）が必須。表やチェックリストは避け、散文を基本とする（チェックリストは Progress だけ）。

### Cited Findings
出典：[Using PLANS.md for multi-hour problem solving](https://developers.openai.com/cookbook/articles/codex_exec_plans)（OpenAI Cookbook、2025-10-07、Aaron Friel）。【参考実装】かつ【推奨】。**ページには "This archived recipe is read-only. It may use outdated models or APIs." の表示がある（2026-12-28 確認）**。本文は gpt-5.2-codex を前提にしている。一方、現行の [Codex best practices](https://learn.chatgpt.com/guides/best-practices.md) は、今もこのページを "execution plans guide" として案内している（"configure Codex to follow a `PLANS.md` or execution-plan template for longer-running or multi-step work"）。
- AGENTS.md からの参照（原文の例。全文）：

```
# ExecPlans

When writing complex features or significant refactors, use an ExecPlan (as described in .agent/PLANS.md) from design to implementation.
```
  - "ExecPlan" は任意の呼び名："Note that this is an arbitrary term, Codex has not been trained on it."
- 定義："a design document that a coding agent can follow to deliver a working feature or system change. Treat the reader as a complete beginner to this repository"
- 必須要件（"NON-NEGOTIABLE REQUIREMENTS"）：自己完結（"Every ExecPlan must be fully self-contained."）、生きた文書、初心者が最後まで実装できる、動作を実証できる、"Every ExecPlan must define every term of art in plain language or do not use it."
- 参照の禁止と繰り返し："Do not say \"as defined previously\" or \"according to the architecture doc.\" Include the needed explanation here, even if you repeat yourself." / "Do not point to external blogs or docs; if knowledge is required, embed it in the plan itself in your own words." ただし "If an ExecPlan builds upon a prior ExecPlan and that file is checked in, incorporate it by reference."
- 形式："Write in plain prose. Prefer sentences over lists. Avoid checklists, tables, and long enumerations unless brevity would obscure meaning. Checklists are permitted only in the `Progress` section, where they are mandatory."
- 目的を先に："Purpose and intent come first."
- 曖昧さ："Do not outsource key decisions to the reader. When ambiguity exists, resolve it in the plan itself and explain why you chose that path."
- 受け入れ条件は観察できる動作で："after starting the server, navigating to http://localhost:8080/health returns HTTP 200 with body OK"（"added a HealthCheck struct" のような内部の属性は悪い例）
- 場所の指定："Name files with full repository-relative paths, name functions and modules precisely"
- 雛形の見出し（"Skeleton of a Good ExecPlan"、原文の順）：

```
# <Short, action-oriented description>
## Purpose / Big Picture
## Progress
## Surprises & Discoveries
## Decision Log
## Outcomes & Retrospective
## Context and Orientation
## Plan of Work
## Concrete Steps
## Validation and Acceptance
## Idempotence and Recovery
## Artifacts and Notes
## Interfaces and Dependencies
```
  - 本文が「必須」と明言するのは4節："ExecPlans must contain and maintain a `Progress` section, a `Surprises & Discoveries` section, a `Decision Log`, and an `Outcomes & Retrospective` section. These are not optional."
- 記述例（原文）：

```
- [x] (2025-10-01 13:00Z) Example completed step.
- [ ] Example incomplete step.
- [ ] Example partially completed step (completed: X; remaining: Y).
```
```
- Observation: …
  Evidence: …
```
```
- Decision: …
  Rationale: …
  Date/Author: …
```
- 版："When you revise a plan, ... you must write a note at the bottom of the plan describing the change and the reason why."

### Inferences
- ID 採番の規定はない。識別は、見出し名、ファイルパス、タイムスタンプ、Date/Author による。
- 「自己完結（参照せず繰り返す）」は1回の長い作業用の計画書の規則で、リポジトリ全体の「目次＋参照」（Harness、AGENTS.md）とは対象が違う。資料でまとめて1つの原則にしない。
- Harness の記事のツリーは `docs/PLANS.md`、Cookbook の例は `.agent/PLANS.md`。同じ構成として扱わない。

### Gaps
- ExecPlan の行数や分量の目安はない。

## 5. Codex の公式ドキュメントと、直近の OpenAI の続報

### Takeaway
公式ドキュメントは「AGENTS.md は小さく保つ」「大きくなったら作業別の Markdown を参照する」「段階的開示」を述べる。2026-09-11 の公式ブログは、毎回読ませる指示をやめて「どの場面でどの文書を使うか」を書くよう勧めている。

### Cited Findings
【仕様】[Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)（developers.openai.com/codex/guides/agents-md の転送先、公表日不明、2026-12-28 確認）
- グローバル（~/.codex）→ プロジェクトのルートから作業ディレクトリへ順に連結し、近いファイルが後ろに来て優先。1ディレクトリ1ファイル（`AGENTS.override.md` → `AGENTS.md` → フォールバック名）。
- 上限："stops adding files once the combined size reaches the limit defined by `project_doc_max_bytes` (32 KiB by default)." / "Raise the limit or split instructions across nested directories when you hit the cap."
- レビュー規則：`## Code Review Rules` を対象のコードに最も近い AGENTS.md に書く。"Keep rules concise, explain the behavior to flag and any safe path or exception, and reserve formatting and lint checks for CI." 例（原文）：

```md
## Code Review Rules

### Experiment cohorts

- Do not filter treatment comparisons on post-exposure behavior, including conversion or retention.
  Safe path: build cohorts from assignment or exposure; report conversion as an outcome.
```

【推奨】[Customization](https://learn.chatgpt.com/docs/customization/overview)（公表日不明、同日確認）
- "`AGENTS.md` gives Codex durable project guidance ... Keep it small." 書く内容は "Build and test commands / Review expectations / repo-specific conventions / Directory-specific instructions"。
- "Too much reading: If it finds the right files but reads too many documents, add routing guidance"
- 強制は別の仕組みで："Pair `AGENTS.md` with infrastructure that enforces those rules: pre-commit hooks, linters, and type checkers catch issues before you see them"

【推奨】[Best practices](https://learn.chatgpt.com/guides/best-practices.md)（公表日不明、同日確認）
- "A short, accurate `AGENTS.md` is more useful than a long file full of vague rules."
- "If `AGENTS.md` starts getting too large, keep the main file concise and reference task-specific markdown files for things like planning, code review, or architecture."

【仕様】[Build skills](https://learn.chatgpt.com/docs/build-skills)（公表日不明、同日確認）
- "A skill is a directory with a `SKILL.md` file plus optional scripts and references. The `SKILL.md` file must include `name` and `description`."（任意：`scripts/`、`references/`、`assets/`、`agents/openai.yaml`）。置き場所はリポジトリでは `.agents/skills`。
- 段階的開示：最初はスキルの一覧だけを読み、選んだときに `SKILL.md` を読む。一覧は既定でコンテキストウィンドウの2%まで。"Starting in 0.176.0, the default list includes only names and locations."（Codex CLI では description が既定で最初の一覧に入らない）
- "Keep each skill focused on one job."

【推奨】[Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)（OpenAI Developers ブログ、2026-09-11）
- "Because `AGENTS.md` applies whenever the model works in your repository, you should frequently revisit each instruction and ask yourself whether it's still needed."
- "Requiring a stack of docs or a full repo map before every edit is excessive for a typo fix."
- 例（原文。図の代替テキスト）："Bad: Before every edit, read architecture.md, database.md, and deployment.md. Good: Use architecture.md for service boundaries, database.md for schema changes, and deployment.md when preparing a deployment."
- description の例："Bad: Create and validate Postgres schema migrations. Use when working with databases, queries, models, or persistence. Good: Create and validate Postgres schema migrations. Use when adding or changing a migration, or reviewing its rollout."
- "For skills with multiple workflows, make the root document a minimal router that points to supporting docs and scripts."
- "overly specific guidance can now hinder results where it previously helped." / "Guidance that helps Sol or Luna may overconstrain GPT-6 Astra"

### Inferences
- 「行数」の目安（約100行）は Harness の自社実践、「32 KiB」は Codex の読み込み上限。性質が違う。
- 参照を書くときは「ファイル名の列挙」ではなく「どの作業のときに読むか」を添える、が公式の例で示せる。

### Gaps
- 直近3か月（2026-09-28 以降）に、文書構造を主題にした OpenAI の公式記事は確認できなかった（上の 9-11 の記事は約3か月半前）。GPT-6.2 向けのガイドがあるという二次情報は、原文を確認できなかった。

## 6. ARCHITECTURE.md の出典（matklad）

### Takeaway
短く保ち、変わりにくいことだけを書く。内容は、問題の概観、コードの地図（どこに何があるか）、アーキテクチャの不変条件、層の境界、横断的関心事。

### Cited Findings
出典：[ARCHITECTURE.md](https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html)（matklad の個人ブログ、2021-02-06）。【推奨】。AI 向けではなく、10k〜200k 行の OSS の人間の貢献者向け。
- "Keep it short: every recurring contributor will have to read it." / "only specify things that are unlikely to frequently change. Don’t try to keep it synchronized with code. Instead, revisit it a couple of times a year."
- "Start with a bird’s eye overview of the problem being solved. Then, specify a more-or-less detailed codemap." / "The codemap should answer “where’s the thing that does X?”. It should also answer “what does the thing that I am looking at do?”."
- "Do name important files, modules, and types. Do not directly link them (links go stale)."
- "Explicitly call-out architectural invariants. Often, important invariants are expressed as an absence of something"（例：model 層は view に依存しない）
- "Point out boundaries between layers and systems as well." / "After finishing the codemap, add a separate section on cross-cutting concerns."
- 詳細は別の文書か、コード内のドキュメントに書く。

### Inferences
- OpenAI は「相互リンクと鮮度を CI で検査」、matklad は「コードへの直接リンクはしない、同期しようとしない」。対象（文書間のリンクと、コードへのリンク）と前提（機械の検査の有無）が違うが、そのまま並べると矛盾して見える。

## 7. Microsoft Inside Track の仕様駆動開発

### Takeaway
2026-09-03 公開の、Microsoft Digital（社内 IT 部門）の【実践】紹介。GitHub Spec Kit を使い、先にチームで constitution を作り、仕様をコードと同じリポジトリで版管理する。テンプレート、ディレクトリ、記述例、定量的な結果は載っていない。

### Cited Findings
出典はすべて [Engineering the Frontier Firm: Sharing our AI-native approach to software development](https://microsoft.com/insidetrack/blog/engineering-the-frontier-firm-sharing-our-ai-native-approach-to-software-development)（2026-09-03、Neil Orint / David Hirning。日付は構造化データ datePublished でも確認）。
- "a living specification, which captures the business intent and acceptance criteria before implementation begins."
- 5つの柱："Spec as the source of truth" / "Living, executable artifacts" / "AI-assisted automation" / "Human validation and collaboration" / "Predictability and measurability"
- 仕様の中身："specifications that capture business goals, user requirements, edge cases, and acceptance tests. These specifications are version-controlled and continuously updated"
- constitution："before creating the specs, the team agrees on a constitution: A shared set of architectural principles, governance requirements, security standards, and development limitations that everyone adheres to." 作成と維持はアーキテクトの責任。
- ツールと流れ："Our teams use GitHub Spec Kit to support the process. This workflow includes six major stages:" Define the business problem and expected outcomes / Clarify ambiguities and unanswered questions / Create a technical implementation plan / Break work into traceable tasks / Validate alignment between requirements and plans / Implement and test the solution
- トレーサビリティと置き場所："teams can trace implementation decisions back to their related business requirements more easily" / "(Specs are version-controlled in the same repository to aid tracking and avoid confusion.)"
- 分割の単位："Smaller, focused specs generate outputs that are easier to review and validate ... breaking large requirements into multiple specs becomes a key practice"（Ajeya Kumar の発言）
- 人の役割：PM が仕様の所有者。"Engineers focus on validating intent, reviewing outputs, and refining requirements." / "Use AI to accelerate execution, not replace judgment."
- 結果の記述は定性的："generate code faster, accelerate testing, and move from idea to implementation more quickly" など。

### Inferences
- これは一部門の実践紹介で、Microsoft 全社の標準や、効果の測定結果ではない。

### Gaps
- 仕様の見出し構成、ファイル名、ディレクトリ、ID、記法、CI での検査、削減時間などの数値は記事にない。

## 8. Microsoft のほかの公式情報

### Takeaway
具体的な実物があるのは、ISE の支援チームのブログ（AGENTS.md の見出しと例、スキルの構成、アンチパターン）。Microsoft for Developers の記事は段階の定義まで。

### Cited Findings
【実践（顧客支援の案件）＋推奨】[Coordinating AI-Assisted Development with AGENTS.md and Skills](https://devblogs.microsoft.com/microsoft-frontier-company-engineering/ai-assisted-development-agents-skills-copilot-cli/)（Microsoft のブログ、2026-05-21。旧 URL の devblogs.microsoft.com/ise/... は 2026-12-28 時点で 404）
- "This post describes a pattern the ISE team applied on a customer engagement"
- "A well-structured AGENTS.md contains:" Project overview（What the product does, who it is for, deployment target）/ Architecture（The full folder structure with annotations）/ Tech stack（Languages, frameworks, versions）/ Coding conventions（Naming patterns, import ordering, error handling, test patterns）
- 例（原文の抜粋）：

```
# Project AI Agent Guidelines
> Instructions for GitHub Copilot and AI coding assistants.
## Project Overview
An environmental risk assessment platform. ...
## Architecture
project-root/
├── Frontend/           # Next.js 15 + React 19 + TypeScript (Turborepo)
...
├── Backend/            # Python 3.13 + FastAPI
│   └── src/
│       ├── main.py
│       ├── models/         # Domain models (dataclasses)
...
└── Infrastructure/     # Terraform + Go (Terratest)
## Coding Conventions
- Testing: Follow AAA pattern (Arrange-Act-Assert) with explicit section comments
- Architecture: SOLID principles — services depend on repository interfaces
- Imports: Use absolute imports from project root
- Error handling: Custom exception classes per domain
```
- スキル：`.github/skills/` の下に1スキル1ディレクトリ。中身は "When to use this skill / Prerequisites / Step-by-step instructions / Template code / Test generation"。
- 役割分担："AGENTS.md provides the “what” and “why” ... Skills provide the “how”"
- "Document usage in AGENTS.md. Add a short catalog section in AGENTS.md that lists available skills and when to use each one."
- 管理："Assign owners." / "Review changes through normal PRs." / "Version alongside the codebase. Avoid external wikis" / "Deprecate rather than delete."
- 強制：テスト（単体、結合、E2E）、CodeQL、lint（Ruff、Prettier、Checkov）を CI で実行。"Accelerate with AI, then verify through engineering rigor."
- アンチパターン："Overly broad scope." / "Brittle assumptions. Hard-coding file paths ..." / "Missing tests." / "Mixed concerns." / "Out-of-sync documentation."
- 限界："too vague and the output becomes generic or inconsistent, too verbose and it exceeds context windows" / "stale skills produce stale output" / コンテキストの制限で、局所的には正しいが他の依存を考慮しない出力があった。

【推奨】[Spec-Driven Development: A Spec-First Approach to AI-Native Engineering](https://developer.microsoft.com/blog/spec-driven-development-ai-native-engineering/)（Microsoft for Developers、2026-06-10、Apoorv Gupta）
- 段階："Constitution – Define principles, standards, and guardrails. / Specify – Capture requirements, scenarios, and acceptance criteria. / Clarify – Resolve ambiguity, dependencies, and edge cases. / Plan – Translate intent into architecture, flows, and constraints. / Tasks – Break the work into implementation-ready units. / Implement – ... / Validate – Verify that the output matches the spec."（Inside Track の「6段階」とは区切りが違う）
- "Good specs capture intent, constraints, and acceptance criteria, not just structure." / "Not every change needs the full lifecycle, so adoption should be right-sized." / "avoid over-specifying too early"
- 事例として、パラメータ化した仕様と差分だけの記述で、オンボーディングが "from 2–3 weeks to a few days" になったと書く（案件名や測定方法は示していない）。

【推奨（意見）】[DevOps Playbook for the Agentic Era](https://devblogs.microsoft.com/all-things-azure/agentic-devops-practices-principles-strategic-direction/)（Microsoft All things Azure、2026-04-15）
- リポジトリに明記すべきものとして、アーキテクチャのパターン、依存の方針、テストの規約、"file organization rules that define where new files should be placed and how they should be named"、セキュリティ要件を挙げる。"They need conventions to be explicit, machine-readable, and enforceable."
- 仕様の成熟度として "Structured Specs"（版管理し、受け入れ条件・制約・背景を書く）と "Living Specs"（コードとテストにリンクし、パイプラインで検証）を区別する。効果の記述に根拠データは示していない。

### Inferences
- ISE の記事の `gh copilot suggest "..."` の実行例は、現行の Copilot CLI（`copilot` コマンド）の動作と合わない可能性がある。資料に引用しないのが安全（本調査では裏取りしていない）。

### Gaps
- ISE Engineering Playbook（microsoft.github.io/code-with-engineering-playbook）は、設計文書や ADR を挙げていることを検索結果で確認しただけで、原文は読んでいない。AI 向けの構造の記述の有無は未確認。
- Microsoft Learn の SDD モジュールは取得したが、本ノートには使っていない（内容未精査）。

## 9. 両社の記事への批判、限界、反証

### Takeaway
OpenAI の記事は、本人たちが一般化と長期の保守性に留保を付け、Böckeler は機能の正しさの検証が書かれていないと指摘している。指示ファイル全般については、成功率を上げない、古い記述にエージェントが従う、という研究がある。

### Cited Findings
- OpenAI 自身の留保："This behavior depends heavily on the specific structure and tooling of this repository and should not be assumed to generalize without similar investment" / "What we don’t yet know is how architectural coherence evolves over years in a fully agent-generated system." — [Harness engineering](https://openai.com/index/harness-engineering/)
- Birgitta Böckeler（Thoughtworks）："What I am missing in the write-up is verification of functionality and behaviour." / "OpenAI do have a vested interest in us believing in AI-maintainable code" / 既存の古いコードベースへの後付けは割に合わない可能性。 — [Harness Engineering - first thoughts](https://martinfowler.com/articles/exploring-gen-ai/harness-engineering-memo.html)（2026-02-17）
- 指示ファイルの効果："providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average" / "while instructions in the context files are well followed by coding agents, repository overviews, although popular and recommended by model providers, are not helpful." — [arXiv:2602.11988](https://arxiv.org/abs/2602.11988)（2026-02-12 初版、2026-09-29 v3。査読の有無は未確認。要旨を確認）
- "Context strategy does not measurably move correctness on either agent"（Claude Code と Codex、17タスク、288回） — [arXiv:2607.27250](https://arxiv.org/abs/2607.27250)（要旨を確認）
- 古い指示ファイル："Without the sentence, 90.1% of the agents' choices followed the stale file." 40の Python プロジェクトで、指示ファイルと既存コードの規約が食い違う条件を作った実験。利用者の指示ファイルに「既存コードを優先する」1文を足すと改善。 — [arXiv:2610.30571](https://arxiv.org/abs/2610.30571)（2026-10-22、要旨を確認）

### Inferences
- 反証は主に「指示ファイル（リポジトリの概要）」についてで、仕様書・設計書の構造化の効果を直接測ったものではない。
- 概要やフォルダ一覧を AGENTS.md に書く ISE の推奨（"The full folder structure with annotations"）と、arXiv:2602.11988 の「リポジトリの概要は役立たない」、OpenAI の 9-11 の記事（毎回全体を読ませない）は緊張関係にある。資料で推奨を書くなら、この不一致を示すか、概要の列挙を勧めない。

### Gaps
- Microsoft Inside Track の記事を直接批判した一次情報は確認できなかった。
- 文書の見出し構成や ID が AI の出力品質を上げることを測定した両社の公式データは確認できなかった。

## 10. DS-930 の4原則との対応、調査観点12〜14、追加の観点（本資料としての整理）

### Takeaway
両社の実物は4原則に割り当てられるが、割り当ては本調査の整理で、両社はこの語を使っていない。

### Cited Findings
以下の根拠は、上の各節の引用と同じ出典（[Harness](https://openai.com/index/harness-engineering/)、[ExecPlan](https://developers.openai.com/cookbook/articles/codex_exec_plans)、[Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Astra の記事](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra)、[Inside Track](https://microsoft.com/insidetrack/blog/engineering-the-frontier-firm-sharing-our-ai-native-approach-to-software-development)、[ISE](https://devblogs.microsoft.com/microsoft-frontier-company-engineering/ai-assisted-development-agents-skills-copilot-cli/)）。

### Inferences
| DS-930 の原則 | 対応する実物（割り当ては推論） |
| --- | --- |
| ①構造化 | Harness の docs/ の分類と index.md、ExecPlan の固定の見出し、AGENTS.md の目次化 |
| ②文脈の明示 | リポジトリ外の知識を書く（Harness）、用語の定義・目的・Decision Log（ExecPlan）、constitution（Microsoft） |
| ③トレーサビリティ | 相互リンクの検査（Harness）、Progress と Decision Log（ExecPlan）、要件→タスクの追跡（Inside Track） |
| ④機械可読性 | Markdown・スキーマをリポジトリに置く、lint と CI で文書を検査（Harness） |

- 観点12（機能横断の文書）：OpenAI は docs/ 直下の横断文書（FRONTEND、RELIABILITY、SECURITY、core-beliefs）と AGENTS.md からの案内。Microsoft は constitution（Inside Track、for Developers）と AGENTS.md の規約（ISE）。データ構造定義の正本について、OpenAI のツリーは `generated/db-schema.md`（生成物）を置き、境界で検証させる。通信仕様のような共通データ構造の文書の実例は、両社の記事にない。
- 観点13（人間の閲覧）：OpenAI は Codex の読みやすさを第一にする。ExecPlan は、平易な散文で、人間の初心者も読める水準を目標にする（"a single, stateless agent -- or a human novice -- can read your ExecPlan"）。人向けの別版や閲覧ツールは、どの出典にもない。
- 観点14（開発プロセスの文書）：常時読み込むのは短い AGENTS.md（ビルドとテストのコマンド、レビューの期待）、手順はスキル、長い作業は ExecPlan、整形や lint で判定できることは CI（Codex AGENTS.md の "reserve formatting and lint checks for CI"）。
- 追加の観点：
  1. 指示の見直し（モデルが変わると過剰な指示が害になる。Astra の記事）
  2. 読み込みの容量の上限（32 KiB、スキル一覧の2%）。超えた分は読まれない
  3. 古い記述の害（arXiv:2610.30571）。鮮度の検査が構造化とは別に必要
  4. 文書の検証状態と所有者を持つ（Harness の verification status、ownership。ISE の Assign owners）
  5. 参照には「いつ読むか」を書く（Astra の記事）
  6. 「表や箇条書きが常によい」とは言えない反例：ExecPlan は散文を基本にする

### Gaps
- 要件番号や文書 ID の採番の実例は、今回の出典にはない（他の調査対象で補う必要がある）。
- EARS、Given/When/Then、Mermaid を使う指定は、今回の出典にはない。
