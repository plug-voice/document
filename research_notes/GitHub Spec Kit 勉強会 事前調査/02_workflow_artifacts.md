# GitHub Spec Kit のワークフロー、コマンド、作成されるファイルの仕様（2026年12月19日時点）

## 調べ方と版（先に読むこと）

- 調査日: 2026年12月19日。`github/spec-kit` の main ブランチ（コミット `ef49c03`、2026-12-17）を `git clone` し、docs/、templates/、extensions/、workflows/、CHANGELOG.md を原文で読んだ。
- 最新リリースは CHANGELOG.md 上で **1.5.1（2026-12-15）**。main の pyproject.toml は `1.5.2.dev0`。 — [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)、[pyproject.toml](https://github.com/github/spec-kit/blob/main/pyproject.toml)
- 「初期化後のフォルダツリー」は、main（1.5.2.dev0）の `specify` CLI を実際に実行して得た結果。1.5.1 のタグそのものではない（差は開発版の 1 リリース分）。
- `gh` による GitHub Releases の公開日の確認と、PyPI のページ確認は、環境の制限でできなかった。リリース日は CHANGELOG の見出しによる。
- 実際に AI エージェントが `spec.md` などを生成する実行はしていない（エージェントとサインインが必要）。生成物の中身は、テンプレートとコマンド定義の原文から記録した。
- 公式ドキュメントのサイト https://github.github.io/spec-kit/ の quickstart ページが、リポジトリの docs/quickstart.md と同じ内容であることは確認した（WebFetch、2026-12-19）。

## 1. インストールと初期化

### Takeaway
公式の推奨は、タグを固定した GitHub からのインストール（`uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@vX.Y.Z`）。PyPI の `specify-cli` からのインストールも公式の経路で、Quick Start は PyPI 版を使う。初期化は `specify init <名前> --integration <キー>`。旧版の `--ai` は廃止方向で、最新版は `--integration`。

### Cited Findings
- 前提: Linux/macOS/Windows、対応する AI コーディングエージェント、uv（推奨）または pipx、Python 3.11 以上、PowerShell 7 以上（PowerShell 用スクリプトを使うとき。Windows の既定のスクリプト種別）、Git（`git+https://` の URL からのインストールか、任意の Git 拡張を使うときだけ。PyPI からのインストールには不要） — [docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)
  - 原文: "Git on `PATH` when installing from a `git+https://` URL or using the optional Git extension. The PyPI install does not require Git."
- GitHub からの永続インストール（推奨）: `uv tool install specify-cli --from git+https://github.com/github/spec-kit.git@vX.Y.Z`（`v` を付ける。例 `v0.12.11`） — [docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- PyPI からのインストール: `uv tool install specify-cli` / `pipx install specify-cli` / `pip install specify-cli`。インストール済みの場合は更新されないので `uv tool install --force specify-cli` を使う。古い CLI（0.1.6 など）は現行リリースのプロジェクトを作れず、`specify init --integration ...` が `No such option: --integration` で失敗する — [docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- 1 回だけ使う場合（uvx）: `uvx --from git+https://github.com/github/spec-kit.git specify init <PROJECT_NAME>`、リリースの固定は `...git@vX.Y.Z`、Git 不要の PyPI 経由は `uvx --from specify-cli specify init <PROJECT_NAME>` — [docs/install/one-time.md](https://github.com/github/spec-kit/blob/main/docs/install/one-time.md)
- Quick Start は `uv tool install specify-cli`（PyPI）→ `specify init taskify --integration copilot` → `cd taskify` — [docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)
- `specify init [<project_name>]` のオプション: `--integration <key>`、`--integration-options`、`--script sh|ps|py`、`--here`、`--force`、`--allow-symlinks`、`--ignore-agent-tools`、`--preset <id>`。ほかに `--non-interactive`（CI 用。installation.md に記載） — [docs/overview/core.md](https://github.com/github/spec-kit/blob/main/docs/overview/core.md)、[docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- `--integration` を省略すると、対話端末では選択画面が出る。非対話（CI、パイプ）では GitHub Copilot が既定。`SPECKIT_INTEGRATION_DEFAULT` で既定を変えられる — [docs/overview/core.md](https://github.com/github/spec-kit/blob/main/docs/overview/core.md)
- `--script` は Windows が `ps`、それ以外が `sh` が既定（対話では選択）。`py`（Python 版）も選べる — [docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- 動作確認: `specify version`、更新の確認: `specify self check`、更新: `specify self upgrade`（upgrade.md の見出し "Recommended: `specify self upgrade`"） — [docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)、[docs/upgrade.md](https://github.com/github/spec-kit/blob/main/docs/upgrade.md)
- `--ai` フラグは `--integration` に置き換えられた（#2218 で deprecate、2026年4月〜5月ごろの CHANGELOG。#2359 で全ドキュメントを置換） — [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
- 実際に main の CLI で `specify init proj-copilot --integration copilot --script sh --ignore-agent-tools --non-interactive` を実行し、正常終了を確認した（CLI Version 1.5.2.dev0）。

### Inferences
- 読む人（Copilot を VS Code と Copilot CLI で使う）には、`uv tool install specify-cli` → `specify init <名> --integration copilot` を示すのが最短。社内の制限で PyPI や GitHub に届かない場合は air-gapped 手順（docs/install/air-gapped.md）がある。

### Gaps
- PyPI の `specify-cli` の最新版番号を PyPI のページで確認できていない（リポジトリ内の記述のみ）。
- Windows での PowerShell 5.1 は非推奨（1.5.1 の CHANGELOG「PowerShell 5.1 support is deprecated. The next minor release will require PowerShell 7 or later.」）。C 開発部門の環境が Windows の場合の影響は未確認。

## 2. 初期化で作成されるフォルダとファイル

### Takeaway
`specify init` は、`.specify/`（constitution、テンプレート、スクリプト、ワークフロー定義）と、選んだエージェント用のスキル（Copilot なら `.github/skills/speckit-*/SKILL.md`、Claude なら `.claude/skills/speckit-*/SKILL.md`）を作成する。`specs/` は init では作成されず、`/speckit-specify` で作成される。Git の初期化も init では行われない。

### Cited Findings
- 実測した `--integration copilot --script sh` のファイル一覧（main 1.5.2.dev0、`find` の結果）:
```text
.github/skills/speckit-analyze/SKILL.md
.github/skills/speckit-checklist/SKILL.md
.github/skills/speckit-clarify/SKILL.md
.github/skills/speckit-constitution/SKILL.md
.github/skills/speckit-converge/SKILL.md
.github/skills/speckit-implement/SKILL.md
.github/skills/speckit-plan/SKILL.md
.github/skills/speckit-specify/SKILL.md
.github/skills/speckit-tasks/SKILL.md
.specify/.gitignore
.specify/init-options.json
.specify/integration.json
.specify/integrations/copilot.manifest.json
.specify/integrations/speckit.manifest.json
.specify/memory/.constitution-template.json
.specify/memory/constitution.md
.specify/scripts/bash/{check-prerequisites.sh, common.sh, create-new-feature.sh, markdown_sections.py, resolve-template.sh, setup-plan.sh, setup-tasks.sh}
.specify/templates/{checklist-template.md, constitution-template.md, plan-template.md, spec-template.md, tasks-template.md}
.specify/workflows/speckit/workflow.yml
.specify/workflows/workflow-registry.json
```
  — 自分で実行して取得（2026-12-19）。`.git/` も `specs/` も作られなかった。
- `--integration claude` の場合は、スキルが `.claude/skills/speckit-*/SKILL.md`（同じ 9 つ）になり、`.specify/` の構成は同じ（`.specify/integrations/claude.manifest.json`）— 自分で実行して取得。
- 公式の記述（Copilot の既定の配置）: "Skills are installed as `.github/skills/speckit-<command>/SKILL.md`." — [docs/integrations/copilot.md](https://github.com/github/spec-kit/blob/main/docs/integrations/copilot.md)
- スクリプトは `--script` に応じて `.specify/scripts/bash/`、`.specify/scripts/powershell/`、`.specify/scripts/python/` のいずれか — [docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- `.specify/.gitignore` は `feature.json`（現在の機能を指すポインタ）と、拡張の `local-config.yml` を Git 管理から除外する。constitution、テンプレート、スクリプトは共有対象 — [docs/overview/core.md](https://github.com/github/spec-kit/blob/main/docs/overview/core.md)
- `init-options.json` の中身（実測）: `ai`、`ai_skills: true`、`allow_symlinks`、`feature_numbering: "sequential"`、`integration`、`script`、`speckit_version`。`integration.json` は `installed_integrations`、`default_integration`、`invoke_separator: "-"` を持つ — 自分で実行して取得
- 初期の `.specify/memory/constitution.md` は、`[PROJECT_NAME]`、`[PRINCIPLE_1_NAME]`〜`[PRINCIPLE_5_NAME]`、`[SECTION_2_NAME]`、`[SECTION_3_NAME]`、Governance、`**Version**: [CONSTITUTION_VERSION] | **Ratified**: ... | **Last Amended**: ...` というプレースホルダーのテンプレート — 実測、[templates/constitution-template.md](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
- `.specify/workflows/speckit/workflow.yml` は init で入る（"Full SDD Cycle"、id: speckit、version 1.0.2、`specify → plan → tasks → implement with review gates`）— 実測
- 旧版との違い: 古い記事の `.github/prompts/*.prompt.md` や `.claude/commands/` ではなく、Copilot の既定は `.github/skills/`（#3976「default integration to skills」、0.16.0、2026-08-05）。Copilot のスキルは model/user 両方から呼び出せる。`--integration-options="--no-model-invocation"` で user-invocable のみにできる — [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)、[docs/integrations/copilot.md](https://github.com/github/spec-kit/blob/main/docs/integrations/copilot.md)。「commands レイアウト」（`.agent.md`/`.prompt.md`）も残っている（copilot.md の記述）。
- 機能ごとのファイル（`specs/...`）は init 後に各コマンドが作成する（次節以降）。

### Inferences
- 勉強会では、init 直後のツリーを図にするなら `.specify/`（memory、templates、scripts、workflows）と `.github/skills/`（9 つのスキル）の 2 系統に絞ると足りる。

### Gaps
- 1.5.1 のタグでの init 結果は未取得（main の開発版で取得）。
- VS Code と Copilot CLI が `.github/skills/` のスキルを実際に読み込んで `/speckit-specify` を実行できることは、Copilot にサインインできないため手元では確認していない（公式 docs の記述のみ）。

## 3. コマンドの一覧、順序、必須と任意

### Takeaway
コアのコマンドは 9 つ: constitution、specify、clarify、plan、checklist、tasks、analyze、implement、converge。公式の順序は `constitution → specify → clarify → plan → checklist → tasks → analyze → implement → converge`。「`specify` だけが `plan` の前に必須」で、clarify / checklist / analyze は任意の品質ゲート。`/speckit.taskstoissues` はコアから削除され、`github` 拡張に移った。

### Cited Findings
- コマンド一覧の表（Command / Agent skill / Purpose）— [docs/reference/agentic-sdd.md](https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md):
  - `/speckit.constitution`（`speckit-constitution`）Establish or update project principles
  - `/speckit.specify`（`speckit-specify`）Define requirements and user stories
  - `/speckit.plan`（`speckit-plan`）Create the technical implementation plan
  - `/speckit.tasks`（`speckit-tasks`）Break the plan into actionable tasks
  - `/speckit.implement`（`speckit-implement`）Execute the tasks
  - `/speckit.converge`（`speckit-converge`）Assess implementation against the artifacts and append remaining work
  - `/speckit.clarify`（`speckit-clarify`）Resolve ambiguity before planning（"optional quality gate; formerly `/quizme`"）
  - `/speckit.analyze`（`speckit-analyze`）Check artifact consistency after tasks and before implementation（optional quality gate）
  - `/speckit.checklist`（`speckit-checklist`）Generate requirements-quality checklists（optional quality gate）
- 公式の順序（原文）: "The commands are designed to run in order, but only `/speckit.specify` is strictly required before `/speckit.plan`. The clarify, checklist, and analyze commands are quality gates you add for anything with meaningful ambiguity." — [docs/reference/agentic-sdd.md](https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md)
  - 順序の図: `/speckit.constitution -> /speckit.specify -> /speckit.clarify -> /speckit.plan -> /speckit.checklist -> /speckit.tasks -> /speckit.analyze -> /speckit.implement -> /speckit.converge`（同ページ）
- Quick Start の 2 つの経路 — [docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md):
  - Shorter path（小さい機能）: specify → plan → tasks → implement → converge
  - Full path（本番向け）: constitution（プロジェクトごとに 1 回）→ specify → clarify → plan → checklist → tasks → analyze → implement → converge
  - 原文: "Establish a constitution once per project with `/speckit-constitution` before starting either path."
- 表記: Copilot の既定（skills モード）は `/speckit-specify`（ハイフン）。ドキュメントの参照表記は `/speckit.specify`（ドット）。Codex などは `$speckit-specify`、Kimi は `/skill:speckit-specify` — [docs/integrations/cli.md](https://github.com/github/spec-kit/blob/main/docs/integrations/cli.md)（"Command Invocation" の表）
- init 直後の Next Steps 画面（実測）: `/speckit-constitution`、`/speckit-specify`、`/speckit-plan`、`/speckit-tasks`、`/speckit-implement`、`/speckit-converge` を主コマンド、`/speckit-clarify`、`/speckit-analyze`、`/speckit-checklist` を "Enhancement Skills (optional)" として表示。
- 各コマンドの位置づけ（Quick Start、agentic-sdd.md、コマンド定義 templates/commands/*.md の原文より）:
  - **constitution**: 原則を引数で渡す。`.specify/memory/constitution.md` を作成・更新し、セマンティックバージョニング（MAJOR/MINOR/PATCH）と Sync Impact Report（HTML コメント）を付ける。「Write only `.specify/memory/constitution.md`」— [templates/commands/constitution.md](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
  - **specify**: 自然言語の説明から `specs/<番号>-<短い名前>/spec.md` と `checklists/requirements.md` を作成。what/why に集中し、技術スタックは書かない — [templates/commands/specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
  - **clarify**: 最大 5 問の質問をして、回答を `spec.md` の `## Clarifications` > `### Session YYYY-MM-DD` に追記する。plan の前に実行する想定 — [templates/commands/clarify.md](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)、agentic-sdd.md（"Asks up to five targeted questions"）
  - **plan**: `plan.md`（Phase 0 で `research.md`、Phase 1 で `data-model.md`、`contracts/`、`quickstart.md`）。引数に技術スタックを渡す。"Command ends after Phase 1 design." — [templates/commands/plan.md](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
  - **checklist**: `checklists/<名前>.md`（"unit tests for your requirements"）。実装の確認ではなく、要件の品質を確認するもの。`[x]` はレビュー担当者が要件の品質基準を満たすと判断した印 — agentic-sdd.md
  - **tasks**: `tasks.md`。Setup → Foundational → ユーザーストーリーごとのフェーズ → Polish。`plan.md` と `spec.md` が必須入力、`data-model.md`、`contracts/`、`research.md`、`quickstart.md` は任意 — [templates/commands/tasks.md](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)
  - **analyze**: **読み取り専用**。`spec.md`、`plan.md`、`tasks.md` の矛盾・抜けを報告する。ファイルは編集しない。constitution との矛盾は常に CRITICAL — agentic-sdd.md、[templates/commands/analyze.md](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)（"Constitution conflicts are automatically CRITICAL"）
  - **implement**: `tasks.md` を依存順に実行する。実行前に checklists の未チェック項目を確認し、未チェックがあれば「続けるか」を尋ねる。チェックマークは変更しない — agentic-sdd.md、[templates/commands/implement.md](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)
  - **converge**: 実装とコードベースを spec/plan/tasks と照らし、抜けがあれば `tasks.md` に Convergence セクションとしてタスクを追記する（**append-only**。コードは編集しない）。`implement` の後にだけ実行。「Converged」になるまで implement と converge を繰り返す — agentic-sdd.md
- `specify`、`plan`、`tasks`、`implement` は `.specify/workflows/speckit/workflow.yml` でも定義され、仕様と計画の後にレビューゲートが入る（第 5 節）。
- `taskstoissues`: 1.3.0（2026-11-03）で「feat!: remove taskstoissues from core (#5053)」。それ以前に 1.0.13（2026-09-29）で bundled の `github` 拡張が追加され（#4488）、1.1.3（2026-10-09）でコアの taskstoissues を deprecate（#4879）。現在のコマンド名は拡張の `speckit.github.taskstoissues`（"Convert tasks from tasks.md into dependency-ordered GitHub issues"）。要件: git と github-mcp-server — [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)、[extensions/github/extension.yml](https://github.com/github/spec-kit/blob/main/extensions/github/extension.yml)。この拡張がプロジェクトに最初から入るかは確認していない（init の実測ツリーには `extensions/` がない）。
- `converge` は 0.11.2（2026-06-18、#3001）で追加。ドキュメント化は #3181。古い記事（2026年6月より前）には存在しない。
- ほかに最新版で追加された拡張由来のコマンド: `/speckit-bug-assess`（bug 拡張）など。bugfix は `assess → fix → test`、成果物は `.specify/bugs/<slug>/assessment.md` — [docs/guides/bugfix.md](https://github.com/github/spec-kit/blob/main/docs/guides/bugfix.md)。勉強会の主題（SDD）には不要。

### Inferences
- 「仕様 → 計画 → タスク → 実装」は公式の順序の骨格と一致するが、最新版はこの後ろに converge（実装の後の確認）、前に constitution と clarify が付く。勉強会の図は「必須 4 つ + 任意の品質ゲート + 前後」の形が公式の記述に最も近い。
- agentic-sdd.md は「`specify` だけが plan の前に必須」と言うが、`tasks` のコマンド定義は `plan.md` と `spec.md` を必須入力にしている。つまり実質は specify → plan → tasks → implement が必須の鎖で、constitution は必須とは書かれていない（Quick Start は "once per project" と書くので、事実上、最初に実行する想定）。

### Gaps
- constitution を実行せずに specify/plan を実行した場合の動作（エラーか、テンプレートのまま進むか）は確かめていない。コマンド定義は "IF EXISTS: Load /memory/constitution.md" で、存在すれば読む書き方。
- `specify init` 時に github 拡張や git 拡張が自動で入るかは、実測の結果入っていない（`extensions/` なし）。

## 4. 作成されるファイルとテンプレート

### Takeaway
機能ごとのフォルダ `specs/<番号>-<短い名前>/` に、spec.md（何を・なぜ）、plan.md（どう作るか）、research.md / data-model.md / contracts/ / quickstart.md（plan が作る設計資料）、tasks.md（作業の一覧）、checklists/（要件の品質確認）が作成される。曖昧な点は spec.md に `[NEEDS CLARIFICATION: ...]` として最大 3 つ残り、質問で解消される。

### Cited Findings
- フォルダ構成（plan-template.md の原文）:
```text
specs/[###-feature]/
├── plan.md              # /speckit.plan command output
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output (/speckit.tasks - NOT created by /speckit.plan)
```
  — [templates/plan-template.md](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)。このほか `spec.md`（specify）と `checklists/`（specify が `requirements.md`、checklist コマンドがその他）が作られる（コマンド定義より）。
- **spec.md**（spec-template.md の見出し）: Feature Specification / User Scenarios & Testing（mandatory。User Story 1〜、Priority P1/P2/P3、Why this priority、Independent Test、Acceptance Scenarios の Given/When/Then）/ Edge Cases / Requirements（Functional Requirements: FR-001〜、Key Entities）/ Success Criteria（Measurable Outcomes: SC-001〜）/ Assumptions。ヘッダーに Feature Branch、Created、Status: Draft、Input — [templates/spec-template.md](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
- **`[NEEDS CLARIFICATION]`**: specify のコマンド定義は「`[NEEDS CLARIFICATION: specific question]` を付けるのは、スコープやユーザー体験に大きく影響し、複数の解釈があり、妥当な既定値がない場合だけ。**最大 3 つ**」「優先順位: scope > security/privacy > user experience > technical details」「それ以外は妥当な既定値で推測し、Assumptions に書く」と定める。残った場合は、選択肢の表（Option A/B/C/Custom）でユーザーに尋ね、回答で置き換える — [templates/commands/specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- **checklists/requirements.md**: specify が作成する組み込みの spec 品質チェックリスト（Content Quality、Requirement Completeness、Feature Readiness の項目）。clarify が評価状態を更新できる。checklist コマンドが作る独立したチェックリストとは別 — specify.md、agentic-sdd.md
- **plan.md**（plan-template.md の見出し）: Summary / Technical Context / Constitution Check（"GATE: Must pass before Phase 0 research. Re-check after Phase 1 design."）/ Project Structure（Documentation、Source Code。Option 1 単一プロジェクト、Option 2 Web、Option 3 モバイル + API）/ Complexity Tracking — [templates/plan-template.md](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
- **research.md**: Technical Context の `NEEDS CLARIFICATION` を調査して解決し、"Decision / Rationale / Alternatives considered" で書く（plan.md のコマンド定義 Phase 0）
- **data-model.md**: エンティティ、フィールド、関係、検証ルール、状態遷移（Phase 1）
- **contracts/**: 外部に公開するインターフェース（API、CLI のコマンド仕様、ライブラリの公開 API など）の契約。内部だけのプロジェクトでは省略（Phase 1）。原文: "Skip if project is purely internal (build scripts, one-off tools, etc.)"
- **quickstart.md**: 機能が end-to-end で動くことを確認する、実行可能な検証シナリオ。実装コードは書かない（Phase 1）
- **tasks.md**（tasks-template.md）: 形式 `- [ ] [TaskID] [P?] [Story?] Description with file path`（`[P]` は並列実行可）。Phase 1 Setup、Phase 2 Foundational、Phase 3〜 各ユーザーストーリー（Priority 順、MVP は P1）、Phase N Polish & Cross-Cutting。テストは「要求された場合だけ」生成（OPTIONAL）。Dependencies & Execution Order、Parallel Example、Implementation Strategy（MVP First、Incremental Delivery）も含む — [templates/tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)、[templates/commands/tasks.md](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)
- **checklists/<名前>.md**（checklist-template.md）: 見出し "[CHECKLIST TYPE] Checklist: [FEATURE NAME]"、カテゴリごとの `- [ ] CHK001 <要件の確認項目>`。チェックはレビュー担当者の判断で、implement は状態を読むだけで変更しない — [templates/commands/checklist.md](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md)
- **constitution.md**: `.specify/memory/constitution.md`。Core Principles（原則 1〜5）、追加の章 2 つ、Governance、Version / Ratified / Last Amended — 実測と constitution-template.md

### Inferences
- 組み込み機器（C）の読み手には、`contracts/` の例が Web API 中心なので、「外部に公開するインターフェース（関数のヘッダ、通信仕様など）」と言い換える余地がある。ただし公式の原文は "public APIs for libraries, command schemas for CLI tools, endpoints for web services, grammars for parsers, UI contracts for applications"。C 言語のヘッダや通信仕様を contracts に書く例は、原文にはない（推測）。

### Gaps
- 実際に生成された spec.md / plan.md / tasks.md のサンプル（エージェント実行後）は取得していない。ドキュメントの実例は、公式の community walkthroughs（docs/community/walkthroughs.md）にあるが、今回は内容を確認していない。

## 5. 機能フォルダ、ブランチ、Git なしの扱い

### Takeaway
機能フォルダは `specs/<番号>-<短い名前>/`（番号は 3 桁の連番が既定、`feature_numbering: "timestamp"` なら `YYYYMMDD-HHMMSS`）。現在の機能は Git のブランチではなく `.specify/feature.json` で決まる。Git の初期化とブランチ作成は、**opt-in の git 拡張**（`specify extension add git`）の役割に変わった。Git なしでも使える。

### Cited Findings
- 原文: "Spec Kit tracks the active feature by the feature directory recorded in `.specify/feature.json` (overridable with the `SPECIFY_FEATURE_DIRECTORY` environment variable). Commands resolve the feature from that state, **not** from the checked-out Git branch — no Git required. The opt-in **git** extension adds numbered feature branches (e.g. `001-feature-name`) ..." — [docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)
- 番号の付け方（原文の要約）: `.specify/init-options.json` の `feature_numbering`（`"sequential"` なら `specs/` の既存フォルダを見て次の 3 桁、`"timestamp"` なら `YYYYMMDD-HHMMSS`）。名前は 2〜4 語の短い名前（例 `003-user-auth`）— [templates/commands/specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)。specify は `.specify/feature.json` に `{"feature_directory": "specs/003-user-auth"}` を書き、以降のコマンドがそれを参照する。
- 「The spec directory name and the git branch name are independent — they may be the same but that is the user's choice」— specify.md
- git 拡張: `specify extension add git`。提供するコマンドは `speckit.git.feature`（機能ブランチ作成）、`validate`、`remote`、`initialize`、`commit`。フックは `before_constitution`（Git リポジトリ初期化）、`before_specify`（ブランチ作成。optional: false）、`before_clarify`/`before_plan`/`before_tasks`/`before_implement` などで任意の自動コミットを提案 — [extensions/git/extension.yml](https://github.com/github/spec-kit/blob/main/extensions/git/extension.yml)
- 変更の時期: 「feat: make git extension opt-in and remove --no-git at v0.10.0 (#2873)」（0.10.0、2026-06-09）。それ以前は init が Git を初期化し、specify が機能ブランチを自動作成していた（`--no-git` が存在した）— [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
- 環境変数: `SPECIFY_FEATURE_DIRECTORY`（機能フォルダを上書き）、`SPECIFY_FEATURE`（表示用のラベル）、`SPECIFY_INIT_DIR`（モノレポで project root を指定）、`SPECIFY_FEATURE_NO_PERSIST` — [docs/overview/core.md](https://github.com/github/spec-kit/blob/main/docs/overview/core.md)

### Inferences
- 古い記事の「`/speckit.specify` を実行すると自動で `001-xxx` ブランチが作られる」は、2026年6月（0.10.0）以降の最新版には当てはまらない。ブランチが要る場合は git 拡張を入れる。

### Gaps
- 0.10.0 より前の挙動を、旧版のコードで確かめてはいない（CHANGELOG の記述による）。

## 6. constitution の役割と、ほかのコマンドからの使われ方

### Takeaway
constitution はプロジェクトの原則（`.specify/memory/constitution.md`）。plan、tasks、implement、clarify、specify、analyze が実行のたびに読み込む。plan は Constitution Check のゲートに使い、analyze は違反を常に CRITICAL と扱う。

### Cited Findings
- 原文（agentic-sdd.md）: "the guiding principles that every later phase is evaluated against"。
- plan: Constitution Check を constitution から埋め、"Evaluate gates (ERROR if violations unjustified)"、Phase 1 の後に再評価。違反は plan-template の Complexity Tracking に理由を書く — [templates/commands/plan.md](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
- specify、clarify、tasks、implement、checklist: いずれも "IF EXISTS: Load `/memory/constitution.md`"（任意の入力として読む）— 各コマンド定義
- analyze: constitution は "non-negotiable"。矛盾は自動で CRITICAL。変更が必要なら別に constitution を更新する — [templates/commands/analyze.md](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)
- 最新版の動作変更: `/constitution` はテンプレートや他のコマンドファイルを書き換えない（#3790）。constitution.md と Sync Impact Report だけを書く。plan、tasks、analyze が実行時に constitution を読む（runtime resolution）— [docs/upgrade.md](https://github.com/github/spec-kit/blob/main/docs/upgrade.md)（"Behavior change: `/constitution` no longer propagates into templates"）。古い記事の「constitution がテンプレートに反映される」説明は当てはまらない。
- 既存プロジェクトでの指針: 既に成り立っている原則や合意済みの原則だけを書く。"Do not invent standards merely to fill the constitution template." — [docs/how-to/existing-projects.md](https://github.com/github/spec-kit/blob/main/docs/how-to/existing-projects.md)
- constitution を feature の成果物（specs/）とは別に持つ（"constitution-only model"）。feature の成果物を残すか消すかはチームの選択 — [docs/how-to/persisting-specs.md](https://github.com/github/spec-kit/blob/main/docs/how-to/persisting-specs.md)（`specs/` を gitignore する選択肢も記述あり）

### Gaps
- 方法論の原文 spec-driven.md が述べる「Article VII Simplicity、VIII Anti-Abstraction、IX Integration-First」などの条文は、spec-driven.md の説明であり、init 直後の constitution テンプレート（Library-First などの例はコメント）とは別。勉強会でどちらを示すかは構成の判断になる。

## 7. 人が確認・承認する箇所

### Takeaway
公式の Quick Start は、「各スキルを 1 つずつ実行し、結果を確認してから次へ進む」とする。確認が仕組みとして入っているのは、(a) clarify と specify の質問への回答、(b) implement 前のチェックリスト未確認の確認、(c) ワークフロー（workflow）機能の `review-spec` / `review-plan` ゲート。通常のスラッシュコマンド運用では、承認は人が次のコマンドを実行するかどうかで決まる。

### Cited Findings
- 原文（quickstart.md）: "Invoke each `/speckit-*` skill separately in your agent's chat and review the result before moving to the next step."
- 「人が確認する」ことを明記した箇所:
  - specify: `[NEEDS CLARIFICATION]` が残ると、選択肢つきの質問を提示し、ユーザーの回答を待つ（最大 3 問）— specify.md
  - clarify: 最大 5 問を 1 問ずつ尋ね、回答を spec.md に反映 — clarify.md
  - checklist: レビュー担当者の所有物。"implementation must not silently self-approve them" — agentic-sdd.md
  - implement: 未チェックのチェックリストがあれば "Do you want to proceed with implementation anyway? (yes/no)" と確認し、回答を待つ — [templates/commands/implement.md](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)
  - analyze: ファイルを編集せず報告するだけで、修正案は「承認を得てから」適用 — agentic-sdd.md
  - 大きな機能は、`/speckit.implement` をフェーズごとに範囲を絞って実行し、各段階を確認する — agentic-sdd.md
- ワークフロー機能（`specify workflow run speckit --input spec="..."`）: 同梱の `speckit` ワークフローは specify → plan → tasks → implement を実行し、**仕様の後（review-spec）と計画の後（review-plan）にレビューゲート**（approve / reject。reject で abort）がある。対話端末では判定を尋ね、そうでなければ一時停止。`specify workflow resume <run_id>` で再開 — [docs/workflows/overview.md](https://github.com/github/spec-kit/blob/main/docs/workflows/overview.md)、init で作られる `.specify/workflows/speckit/workflow.yml`（実測）
  - 原文: "The bundled SDD workflow runs specify, plan, tasks, and implement, with review gates after specification and planning."
  - tasks の後と implement の前にゲートは置かれていない（workflow.yml の steps は specify → review-spec → plan → review-plan → tasks → implement）。
- 完成の確認: converge が "Converged" と報告したら、「proceed to review or open a PR」— quickstart.md。コード自体のレビューは、Spec Kit のコマンドではなく通常のプルリクエストのレビューに委ねる記述（"review code and artifact changes together" — existing-projects.md）

### 「仕様 → 計画 → タスク → 実装の順に進み、段階ごとに人が確認する」という理解の裏付けと反証
- 裏付け: quickstart.md（各スキルを分けて実行し確認してから次へ）、workflow.yml の review-spec / review-plan ゲート、spec-driven.md の「テストを先に生成し、承認してから実装」（line 315 付近、Test-First の記述）。
- 反証 / 合わない記述:
  1. 順序は任意の部分がある: "only `/speckit.specify` is strictly required before `/speckit.plan`"、clarify、checklist、analyze は任意（agentic-sdd.md）。Shorter path は clarify/checklist/analyze を省く。
  2. 順序は固定の一本道ではない: analyze や checklist で問題が出たら前のコマンドに戻る（agentic-sdd.md "return to the earlier step that owns them"）。implement の後に converge を繰り返す。
  3. 人の確認は仕組みとして強制されない: 通常のスラッシュコマンド運用では、承認のための専用ゲートはなく、人が結果を読んで次のコマンドを実行する運用規範。強制のゲートがあるのは workflow 機能の 2 か所（spec の後、plan の後）だけ。tasks の後と implement の前の承認ゲートはない。implement 前に人が止まるのは、チェックリストが未チェックのときだけ。
  4. AI 駆動開発の定義（人がほとんど介入しない）との関係: Spec Kit のコアは、人が 1 コマンドずつ実行する運用が基本で、依頼者の定義する「AI エージェントがほぼ自律的に進める」運用とは別。workflow 機能と組み合わせると連続実行できるが、ゲートで止まる。

### Gaps
- workflow の `gate` ステップが `--input ..._verdict=approve` の自動承認に対応していること（人が介在しない運用ができること）は docs に記述あり。勉強会でこれをどう扱うかは構成の判断。
- Spec Kit の公式が「人が承認すべき箇所」を一覧で定義した文書は見つからなかった。

## 8. 拡張・変更の仕組み（extensions、presets、テンプレートの上書き、workflows、bundles）

### Takeaway
最新版は 5 種類の拡張点を持つ: 拡張（extensions: コマンドや機能を足す）、プリセット（presets: テンプレートとコマンドの内容を上書きする）、プロジェクト内の上書き（`.specify/templates/overrides/`）、ワークフロー（workflows: 複数ステップの自動化）、バンドル（bundles: 役割ごとの一式）。さらに integrations（エージェントへの配信）がある。

### Cited Findings
- 選び方の表 — [docs/how-to/customization.md](https://github.com/github/spec-kit/blob/main/docs/how-to/customization.md):
  - 新しいコマンド・機能・プロセスを足す → Extension
  - 外部のツールやサービスとの連携 → Extension
  - spec、plan、tasks の形式や用語を変える → Preset
  - 既存テンプレートに組織や規制の基準を強制する → Preset
  - 1 プロジェクトだけの小さな変更 → Project-local override（`.specify/templates/overrides/`）
  - 複数ステップの処理の自動化 → Workflow
  - 役割ごとの一式を一括で用意 → Bundle
- 拡張の操作: `specify extension search`、`specify extension add <名前>`。例: Jira 連携、実装後のコードレビュー、V-Model のテストのトレーサビリティ、プロジェクトの診断。同梱の拡張: `git`、`github`、`bug`、`assess`、`agent-context`（extensions/ ディレクトリ）— customization.md、リポジトリの `extensions/` フォルダ
- プリセットの操作: `specify preset search`、`specify preset add <名前>`。複数を優先順位つきで重ねられる。`specify init --preset lean` のように init 時にも入れられる。同梱: `lean`、`constitution-sync`、`scaffold`、`self-test`（`presets/` フォルダ）。コミュニティのプリセット例: ガバナンス系のプリセット多数（CHANGELOG に A11Y Governance、Model Routing Governance、iSAQB Architecture Governance など）
- テンプレートの解決順: (1) プロジェクト内の上書き、(2) インストール済みプリセット（優先順位順）、(3) インストール済み拡張、(4) コアのテンプレート（`.specify/templates/`）。prepend / append / wrap の合成ができる — customization.md
- コマンドの上書きは、テンプレートと違い、インストール時に各エージェントのコマンドのファイルとして具体化される — customization.md
- フック: 拡張はコマンドの前後（`before_specify`、`after_plan` など）にフックを登録でき、コマンド定義は `.specify/extensions.yml` を読んで実行する。`optional: false` のフックは必ず実行される — [templates/commands/specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
- ワークフロー: YAML で、エージェントコマンド、プロンプト、シェル、制御フロー、人のレビューゲートをつなぐ。再開できる。`specify workflow add speckit`、`specify workflow run ...`。GitHub Actions とは別物 — [docs/workflows/overview.md](https://github.com/github/spec-kit/blob/main/docs/workflows/overview.md)
- コミュニティのカタログがある（`extensions/catalog.community.json` など）。CHANGELOG には毎日のようにコミュニティ拡張・プリセットの追加が並ぶ（1.5.1 の期間も Wiremark Wireframes、Checkwright、Architecture Governance preset など）。コミュニティ製は独立して保守され、利用前にコードを確認するよう公式が注意している — customization.md（"Community components are independently maintained. Review source code before installation"）

### Inferences
- 組み込み開発の部門で意味がありそうな拡張点は、プリセットまたはプロジェクト内の上書きによる spec/plan テンプレートの変更（例: C 言語向けの Technical Context、MISRA C の遵守を constitution に書く）。ただしこれは推測で、公式の組み込み向けの例は確認していない。

### Gaps
- 個別の拡張やプリセットの品質・保守状況は評価していない。
- `.specify/extensions.yml` は init 直後には存在しない（実測ツリーになし）。拡張を入れると作られると思われるが、確認していない。

## 9. 既存プロジェクトへの導入と、機能の追加

### Takeaway
既存リポジトリでは、コミットかブランチで基準点を作ってから `specify init --here --force --integration <キー>` を実行する。アプリのコードは書き換わらず、`.specify/` とエージェント用のスキルが追加される。最初は範囲の限られた変更 1 つで進める。

### Cited Findings
- 原文（existing-projects.md）: "`specify init --here --force --integration <key>`. `--here` targets the current directory. `--force` allows initialization in a non-empty directory and may replace files at conflicting managed paths ... It does not delete the rest of your application." / "Initialization adds the shared `.specify/` project files and the command or skill files required by your selected integration. It does not rewrite your application or infer specifications for existing behavior." — [docs/how-to/existing-projects.md](https://github.com/github/spec-kit/blob/main/docs/how-to/existing-projects.md)
- 手順: (1) 基準を作る（コミット/ブランチ）→ (2) `/speckit-constitution` に、既に成り立っている原則（README、設計判断記録、CI の設定を根拠に）を書く → (3) 範囲の限られた最初の変更を選ぶ（"Do not make 'document the entire existing system' your first feature"）→ (4) clarify → plan（既存のアーキテクチャ・依存・テスト規約の再利用を確認）→ tasks → analyze → implement → converge。既存のコードは「実装の文脈」で、`spec.md` は意図する変更を定義する（既存の振る舞いの後付けの仕様ではない）— 同ページ
- 既存プロジェクトの例は `/speckit-specify Add CSV export to the existing orders page. Preserve current filters and authorization behavior. ...`（互換性の境界を書く）— 同ページ
- 機能の追加: 新しい機能は `/speckit-specify` を実行して `specs/` に新しい機能フォルダを作る（番号が次に進む）。要件の変更は、`spec.md` を修正し、plan と tasks を再生成して analyze で確認し、implement → converge — [docs/how-to/evolving-specs.md](https://github.com/github/spec-kit/blob/main/docs/how-to/evolving-specs.md)
  - 原文: "Core has no dedicated command that automatically reconciles differences among `spec.md`, `plan.md`, and `tasks.md`."（spec、plan、tasks の自動的な整合の取り直しは、コアにはない）
- 完了した機能の成果物を残すかは選択制（specs/ を残す、constitution だけ残す、`specs/` を gitignore する）— [docs/how-to/persisting-specs.md](https://github.com/github/spec-kit/blob/main/docs/how-to/persisting-specs.md)
- 更新: `specify self upgrade`（CLI）、プロジェクトのファイルは `specify integration upgrade <キー>` など。constitution とメモリのカスタマイズの上書きに注意の節がある — [docs/upgrade.md](https://github.com/github/spec-kit/blob/main/docs/upgrade.md)

### Gaps
- C 言語・組み込みの既存プロジェクトへの導入例は、公式 docs にはない（community walkthroughs に .NET、Java、Go/React の例があると existing-projects.md が述べる）。ファームウェアの例は未確認。

## 10. 直近 6 か月（2026年6月〜12月）の変更点と、古い説明との違い

### Takeaway
古い記事（2025年〜2026年前半）と最新版で違う点は、(1) 呼び出しの表記（`/speckit.*` → Copilot では `/speckit-*`）、(2) 配置（`.github/prompts` → `.github/skills`）、(3) Git が opt-in になった、(4) converge の追加、(5) taskstoissues が拡張へ移動、(6) `--ai` から `--integration`、(7) constitution がテンプレートを書き換えなくなった、(8) specs と feature.json による機能の特定。

### Cited Findings（CHANGELOG の見出しとバージョンによる。すべて [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)）
- 0.8.1（2026-04-24）: コマンド参照を統合ごとにドット/ハイフンで解決（#2354）。0.8.5（2026-05-04）: init 時に git 拡張の既定変更を通知（#2432）。
- 0.10.0（2026-06-09）: **git 拡張を opt-in にし、`--no-git` を削除**（#2873）。
- 0.11.2（2026-06-18）: **`/speckit.converge` を追加**（#3001）。
- 0.12.12（2026-07-13）: Copilot の skills モード（`--skills`）と markdown（旧形式）の非推奨を文書化（#3313）。
- 0.15.1（2026-07-31）: constitution-sync プリセット（opt-in）（#3873）。ワークフローのゲートの verdict 入力は CLI 0.15.1 以降。
- 0.16.0（2026-08-05）: **Copilot の既定を skills に変更**（#3976）。
- 1.0.13（2026-09-29）: bundled の `github` 拡張を追加（taskstoissues 用）（#4488）。1.1.3（2026-10-09）: コアの taskstoissues を deprecate（#4879）。
- 1.3.0（2026-11-03）: **コアから taskstoissues を削除**（#5053、"feat!"）。
- 1.5.0（2026-12-09）: PowerShell 5.1 を deprecate（#5788）、checklist の生成に spec を必須化（#5785）。1.5.1（2026-12-15）: PowerShell 7 以上を要求する方向。
- ドキュメント上の変更: Quick Start の経路に converge が入り、「Context Awareness: feature.json で機能を特定、Git のブランチではない」の記述がある（現行の quickstart.md）。
- `/quizme` は clarify の旧名（agentic-sdd.md "formerly `/quizme`"）。いつ改名したかは確認していない。
- 6 か月より古い情報（2026年6月より前）で、今も成り立つことを確かめたもの: 9 つ中 8 つのコマンド名（constitution/specify/clarify/plan/checklist/tasks/analyze/implement）、spec.md/plan.md/tasks.md の中心的な構成、research.md/data-model.md/contracts/quickstart.md は、現行のテンプレートとコマンド定義で確認済み。成り立たないもの: 自動の機能ブランチ作成、`.github/prompts/` 配置、`/speckit.taskstoissues` のコア提供。

### Gaps
- 6 月より前の具体的な旧版の挙動（init が Git を初期化した、`.github/prompts`）は、CHANGELOG の記述と現行の docs による推定で、旧版のタグで再現して確かめてはいない。
- 公式ドキュメントの公開サイト（github.github.io）の更新日は確認していない。
