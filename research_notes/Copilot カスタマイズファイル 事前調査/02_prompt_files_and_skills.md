# プロンプトファイル（*.prompt.md）と Agent Skills（SKILL.md）— 2026-12-13 時点の調査

調査日: 2026-12-13。取得方法: 公式ページを curl／WebFetch で原文取得（VS Code Docs は各ページ末尾に「12/9/2026」の表示があり、これを更新日として扱う。GitHub Docs は日付の記載なし）。引用は原文のまま。

最重要の発見: VS Code 公式ドキュメントは、プロンプトファイルを「legacy かつ Local ハーネス専用」と明記し、新規には Agent Skills を使うよう案内している。一方 GitHub Docs の一部ページ（カスタマイズのチートシート、プロンプトファイルのページ）はプロンプトファイルを通常の機能として載せ、「比較」ページには載せていない。前提「役割がはっきり分かれた2つのファイル」は成り立たない。

## 1. プロンプトファイル（*.prompt.md）の仕様・配置・呼び出し・対応状況

### Takeaway
VS Code Docs の題は「Use prompt files in VS Code」。配置は `.github/prompts`（ワークスペース）とユーザープロファイルで、`/名前` で手動実行する。ただし 2026-12 時点で VS Code では「Local ハーネスのセッションでのみ動く」旧機能で、Local ハーネスは 2027年2月に削除される。

