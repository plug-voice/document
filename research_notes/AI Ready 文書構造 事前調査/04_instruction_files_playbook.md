# AI 向け指示ファイルと AI-native SDLC playbook が定める文書の種類、構造、書き分け

## 出典の一覧（確認日 2026-12-28。以下の本文のリンクと対応）

### Takeaway
公表日がわかるのは playbook、OpenAI の記事、VS Code Docs、検証ループの記事、論文で、agents.md、GitHub Docs、Claude Code Docs はページに公表日がない。事実の「種別」は、公式ドキュメント（仕様・推奨）、公式見解（企業ブログ）、参考実装（例のファイル）、研究に分けた。

### Cited Findings
| 出典 | 題名 | 公表日 | 種別 |
|---|---|---|---|
| agents.md | AGENTS.md | 不明 | オープン形式の公式サイト。[link](https://agents.md/) |
| playbook | The AI-native SDLC playbook（Anthropic。著者 Louis Claxton） | 2026-08-21 | 公式見解と参考実装。[link](https://claude.com/blog/the-ai-native-sdlc-playbook) |
| GitHub 概念 | Custom instructions for GitHub Copilot | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions) |
| GitHub 作成 | Adding repository custom instructions for GitHub Copilot | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) |
| GitHub チュートリアル | Using custom instructions to unlock the power of Copilot code review | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/tutorials/use-custom-instructions) |
| GitHub skills | Agent skills | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/about-agent-skills) |
| GitHub skills 作成 | Adding agent skills for GitHub Copilot | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills) |
| GitHub 比較 | Comparing Copilot customization features | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations) |
| GitHub 早見表 | Copilot customization cheat sheet | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/reference/customization-cheat-sheet) |
| GitHub 対応表 | Support for different types of custom instructions | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/reference/custom-instructions-support) |
| GitHub CLI | Adding custom instructions for GitHub Copilot CLI | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) |
| GitHub hooks | Hooks for GitHub Copilot | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/concepts/agents/hooks) |
| GitHub best results | Get the best results（cloud agent のチュートリアル） | 不明 | 公式ドキュメント。[link](https://docs.github.com/en/copilot/tutorials/coding-agent/get-the-best-results) |
| VS Code 指示 | Use custom instructions in VS Code | 2026-12-15（ページの日付） | 公式ドキュメント。[link](https://code.visualstudio.com/docs/agent-customization/custom-instructions) |
| VS Code 参照 | Custom instructions reference | 2026-12-15（ページの日付） | 公式ドキュメント。[link](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) |
| VS Code skills | Agent Skills（VS Code） | 2026-12-15（ページの日付） | 公式ドキュメント。[link](https://code.visualstudio.com/docs/agent-customization/agent-skills) |
| VS Code TDD | Practice test-driven development with AI | 2026-12-15（ページの日付） | 公式ドキュメント。[link](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide) |
| Agent Skills 仕様 | Specification - Agent Skills | 不明 | 公開仕様。[link](https://agentskills.io/specification) |
| Claude memory | How Claude remembers your project | 不明 | 公式ドキュメント。[link](https://code.claude.com/docs/en/memory) |
| Claude skills | Extend Claude with skills | 不明 | 公式ドキュメント。[link](https://code.claude.com/docs/en/skills) |
| Claude hooks | Automate actions with hooks | 不明 | 公式ドキュメント。[link](https://code.claude.com/docs/en/hooks-guide) |
| Claude best practices | Claude Code Docs: best-practices | 不明 | 公式ドキュメント。[link](https://code.claude.com/docs/en/best-practices) |
| 検証ループ | Building verification loops in Claude Code with skills | 2026-07-22 | 公式見解。[link](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills) |
| OpenAI harness | Harness engineering | 2026-02-11 | 公式見解（自社の1プロジェクトの事例）。[link](https://openai.com/index/harness-engineering/) |
| Codex AGENTS.md | Custom instructions with AGENTS.md（Codex のガイド） | 不明 | 公式ドキュメント。[link](https://developers.openai.com/codex/guides/agents-md) |
| 論文1 | Evaluating AGENTS.md | 2026-02-12（v3 は 2026-09-29） | 研究（プレプリント。ICLR 2026 のページもある）。[link](https://arxiv.org/abs/2602.11988) |
| 論文2 | On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents | 2026-01 | 研究（5ページ）。[link](https://arxiv.org/abs/2601.20404) |
| 論文3 | Instruction adherence の要因実験 | 2026-05-11 | 研究（プレプリント）。[link](https://arxiv.org/abs/2605.10039) |
| 論文4 | Stale Instruction Files（URL の題名は検索結果による） | 2026-10-22 | 研究（プレプリント、投稿中）。[link](https://arxiv.org/abs/2610.30571) |
| 論文5 | Toward an Evidence-Based Template for Agent Instruction Files | 2026-11-02（v2 は 11-07） | 研究（プレプリント）。[link](https://arxiv.org/abs/2611.02383) |

### Inferences
- 2026年6月より古いのは OpenAI の記事（2月）と論文1〜3。OpenAI の記事は今も公開されているが、同社の運用が現在も同じかは確認していない。

### Gaps
- 取得した本文は /tmp/claude-0/s/872008879350/scratchpad/instruction_files/ にある（一時フォルダ）。

## Q1. agents.md は AGENTS.md に何を書くと説明しているか

### Takeaway
AGENTS.md は必須の項目も決まった見出しもない普通の Markdown で、「エージェント向けの README」と位置づけられる。人向けの README とは分け、ビルド、テスト、規約などを書く。

### Cited Findings
- 位置づけ: "Think of AGENTS.md as a README for agents: a dedicated, predictable place to provide the context and instructions to help AI coding agents work on your project." [agents.md](https://agents.md/)
- README との書き分け: "README.md files are for humans: quick starts, project descriptions, and contribution guidelines. AGENTS.md complements this by containing the extra, sometimes detailed context coding agents need: build steps, tests, and conventions that might clutter a README or aren’t relevant to human contributors." / "We intentionally kept it separate to: Give agents a clear, predictable place for instructions. Keep READMEs concise and focused on human contributors. Provide precise, agent-focused guidance that complements existing README and docs." [agents.md](https://agents.md/)
- 推奨の項目（"Popular choices"）: Project overview / Build and test commands / Code style guidelines / Testing instructions / Security considerations。ほかに "Commit messages or pull request guidelines, security gotchas, large datasets, deployment steps: anything you’d tell a new teammate belongs here too." [agents.md](https://agents.md/)
- 必須項目はない: "No. AGENTS.md is just standard Markdown. Use any headings you like; the agent simply parses the text you provide." [agents.md](https://agents.md/)
- テストのコマンドを書くと実行される、という説明: "Yes—if you list them. The agent will attempt to execute relevant programmatic checks and fix failures before finishing the task." [agents.md](https://agents.md/)（これは agents.md の説明で、各ツールの動作保証ではない）
- 入れ子: "Place another AGENTS.md inside each package. Agents automatically read the nearest file in the directory tree, so the closest one takes precedence ... at time of writing the main OpenAI repo has 88 AGENTS.md files." 競合時は "The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything." [agents.md](https://agents.md/)
- 運営主体: "AGENTS.md is now stewarded by the Agentic AI Foundation under the Linux Foundation." 成り立ちは "collaborative efforts ... including OpenAI Codex, Amp, Jules from Google, Cursor, and Factory." [agents.md](https://agents.md/)
- 対応ツールとして挙がるもの: Codex, Jules, Factory, Aider, goose, opencode, Zed, Warp, VS Code, Devin, UiPath, Junie, Amp, Cursor, RooCode, Gemini CLI, Kilo Code, Phoenix, Semgrep, GitHub Copilot の Coding agent, Ona, Windsurf, Augment Code。"used by over 60k open-source projects" [agents.md](https://agents.md/)（件数は同サイトの自己申告）
- 例（原文のまま。参考実装） [agents.md](https://agents.md/)

````markdown
# Sample AGENTS.md file

## Dev environment tips
- Use `pnpm dlx turbo run where <project_name>` to jump to a package instead of scanning with `ls`.
- Run `pnpm install --filter <project_name>` to add the package to your workspace so Vite, ESLint, and TypeScript can see it.
- Use `pnpm create vite@latest <project_name> -- --template react-ts` to spin up a new React + Vite package with TypeScript checks ready.
- Check the name field inside each package's package.json to confirm the right name—skip the top-level one.

## Testing instructions
- Find the CI plan in the .github/workflows folder.
- Run `pnpm turbo run test --filter <project_name>` to run every check defined for that package.
- From the package root you can just call `pnpm test`. The commit should pass all tests before you merge.
- To focus on one step, add the Vitest pattern: `pnpm vitest run -t "<test name>"`.
- Fix any test or type errors until the whole suite is green.
- After moving files or changing imports, run `pnpm lint --filter <project_name>` to be sure ESLint and TypeScript rules still pass.
- Add or update tests for the code you change, even if nobody asked.

## PR instructions
- Title format: [<project_name>] <Title>
- Always run `pnpm lint` and `pnpm test` before committing.
````

### Inferences
- 「近いファイルが優先」はツール共通の動作ではない。VS Code の Copilot ハーネスは "Applicable instructions are combined."（[VS Code 参照](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)）、Copilot CLI は "does not define a general precedence order"（[GitHub CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)）。一方 [GitHub 作成](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) は "the nearest AGENTS.md file in the directory tree will take precedence" と書く。GitHub の公式の記述の間でも一致していない。

### Gaps
- agents.md は分量の目安を述べていない。公表日も版もない。

## Q2. GitHub Docs と VS Code Docs のカスタム指示（種類、書く内容、分量）

### Takeaway
指示は3層（リポジトリ全体 `.github/copilot-instructions.md`、パス別 `*.instructions.md` の `applyTo`、`AGENTS.md`）。短く自己完結した文で、大半の依頼に当てはまることだけを書くよう勧める。分量の目安は「2ページ以内」（生成用プロンプト）と「1ファイル約1,000行まで」（コードレビューのチュートリアル）で、ページにより異なる。

### Cited Findings
**種類と読み込み**
- 全体: "Repository-wide custom instructions, which apply to all requests made in the context of a repository. These are specified in a copilot-instructions.md file in the .github directory." パス別: "These are specified in one or more NAME.instructions.md files within or below the .github/instructions directory." 目的は "you can avoid overloading your repository-wide instructions with information that only applies to files of certain types, or in certain directories." エージェント指示: `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`（"currently not supported by all Copilot features"） [GitHub 概念](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- frontmatter（原文） [GitHub CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)

````yaml
---
applyTo: "app/models/**/*.rb"
---
````
- 全体とパス別の両方が当てはまれば "the instructions from both files are used." [GitHub 作成](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
- VS Code: `applyTo` のパターンはワークスペースのルートからの相対。`.instructions.md` 以外の `AGENTS.md`、`copilot-instructions.md` は frontmatter 不要（"don't require YAML frontmatter"） [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)、[VS Code 参照](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- 読み込みの分類（VS Code）: Project-wide / File pattern（`applyTo`、Claude の rules は `paths`）/ Task relevance（Local だけ。Local は 2027年2月に削除予定）/ Manual [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 対応の差: VS Code の Copilot code review は全体の指示だけ。GitHub.com の code review は全体、パス別、エージェント指示（REVIEW.md を含む）。Copilot CLI は全体、パス別、AGENTS.md/CLAUDE.md/GEMINI.md、個人 [GitHub 対応表](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- ファイル参照: Copilot CLI では "In .github/copilot-instructions.md, AGENTS.md, or CLAUDE.md, use @ followed by a relative path to include another file. Copilot CLI reads the referenced file immediately"。`*.instructions.md` では展開されない [GitHub CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)。VS Code は "Use Markdown links with relative paths and / separators. A link doesn't guarantee that the document's contents reach the model." [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- Copilot code review は "Follow external links" に対応しない（対処: "Copy the relevant content directly into your instruction file instead"） [GitHub チュートリアル](https://docs.github.com/en/copilot/tutorials/use-custom-instructions)

**書く内容**
- "The instructions you add to your custom instruction file(s) should be short, self-contained statements ... Because the instructions are sent with every chat message, they should be broadly applicable to most requests" 出発点は、プロジェクトの概要（目的、背景）、規約（命名、書式）、使うツール・ライブラリと版 [GitHub 概念](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- よくある用途: Response preferences / Project context / Languages and frameworks / Coding and testing conventions / Review and security guidance / Organization requirements [GitHub 概念](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- cloud agent に生成させるプロンプト（公式の参考実装）は、HighLevelDetails（概要、言語、ランタイム）、BuildInstructions（"For each of bootstrap, build, test, run, lint ... document the sequence of steps ... as well as the versions of any runtime or build tools used."、"Each command should be validated by running it"）、ProjectLayout（構成、lint やテストの設定の場所、CI のチェック）を書かせる。制限は "Instructions must be no longer than 2 pages." と "Instructions must not be task specific." [GitHub 作成](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
- VS Code の「書き方」: "Write rules that help the agent make project-specific decisions, rather than describing everything in the repository." / "Keep rules concise. Use a short statement for each requirement and explain non-obvious constraints." / "Prefer actionable details. Name the command, directory, library, or existing example the agent should use." / "Avoid unnecessary context. Don't duplicate rules enforced by formatters or linters. Move specialized guidance out of the project-wide file." / "Maintain instructions with the code." [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 悪い例→良い例（VS Code）: "Write good tests." → "Reuse fixtures from tests/conftest.py and run python -m pytest <test-file> after changing a test." / "Follow the architecture." → "Keep database access in src/repositories so HTTP handlers remain independently testable." [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 始め方: "Start with one convention the agent repeatedly misses." [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)、"Begin with 10–20 specific instructions" [GitHub チュートリアル](https://docs.github.com/en/copilot/tutorials/use-custom-instructions)

**分量と形**
- "Best practice: Limit any single instruction file to a maximum of about 1,000 lines. Beyond this, the quality of responses may deteriorate." / "Shorter instruction files are more likely to be fully processed" / "Distinct headings ... Bullet points ... Short, imperative directives rather than long narrative paragraphs." [GitHub チュートリアル](https://docs.github.com/en/copilot/tutorials/use-custom-instructions)
- 推奨の構造（コードレビュー向けの参考テンプレート）: frontmatter `applyTo` → `# [Title] Guidelines` → `## Purpose` / `## Naming Conventions` / `## Code Style` / `## Error Handling` / `## Security Considerations` / `## Testing Guidelines` / `## Performance`。良い書き方と悪い書き方のコード例を入れる [GitHub チュートリアル](https://docs.github.com/en/copilot/tutorials/use-custom-instructions)
- ファイルの分割例 [GitHub チュートリアル](https://docs.github.com/en/copilot/tutorials/use-custom-instructions)

````text
AGENTS.md                          # Agent-specific
.github/
  copilot-instructions.md          # General standards
.github/instructions/
  python.instructions.md           # Python-specific
  javascript.instructions.md       # JavaScript-specific
  security.instructions.md         # Security-specific
  api.instructions.md              # API-specific
````
- 短い AGENTS.md の例（VS Code） [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)

````markdown
# Project instructions
* Add HTTP handlers under `src/api/routes`.
* Keep database access in `src/repositories` so handlers remain independently testable.
* Add or update tests for behavior changes, and run `npm test -- <test-file>` for the affected tests.
````
- copilot-instructions.md の例（GitHub。抜粋の冒頭） [GitHub best results](https://docs.github.com/en/copilot/tutorials/coding-agent/get-the-best-results)

````text
This is a Go based repository with a Ruby client for certain API endpoints. It is primarily responsible for ingesting metered usage for GitHub and recording that usage. Please follow these guidelines when contributing:
## Code Standards
### Required Before Each Commit
- Run `make fmt` before committing any changes to ensure proper code formatting
- This will run gofmt on all Go files to maintain consistent style
### Development Flow
- Build: `make build`
- Test: `make test`
- Full CI check: `make ci` (includes build, fmt, lint, test)
## Repository Structure
- `cmd/`: Main service entry points and executables
- `internal/`: Logic related to interactions with other GitHub services
- `lib/`: Core Go packages for billing logic
- `admin/`: Admin interface components
- `config/`: Configuration files and templates
- `docs/`: Documentation
- `proto/`: Protocol buffer definitions. Run `make proto` after making updates here.
- `ruby/`: Ruby implementation components. Updates to this folder should include incrementing this version file using semantic versioning: `ruby/lib/billing-platform/version.rb`
- `testing/`: Test helpers and fixtures
## Key Guidelines
1. Follow Go best practices and idiomatic patterns
2. Maintain existing code structure and organization
3. Use dependency injection patterns where appropriate
4. Write unit tests for new functionality. Use table-driven unit tests when possible.
5. Document public APIs and complex logic. Suggest changes to the `docs/` folder when appropriate
````
（HTML をテキストに変換して抜き出したため、見出しや記号の体裁は原文と異なる場合がある）

### Inferences
- GitHub の「約1,000行まで」と Claude Code の「200行未満」、VS Code の簡潔さの指示は、ツールと用途が違う。統一の上限として書けない。

### Gaps
- VS Code Docs と GitHub 概念ページに、行数の上限の記述は見つからなかった。
- 「書いてはいけないもの」の一覧は、コードレビュー向け（表示形式の変更、PR のマージのブロック、外部リンク、"Be more accurate" などの曖昧な指示）にしかない（[GitHub チュートリアル](https://docs.github.com/en/copilot/tutorials/use-custom-instructions)）。

## Q3. Agent Skills のフォルダ構成、frontmatter、読み込みの段階、カスタム指示との使い分け

### Takeaway
スキルは `SKILL.md`（frontmatter の `name`、`description`）を持つフォルダ。名前と説明は起動時、本文は使うときに、付属ファイルは必要なときに読み込まれる。大半の作業に当てはまる決まりは指示に、特定の作業の手順はスキルに書く。

### Cited Findings
- GitHub の定義: "Agent skills are folders of instructions, scripts, and resources that Copilot can load when relevant"。例: "a skill for writing release notes can include your team's template, a script for gathering changes, and instructions for grouping them." [GitHub skills](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/about-agent-skills)
- 置き場所: `.github/skills`, `.claude/skills`, `.agents/skills`（プロジェクト）、`~/.copilot/skills`, `~/.agents/skills`（個人） [GitHub skills](https://docs.github.com/en/enterprise-cloud@latest/copilot/concepts/agents/about-agent-skills)
- frontmatter: `name`（必須）、`description`（必須。何をし、いつ使うか）、`license`（任意） [GitHub skills 作成](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- 仕様の構成（原文） [Agent Skills 仕様](https://agentskills.io/specification)

````text
skill-name/
├── SKILL.md          # Required: metadata + instructions
├── scripts/          # Optional: executable code
├── references/       # Optional: documentation
├── assets/           # Optional: templates, resources
└── ...               # Any additional files or directories
````
- 仕様の frontmatter: `name`（必須。64文字以内、小文字・数字・ハイフン、親フォルダ名と一致）、`description`（必須。1024文字以内）、`license`、`compatibility`（500文字以内）、`metadata`（任意の key-value。例 `author`, `version: "1.0"`）、`allowed-tools`（実験的） [Agent Skills 仕様](https://agentskills.io/specification)
- 本文の推奨: "There are no format restrictions." 推奨の節は Step-by-step instructions / Examples of inputs and outputs / Common edge cases [Agent Skills 仕様](https://agentskills.io/specification)
- 読み込みの段階: "Metadata (~100 tokens): ... loaded at startup for all skills / Instructions (< 5000 tokens recommended): The full SKILL.md body is loaded when the skill is activated / Resources (as needed)"、"Keep your main SKILL.md under 500 lines."、"Keep file references one level deep from SKILL.md." [Agent Skills 仕様](https://agentskills.io/specification)。検査は `skills-ref validate ./my-skill`（frontmatter と命名の検査） [Agent Skills 仕様](https://agentskills.io/specification)
- VS Code も3段階（名前と説明 → 本文 → 付属ファイル）。"you can install many skills without consuming context." [VS Code skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- GitHub の使い分け: 指示は "tell Copilot how to behave in general"、スキルは "how to handle a specific kind of task"。指示を最小にするのは "You only want the behavior for one kind of task. Use a skill instead." と "The instructions are so detailed that they distract from the immediate task." スキルを使うのは "A repeatable workflow" / "A consistent output format" / "A workflow you sometimes need, but not always"。使わないのは "The guidance should apply broadly to your work. Use custom instructions instead." [GitHub 比較](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations)
- 早見表: Custom instructions = "Automatic"、"Standards, guidelines, or expectations that apply broadly"。Agent skills = "Multi-step workflows with bundled assets that should be loaded as needed"（例 "deployment procedures, release note drafting"）。Hooks = "guaranteed execution" [GitHub 早見表](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- VS Code の比較: Skills は "Task-specific, loaded on-demand"、指示は "Always applied (or via glob patterns)"。スキル向けは "testing, debugging, or deployment processes"、指示向けは "project-specific coding standards"、"code review or commit message guidelines"。 [VS Code skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)。指示のページは "Keep repository-specific commands and conventions in your project instructions." [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 例（GitHub の SKILL.md。参考実装） [GitHub skills 作成](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)

````markdown
---
name: github-actions-failure-debugging
description: Guide for debugging failing GitHub Actions workflows. Use this when asked to debug failing GitHub Actions workflows.
---

To debug failing GitHub Actions workflows in a pull request, follow this process, using tools provided from the GitHub MCP Server:
1. Use the `list_workflow_runs` tool to look up recent workflow runs for the pull request and their status
2. Use the `summarize_job_log_failures` tool to get an AI summary of the logs for failed jobs, to understand what went wrong without filling your context windows with thousands of lines of logs
3. If you still need more information, use the `get_job_logs` or `get_workflow_run_logs` tool to get the full, detailed failure logs
4. Try to reproduce the failure yourself in your own environment.
5. Fix the failing build. If you were able to reproduce the failure yourself, make sure it is fixed before committing your changes.
````

### Inferences
- デバッグ方針のうち「特定の失敗の調べ方」は、GitHub の例ではスキルに置かれている（上の例）。

### Gaps
- `compatibility`、`metadata` を Copilot が解釈するかは確認していない。

## Q4. The AI-native SDLC playbook が定める文書の種類、構成、役割分担

### Takeaway
各段階が Markdown などの成果物をバージョン管理にコミットし、次の段階がそれを読む（intent.md → spec.md → plan.md → 差分とテスト → PR のレビュー結果 → 事故の記録）。恒常の知識は CLAUDE.md（1ページ未満）、場面ごとの方針はスキル、必ず守らせるものはフックに分ける。公表は 2026-08-21。

### Cited Findings
**全体**
- "The thread running through the right-hand column is the committed artifact. Each stage ends by writing one to version control (including intent.md, spec.md, plan.md, the diff and its tests, the PR with its review findings, and the incident record) and the next stage begins by reading it. For the early stages, .md files are the predominant artifact because a product owner and an agent can both read and act on the same file." [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- 6段階は Plan, Design, Build, Test, Deploy, Maintain。"This guide consolidated many of the real best practices our Applied AI team executes on a daily basis for our customers"（Anthropic の見解。採用実績の数値は示していない） [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- 正本の決め方: "for every artifact the process produces, name one system as the source of truth, with everything else holding a copy or a link to the original." 選択肢は repo が正本 / 既存システム（Jira など）が正本で markdown は作業用の写し / 最低限の相互リンク（"All artifacts note the record ID and all legacy records contain the commit SHA of the markdown file."） [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

**intent.md（何を、なぜ、どの制約で）**
- "The artifact contains what is wanted, why, and under which constraints." 内容は "the problem, proposed outcome, affected users and systems, constraints, and open questions." テンプレートはスキルにできる。置き場所は製品リポジトリの `intent/`。承認は product owner。 [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- 例（原文） [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)


````markdown
# Intent: claims status self-service
Author: J. Ortiz (claims operations). Status: draft.

## Problem
Customers phone the contact center to ask where their claim is.
Handlers spend roughly a third of call time on status-only queries.

## Proposed outcome
Customers see claim status, next step and expected date in the portal.

## Affected users and systems
Claims handlers, portal team, claims-core API.

## Constraints
No new PII in the portal session. Existing authentication only.

## Open questions
Do third-party loss adjusters need access too?
````

**spec.md（要件と設計）**
- intent.md を受けて "a requirements and design spec" を作る。組織の brand, security, compliance, UX のスキルを制約にし、懸念点を明示させる。product owner は "reviews that spec, but doesn't write it"。確認点は "Does the spec solve the stated problem, and are the open questions from intent.md answered or carried forward?" "Commit spec.md alongside intent.md. The file pair records what was asked for and what was decided." [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- 見出しのテンプレートや例はない。示されるのは依頼文だけ [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

````text
Read the attached intent.md and produce a requirements and design spec for integrating it into our existing codebase. Apply the skills available to you so the plan conforms to our brand guidelines, security policies and UX standards. Document the spec fully as spec.md, ready to hand to the engineering team. Describe clearly any areas of concern, especially where you cannot satisfy contradicting policies.
````

**plan.md（実装の計画）**
- "an implementation plan that names the files that change, the order of the work, and the tests that prove it."、完成の基準は "Iterate until an engineer who has never seen the conversation could implement the change from the plan alone."、実装が外れたら "update plan.md in the same commit. Consider using a hook to enforce synchronization" [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

````markdown
# Plan: claims status self-service (from intent.md 2026-06-02)

## Files that change
portal/src/claims/StatusPanel.tsx (new), claims-api/routes/status.py,
claims-api/tests/test_status.py

## Order of work
1. Add the status endpoint behind existing auth.
2. Panel against the endpoint.
3. Wire into the portal nav.

## Risks
The claims-core API rate-limits at 50 rps; the panel must cache.

## Proof
test_status.py covers the four claim states; screenshot matches the
approved mock.
````

**CLAUDE.md（毎回読む恒常の知識）**
- "covering conventions, commands, architecture, and the mistakes the team sees most often." / "Keep the build, test and lint commands, the conventions that matter, and the things Claude keeps getting wrong." / "When Claude makes a mistake twice, the correction goes into CLAUDE.md." / "Keep it under a page, because Claude reads all of it at the start of a session and anything stale is taking up context for no benefit." 変更は code owner が PR で承認 [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

````markdown
# Payments service

## Commands
- Build: make build
- Test: make test (unit), make itest (integration, needs docker)
- Lint: make lint (runs in CI; fix before pushing)

## Conventions
- Java 21, Spring Boot 3. No new Lombok.
- Money is always BigDecimal, never double.
- Every endpoint needs an integration test in src/itest.

## Architecture
- api/ holds REST controllers, core/ holds domain logic,
  adapters/ talks to external systems.
- Kafka events are defined in schemas/; never edit generated classes.

## Things Claude gets wrong
- Do not bump dependency versions; the platform team owns them.
- The legacy v1/ package is frozen; changes go in v2/.
````
- 検証の節の例（テスト方針と lint の書き方） [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

````markdown
## Verifying your work

- Build: make build (must finish with "Build succeeded")
- Test: make test (all green; never skip or delete a failing test)
- Lint: make lint (zero warnings)

Run all three before reporting any task complete, and paste the output.
If a test fails, fix the code, not the test.
````

**Skills（一貫して適用する組織の知識）**
- "write a skill for institutional knowledge that must be applied consistently; don't write a skill for components that belong in CLAUDE.md or a prompt." 正本は方針の責任者の文書: "An engineer writes it from the policy owner's source of truth" [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- "A skill is a control, though an advisory one. It makes Claude likely to apply the policy while the code is written, and nothing forces a session to comply with it. A policy that must always hold needs something deterministic behind the skill, such as a hook that blocks the action or a review pass that re-checks the policy at the PR." [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

````markdown
---
name: secure-api-review
description: Apply the API security standard. Use whenever creating or
  modifying an external-facing endpoint, reviewing API code, or
  generating an OpenAPI spec.
---
# Secure API review

When you create or change an API endpoint:
1. Authentication: every endpoint requires the gateway JWT;
   no anonymous routes outside /health.
2. Input validation: validate request bodies against the OpenAPI
   schema and reject unknown fields.
3. Audit: every state-changing endpoint emits an audit event with
   actor, action, entity and timestamp.
4. Data classification: fields tagged pii in the schema must never
   appear in logs or error messages.

Run scripts/check-endpoints.sh and include its output in your summary.
````

**Hooks、REVIEW.md、subagent、evals**
- "A skill is an advisory control while a hook is the deterministic layer behind it." build 段階のフックは保護パスの編集の禁止、編集後の formatter と linter の実行、認証情報の混入防止。"build-phase hooks should be fast and scoped to the file that changed. Heavier checks such as the full test suite belong at the commit or the PR." 承認の関門（allow, ask, block）は `.claude/settings.json`、個人が外せないものは managed settings [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- テスト: バグ修正は "write the failing test first ... Commit that test. Only then ask Claude to make it pass without editing the test, with the test-file hook ... enforcing the restriction." 指示は CLAUDE.md に置き（"Instruction lives in CLAUDE.md."）、保証したいときはフック [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- REVIEW.md はリポジトリのルート。レビューの観点（Bugs / Security / Compliance: spec.md、plan.md との一致）、"Important" の定義、指摘しないもの（"Generated files under src/gen/ and anything CI already enforces."） [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

````markdown
# Review instructions

## Passes
Run three passes and tag each finding with its pass:
- Bugs: logic errors, broken edge cases, subtle regressions
- Security: injection risks, authentication gaps, PII in logs
- Compliance: the change matches spec.md, plan.md and our design principles

## What Important means here
Reserve Important for findings that would break behavior, leak data
or breach a policy. Style and naming are nits.

## Cap the nits
Report at most five nits per review; summarize the rest as a count.

## Do not report
Generated files under src/gen/ and anything CI already enforces.
````
- subagent は `.claude/agents/*.md`（`name`, `description`, `tools`）。例の本文は "Report ... any behavior that does not match plan.md. Do not fix anything; report only." [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)
- CLAUDE.md、skills、hooks の変更は CI で eval にかける（`paths: ['CLAUDE.md', '.claude/**']`） [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

### Inferences
- playbook が示すテンプレートの見出しは intent.md、plan.md、CLAUDE.md、SKILL.md、REVIEW.md の例だけで、spec.md の章立て、要件番号、ID の採番は定めていない。追跡の手段は、ファイルの組、コミット、PR の記録。
- plan.md の例の見出し行 `(from intent.md 2026-06-02)` は、前の段階の成果物への参照を文書内に書く形の例。

### Gaps
- 版の表記や変更履歴の節は定めず、git の履歴を使う。
- PDF 版（https://assets.claude.com/5f640b0ae71b855ddd9989d43952da707f62866f.pdf）は「same six stages, plays, and worked examples」とされ、差分は精査していない（spec.md の箇所の一致は確認した）。
- リンクされた "companion" の security guide は読んでいない。

## Q5. Claude Code Docs: CLAUDE.md、インポート、.claude/rules/、スキル、フック

### Takeaway
CLAUDE.md は強制ではなく文脈で、200行未満を目標に毎回必要な事実だけを書く。手順はスキル、一部のファイルだけの決まりは `paths` 付きの rules、例外を許さない決まりはフックや deny rule に移す。

### Cited Findings
**CLAUDE.md**
- "Claude treats CLAUDE.md files and auto memory as context. They aren't enforced configuration. To block an action regardless of what Claude decides, use a PreToolUse hook instead." [Claude memory](https://code.claude.com/docs/en/memory)
- 書くきっかけ: 同じ間違いを2回した / コードレビューで指摘された / 前の会話と同じ訂正を打った / 新しいメンバーにも必要な文脈。"Keep it to facts Claude should hold in every session: build commands, conventions, project layout, "always do X" rules. If an entry is a multi-step procedure or only matters for one part of the codebase, move it to a skill or a path-scoped rule instead." [Claude memory](https://code.claude.com/docs/en/memory)
- "**Size**: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." / "**Structure**: group related instructions under markdown headers and bullets." / "**Consistency**: if two instructions contradict each other, Claude may pick one arbitrarily." 具体的に書く: "Use 2-space indentation" instead of "Format code properly" [Claude memory](https://code.claude.com/docs/en/memory)
- インポート: `@path/to/import`。相対パスは書いたファイル基準、最大4段。"Imports help you organize a long file but don't reduce its context cost" [Claude memory](https://code.claude.com/docs/en/memory)
- 人向けの注記: ブロックの HTML コメントはコンテキストに入る前に除かれる [Claude memory](https://code.claude.com/docs/en/memory)
- AGENTS.md: 既定では、作業ディレクトリ以上に CLAUDE.md がないときだけ読む（v2.1.277 以降） [Claude memory](https://code.claude.com/docs/en/memory)
- 書く内容（現行の best-practices）: "the file works best when it only holds what Claude couldn't work out from the code itself:" 正確な test, typecheck, lint のコマンド / コードが誤解を招く場所 / リポジトリにない決定 / 2回訂正したこと [Claude best practices](https://code.claude.com/docs/en/best-practices)

````markdown
# Commands
- Install: pnpm install
- Run one test file: pnpm vitest run path/to/file.test.ts
- Typecheck: pnpm tsc --noEmit

# Conventions
- Use the error helpers in src/lib/errors.ts, never throw raw strings
- src/legacy/ is still live but don't copy its patterns into new code

# Gotchas
- Integration tests need DATABASE_URL set, see .env.example
````
- `/doctor` は "cuts content Claude can derive from the codebase, such as directory layouts, dependency lists, and architecture overviews, and keeps pitfalls, rationale, and conventions that differ from tool defaults." [Claude memory](https://code.claude.com/docs/en/memory)

**.claude/rules/**
- "Each file should cover one topic, with a descriptive filename like testing.md or api-design.md." `paths` がなければ起動時に読み、あれば一致するファイルを扱うときに読む。frontmatter で読むのは `paths` だけ [Claude memory](https://code.claude.com/docs/en/memory)

````text
your-project/
├── .claude/
│   ├── CLAUDE.md           # Main project instructions
│   └── rules/
│       ├── code-style.md   # Code style guidelines
│       ├── testing.md      # Testing conventions
│       └── security.md     # Security requirements
````
````markdown
---
paths:
  - "src/api/**/*.ts"
---

# API Development Rules

- All API endpoints must include input validation
- Use the standard error response format
- Include OpenAPI documentation comments
````

**スキル**
- "Create a skill when you keep pasting the same instructions, checklist, or multi-step procedure into chat, or when a section of CLAUDE.md has grown into a procedure rather than a fact." / "a skill's body loads only when it's used" [Claude skills](https://code.claude.com/docs/en/skills)
- 内容の2種類: Reference content（"Conventions, patterns, style guides, domain knowledge"）と Task content（手順。副作用があるものは `disable-model-invocation: true`） [Claude skills](https://code.claude.com/docs/en/skills)
- "Keep SKILL.md under 500 lines. Move detailed reference material to separate files." / Claude Code では全項目が任意で `description` を推奨。独自項目に `paths`、`hooks`、`context: fork` など [Claude skills](https://code.claude.com/docs/en/skills)
- "Put team procedures in skills: ... how your team does a release, what your incident runbook says, or how you want API docs written." [Claude best practices](https://code.claude.com/docs/en/best-practices)

**フック（指示は助言、フックは必ず実行）**
- "Hooks are user-defined shell commands. ... which gives you deterministic control: certain actions always happen rather than relying on the LLM to choose to run them." [Claude hooks](https://code.claude.com/docs/en/hooks-guide)
- "For a rule you don't want left to Claude's judgment, use a hook, a deny rule, or a managed setting. CLAUDE.md is for guidelines, and Claude is allowed to decide a guideline doesn't apply." [Claude best practices](https://code.claude.com/docs/en/best-practices)
- "If you keep adding emphasis to a CLAUDE.md line and Claude still misses it, that's a sign the line belongs in a hook. The reverse holds too: if you have hooks for things that are only preferences, delete them" / "a hook is for a rule with zero exceptions, and `Prefer named exports` has plenty, so that one stays in CLAUDE.md." / "keep the enforced set small." [Claude best practices](https://code.claude.com/docs/en/best-practices)
- `prompt`、`agent` 型のフックはモデルが判定するので決定的ではない。強制には `command`, `http`, `mcp_tool` を使う [Claude best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- 現行の best-practices は、以前よく引用された「Include / Exclude の表」の形ではない（取得した本文に表は見つからなかった）。古い引用を使わない。

### Gaps
- 「コードの書き方は linter に任せる」という一文の形の記述は、現行の Claude Code の best-practices で見つからなかった（フックや CI に移すという記述はある）。

## Q6. 「常時読み込みは短く、詳細はポインタ」「機械で検査できることは仕組みに」の公式の言い方

### Takeaway
4社とも同じ方向を述べるが、言い方と根拠の強さは違う。OpenAI は「AGENTS.md は百科事典ではなく目次」、VS Code は「formatter や linter が強制する規則を重ねて書かない」と明記する。

### Cited Findings
- OpenAI（自社の1事例）: "give Codex a map, not a 1,000-page instruction manual." / 巨大な1ファイルの失敗理由 "A giant instruction file crowds out the task, the code, and the relevant docs" / "Too much guidance becomes non-guidance." / "It rots instantly." / "It’s hard to verify." / "So instead of treating AGENTS.md as the encyclopedia, we treat it as the table of contents." / "A short AGENTS.md (roughly 100 lines) is injected into context and serves primarily as a map, with pointers to deeper sources of truth elsewhere." [OpenAI harness](https://openai.com/index/harness-engineering/)
- OpenAI の docs/ 構成（原文。行番号を除いた） [OpenAI harness](https://openai.com/index/harness-engineering/)

````text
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
````
- OpenAI の機械的な強制: "Dedicated linters and CI jobs validate that the knowledge base is up to date, cross-linked, and structured correctly." / 定期実行のエージェントが古い文書を直す / "we write the error messages to inject remediation instructions into agent context." 独自 lint の対象は構造化ログ、命名、ファイルサイズの上限など [OpenAI harness](https://openai.com/index/harness-engineering/)
- OpenAI: "From the agent’s point of view, anything it can’t access in-context while running effectively doesn’t exist." Google Docs やチャットの知識は見えない [OpenAI harness](https://openai.com/index/harness-engineering/)
- Codex の上限: 連結した指示が `project_doc_max_bytes`（"32 KiB by default"）に達すると追加をやめる。ルートから作業ディレクトリまで順に連結し、近いものが後ろに来る。`AGENTS.override.md` が同じ階層で優先 [Codex AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- VS Code: "Don't duplicate rules enforced by formatters or linters. Move specialized guidance out of the project-wide file." / "Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls." [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- GitHub: "custom instructions do not guarantee that generated content will comply with a policy." [GitHub 概念](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- GitHub hooks: "Unlike custom instructions, hooks run code rather than asking the model to follow a rule." 設定は `.github/hooks/*.json`。`preToolUse` で実行の承認や拒否、"enforce security policies and coding standards"。CLI は personal hooks も [GitHub hooks](https://docs.github.com/en/copilot/concepts/agents/hooks)
- Anthropic: Q4、Q5 の引用（"advisory control" と "deterministic layer"）

### Inferences
- 線引きを本資料の整理として書くなら「毎回・例外なく必要で、機械で判定できるものは lint、CI、フック。判断が要る決まりは指示かスキル」。これは複数社の記述をまとめた整理で、1社の確立した手法ではない。

### Gaps
- agents.md は、短くする方針も linter との分担も述べていない。

## Q7. 開発プロセスの決まり（テスト、コマンド、ツールチェーン、TDD、デバッグ、開発環境）をどこに書くと例示しているか

### Takeaway
コマンド、版、常に守る規約は常時読み込みの指示に書く例が多い。長い手順、特定の作業の手順はスキルに分ける。TDD は、VS Code Docs が「段階とレビューの決まりはプロジェクト全体の指示に」と例示しており、「TDD はスキルに書く」と一律には言えない。

### Cited Findings
| 決まり | 置き場所の例 | 出典 |
|---|---|---|
| ビルド、テスト、lint のコマンド | AGENTS.md（"Build and test commands"） | [agents.md](https://agents.md/) |
| 同上と、ランタイムやビルドツールの版、環境の準備 | copilot-instructions.md | [GitHub 作成](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) |
| 同上 | CLAUDE.md の Commands / Verifying your work | [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook) |
| 言語、フレームワークの版 | CLAUDE.md の Conventions（例 "Java 21, Spring Boot 3."） | [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook) |
| テストの規約（全体） | "Write unit tests for new functionality. Use table-driven unit tests when possible."（copilot-instructions.md の例） | [GitHub best results](https://docs.github.com/en/copilot/tutorials/coding-agent/get-the-best-results) |
| テストの規約（テストのファイルだけ） | `applyTo: 'tests/**/*.py'` の instructions、または `tests/AGENTS.md` | [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions) |
| TDD の段階の決まり | copilot-instructions.md か AGENTS.md（全体）。テストファイル固有の規約はパス別 | [VS Code TDD](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide) |
| 検証の手順（build, run, observe） | スキル | [検証ループ](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills) |
| テスト、デバッグ、デプロイの専門手順 | スキル | [VS Code skills](https://code.visualstudio.com/docs/agent-customization/agent-skills) |
| 依存の事前インストール（開発環境） | `copilot-setup-steps.yml`（指示ファイルではなく実行される設定） | [GitHub best results](https://docs.github.com/en/copilot/tutorials/coding-agent/get-the-best-results) |

- TDD の原文: "Add the verified test commands, framework, file locations, and relevant mocking conventions." と次の文例。"Keep phase and review rules in project-wide instructions because they apply to implementation changes as well as tests. For test-file-specific conventions, use file-based instructions." 役割を繰り返すなら custom agent も可 [VS Code TDD](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide)

````markdown
* Work on one agreed behavior at a time.
* In the red phase, add a test and confirm the expected failure before
  implementing behavior.
* Do not weaken assertions, skip tests, or change expected values solely
  to make tests pass.
* Run focused tests and the related suite after implementation changes.
  Report failures, skipped tests, and checks that could not run.
* Stop for review between red, green, and refactor phases.
````
- TDD の段階の表: Red（テストだけ追加し、失敗を確認）/ Green（テストを弱めず実装）/ Refactor（振る舞いを変えず整える） [VS Code TDD](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide)
- Anthropic の検証ループ: "A good practice is to list your exact build and test commands in CLAUDE.md so Claude doesn't have to infer them." 手動の確認はスキルにする。特定の作業に属する確認は、そのスキルの本文に1行足す [検証ループ](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills)
- OpenAI は品質、信頼性、セキュリティを docs/ の文書（`QUALITY_SCORE.md`, `RELIABILITY.md`, `SECURITY.md`）、計画を `exec-plans/active|completed/` に置く [OpenAI harness](https://openai.com/index/harness-engineering/)

### Inferences
- 依頼者の (b) に対する整理案（本資料の整理。どの1社もこの全体は定めていない）: コマンドと版は指示ファイル / 全作業の決まりは指示ファイル / テストコードだけの決まりはパス別指示 / 長い手順はスキル / 合否の強制は CI とフック / 機能ごとのテスト方法は plan.md（playbook の Proof の節）。

### Gaps
- GoogleTest、カバレッジを品質指標にするか、単体・結合・E2E を分けた TDD の置き場所を述べた公式の記述は、読んだ範囲では見つからなかった。C/C++ や組み込みの例もなかった。
- テスト方針を「人向けの通常の文書」に書き、指示ファイルは参照にする、と明記した例は OpenAI の docs/ 以外に確認していない。

## Q8. 指示ファイルの効果を否定または限定する一次情報

### Takeaway
指示ファイルがあっても成功率が上がるとは限らず、費用は増える、という研究がある。一方、時間やトークンが減った研究、長さの影響が検出されなかった研究もあり、結果は割れている。古くなった指示に従ってしまう弊害も報告されている。

### Cited Findings
- 論文1（Gloaguen ら）: "providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average." / "instructions in the context files are well followed by coding agents, repository overviews, although popular and recommended by model providers, are not helpful." / "context files are useful for specifying non-standard coding practices, any attempts to improve performance should be rigorously evaluated before deployment." 本文では "LLM-generated context files have a marginal negative effect on task success rates, while developer-written ones provide a marginal performance gain, neither statistically significant." [論文1](https://arxiv.org/abs/2602.11988)、[本文](https://arxiv.org/html/2602.11988)
- 論文2（10リポジトリ、124 PR）: AGENTS.md があると "lower median runtime (Δ28.64%) and reduced output token consumption (Δ16.58%), while maintaining a comparable task completion behavior." 正しさの評価ではない [論文2](https://arxiv.org/abs/2601.20404)
- 論文3: ファイルの長さ、指示の位置、分割の仕方、矛盾は、調べた条件では遵守に検出できる差がなかった。生成する関数が増えるごとに遵守の確率が下がった（約5.6%。事後に見つけた結果）。対象は Claude Code と TypeScript [論文3](https://arxiv.org/abs/2605.10039)
- 論文4: "Coding agents follow a project's instruction file ... even when it disagrees with the existing code" 40の Python プロジェクトで "90.1% of the agents' choices followed the stale file." [論文4](https://arxiv.org/abs/2610.30571)
- 論文5（1,000リポジトリ、3,387ファイル）: 複数形式を持つリポジトリが 42.2%（人気の高い群）、対応する節の組の 16.1% が食い違い、40.4% は変更の記録が1回だけ [論文5](https://arxiv.org/abs/2611.02383)
- 公式の注意書き: "Copilot may not always follow your custom instructions in exactly the same way" [GitHub 概念](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions) / "Very long instruction files may result in some instructions being overlooked." [GitHub チュートリアル](https://docs.github.com/en/copilot/tutorials/use-custom-instructions) / "Longer files consume more context and reduce adherence." [Claude memory](https://code.claude.com/docs/en/memory)
- スキル: "A skill is a control, though an advisory one." [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)

### Inferences
- 「指示ファイルを整えると品質が上がる」とは書けない。書けるのは「ツールは読み込む」「公式は短く具体的にと勧める」「研究では、コードから読み取れる概要は役立たず、独自の決まりは従われた」。
- 論文3（長さの影響なし）と各社の「長いと守られない」は食い違う。論文3は条件が限られる。
- 論文4から、正本の文書と指示ファイルに同じことを書くと、古いほうに引きずられる危険がある、と言える（研究はコードとの食い違いを調べたもので、文書どうしではない）。

### Gaps
- 仕様書・設計書の見出し構造が AI の成果に与える影響を測った研究は、この担当範囲では調べていない。
- 論文は要旨と一部の本文の確認だけで、査読の状況は論文1の ICLR 2026 のページ（検索結果で確認、本文は未確認）以外わからない。

## Q9. 追加の観点と、依頼者の (a)〜(d)、調査観点との対応

### Takeaway
(a) は「正本は別の文書、指示ファイルは目次と要点」が OpenAI の明記する形で、playbook も正本を1つに決めるよう述べる。追加の観点は「指示の鮮度の検査」「ツールによる読み込みの差」「指示の量の総量」「文書の言語と人向けの注記」。

### Cited Findings
- (a) 正本と指示ファイル: docs/ が "system of record"、AGENTS.md は目次 [OpenAI harness](https://openai.com/index/harness-engineering/)。スキルは方針の責任者の正本から書き、方針が変われば直す。指摘がゼロに近づかなければ "its text has drifted from the official policy." [playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)。AGENTS.md は README や docs を補う位置づけ [agents.md](https://agents.md/)
- 追加の観点1（鮮度と矛盾の検査）: `/doctor prompt-audit` が古い指示、存在しないファイルやコマンドへの参照、ファイル間の矛盾を報告する（v2.1.283 以降） [Claude memory](https://code.claude.com/docs/en/memory)。OpenAI は CI で鮮度と相互リンクを検査 [OpenAI harness](https://openai.com/index/harness-engineering/)
- 追加の観点2（読み込みの差）: "The selected agent harness, not the language model, determines instruction support." [VS Code 参照](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)。Copilot の code review は head ブランチの指示とスキルを読むので、同じ PR で変更を試せる [GitHub 概念](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- 追加の観点3（読み込めたかの確認）: References の欄は読み込みの確認で、遵守の確認ではない（"helps check inclusion, not compliance"）。確認は、決まりを書かずに小さな作業を依頼して結果を見る [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 追加の観点4（人向けの注記）: CLAUDE.md の HTML コメントはコンテキストから除かれる [Claude memory](https://code.claude.com/docs/en/memory)
- 追加の観点5（指示に理由を書く）: "explain non-obvious constraints." [VS Code 指示](https://code.visualstudio.com/docs/agent-customization/custom-instructions)

### Inferences
- 調査観点との対応: 1 文書の種類=Q1, Q2, Q4 / 2 ファイル構成=Q2, Q3, Q6 / 3 見出し=Q1〜Q5 の例 / 4 識別情報=frontmatter（`applyTo`, `paths`, `name`, `description`, `metadata`）。指示ファイル本体には ID や版の定めがない / 8 参照=`@` インポート、Markdown リンク、AGENTS.md の目次、plan.md の from intent.md / 9 版=git の履歴 / 10 機械検査=skills-ref validate、独自 lint と CI、eval、prompt-audit / 12 機能横断=全体の指示、パス別、docs/ / 13 人の閲覧=Markdown を人と AI の両方が読む（playbook）、README との分離。
- (c) 常時と必要時: 常時=全体の指示、CLAUDE.md、paths のない rules、スキルの name と description。対象パス=`applyTo`、`paths`、入れ子の AGENTS.md。必要時=スキル本文と付属ファイル、リンク先の文書。
- (d) 文書と強制: 指示は助言。強制はフック、deny rule、CI、ブランチ保護（playbook の "Branch protection policies"）。

### Gaps
- 5 記法（EARS、Given/When/Then、Mermaid）、6 文脈の書き方の章立て、7 用語統一、11 DS-930 の4原則との対応は、今回の出典（指示ファイルと playbook）では扱いがほとんどないか、DS-930 を読んでいないので判断していない。
- 共通データ構造（メッセージキューで渡す構造体など）の正本の置き場所は、playbook の CLAUDE.md の例 "Kafka events are defined in schemas/; never edit generated classes."（[playbook](https://claude.com/blog/the-ai-native-sdlc-playbook)）と OpenAI の `generated/db-schema.md`（[OpenAI harness](https://openai.com/index/harness-engineering/)）が例になる程度で、方針の記述は確認できなかった。
