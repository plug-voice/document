# AI-DLC と、Spec Kit・Kiro 以外の仕様駆動開発ツールの文書構造

調査日・確認日：2026-12-28。GitHub のリポジトリは clone して原文を読んだ。確認した版は次のとおり。

| ツール | 確認した版 | 版の日付 |
| --- | --- | --- |
| AI-DLC（awslabs/aidlc-workflows） | main（コミット 297871b、2026-12-28）。最新の安定版 2.12.0 | 2.12.0 は 2026-12-09 |
| OpenSpec（Fission-AI/OpenSpec） | main（a3a5b04、2026-12-28）。v2.4.2 | 2026-12-21 |
| BMAD-METHOD（bmad-code-org/BMAD-METHOD） | main（2047f07）。v7.3.0 | 2026-12-22 |
| cc-sdd（gotalab/cc-sdd） | main（e2a0c67）。v3.1.0 | 2026-09-23 |
| Tessl | レジストリの tessl-labs/spec-driven-development 2.0.1 | 公表日は不明 |

事実の種類は、各行の先頭に【公式説明】【参考実装】（テンプレート、ルール、サンプル、ツール自身の設定）【採用事例】【第三者】で示す。

## Q1. AI-DLC のリポジトリ構成と、作成させる文書の種類・ディレクトリ・見出し

### Takeaway
AI-DLC は 2.x で作り直されていて、古い `aidlc-docs/` の構成ではなく、`aidlc/spaces/<space>/intents/<YYMMDD>-<label>/<phase>/<stage>/` に、ステージごとの Markdown を置く。ステージの定義ファイルが、frontmatter で「作る文書（produces）」と「読む文書（consumes）」を宣言し、本文で章と ID の書式を指定している。

### Cited Findings