### Cited Findings
- 名称（VS Code Docs 英語）: ページ題「Use prompt files in VS Code」。VS Code Docs の目次では「Migration and Legacy」の下に「Prompt Files」がある。 — [Use prompt files in VS Code（更新日 12/9/2026 表示）](https://code.visualstudio.com/docs/agent-customization/prompt-files)（旧 URL `/docs/copilot/customization/prompt-files` から転送）
- 名称（GitHub Docs 英語）: 「Prompt files for GitHub Copilot」。日本語版の題は「GitHub Copilot 用のプロンプト ファイル」。 — [EN](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-files)、[JA](https://docs.github.com/ja/copilot/concepts/prompting-and-context/prompt-files)（日付の記載なし）
- 定義（VS Code）: "Prompt files simplify prompting for common tasks by encoding them as standalone Markdown files that you invoke as slash commands in chat. Each prompt file includes task-specific context and guidelines about how the task should be performed." — 同上 VS Code ページ
- 定義（GitHub Docs）: "Prompt files are reusable, standalone Markdown templates for focused Copilot interactions. They can include input variables and additional context so you can reuse a prompt with different inputs. Repository prompt files use the .prompt.md extension and are typically stored in .github/prompts/ . Visual Studio Code and JetBrains IDEs also let you configure a different location." — [GitHub Docs EN](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-files)
- 日本語（GitHub Docs）: "プロンプト ファイルは、フォーカスされた Copilot やり取りのための再利用可能なスタンドアロン Markdown テンプレートです。" "リポジトリプロンプトファイルは .prompt.md 拡張子を使用し、通常は .github/prompts/ に格納されます。" — [GitHub Docs JA](https://docs.github.com/ja/copilot/concepts/prompting-and-context/prompt-files)
- 配置（VS Code の表）: Workspace = ".github/prompts folder"、User profile = "Your user data (specific to your VS Code profile)"。ユーザー用ファイルは "use the Agent Customizations editor or the Chat: New Prompt File command" で作る。 — [VS Code prompt-files](https://code.visualstudio.com/docs/agent-customization/prompt-files)
- 配置（補足）: 設定 `chat.useCustomizationsInParentRepositories` で親リポジトリのプロンプトファイルも検出（モノレポ用）。設定 `chat.promptFilesLocations` は存在し、移行ページが "Prompt files from setting(chat.promptFilesLocations) are handled by prompt file migration" と書く（この設定自体の説明ページは今回確認できず）。 — [VS Code prompt-files](https://code.visualstudio.com/docs/agent-customization/prompt-files)、[Migrate customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)
- フロントマター（全6項目、すべて任意）— [VS Code prompt-files](https://code.visualstudio.com/docs/agent-customization/prompt-files):
  - `description`: "A short description of the prompt."
  - `name`: "The name of the prompt, used after typing / in chat. If not specified, the file name is used."
  - `argument-hint`: "Hint text shown in the chat input field to guide users on how to interact with the prompt."
  - `agent`: "The agent used for running the prompt: ask, agent, plan, or the name of a custom agent. By default, the current agent is used. If tools are specified, the default agent is agent."
  - `model`: "The language model used when running the prompt. If not specified, the currently selected model in model picker is used."
  - `tools`: "A list of tool names that are available for this Local harness prompt. Can include built-in tools, MCP tools, or tools contributed by extensions. To include all tools of an MCP server, use the <server name>/* format. Existing tool-set references are deprecated; see Replace tool sets."
  - 今回のページに旧キー `mode` の記載は見つからず（確認できず）。
- 呼び出し（3通り）: "In the Chat view, type / followed by the prompt name in the chat input field. Agent skills also appear as slash commands alongside prompt files." / "Run the Chat: Run Prompt command from the Command Palette" / "Open the prompt file in the editor, and press the play button in the editor title area." 追加の入力例: "/review-api-security src/api identifies the API folder to review." また `/prompts` を Local チャットに入力すると Configure Prompt Files が開く。 — [VS Code prompt-files](https://code.visualstudio.com/docs/agent-customization/prompt-files)
- 変数・参照: 本文でのファイル参照は "Markdown links or the #file: syntax"（`~` でホーム）。ツール参照は "#tool:<tool-name>"。入力変数: "You can also use a syntax like ${input:variableName}, ${input:variableName:placeholder}. Most language models understand this syntax and will prompt for these inputs." 組み込み変数は Tips に "Take advantage of built-in variables like ${selection} and input variables to make prompts more flexible." とのみあり、`${selection}` 以外の一覧は今回のページでは確認できず。 — 同上
- ツール一覧の優先順: "Tools specified in the prompt file (if any)" → "Tools from the referenced custom agent in the prompt file (if any)" → "Default tools for the selected agent (if any)". — 同上
- 対応サーフェス（GitHub Docs チートシート）: 表のキー ✓=対応、✗=非対応、P=プレビュー。プロンプトファイル行は VS Code ✓、Visual Studio ✓、JetBrains P、Eclipse ✗、Xcode P、GitHub.com ✗、Copilot CLI ✗。 — [Copilot customization cheat sheet（EN）](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)（日付の記載なし）
- 対応サーフェス（プロンプトファイル解説ページ）: "Prompt files are available in Visual Studio Code, Visual Studio, JetBrains IDEs, and Xcode." — [GitHub Docs EN](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-files)。Eclipse・CLI・GitHub.com・クラウドエージェントでの対応は、これらの公式ページに記載なし。
- ステータス: "Copilot prompt files are in public preview and subject to change. Prompt files are only available in VS Code, Visual Studio, and JetBrains IDEs." — [Prompt files（customization library）](https://docs.github.com/en/copilot/tutorials/customization-library/prompt-files)（日付の記載なし。Xcode が欠けており、上の解説ページと記述が食い違う）。一方チートシートの P は JetBrains・Xcode のみ。VS Code Docs はプレビュー表記なし。
- Copilot CLI: チートシートで ✗。Copilot CLI の changelog（github/copilot-cli、最新 1.0.125 / 2026-12-11）を `prompt.md` `prompt file` `.github/prompts` で検索し該当なし。 — [チートシート](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)、[CLI changelog](https://github.com/github/copilot-cli/blob/main/changelog.md)

### Inferences
- GitHub Docs のプレビュー注記（customization library）は、VS Code Docs が示す旧機能化の流れより古い記述の残りと思われる（推測）。
- 資料に書く際は「VS Code（Local ハーネス）では今も使えるが旧機能」と書き、CLI 非対応は「チートシートで非対応、CLI 側の記述なし」と出典付きで書く。

### Gaps
- Visual Studio・JetBrains・Xcode でのフロントマターの差異（`mode` の扱いなど）は未確認。
- Copilot クラウドエージェント・GitHub.com での読み込み: チートシートの「GitHub.com ✗」以外に記述なし。

## 2. プロンプトファイルは legacy か（スキルとの関係）

### Takeaway
VS Code 公式は明確に「legacy」「Local 専用」「新規はスキル」と書く。GitHub Docs には同種の記述が見つからず、2つの公式ドキュメントで扱いが食い違う。

### Cited Findings
- "Prompt files are legacy and Local-only. Use agent skills for new work." — [Customize agents for your workflow（Choose how to customize の表）](https://code.visualstudio.com/docs/agent-customization/overview)（更新日 12/9/2026 表示）
- "Prompt files run only in Local harness sessions in the Chat view. The Local harness is deprecated and will be removed by February 2027. Before then, convert existing prompt files to skills for use with the Copilot harness. For new reusable workflows, create an agent skill." — [Use prompt files in VS Code](https://code.visualstudio.com/docs/agent-customization/prompt-files)
- "Copilot harness sessions use agent skills for reusable workflows and do not load *.prompt.md files. Convert workspace and user prompt files to skills to use those workflows with the Copilot harness. Prompt files remain supported in Local harness sessions." — [Migrate customizations to the Copilot harness in VS Code](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)
- 変換の中身: "Conversion maps the prompt file's name, description, and argument guidance to the skill. It does not preserve prompt-specific agent, model, or tools selection." / "Conversion preserves explicit invocation by adding disable-model-invocation: true to the generated skill." — 同上
- スラッシュコマンドとしての統合表示: "Agent skills also appear as slash commands alongside prompt files."（prompt-files ページ）、"Type / in the chat input field to see available skills and prompts, and select a skill to invoke it."（agent-skills ページ）。 — [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- 概念ページ: "For saved prompts that you invoke explicitly, prompt files are available in Local harness sessions only." — [Understand agent customization](https://code.visualstudio.com/docs/agents/concepts/customization)
- 経緯（VS Code 1.129、リリース日 July 15, 2026）: "Prompt files (*.prompt.md) are used to describe custom slash commands. They are only supported in the Local agent harness while other harnesses express slash commands with skills. For compatibility across harnesses, we recommend migrating all prompt files to skills." — [VS Code 1.129 release notes](https://code.visualstudio.com/updates/v1_129)
- Local ハーネスの廃止: "As of this release, the Local harness is deprecated and will be removed in three months (February 2027)" — [VS Code 1.146 release notes（Release date: November 11, 2026）](https://code.visualstudio.com/updates/v1_146)。GitHub Changelog: "Visual Studio Code 1.146 deprecates the Local harness ... The Local harness will be removed in February 2027." — [VS Code retires the Local harness in February 2027（2026-11-16）](https://github.blog/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027)
- Copilot ハーネスの位置づけ: "The Copilot harness uses a shared runtime for core capabilities and more consistent behavior across VS Code, GitHub Copilot CLI, and the GitHub Copilot app." — [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- プロンプトファイルを選ぶ場面に関する公式文: VS Code は "Use prompt files to: Simplify prompting for common tasks, such as scaffolding a new component, running and fixing tests, or preparing a pull request / Override default behavior of a custom agent, such as creating a minimal implementation plan or generating mockups for API calls"（Local 専用の前提つき）。GitHub Docs チートシートは "Focused single tasks you run once with different inputs each time"（Best for）、"Manual: reference directly in chat or use the prompt file picker"（How to trigger）。 — [VS Code](https://code.visualstudio.com/docs/agent-customization/prompt-files)、[チートシート](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- 旧 URL: `code.visualstudio.com/docs/copilot/customization/prompt-files` は `/docs/agent-customization/prompt-files` へ転送（curl で確認）。

### Inferences
- 「プロンプトファイルかスキルか」の公式の選び方は、VS Code 側では「新規はスキル。プロンプトファイルは Local ハーネス限定の既存資産」。GitHub 側に同等の選び方の文は見つからなかった。
- プロンプトファイルにしかない機能は `agent` / `model` / `tools` の指定。変換で失われるため、必要ならカスタムエージェントで補う（VS Code 移行ページの記述に基づく）。

### Gaps
- GitHub Docs に「プロンプトファイルは legacy」と書かれたページは確認できず。
- Local ハーネス削除の正確な日は未公表（「February 2027」のみ）。

## 3. SKILL.md（Agent Skills）の仕様とフロントマター

### Takeaway
仕様の必須は `name` と `description`、任意は `license` / `compatibility` / `metadata` / `allowed-tools`。VS Code は独自に `argument-hint` / `user-invocable` / `disable-model-invocation` / `context` を持つ。GitHub Docs（CLI・クラウドエージェント）が挙げる項目は `name` / `description` / `license` / `allowed-tools`。

### Cited Findings
- 仕様（agentskills.io）ディレクトリ: "A skill is a directory containing, at minimum, a SKILL.md file" ／ `SKILL.md`（必須）、`scripts/`（"Optional: executable code"）、`references/`（"Optional: documentation"）、`assets/`（"Optional: templates, resources"）。 — [Specification](https://agentskills.io/specification)（日付の記載なし。HTTP の last-modified は 2026-12-12）
- 仕様のフロントマター表: `name` Yes "Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen." / `description` Yes "Max 1024 characters. Non-empty. Describes what the skill does and when to use it." / `license` No "License name or reference to a bundled license file." / `compatibility` No "Max 500 characters. Indicates environment requirements (intended product, system packages, network access, etc.)." / `metadata` No "Arbitrary key-value mapping for additional metadata" / `allowed-tools` No "Space-separated string of pre-approved tools the skill may use. (Experimental)"。`name` は "Must match the parent directory name"、連続ハイフン不可。 — 同上
- 段階的読み込み（仕様）: "Metadata (~100 tokens): The name and description fields are loaded at startup for all skills / Instructions (< 5000 tokens recommended): The full SKILL.md body is loaded when the skill is activated / Resources (as needed): Files (e.g. those in scripts/ , references/ , or assets/ ) are loaded only when required"。"Keep your main SKILL.md under 500 lines." — 同上
- VS Code の SKILL.md 表: `name`（必須。"Must match the parent directory name. Maximum 64 characters."）、`description`（必須。"Maximum 1024 characters."）、`argument-hint`（任意。"Hint text shown in the chat input field when the skill is invoked as a slash command."）、`user-invocable`（"Defaults to true. Set to false to hide the skill from the / menu while still enabling the agent to load it automatically."）、`disable-model-invocation`（"Defaults to false. Set to true to require manual invocation through the / slash command only."）、`context`（"Set to fork to run the skill in a dedicated subagent context"。機能フラグ forked-skill-context、設定 `github.copilot.chat.skillTool.enabled` が必要）。 — [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)（更新日の表示は未確認）
- VS Code のスラッシュ／自動読み込みの表: 既定 = スラッシュ Yes・自動 Yes、`user-invocable: false` = スラッシュ No・自動 Yes、`disable-model-invocation: true` = スラッシュ Yes・自動 No、両方 = 無効。 — [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- GitHub Docs（CLI）のフロントマター: "name (required)... description (required)... license (optional)"、任意で `allowed-tools`。`argument-hint` / `user-invocable` / `disable-model-invocation` は、GitHub Docs の CLI・クラウドエージェントの skills ページには記載なし（確認できず）。 — [Adding agent skills for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)（日付の記載なし）
- `allowed-tools` の注意: "In Copilot CLI, omitting a tool from allowed-tools does not guarantee a permission prompt. Existing permission settings or approvals can still allow the tool without a prompt." — 同上

### Inferences
- 同じ SKILL.md でも、VS Code 専用キー（`user-invocable` など）は GitHub Docs 側には書かれていない。資料では「VS Code Docs に記載」と出典を分けて書く必要がある。

### Gaps
- Copilot CLI が `user-invocable` / `disable-model-invocation` を解釈するかは、公式ページで確認できず。
- クラウドエージェント用ページ（docs.github.com/…/customize-cloud-agent/add-skills）のフロントマター詳細は本調査では未精読（取得したのは冒頭の配置説明のみ）。

## 4. スキルの配置場所・読み込み・呼び出し

### Takeaway
GitHub Docs の配置は、プロジェクト `.github/skills` `.claude/skills` `.agents/skills`、個人 `~/.copilot/skills` `~/.agents/skills`。VS Code Docs は「ハーネスごとの表」で、`~/.claude/skills` と `chat.agentSkillsLocations` は Local（非推奨）に紐づけて書く。

### Cited Findings
- GitHub Docs: "Project skills, stored in your repository (.github/skills, .claude/skills, or .agents/skills) / Personal skills, stored in your home directory and shared across projects (~/.copilot/skills or ~/.agents/skills)" — [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)（日付の記載なし。同内容が `/concepts/customizations/agent-skills` にもある）
- "To make personal skills available in cloud sandbox sessions, include them in .copilot/skills in your dotfiles repository. This does not apply to GitHub Actions-based sessions." / "Supported locations depend on the surface. Use its setup guide to choose a location rather than assuming that a personal skill is available to an agent running in the cloud." — 同上
- VS Code（ハーネス別）: Copilot = Project `.github/skills/`、Personal `~/.copilot/skills/`。Anthropic Claude = `.claude/skills/`、`~/.claude/skills/`。OpenAI Codex = `.agents/skills/`、`~/.agents/skills/`。"The following table gives a supported project and personal location for each harness, not every directory it recognizes." — [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- VS Code（Local・非推奨）: "Local sessions also read project skills from .claude/skills/ and .agents/skills/, and personal skills from ~/.claude/skills/ and ~/.agents/skills/. The deprecated setting(chat.agentSkillsLocations) setting adds other skill locations for Local sessions and remains available for compatibility." — 同上。今回の VS Code ページに、Copilot ハーネスで `.claude/skills` 等を読むかの明記はなし（確認できず）。
- 読み込み（VS Code）: "Discovery: Copilot reads the skill's name and description from the YAML frontmatter ... / Instructions loading: Copilot loads the SKILL.md body into its context ... You can also trigger this step directly by typing /webapp-testing in chat. / Resource access: ... accesses additional files in the skill directory ... only when it references them. If a file isn't referenced in the instructions, it won't be loaded. This three-level loading system means you can install many skills without consuming context." — [Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- 読み込み（GitHub Docs）: "Agent skills are folders of instructions, scripts, and resources that Copilot can load when relevant to improve its performance in specialized tasks." "The agent loads those resources when working on release notes, rather than including the whole workflow in every conversation." — [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)
- 手動呼び出し（CLI）: "To tell Copilot to use a specific skill, include the skill name in your prompt, preceded by a forward slash." 例 "Use the /frontend-design skill to create a responsive navigation bar in React." CLI のコマンド: `/skills list`、`/skills get SKILL-NAME`、`/skills add SKILL-DIRECTORY`（別の保存場所の追加）、`/skills reload`、`/skills remove`、端末から `copilot skill list|add|disable|enable`。 — [Adding agent skills for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- 手動呼び出し（VS Code）: "Type / in the chat input field to see available skills and prompts, and select a skill to invoke it. You can add context after the command, such as /test-changes for the authentication update." — [VS Code agent-skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- 対応サーフェス（GitHub Docs）: "The GitHub Copilot app. / GitHub Copilot CLI. / Copilot cloud agent and Copilot code review on GitHub.com. / Agent mode in Visual Studio Code, Visual Studio, and JetBrains IDEs. IDE support depends on the version you use." — [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)。チートシートの表: エージェントスキル行は VS Code ✓、Visual Studio ✓、JetBrains P、Eclipse ✗、Xcode ✗、GitHub.com ✓、Copilot CLI ✓。 — [チートシート](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- ステータス: GitHub Docs の skills ページに GA／プレビューの明記なし。VS Code では、Marketplace からのスキル導入が "Install a skill from the Customization Marketplace (Preview)"、MCP サーバー提供スキルが "Skills from MCP servers is experimental and might change or be removed." — [VS Code agent-skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)。JetBrains は表で P。
- 日本語題: GitHub Docs JA「エージェントのスキル」（`/ja/copilot/concepts/customizations/agent-skills`）、チートシート JA「Copilot カスタマイズのチートシート」。比較ページ JA「Copilotカスタマイズ機能の比較」。VS Code Docs の日本語版は今回確認せず。
- 追加ツール: "You can also use gh skill in GitHub CLI to discover and install skills from GitHub repositories." — [Agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills)

### Inferences
- 配置は、Copilot（CLI・GitHub Docs）が5つの場所を並べるのに対し、VS Code Docs の表は「ハーネスごとに1組」の書き方で、読者が混乱しやすい。`~/.claude/skills` は GitHub Docs の Copilot 対応リストにはなく、VS Code Docs では Local と Claude ハーネスの記述にのみ出る。資料では `~/.claude/skills` を Copilot の個人スキルとして書かない方が安全。

### Gaps
- 組織・エンタープライズ単位のスキル: チートシートはカスタムエージェントの org／enterprise 配置を書くが、スキルについては記載なし（確認できず）。
- Copilot code review でのスキルの読み込み方・配置は、"Copilot code review on GitHub.com" で使える旨以外の詳細を確認できず。

## 5. プラグイン／マーケットプレースによる配布

### Takeaway
プラグインはスキルなどをまとめて配布する仕組みで、CLI・VS Code・Copilot アプリ・クラウドで使える。VS Code のカスタマイズ Marketplace は Preview 表示。

### Cited Findings
- "Plugins package related customizations so you can install and manage them together instead of setting up each one separately." 対応: "Visual Studio Code ... GitHub Copilot CLI ... The GitHub Copilot app ... Copilot in the cloud." 含められる部品に "Skills — Task-specific instructions, scripts, and resources (skill subdirectories in skills/ , containing a SKILL.md file)"。プロンプトファイルは部品の一覧にない。 — [Plugins for GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/plugins)（日付の記載なし）
- CLI: "Copilot CLI includes the awesome-copilot marketplace by default." コマンド `/plugin marketplace add OWNER/REPOSITORY`、`/plugin install PLUGIN-NAME@MARKETPLACE-NAME`（端末では `copilot plugin install ...`）。 — [Finding and installing plugins for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)
- VS Code: "When a skill is distributed through a plugin, the plugin name is automatically used as a command prefix (for example, /my-plugin:test-runner)." — [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)
- VS Code の Marketplace: "Install a skill from the Customization Marketplace (Preview)"。"A marketplace is a discovery and distribution mechanism, not another customization type." — [VS Code agent-skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)、[Understand agent customization](https://code.visualstudio.com/docs/agents/concepts/customization)
- プラグインのステータス（GA／プレビュー）は、上記 GitHub Docs ページに明記なし（確認できず）。

### Gaps
- VS Code 用「agent plugins」自体の成熟度（Preview か）は agent-plugins ページを取得したが精読せず、確認できず。

## 6. 3種の使い分けに関する公式の文言

### Takeaway
GitHub Docs の比較ページは「カスタム指示 vs スキル」を示し、プロンプトファイルを含めない。VS Code Docs は「新規はスキル」。プロンプトファイルとスキルを直接比べる公式の文は VS Code の移行ページ以外に見つからない。

### Cited Findings
- GitHub Docs「Comparing Copilot customization features」: "Custom instructions ... tell Copilot how to behave in general." "Agent skills ... tell Copilot how to handle a specific kind of task." 本文に "prompt file" の語は0件（grep で確認）。 — [Comparing Copilot customization features](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations)（日付の記載なし）
- スキルを使う場面: "A repeatable workflow." "A consistent output format." "A workflow you sometimes need, but not always." 使わない場面: "The guidance should apply broadly to your work. Use custom instructions instead." — 同上
- カスタム指示とスキル（CLI ページ）: "We recommend using custom instructions for simple instructions relevant to almost every task (for example information about your repository's coding standards), and skills for more detailed instructions that Copilot should only access when relevant." — [Adding agent skills for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- チートシート（GitHub Docs）の使い分け表: カスタム指示 = "Automatic" / プロンプトファイル = "Manual: reference directly in chat or use the prompt file picker"、Best for "Focused single tasks you run once with different inputs each time" / エージェントスキル = "Automatic: chosen by Copilot when relevant to your prompt"、Best for "Multi-step workflows with bundled assets that should be loaded as needed"。 — [チートシート](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- VS Code: "Unlike custom instructions that are applied automatically, you invoke prompt files manually in chat." / スキルとカスタム指示の表: Purpose "Teach specialized capabilities and workflows" vs "Define coding standards and guidelines"、Scope "Task-specific, loaded on-demand" vs "Always applied (or via glob patterns)"、Content "Instructions, scripts, examples, and resources" vs "Instructions only"。 — [VS Code prompt-files](https://code.visualstudio.com/docs/agent-customization/prompt-files)、[VS Code agent-skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)
- VS Code: "Keep shared project conventions in instructions, task-specific steps in skills, and role-specific guidance in custom agents. Avoid repeating the same rules across them, which makes updates harder and can introduce contradictions." — [Understand agent customization](https://code.visualstudio.com/docs/agents/concepts/customization)
- VS Code: "Instructions are not enforcement." / "Loading instructions or invoking a skill doesn't guarantee that the model follows every rule" — 同上

### Inferences
- スキルは「自動（モデルが選ぶ）」と「手動（`/名前`）」の両方で呼べ、`disable-model-invocation: true` で手動専用にできる。プロンプトファイルの「手動実行」の役割は、スキルで代替できる（VS Code の移行ページが `disable-model-invocation: true` を付けて変換する点が根拠）。

### Gaps
- 「どのときにプロンプトファイルをスキルより選ぶか」の GitHub 側の公式文は、チートシートの "Focused single tasks you run once with different inputs each time" のみ。

## 7. 直近3か月（2026-09-13 以降）の変更

### Takeaway
最大の変更は 2026-11-11（VS Code 1.146）の Local ハーネス非推奨化。プロンプトファイル（Local 専用）の終了期限が 2027年2月と確定した。

### Cited Findings
- 2026-11-11 VS Code 1.146: Local ハーネス非推奨、2027年2月削除、Copilot ハーネスが 1.143 から新規セッションの既定。 — [1.146 release notes](https://code.visualstudio.com/updates/v1_146)
- 2026-11-16 GitHub Changelog「VS Code retires the Local harness in February 2027」。"Switching harnesses doesn't automatically convert every customization." — [Changelog](https://github.blog/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027)
- VS Code 1.146: "Skills over MCP (Preview)"。"This release of VS Code adds support for SEP-2640 Skills over MCP, allowing MCP servers to automatically provide skills to the model." — [1.146 release notes](https://code.visualstudio.com/updates/v1_146)
- CLI 1.0.125（2026-12-11）までの changelog に、プロンプトファイルの読み込みの記述なし。スキル関連の修正は多数（例: `copilot skill remove` が `.agents/skills`・`.claude/skills` のプロジェクトスキルも削除する、など）。 — [github/copilot-cli changelog](https://github.com/github/copilot-cli/blob/main/changelog.md)
- agentskills.io の仕様ページは 2026-12-12 更新（HTTP last-modified）。内容の変更履歴は今回確認できず。
- 半年より古い情報の確認: 1.129（2026-07-15）の「プロンプトファイルをスキルへ移行」勧告は、2026-12-09 表示の VS Code 現行ページ（上記）でも維持されている。

### Gaps
- GitHub Changelog 上の、スキル／プロンプトファイルに関する 2026-09-13 以降の個別記事は、検索で特定できず（確認できず）。
- agentskills.io 仕様の変更履歴（リポジトリの commit）は未確認。

## 8. 前提への反証・矛盾

### Takeaway
「役割が分かれた2つのファイル」という前提は、現行の VS Code 公式では成り立たない。プロンプトファイルは Local ハーネス専用の旧機能で、スキルに統合されつつある。GitHub Docs は記述が追随していない。

### Cited Findings
- 統合の証拠: スキルが `/` メニューにプロンプトファイルと並ぶ。変換時は `disable-model-invocation: true` で「手動のみ」のスキルになる。 — [VS Code agent-skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)、[Migrate customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)
- Docs 間の矛盾1: VS Code は "Prompt files are legacy and Local-only"。GitHub のチートシートは、プロンプトファイルを Custom agents・Agent skills と同じ表で VS Code ✓ と載せ、注記なし。 — [VS Code overview](https://code.visualstudio.com/docs/agent-customization/overview) と [チートシート](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)
- Docs 間の矛盾2: GitHub Docs の2ページでプロンプトファイルの対応 IDE が違う（解説ページは Xcode を含み、customization library は含まない。チートシートは JetBrains・Xcode が P）。 — [解説](https://docs.github.com/en/copilot/concepts/prompting-and-context/prompt-files)、[library](https://docs.github.com/en/copilot/tutorials/customization-library/prompt-files)
- Docs 間の矛盾3: GitHub の比較ページ（「Comparing Copilot customization features」）はプロンプトファイルを載せず、スキルを「繰り返しのワークフロー」に推す。 — [Comparing](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations)
- 配置の食い違い: GitHub Docs は個人スキルを `~/.copilot/skills` と `~/.agents/skills` の2つとする。VS Code は `~/.claude/skills` も Local／Claude ハーネスで挙げる。
- 仕様の項目の食い違い: agentskills.io の仕様に `argument-hint` / `user-invocable` / `disable-model-invocation` / `context` はない（VS Code 独自）。`allowed-tools` は仕様で Experimental。
- VS Code の Copilot ハーネスと Copilot CLI は同じランタイム: "The Copilot harness uses a shared runtime for core capabilities and more consistent behavior across VS Code, GitHub Copilot CLI, and the GitHub Copilot app." CLI 利用者にとって、スキルは VS Code と共通で使えるが、プロンプトファイルは使えない。

### Inferences
- 資料の組み立て案: 「プロンプトファイル（旧・VS Code の Local 専用、期限 2027年2月）と SKILL.md（現行・複数サーフェス共通）」という新旧の関係で書くのが正確。2つを対等な使い分けとして書くと、VS Code 公式と矛盾する。

### Gaps
- 公式に「プロンプトファイルは deprecated」と書いたページは確認できず。公式の語は "legacy" と、Local ハーネスの "deprecated"（プロンプトファイル自体は "remain supported in Local harness"）。
- 日本語版 VS Code Docs の訳語（プロンプトファイル、エージェントスキル）は未確認。

## 取得できなかった・未精読の項目（まとめ）
- GitHub クラウドエージェント用スキルページの全文、`gh skill` の詳細、VS Code agent-plugins ページの成熟度表記。
- 組織／エンタープライズ単位のスキル配布（記述なし）。
- Visual Studio・JetBrains・Xcode のプロンプトファイル詳細仕様。