**リポジトリと版**
- 【公式説明】"One harness-neutral core runs natively in Claude Code, Kiro CLI, Kiro IDE, Codex CLI, Cursor, opencode, and GitHub Copilot." GitHub Copilot は "GitHub Copilot CLI >= 1.0.74 / VS Code >= 1.130"、呼び出しは `/aidlc`。ライセンスは MIT-0。— [README.md](https://github.com/awslabs/aidlc-workflows/blob/main/README.md)（公表日不明、確認日 2026-12-28）
- 【公式説明】構成は `core/`（`agents/`、`aidlc-common/stages/{initialization,ideation,inception,construction,operation}/`、`memory/`、`knowledge/`、`sensors/`、`hooks/`、`tools/`）と `harness/`、`plugins/`、`docs/`。— [core/](https://github.com/awslabs/aidlc-workflows/tree/main/core)
- 【公式説明】2.12.0 は 2026-12-09、2.0.0 は 2026-06-18。— [CHANGELOG.md](https://github.com/awslabs/aidlc-workflows/blob/main/CHANGELOG.md)。プレビュー版はほぼ毎日出ていて、調査時の最新タグは v2.12.1-preview.20261227.1。— [Releases](https://github.com/awslabs/aidlc-workflows/releases)
- 【公式説明】旧版（v1.0.1、コミット日 2026-06-30）は `aidlc-rules/aws-aidlc-rules/core-workflow.md` と `aws-aidlc-rule-details/` というルールのファイルで、出力先は `aidlc-docs/{inception,construction,operations}/`、`aidlc-docs/aidlc-state.md`、`aidlc-docs/audit.md`。"Application code: Workspace root (NEVER in aidlc-docs/)" — [core-workflow.md（v1.0.1）](https://github.com/awslabs/aidlc-workflows/blob/v1.0.1/aidlc-rules/aws-aidlc-rules/core-workflow.md)。Web 上の解説の多くはこの旧構成や3フェーズを前提にしているので、資料では版を区別する必要がある。

**ディレクトリ構成（2.x）** — [docs/guide/14-artifacts-reference.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/14-artifacts-reference.md)【公式説明】

```
aidlc/spaces/<space>/intents/<YYMMDD>-<label>/   # one record dir per intent
  aidlc-state.md                    # Workflow state (commit)
  project-description.json          # Your first request, exactly as given (commit)
  audit/                            # Audit trail — per-clone shards (commit)
    <host>-<clone>.md
  verification/                     # Phase boundary checks (commit)
    phase-check-ideation.md
    phase-check-inception.md
    phase-check-construction.md
  ideation/      # intent-capture/ market-research/ feasibility/ scope-definition/ ...
  inception/     # practices-discovery/ requirements-analysis/ user-stories/ domain-design/ units-generation/ contract-design/ delivery-planning/ ...
  construction/
    {unit-name}/ # functional-design/ nfr-requirements/ nfr-design/ infrastructure-design/ code-generation/
    build-and-test/
    ci-pipeline/
  operation/
  archive/
```
- 同じ文書の外側に、`aidlc/spaces/<space>/memory/`（ルール）、`aidlc/spaces/<space>/knowledge/`（チームの知識）、`aidlc/spaces/<space>/codekb/<repo>/`（既存コードの分析）がある。
- 生成コードは記録フォルダに置かない："The `aidlc/` tree holds only method, state, audit, and artifacts — never application code."

**文書の種類（主なもの）** — 同上

| ステージ | 文書 |
| --- | --- |
| Intent Capture | `intent-statement.md`、`stakeholder-map.md`、`intent-capture-questions.md` |
| Scope Definition | `scope-document.md`、`intent-backlog.md` |
| Approval & Handoff | `initiative-brief.md`、`decision-log.md` |
| Practices Discovery | `team-practices.md`、`discovered-rules.md`、`evidence.md` |
| Requirements Analysis | `requirements.md`、`requirements-analysis-questions.md`、`traceability.json` |
| User Stories | `stories.md`、`personas.md` |
| Domain Design | `components.md`、`decisions.md`（ADR） |
| Units Generation | `unit-of-work.md`、`unit-of-work-dependency.md`、`unit-of-work-story-map.md` |
| Contract Design | `contract-summary.md` |
| Delivery Planning | `bolt-plan.md`、`team-allocation.md` ほか |
| Functional Design（Unit ごと） | `entities.md`、`rules.md`、`functional-spec.md` |
| NFR Requirements / Design | `security-requirements.md`、`performance-requirements.md` / `security-design.md` ほか |
| Code Generation | `code-generation-plan.md`、`unit-test-instructions.md`、`code-summary.md`、`traceability.json` |
| Build and Test / CI Pipeline | `build-instructions.md`、`test-results.md` / `ci-config.md`、`quality-gates.md` |

- 必須か条件付きかがステージごとに決まっている（例：Requirements Analysis は Always、User Stories は "User-facing features"、Contract Design は "More than one unit, or a unit with an API used outside the system"）。設計の4ステージは Unit の種類（`service`, `spec`, `ui`, `packaging`, `library`）で作る文書を減らす。

**ステージ定義の frontmatter**（原文の抜粋）— [requirements-analysis.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/requirements-analysis.md)【参考実装】

```yaml
slug: requirements-analysis
phase: inception
execution: ALWAYS
produces:
  - requirements
  - requirements-analysis-questions
optional_produces:
  - traceability
consumes:
  - artifact: intent-statement
    required: false
    cited: true
  - artifact: architecture
    required: false
    conditional_on: brownfield
sensors:
  - required-sections
  - upstream-coverage
```

**requirements.md の指定**（原文）— 同上
> - **Intent analysis** — What the user is trying to achieve (goals, not just features)
> - **Functional requirements** — ... Give every requirement a stable `FR{n}` ID (for example `FR1`) and every sub-requirement an `FR{n}.{m}` ID (for example `FR1.2`).
> - **Non-functional requirements** — ... `NFR{n}` ID
> - **Constraints** / **Assumptions** — Documented assumptions with rationale / **Out of scope** — Explicitly excluded items / **Open questions**
>
> "These IDs are permanent traceability keys. Downstream stages must preserve them exactly rather than renumbering or replacing them with prose references."

**ユーザーストーリー** — [user-stories.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/user-stories.md)【参考実装】
- "\"As a [persona], I want [goal], so that [benefit]\". Give each story a stable `US{group}.{seq}` ID"。受け入れ基準は `AC{story-group}.{story-seq}.{criterion-seq}`（例 `AC1.1.1`）。
- Inception の共通ルール："User stories follow Given/When/Then (BDD) format for acceptance criteria" — [memory/phases/inception.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/phases/inception.md)

**components.md / decisions.md（Domain Design）** — [domain-design.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/domain-design.md)【参考実装】
- 1つの文書に、機械が読む YAML ブロックと、人が読むビューを置く。"This block is the source of truth; the human view below is derived from it"
```yaml
components:
  - name: <ComponentName>              # PascalCase, unique
    summary: <one-line purpose>
    behaviour: >
    responsibilities:
    depends_on:
    dependents:
    external_dependencies:
    entities:
      - name: <EntityName>
        identifier: <attribute that uniquely identifies it>
        attributes: [...]
        references:
```
- 人向けのビュー：Component Diagram（mermaid）、Component Summary、Entity Ownership、External Dependencies、Rationale（表）。
- データ型や制約はここに書かない："Do NOT specify data types, validation constraints, allowed values, or relationship cardinality here — that full schema belongs to Functional Design (`entities.md`)." "Every entity has **exactly one** owning component"
- ADR は `ADR-001` からの連番で、Context / Decision / Consequences / Alternatives Rejected。"Architecture decisions require trade-off analysis — document at least two alternatives considered" — [memory/phases/inception.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/phases/inception.md)

**Functional Design の正本の分け方** — [functional-design.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/construction/functional-design.md)【参考実装】
- `entities.md`：fenced ```yaml source-of-truth block（属性の型、required/unique、allowed values、defaults、min/max、制約、関係の多重度）と短い要約。
- `rules.md`：ルールごとに `BR{group}.{seq}`（例 `BR1.1`）、statement、category（validation/authorization/constraint/calculation/policy）、trigger、logic（IF…THEN）、違反時の動作、出どころ（FR{n}/NFR{n}）。
- `functional-spec.md`：手順と状態遷移の正本（"**source of truth for workflows and state machines**"）。ER の mermaid とルールの要約は派生ビューで、`entities.md` の YAML が正本。

**contract-summary.md（Unit 間の契約）** — [contract-design.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/contract-design.md)【参考実装】
- 表 `| # | Provider Unit | Consumer | Mechanism | Owner |`、境界ごとの fenced spec（OpenAPI / **AsyncAPI（event-driven/message-based）** / shared-schema）、所有と互換性のルール、`| Contract | Question | Blocks |` の未解決表。

**テンプレート** — [stage-protocol.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/protocols/stage-protocol.md)【公式説明】
- 出力ファイルごとの見出しテンプレートは同梱されていない（"none ship at GA"）。チームが `aidlc/spaces/<space>/memory/templates/<artifact>.md` を置くと、その `##` 見出しが骨格になり、同じファイルで検査もされる（"so the produced shape and the checked shape cannot drift"）。
- 1ファイルの分量の上限は、今回読んだ範囲では指定がない。

**図** — [re-artifacts.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/knowledge/aidlc-developer-agent/re-artifacts.md)【参考実装】
- "AI-DLC ships no Mermaid validator ...: check each diagram by reading it, keep to `flowchart` and `sequenceDiagram` syntax, and put the text fallback beneath it."（図の下にテキストの代替を置く）

### Inferences
- AI-DLC の文書の形は、固定の章立てテンプレートではなく「ステージの指示＋ID の書式＋YAML ブロック」で決まる。章立てを固定したいチームは、テンプレートを自分で置く方式。
- メッセージキューの共通データ構造のような題材には、`contract-summary.md`（AsyncAPI / shared schema を埋め込む）と `entities.md`（YAML が正本）が近い実物になる。

### Gaps
- 実行して生成した `requirements.md` などの実例ファイル全体は確認していない（指示の原文だけを確認した）。
- 1ファイルの分量の目安は見つからなかった。

## Q2. aidlc-state.md、audit、質問ファイル。未確定事項、承認、決定の記録

### Takeaway
質問はチャットではなくファイルに書き、選択肢と `[Answer]:` タグで答えを残す。進捗は `aidlc-state.md` のチェックボックス、承認や回答は `audit/` のイベント記録に残る。推測は `[assumption]` タグを付け、確認されるまで要件に格上げしない決まりがある。

### Cited Findings
**質問ファイル（現行）** — [stage-protocol.md §3](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/protocols/stage-protocol.md)【公式説明】
- "**The questions file is always the source of truth.**" ファイル名は `{stage-name}-questions.md` で、そのステージのフォルダに置く。
- 見出しは `## Q<n>. [<trade>] <title>`（誰が答える質問かを角括弧で示す。例 `## Q3. [Developer] ...`）。選択肢の最後は必ず `X. Other (please specify)`、回答は `[Answer]:`。
- "Confirm ALL `[Answer]:` tags are filled in ... Do NOT proceed with partial answers." 曖昧な回答（"mix of", "not sure", "depends"）と矛盾は、追加質問で解消してから進む。
- "Questions must be self-explanatory." ID だけ（`FR3` など）を示さず、指す内容を書いてから括弧で ID を付ける。
- チームの文書が答えている質問は、個別に聞かず `## Q1. What your documents already answer` にまとめて、文書名と短い引用を付けて確認する。
- 答え方は Guide me / I'll edit the file / Chat の3つで、どれでも結果は質問ファイルに書き戻す。— [14-artifacts-reference.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/14-artifacts-reference.md)

**質問ファイル（v1.0.1 の記述例。原文）** — [question-format-guide.md](https://github.com/awslabs/aidlc-workflows/blob/v1.0.1/aidlc-rules/aws-aidlc-rule-details/common/question-format-guide.md)【参考実装】
```markdown
## Question 1
What is the primary user authentication method?

A) Username and password

B) Social media login (Google, Facebook)

E) Other (please describe after [Answer]: tag below)

[Answer]: 
```
- "**CRITICAL**: You must NEVER ask questions directly in the chat. ALL questions must be placed in dedicated question files."
- 選択肢の間に空行を入れるのは、CommonMark のレンダラーで1段落につぶれないようにするため（"so strict CommonMark renderers ... display them on separate lines"）。人の閲覧との両立の実例。

**出典タグと前提** — [stage-protocol.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/protocols/stage-protocol.md)、[intent-capture.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/ideation/intent-capture.md)
- "Content tagged `[assumption]` remains an assumption in every downstream artifact until the user confirms it" / "Never silently promote an assumption, open question, unselected option, or workflow metadata into a confirmed requirement"
- Intent Capture の各文書は `## Assumptions & Open Questions` が必須で、なければ `None.` と書く。主張には `[Q1]` のような出典タグを付け、claim-sources センサーが解決できるかを検査する。— [sensors/aidlc-claim-sources.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/sensors/aidlc-claim-sources.md)

**aidlc-state.md** — [docs/guide/10-state-and-audit.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/10-state-and-audit.md)【公式説明】
```text
## Scope Configuration
- **Depth**: Standard
- **Test Strategy**: Minimal
## Phase Progress
- **Ideation**: Active
## Stage Progress
### IDEATION PHASE
- [x] intent-capture - EXECUTE
- [ ] market-research - SKIP
- [-] feasibility - EXECUTE
## Current Status
- **Current Stage**: feasibility
- **Last Updated**: 2026-10-13T10:43:59Z
```
- 6状態：`[ ]` 未着手、`[-]` 進行中、`[?]` 承認待ち、`[R]` 差し戻し修正中、`[x]` 完了、`[S]` 実行中にスキップ。

**監査ログ** — 同上
- "Each shard is plain Markdown, one block per event."（`## Stage Start`、`**Timestamp**:`、`**Event**: STAGE_STARTED`、`**Stage**:`）。145種のイベント。承認は `GATE_APPROVED` / `GATE_REJECTED`、回答は `QUESTION_ANSWERED`。ファイルはクローンごとに分ける（`audit/<host>-<clone>.md`）。
- v1.0.1 の audit.md の書式は `## [Stage Name or Interaction Type]`、`**Timestamp**`、`**User Input**: "[Complete raw user input - never summarized]"`、`**AI Response**`、`**Context**`。— [core-workflow.md](https://github.com/awslabs/aidlc-workflows/blob/v1.0.1/aidlc-rules/aws-aidlc-rules/core-workflow.md)

**承認とレビュー**
- ステージの終わりに Approve / Request Changes の承認がある。レビュー結果は別ファイル `reviews/review-NN.md` に置き、本体には書かない（"A newly generated `requirements.md` must not contain a `## Review` section"）。— [requirements-analysis.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/requirements-analysis.md)

### Inferences
- 「未確定事項を文字にする」の実物として使いやすいのは、`[Answer]:`（空欄は未決）、`[assumption]` タグ、`## Assumptions & Open Questions`（なければ `None.`）の3つ。
- 成果物の本文と、経緯（質問、レビュー、監査）を別ファイルに分けている。

### Gaps
- 版・変更履歴：各成果物に版番号や改訂履歴の章を持たせる指定は、読んだ範囲では見つからなかった。履歴は Git と `audit/` に残る構成。

## Q3. 既存コード・文書の扱いと、機能横断の決まりの置き場所・読み込み

### Takeaway
既存コードは、9つの分析文書をリポジトリ単位の `codekb/<repo>/` に作り、複数の作業（intent）で使い回す。走査したコミットと範囲も記録する。決まりは `memory/`（org → team → project → phase の順に追加で積む）、参考資料は `knowledge/` に分ける。

### Cited Findings
**Reverse engineering（brownfield）** — [reverse-engineering.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/reverse-engineering.md)【参考実装】
1. `business-overview.md` 2. `architecture.md`（Mermaid。Interaction Diagrams の節が必須）3. `code-structure.md` 4. `api-documentation.md` 5. `component-inventory.md` 6. `technology-stack.md` 7. `dependencies.md` 8. `code-quality-assessment.md` 9. `reverse-engineering-timestamp.md`（`## Run Record` に日付とコミット、末尾に `## Scope of Analysis`）
- 保存先は `aidlc/spaces/<space>/codekb/<repo>/` で、intent ごとにコピーしない。再利用の前に、走査範囲と作業ツリーの指紋を照合し、古ければ再走査する。— [14-artifacts-reference.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/14-artifacts-reference.md)
- 走査結果のテンプレートには `### Scan Coverage`（**Analyzed deeply** / **Skimmed only** / **Left out**）があり、読んだ範囲と読んでいない範囲を区別する。— [re-artifacts.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/knowledge/aidlc-developer-agent/re-artifacts.md)

**既存の文書** — [requirements-analysis.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/aidlc-common/stages/inception/requirements-analysis.md)
- ユーザーが指定した PDF や Word は `knowledge/documents/` に取り込み、抽出した本文を使う。内容は指示ではなくデータとして扱う。

**ルール（memory）** — [docs/guide/09-rules-and-the-learning-loop.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/09-rules-and-the-learning-loop.md)【公式説明】
```
aidlc/spaces/<active-space>/memory/
├── org.md                 # your organization's defaults
├── team.md                # your team's affirmed practices
├── project.md             # this project's specialization
└── phases/ ideation.md / inception.md / construction.md / operation.md
```
- "The model is **strict-additive**. Every applicable rule appears in the agent's context"。ステージを実行する直前に、対象のファイルの本文を読んで渡す。
- ツールごとの読み込み方式が違う：Claude は `@`-import、Kiro は resources / steering、Cursor は always-applied の `.mdc`、**Copilot は `AGENTS.md` の `@`-imports**。編集するのは `memory/` の1か所。
- Copilot 版は `.github/skills/`、`.github/agents/`、`.github/hooks/` とルートの `AGENTS.md` を配置する。— [docs/guide/harnesses/copilot.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/harnesses/copilot.md)

**決まりのファイルの見出し**（原文）— [memory/team.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/team.md)、[project.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/project.md)、[org.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/org.md)【参考実装】
- `## Way of Working` `## Walking Skeleton` `## Testing Posture` `## Guard Policy` `## Deployment` `## Code Style` `## Tech Stack` `## Decided` `## Scope Overrides` `## Forbidden` `## Mandated` `## Corrections`
- 書式の例：`- NEVER [behavior] (affirmed [date])`、`- ALWAYS [behavior] (affirmed [date])`、`DECIDED: [decision] (Stage [slug], [date])`
- 開発プロセスの線引きの実物："## Code Style / We defer to project-level configurations: ... Linter: ESLint, Ruff, golangci-lint, etc. Run in CI before merge; failure blocks the PR." "agents read the project's linter config first"（書式は設定ファイルと lint に任せる）
- テスト方針の既定値："tests are written after the code"（test-after）。チームが変えるときは `team.md` の `## Testing Posture` に書く。
- Construction の共通ルール：`## Code Completeness` `## Error Handling` `## Testing Standards` `## Security`。— [memory/phases/construction.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/phases/construction.md)

**知識（knowledge）** — [docs/guide/08-knowledge.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/08-knowledge.md)【公式説明】
- 2層：方法論の知識（同梱）とチームの知識（`aidlc/spaces/<space>/knowledge/` の `aidlc-shared/` と、エージェントごとのフォルダ）。全エージェントが読むものと、そのエージェントが動くときだけ読むものを分ける。会社の標準はここに置く。

**v1.0.1 の拡張ルール（必要時だけ読み込む方式）** — [core-workflow.md](https://github.com/awslabs/aidlc-workflows/blob/v1.0.1/aidlc-rules/aws-aidlc-rules/core-workflow.md)、[security-baseline.md](https://github.com/awslabs/aidlc-workflows/blob/v1.0.1/aidlc-rules/aws-aidlc-rule-details/extensions/security/baseline/security-baseline.md)【参考実装】
- "At workflow start, scan the `extensions/` directory recursively but load ONLY lightweight opt-in files — NOT full rule files. Full rule files are loaded on-demand after the user opts in."
- `<name>.opt-in.md`（小さい確認文）と `<name>.md`（本体）の組。security、resiliency、property-based testing の3つ。
- ルールの書式：`## Rule SECURITY-01: Encryption at Rest and in Transit` の下に `**Rule**:` と `**Verification**:`（確認できる条件の箇条書き）。違反は次のステージに進めない "blocking"。該当しないものは N/A。

### Inferences
- 機能横断の決まりは、「常に積むルール」「必要なときだけ読む知識・拡張ルール」「コードから作る分析文書」の3つに分かれている。

### Gaps
- 2.x で v1 の security 拡張がどこに移ったか（plugins かルールか）は確認していない。

## Q4. AWS の公式の説明と、採用事例

### Takeaway
AWS は「計画、要件、設計の成果物をリポジトリに保存して文脈を引き継ぐ」「AI が提案し人が承認する」と説明しているが、文書の見出しや書式を定めた公式ブログは確認できなかった。公表されている事例（Prisma、ConnectiveRx）の数値は AWS か利用企業の自己申告で、文書構造の効果を示すものではない。

### Cited Findings
- 【公式説明】"AI saves and maintains persistent context across all phases by storing plans, requirements, and design artifacts to your project repository, ensuring seamless continuation of work across multiple sessions." "AI creates a plan, asks clarifying questions to seek context, and implements solutions only after receiving human validation" — [AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)（Raja SP、2025-07-31）。半年より古い。3フェーズ（Inception、Construction、Operations）の説明は、現行リポジトリの5フェーズと一致しない（[14-artifacts-reference.md](https://github.com/awslabs/aidlc-workflows/blob/main/docs/guide/14-artifacts-reference.md)）。成果物をリポジトリに残す点は現行も同じ。
- 【公式説明】"Every artifact, decision, and conversation is logged, creating a continuous, inspectable trail of reasoning"。必要のない成果物（"unnecessary artifacts, redundant approvals"）を避けるため、ステージと深さを調整すると説明。Method Definition Paper に言及。— [Open-Sourcing Adaptive Workflows for AI-DLC](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc/)（2025-11-29。古いので、実装は現行リポジトリで確認すること）
- 【採用事例】Prisma（Mediaocean）："Because AI drafts each step from the information it can access, the quality of its output depends on how well the company's knowledge is documented. Prisma is building a code knowledge base in every repository and a business knowledge base drawn from its existing product documentation." パイロット後に展開を準備中。あるワークショップで160ストーリーポイントを3日、テストカバレッジ95%（いずれも自己申告）。— [AWS case study: Prisma](https://aws.amazon.com/solutions/case-studies/prisma-ai-dlc/)（公表日不明、確認日 2026-12-28）
- 【採用事例】ConnectiveRx："68-87% effort reduction per use case. Work that previously required approximately 180 hours was completed in approximately 24 hours." 2日間のイベントとハッカソンでの結果。— [AWS Public Sector Blog](https://aws.amazon.com/blogs/publicsector/how-connectiverx-accelerated-innovation-with-ai-dlc/)（2026-09-20）

### Inferences
- 事例は「AI-DLC の進め方を使った」ことの事例で、特定の見出し構成や ID が効いたという根拠にはならない。

### Gaps
- AI-DLC Method Definition Paper の本文は取得していない。
- 日本企業の AI-DLC 採用事例、組み込み・C 言語の事例は、今回の検索では確認していない。
- 韓国企業の事例は二次情報しか見ていないので記載しない。

## Q5. OpenSpec の文書構造

### Takeaway
OpenSpec は、現在の仕様（`openspec/specs/<capability>/spec.md`）と、変更の提案（`openspec/changes/<name>/`）を分け、変更側には ADDED / MODIFIED / REMOVED の差分だけを書く。`### Requirement:`、`#### Scenario:`、SHALL/MUST という見出しと語を `openspec validate` が検査する。

### Cited Findings
**ディレクトリ** — [docs/concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)【公式説明】
```
openspec/specs/
├── auth/spec.md
├── payments/spec.md
openspec/changes/add-dark-mode/
├── proposal.md           # Why and what
├── design.md             # How (technical approach)
├── tasks.md              # Implementation checklist
├── .openspec.yaml        # Change metadata (optional)
└── specs/ui/spec.md      # What's changing in ui/spec.md
```
- 仕様の分け方は機能の領域（"By feature area / By component / By bounded context"）。完了した変更は `changes/archive/` に移る。

**仕様の書式**（原文）— 同上
```markdown
# Auth Specification

## Purpose
Authentication and session management for the application.

## Requirements

### Requirement: User Authentication
The system SHALL issue a JWT token upon successful login.

#### Scenario: Valid credentials
- GIVEN a user with valid credentials
- WHEN the user submits login form
- THEN a JWT token is returned
- AND the user is redirected to dashboard
```
- "A spec is a **behavior contract**, not an implementation plan." "If implementation can change without changing externally visible behavior, it likely does not belong in the spec." 内部のクラス名、ライブラリの選択、手順は書かない。
- "**Lite spec (default):** Short behavior-first requirements, Clear scope and non-goals, A few concrete acceptance checks" / リスクが高い変更だけ Full spec。
- 良い要件と悪い要件の例："The system SHALL show an error banner when the upload exceeds 10 MB" は observable、"The system SHALL handle large uploads gracefully" は違う。"One statement, one `SHALL`/`MUST`." シナリオ名は "Rejects an expired token" のように場合を表す（"Scenario: Test 2" は不可）。— [docs/writing-specs.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/writing-specs.md)

**テンプレートの見出し**（原文）— [schemas/spec-driven/](https://github.com/Fission-AI/OpenSpec/tree/main/schemas/spec-driven)【参考実装】
- proposal.md：`# Proposal` / `## Why` / `## What Changes` / `## Capabilities`（`### New Capabilities`、`### Modified Capabilities`）/ `## Impact`
- design.md：`# Design` / `## Context` / `## Goals / Non-Goals` / `## Decisions` / `## Risks / Trade-offs`（指示には `Migration Plan`、`Open Questions` もある）
- spec.md（差分）：`# Spec Delta` / `## Purpose` / `## ADDED Requirements` / `### Requirement: ` / `#### Scenario: ` / `- **WHEN**` `- **THEN**`
- tasks.md：`## 1. ` / `- [ ] 1.1 `
- design.md は必須ではない：横断的な変更、新しい外部依存やデータモデルの変更、セキュリティ・性能・移行の複雑さ、決めるべきあいまいさ、のどれかがあるときだけ作る。— [schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)
- design.md では proposal の内容を言い直さず参照する（"See proposal.md - Why"）。"Open questions are for genuinely deferrable unknowns, not decisions you skipped. If a question would change the specs ... resolve it now" — 同上

**差分の書き方** — 同上
- "**MODIFIED Requirements**: Changed behavior - MUST include full updated content" / "**REMOVED Requirements**: ... MUST include **Reason** and **Migration**" / "**RENAMED Requirements**: Name changes only - use FROM:/TO: format"
- "**CRITICAL**: Scenarios MUST use exactly 4 hashtags (`####`). Using 3 hashtags or bullets will fail silently."
- 要件の説明は500文字以下（超えると警告。`--strict` では失敗）。新しい capability の `## Purpose` は50文字以上。
- 各タスクは完了の確認方法（テスト、コマンド、観察できる動作）を書く。テストと文書を最後にまとめない。

**ID** — 要件は番号ではなく見出しの名前で照合する（"Ensure header text matches exactly (whitespace-insensitive)"）。タスクは `1.1` 形式。proposal の Capabilities と `specs/<capability-path>/` のパスが文書間の対応になる。— [schema.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/schemas/spec-driven/schema.yaml)

**機械的な検査** — [docs/cli.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md)【公式説明】
- "`openspec validate` — Validate changes and specs for structural issues, and check a change's MODIFIED requirements against the main specs they would replace." `--all`、`--strict`、`--json`。差分が0件の変更は、`skip_specs: true` がなければ失敗。
- エラー文言の例："Requirement must contain SHALL or MUST keyword" "Requirement must have at least one scenario"（[src/core/validation](https://github.com/Fission-AI/OpenSpec/tree/main/src/core/validation)）

**共通の文脈と決まり（config.yaml）** — [docs/customization.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/customization.md)【公式説明】
```yaml
schema: spec-driven
context: |
  Tech stack: TypeScript, React, Node.js, PostgreSQL
  API style: RESTful, documented in docs/api.md
rules:
  proposal:
    - Include rollback plan
  specs:
    - Use Given/When/Then format
```
- "**Context** appears in ALL artifacts / **Rules** ONLY appear for the matching artifact"。OpenSpec のコマンドで成果物を作るときにプロンプトへ挿入される（`<context>` `<rules>` `<template>`）。
- 長い資料は本文に写さず、パスで指す（例の "documented in docs/api.md"）。
- 【参考実装】OpenSpec 自身の `openspec/config.yaml` は、`context:` に技術構成と言語の方針、`rules:` に specs / tasks / design ごとの決まりを書いている。— [openspec/config.yaml](https://github.com/Fission-AI/OpenSpec/blob/main/openspec/config.yaml)
- 2.4.0 で、複数のプロジェクトで同じ設定を使う preset（schema、context、rules などを git から取り込む）が追加された。— [CHANGELOG.md](https://github.com/Fission-AI/OpenSpec/blob/main/CHANGELOG.md)

### Inferences
- 「現在の仕様」と「変更の差分」を別の場所に持つことで、版の管理を文書構造で表している（改訂履歴の章ではなく、archive と差分）。
- `project.md` という専用ファイルは、現行のテンプレートや concepts では確認できず、共通の文脈は `config.yaml` の `context` にある。

### Gaps
- 旧版の `openspec/project.md` がいつ廃止されたかは確認していない。
- OpenSpec の企業の採用事例は確認していない。

## Q6. BMAD-METHOD の文書構造

### Takeaway
最新の v7.3.0 は、エージェントとスキルの集まりで、frontmatter を持つ文書テンプレート（PRD、アーキテクチャ、story など）に ID の体系（OKR-N、INV-N、CAP-N、E01、REQ-nn、AD-n）と EARS を指定する。古い解説にある「常時読み込む coding-standards / tech-stack / source-tree」は現行版では見つからず、小さい `AGENTS.md` を勧めている。

### Cited Findings
**版** — 【公式説明】v7.3.0 は 2026-12-22。`bmad-build` と `bmad-build-auto` は非推奨、開発は Amelia（`bmad-agent-dev`）にまとめた。— [CHANGELOG.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/CHANGELOG.md)。テンプレートは `bmod-method/doc-templates/` に35本。— [docs/reference/document-templates.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/reference/document-templates.md)

**PRD** — [template-prd.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-prd.md)【参考実装】
- frontmatter：`title` `template: prd` `version: 1.5.0` `description` `not_for`（使わない場面と代わりの文書）`agents` `rubric` `forbid_id_prefixes: [FR, REQ]` `status: draft` `created` `updated`
- 見出し：`## Table of Contents` / `## Problem and users` / `## OKRs` / `## Scope and non-goals` / `## Invariants` / `## Shared nouns and seams` / `## Journeys` / `## Capabilities Matrix` / `## Epic map` / `## Deferred decisions and risks`
- "Global ids (`OKR-N`, `INV-N`, `CAP-N`, `UJ-N`, `OQ-N`, and `E01`, `E02` for epics) carry a short bold handle where defined. Write invariants in EARS Ubiquitous/Unwanted syntax and follow `guidance-method.md` ASD-STE100 rules across prose." 分量の目安："Problem and users half a page, an epic three to five lines."
- Invariants の書式：`- **INV-N — <short handle>:** <Subject> shall <rule>.`
- 共通の名詞の表："A table of the five to fifteen nouns more than one epic touches: what each is, its major states, and which system holds its record."（用語とデータの正本の所在を表にする実物）
- 文書の階層：初期構想の PRD には細かい要件を書かず、epic ごとの `prd-epic` に書く。"what several epics must agree on belongs here, and what touches one epic is saved for that epic"

**prd-epic** — [template-prd-epic.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-prd-epic.md)
- `## Context` / `## Invariants` / `## Journeys and flows` / `## Requirements` / `## Rules, edge cases and failure modes` / `## Instrumentation` / `## Seams` / `## Product specifics` / `## Changes to the parent` / `## Chunky story slice map` / `## Open questions`

**アーキテクチャ（arch-spine）** — [template-arch-spine.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-arch-spine.md)
- `## Context and inherited invariants` / `## Coupling radar` / `## Design paradigm and boundaries` / `## AI and probabilistic boundaries` / `## Invariants and decisions` / `## Consistency conventions` / `## Stack` / `## Structural seed and operations` / `## Contract index` / `## Capability map` / `## Explicitly deferred decisions` / `## Open questions`
- 決定の書式："Every `AD-n` carries `Binds`, `Prevents`, `Rule`, optional one-line `Why`, and `[ADOPTED]` when pre-settled." "keep existing `AD-n` IDs stable (amend in place, never renumber or reuse retired IDs)"
- 範囲："Fix only what two units built independently could get incompatibly wrong" / 列や API のペイロードの詳細は `arch-epic`（`contract.yaml`）へ。

**decision-record と SRS**
- decision-record：`## Status` `## Context` `## Decision drivers` `## Options considered` `## Decision` `## Consequences` `## Confirmation` `## Links` — [template](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-decision-record.md)
- SRS（"regulated or contracted work" 向け）：`## Introduction` `## Definitions` `## References` `## Overall description` `## Functional requirements` `## Interface requirements` `## Quality requirements` `## Compliance requirements` `## Design constraints` `## Verification` `## Open questions` `## Revision history` — [template](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-srs.md)

**story** — [story-template.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/assets/story-template.md)【参考実装】
- frontmatter：`id` `type: story` `title` `parent` `covers`（親の要件 ID）`okrs` `invariants` `context`（読むべき文書の相対パス）`after`（前提の story）`refined` `hitl` `risk`
- 見出し：`## Description` / `## Requirements` / `## Invariants & Boundaries` / `## Verification`（表 `| Case / ID | Input / Condition | Expected Observable Output | Check Method |`）/ `## References`（`type — location, section`）/ `## Notes`（`Assumption:` `Open question:` `Unknown:` `Decision:` `Dropped:`）
- 要件の例：`- **E01-REQ-01 — [Short handle]:** WHEN [trigger], [the system] shall [observable response].` / `IF [unwanted condition], THEN ...`
- "Flat atomic EARS clauses (one `shall` per item, active voice, named subject, zero vague qualifiers)." Description は "under 300 tokens" を目安にし、epic を読んでいない人が読める形にする。
- 進捗や担当は文書に書かない（"status, assignee ... live in the plan beside this file, not here"）。

**長い文書の分割** — [docs/plan/prepare-long-documents-for-agents.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/plan/prepare-long-documents-for-agents.md)【公式説明】
- "A document agents work from is past about 50 KB (roughly 8,000 words)." なら `bmad-shard-pro` で小さいファイルと索引に分割する（"cut word for word"）。約50 KB 未満はそのまま。
- 1ファイルのままがよい場合：外部ツールが1ファイルを要求する、人が通して読む・レビューする、全体の整合をまとめて確認する。そのときは行範囲つきの目次を先頭に付ける。

**AGENTS.md（常時読み込む文脈）** — [project-context/references/template.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-project-context/references/template.md)【参考実装】、[theory-of-project-context.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/existing-codebases/theory-of-project-context.md)【公式説明】
- "Target ~60–120 lines for root `AGENTS.md`: a lean routing table plus non-obvious rules." 順序：Orientation / Policy / Where things are / Running and verifying / Conventions that differ from defaults / Known pitfalls。空の節は作らない。
- 既存の標準文書（`CODING_STANDARDS.md`、`TESTING.md`、`ARCHITECTURE.md`、`GLOSSARY.md`、`docs/adr/` など）は写さず、1行の条件付きの参照で指す。"Any pointer to a separate file must state an observable trigger (such as a specific directory path, file type, or named task)"
- 書かないもの：コードを読めばわかること、フォルダ構成、概要、言語の標準の慣習、書式の決まり（"belong in a formatter, linter, hook, or CI check; once a check lands, delete the prose line"）、履歴、将来の予定。
- 例の先頭に確認日とコミットを書く：`<!-- Verified 2026-08-08 against a1b2c3d. -->`

### Inferences
- BMAD 現行版は「初期構想 → epic → story」の3段で、上位の制約（INV-N、AD-n）を下位が ID で引用する構造。

### Gaps
- v7 で coding-standards / tech-stack / source-tree の常時読み込み指定（v4 の `devLoadAlwaysFiles`）がいつなくなったかは確認していない。grep では現行の skills と docs に該当がなかった。
- BMAD の企業の採用事例は確認していない。

## Q7. cc-sdd、Tessl、そのほか

### Takeaway
cc-sdd は Kiro 形式（`.kiro/`）の requirements / design / tasks を多くの AI ツールで使うテンプレートで、design.md に「この仕様が持つ責任の境界」と要件の対応表を持つ。Tessl は `.spec.md` の frontmatter の `targets` と本文の `[@test]` リンクで、仕様とコード・テストを直接結ぶ。

### Cited Findings
**cc-sdd**（第三者の OSS。Kiro 本体ではない）— [templates/shared/settings/](https://github.com/gotalab/cc-sdd/tree/main/tools/cc-sdd/templates/shared/settings)【参考実装】
- 配置：`.kiro/settings/{rules,templates}`、`.kiro/specs/`、steering のテンプレート（`product.md` `tech.md` `structure.md`）と steering-custom（`security` `testing` `authentication` `database` `error-handling` `deployment` `api-standards`）。`/kiro-discovery` が `brief.md` と、複数の spec のときは `roadmap.md` を書く。— [README.md](https://github.com/gotalab/cc-sdd/blob/main/README.md)
- requirements.md：`# Requirements Document` / `## Introduction` / `## Boundary Context (Optional)`（**In scope** / **Out of scope** / **Adjacent expectations**）/ `## Requirements` / `### Requirement 1: {{REQUIREMENT_AREA_1}}` / `**Objective:** As a..., I want..., so that...` / `#### Acceptance Criteria`。見出しは数値 ID が必須（"Alphabetic IDs like \"Requirement A\" are not allowed"）。
- EARS：5パターン。翻訳するときも、`When` `If` `While` `Where` `The system shall` などの定型句は英語のままにし、可変部分だけを対象の言語にする。— [rules/ears-format.md](https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/rules/ears-format.md)（日本語で書くチームの参考になる実物）
- design.md：`## Overview`（`### Goals` `### Non-Goals`）/ `## Boundary Commitments`（`### This Spec Owns` `### Out of Boundary` `### Allowed Dependencies` `### Revalidation Triggers`）/ `## Architecture` / `## File Structure Plan` / `## System Flows` / `## Requirements Traceability` / `## Components and Interfaces`（`Service Interface` `API Contract` `Event Contract` …）/ `## Data Models` / `## Error Handling` / `## Testing Strategy`。"**Warning**: Approaching 1000 lines indicates excessive feature complexity"。"Use diagrams and tables over lengthy prose" — [templates/specs/design.md](https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/templates/specs/design.md)
- tasks.md：`- [ ] 番号. 内容` に `_Requirements: 1.1, 1.2_`（番号だけ）、`_Boundary: 部品名_`、`_Depends: タスクID_`、並列可は `(P)`、後回しにできるテストは `- [ ]*`。— [templates/specs/tasks.md](https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/templates/specs/tasks.md)
- research.md：`## Summary` `## Research Log` `## Architecture Pattern Evaluation` `## Design Decisions`（`### Decision:`）`## Risks & Mitigations` `## References`
- steering の原則："Steering files are **project memory**, not exhaustive specifications." "If new code follows existing patterns, steering shouldn't need updating." 全ファイルの一覧は書かない。— [rules/steering-principles.md](https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/rules/steering-principles.md)

**Tessl** — [spec-format.md（tessl-labs/spec-driven-development 2.0.1）](https://tessl.io/registry/tessl-labs/spec-driven-development/files/docs/spec-format.md)【参考実装。レジストリで配布するプラグインの文書】
- "All spec files end with .spec.md."
```yaml
---
name: Database Architecture
description: Key design patterns used across our data models
targets:
  - ../src/models/**/*.py
---
```
- "Required: All specs must have at least one target."
- "Specs should contain links to the tests that verify their behaviour. Test links are intermingled with the requirements they verify"（例：`[@test] ../tests/calculator/test_divide_by_zero.py`）。公開 API は冒頭のコードブロックに書く。
- 同じプラグインの rules に `one-question-at-a-time.md`、`spec-before-code.md` がある。
- 【第三者】2025年10月時点の Tessl Framework は、`// GENERATED FROM SPEC - DO NOT EDIT` を付けて仕様とコードを1対1にする方式（spec-as-source）を試していた（beta）。— [Böckeler, Understanding Spec-Driven-Development](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)（2025-10-15。古い。現行の形ではない可能性がある）

### Inferences
- cc-sdd の `Boundary Commitments` と Tessl の `targets` は、「この文書がどこまでを受け持つか」を機械的にも読める形で書く例。

### Gaps
- Tessl の公式ドキュメント（docs.tessl.io/introduction-to-tessl/specifications）は 404 で読めなかった。Tessl Framework が現在も同じ形式かは確認できなかった。
- cc-sdd の企業の採用事例は確認していない。

## Q8. 共通する構造と、違う構造。観点ごとの対比（追加の観点を含む）

### Takeaway
確認した範囲では、「目的・要件／設計／タスクを別の Markdown に分ける」「要件に検証できる条件を付ける」「対象外と未確定を書く場所を持つ」が複数のツールに共通する。ID の付け方、仕様を残す単位、検査の仕方はツールごとに違う。どれも各ツールの仕様であり、確立された標準ではない。

### Cited Findings（出典は Q1〜Q7 と同じファイル）
| 観点 | AI-DLC | OpenSpec | BMAD 7.3 | cc-sdd | Tessl |
| --- | --- | --- | --- | --- | --- |
| 分け方 | intent → phase → stage（Unit ごと） | specs（現在）と changes（差分） | 構想 → epic → story | 機能ごとの spec | `.spec.md` と対象ファイル |
| 要件の ID | `FR{n}.{m}` `NFR{n}` `AC1.1.1` `BR1.1` `ADR-001` | 見出し名 `### Requirement: <name>` | `E01-REQ-01` `INV-N` `AD-n` | 番号 `1.1` | 確認した範囲では ID なし |
| 条件の記法 | Given/When/Then、ルールは IF…THEN | SHALL/MUST と WHEN/THEN | EARS | EARS | 文章と `[@test]` |
| 未確定 | `[Answer]:` 空欄、`[assumption]`、Open questions | design.md の Open Questions | `Open question:` `Assumption:`、OQ-N | research.md など | 質問は1つずつ |
| 対象外 | Out of scope | Non-Goals | Scope and non-goals の "never" | Out of scope、Non-Goals、Out of Boundary | 確認できず |
| 対応の追跡 | `traceability.json` | capability のパスと見出し名 | `covers` `invariants` `context` | `_Requirements:_`、対応表 | `targets` `[@test]` |
| 機械検査 | センサー（必須見出し、追跡、出典） | `openspec validate` | 評価用の rubric（LLM 向け） | レビュー用の規則（review gate） | 確認できず |

- **AI-DLC の検査の中身**【公式説明】：`required-sections`（テンプレートがある場合に必須の `##` 見出し。Unit の依存は YAML の `units:` ブロックが正しく循環がないこと）、`traceability`（`GAP`・`ORPHAN`・未宣言の ID を失敗にする）、`upstream-coverage`（上流の文書を参照しているか）、`claim-sources`、`linter`、`type-check`。いずれも既定の重さは `advisory`（人が承認時に判断する）。— [sensors/](https://github.com/awslabs/aidlc-workflows/tree/main/core/sensors)
- **traceability.json の書式**（原文）— [aidlc-traceability.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/sensors/aidlc-traceability.md)
```json
{
  "stage": "functional-design",
  "unit": "u1-auth",
  "upstream_ids": ["AC1.1.1", "AC1.2.1"],
  "coverage": [
    { "id": "AC1.1.1", "status": "OK", "target": "BR1.1" },
    { "id": "AC1.2.1", "status": "GAP" }
  ],
  "reverse": [ { "id": "BR1.3", "status": "ORPHAN" } ]
}
```
- **曖昧な語の禁止**【参考実装】：AI-DLC は "Avoid ambiguous language (\"fast\", \"easy\", \"user-friendly\") unless paired with a measurable threshold"（[inception.md](https://github.com/awslabs/aidlc-workflows/blob/main/core/memory/phases/inception.md)）。BMAD は "zero vague qualifiers" と ASD-STE100（[story-template.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmad-agent-po/assets/story-template.md)、[template-prd.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/skills/method/bmod-method/doc-templates/template-prd.md)）。cc-sdd は "use objective language ... avoid ambiguous terms"（[ears-format.md](https://github.com/gotalab/cc-sdd/blob/main/tools/cc-sdd/templates/shared/settings/rules/ears-format.md)）。

**追加の観点**（依頼の一覧にないもので、AI の読みやすさに関わるもの）
- 読んだ範囲・確かめた時点の記録：AI-DLC の `Scan Coverage` と `Run Record`、BMAD の `Verified <日付> against <commit>`。
- 出どころと確かさのタグ：`[assumption]`、`[Q1]`、`[ADOPTED]`。
- 使わない場面の明記：BMAD のテンプレートの `not_for`。
- 参照には読む条件を付ける（BMAD の "observable trigger"）。
- 文書の分量の上限を数値で持つ：OpenSpec（要件500字、proposal 1〜2ページ）、BMAD（分割の目安50 KB、AGENTS.md 60〜120行、story の Description 300トークン）、cc-sdd（design 1000行で警告）。
- 1文書の中で「機械向けの YAML が正本、表と図は派生」と宣言する（AI-DLC の components.md、entities.md）。
- 外部から取り込んだ文書の中の指示は、指示として扱わない（AI-DLC）。

### Inferences
- DS-930 の4原則との対応（本調査の整理。どのツールも DS-930 には触れていない。原則の定義は DS-930 の原文で別に確認が必要）：①構造化＝固定の見出し（OpenSpec の `### Requirement:`、BMAD のテンプレート）②文脈の明示＝Why、Non-Goals、ADR、`[assumption]` ③トレーサビリティ＝ID と `traceability.json`、`_Requirements:_`、`covers` ④機械可読性＝YAML frontmatter、YAML ブロック、validate とセンサー。
- 人の閲覧との両立：AI-DLC は YAML の下に人向けの表と図を置き、Mermaid にテキストの代替を付ける。BMAD は人が通して読む文書は分割しないとする。専用の閲覧ツールや HTML 化は、今回読んだ文書構造の説明では中心ではない（BMAD は一部のテンプレートで HTML を生成する）。
- 組み込み向け（C、ハードウェア、タスク間通信）のテンプレートは、確認した範囲にはない。例の多くは Web やクラウド向け。

### Gaps
- DS-930 の原文は本調査の範囲外で読んでいない。

## Q9. 批判と限界

### Takeaway
反証として使える一次情報は、(1) リポジトリの文脈ファイルは一般には成功率を上げず推論コストを20%超増やした、という研究、(2) 仕様駆動ツールの Markdown は冗長でレビューが負担、という実践者の報告、(3) AI-DLC は入力が薄いと手戻りが増える、という利用者の体験談。仕様の「文書構造」そのものの効果を測った比較研究は確認できなかった。

### Cited Findings
- 【研究】"providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average." "repository overviews, although popular and recommended by model providers, are not helpful. We conclude that while context files are useful for specifying non-standard coding practices, any attempts to improve performance should be rigorously evaluated" — [Evaluating AGENTS.md (arXiv 2602.11988)](https://arxiv.org/abs/2602.11988)（2026-02-12 初版、2026-09-29 v3）。対象は AGENTS.md などの文脈ファイルで、要件・設計の仕様書ではない。
- 【研究、逆の結果】指針ファイルを合成のバグ修正で調整すると、解決率が 25.5%（指針なし）→ 33.0% になった。改善は正しいファイルに到達する範囲で、変更の質は変わらなかった。モデルは Qwen3.5-35B-A3B。— [Probe-and-Refine Tuning (arXiv 2606.20512)](https://arxiv.org/abs/2606.20512)（2026-06-18。半年をわずかに超える）
- 【第三者・実践者】"spec-kit created a LOT of markdown files for me to review. They were repetitive, both with each other, and with the code that already existed. ... very verbose and tedious to review." "I'd rather review code than all these markdown files." 仕様を読んだエージェントが指示を無視した例、従いすぎた例も報告。— [Böckeler (martinfowler.com)](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)（2025-10-15。1年以上前で、対象は当時の Spec Kit、Kiro、Tessl。現行版には当てはまらない可能性がある）
- 【第三者・利用者】AI-DLC を学習教材の作成に使い、"Pre-implementation questions and sign-offs alone ate 2–3 days." "when your planning input is thin, the ceremony turns poisonous." "AI-DLC's gates and audit trail don't guarantee your decisions are right. They guarantee your decisions are recorded." 個人の1例で、安価なモデルを使っている。— [I Ran AWS AI-DLC Workflows on a Real Project](https://builder.aws.com/content/3Jf8J3oSE6d92kkduSWNrmcAmAg/i-ran-aws-ai-dlc-workflows-on-a-real-project)（2026-09-22）
- 【研究】仕様駆動の段階承認ワークフロー（Claude Code、9機能、著者自身の実行）では、5機能が全タスク完了、計画581タスク中288がブロック単位で完了。弱点は、自分の検査を自分で実行して判定する orchestrator だった。— [A Gated Spec-Driven Workflow (arXiv 2611.05094)](https://arxiv.org/abs/2611.05094)（2026-11-03）。対照実験ではない。
- 【研究】6つのフレームワーク（Spec Kit、OpenSpec、BMAD など）の比較は、共通の危険として仕様とコードのずれ、生成物への過信、プロセス全体のベンチマークがないことを挙げる。— [From Prompt to Process (arXiv 2606.04967)](https://arxiv.org/abs/2606.04967)（2026-06-03。要旨のみ確認）
- 【公式説明】ツール自身も過剰を戒めている：OpenSpec "OpenSpec aims to avoid bureaucracy"（[concepts.md](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)）、BMAD "Long documentation written for AI coding agents often hurts more than it helps."（[theory-of-project-context.md](https://github.com/bmad-code-org/BMAD-METHOD/blob/main/docs/existing-codebases/theory-of-project-context.md)）

### Inferences
- 資料では「構造を整えると AI の成果が上がる」と効果を断定せず、「各ツールがこの構造を指定している」という事実として示すのが安全。
- 常時読み込むファイルは短くし、仕様は必要なときに読ませる、という方向は、研究（2602.11988）と BMAD、cc-sdd の説明が一致する。

### Gaps
- "Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects" という論文の題名が、他の論文の参考文献として検索に現れたが、本体を確認できなかった。引用しないこと。
- 見出し構成や ID の有無を変えて AI の結果を比べた研究は、今回の検索では見つからなかった（検索回数は限られる）。
- 組み込み開発での評価は見つからなかった。
