# 依頼者の7ファイル以外の Copilot カスタマイズファイルと、サーフェス別の対応表

調査日: 2026-12-13。原文はすべて英語のまま引用する。「GitHub Docs の raw Markdown」は github/docs リポジトリ main の `content/` 配下を `raw.githubusercontent.com` から取得したもので、docs.github.com の描画前のソース。ページに更新日の記載はない（「日付の記載なし」）。

## 1. 7ファイル以外に Copilot が公式に読むファイルは何か

### Takeaway
7ファイルだけでは網羅にならない。公式ドキュメントには、少なくとも次が追加で出てくる。hooks（`.github/hooks/*.json`）、MCP 設定（`~/.copilot/mcp-config.json`、`.mcp.json`、`.github/mcp.json`、リポジトリ設定）、`copilot-setup-steps.yml`、`copilot-code-review.yml`、プラグイン（`plugin.json`、`marketplace.json`）、CLI 設定（`~/.copilot/settings.json`、`.github/copilot/settings.json`）、`CLAUDE.md` / `GEMINI.md` / `.claude/`、`~/.copilot/` 配下の個人用ファイル。`.copilotignore` は公式資料で確認できなかった。

### Cited Findings

#### 1-1. 公式の一覧ページ（GitHub Docs の cheat sheet）が挙げるファイル
- 公式 cheat sheet の「Filename and location」列は、依頼者の7ファイルより広い。`REVIEW.md` と `*.chatmode.md` はこの表に出ない。hooks、MCP、サブエージェントの行がある。
  - Custom instructions: "`.github/copilot-instructions.md` (repo-wide), `.github/instructions/*.instructions.md` (path-specific), `AGENTS.md` (third-party agents), or personal/org settings via UI on GitHub"
  - Prompt files: "`.github/prompts/*.prompt.md`"
  - Custom agents: "`.github/agents/AGENT-NAME.md` (repository), `/agents/AGENT-NAME.md` in the organization's `.github` or `.github-private` repository (org-level), `/agents/AGENT-NAME.md` in a designated `.github-private` repository (enterprise-level), or user profile"
  - Subagents: "N/A (runtime process, not a user-configured file)"
  - Agent skills: "`.github/skills/<skill-name>/SKILL.md`, `.claude/skills/<skill-name>/SKILL.md`, or `.agents/skills/<skill-name>/SKILL.md` (project); `~/.copilot/skills/<skill-name>/SKILL.md` or `~/.agents/skills/<skill-name>/SKILL.md` (personal)"
  - Hooks: "`.github/hooks/*.json`"
  - MCP servers: "`mcp.json` (path varies by IDE), repository MCP settings on GitHub (applies to Copilot cloud agent and Copilot code review), or `mcp-servers` property in custom agent configurations"
  - 出典: [Copilot customization cheat sheet（raw Markdown）](https://raw.githubusercontent.com/github/docs/main/content/copilot/reference/customization-cheat-sheet.md)（公開 URL: https://docs.github.com/en/copilot/reference/customization-cheat-sheet、日付の記載なし）

#### 1-2. hooks
- パスと形式: リポジトリは `.github/hooks/*.json`、個人は `~/.copilot/hooks/*.json`。形式は `{ "version": 1, "hooks": { ... } }` の JSON。
  - "For Copilot CLI and Copilot cloud agent, you can define repository hooks in .github/hooks/*.json. Copilot CLI also supports personal hooks in ~/.copilot/hooks/*.json."
  - 出典: [Hooks for GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/hooks)（日付の記載なし）
- 読み込み元の全体像（CLI）。policy → user → project → plugins の順に読み、同じイベントは全部実行する。
  - "Hooks are loaded from the following sources in order (policy, then user, then project, then plugins) and combined."
  - 列挙: policy 用 JSON（`/etc/github-copilot/policy.d/*.json`、Windows は `C:\ProgramData\GitHub\Copilot\policy.d\*.json`）、`.github/hooks/*.json`、`~/.copilot/hooks/`（`COPILOT_HOME` があれば `$COPILOT_HOME/hooks/`）、`.github/copilot/settings.json` と `.github/copilot/settings.local.json` の inline `hooks`、`~/.copilot/settings.json` の inline `hooks`、プラグインの `hooks.json`。"Cross-tool .claude/settings.json and .claude/settings.local.json files in the repository are also read."
  - "The CLI no longer reads ~/.copilot/config.json for hooks."
  - 出典: [GitHub Copilot hooks reference](https://docs.github.com/en/copilot/reference/hooks-configuration)（日付の記載なし）
- クラウドエージェントでの読み込み。
  - "In a cloud agent job, the only hook configuration that exists by default is .github/hooks/*.json inside the cloned repository."
  - 同じ出典。クラウドでは "A subset of events fires, and only bash (or command) entries are honored."
- イベント名（CLI の runtime 名）: `sessionStart`、`sessionEnd`、`userPromptSubmitted`、`preToolUse`、`postToolUse`、`postToolUseFailure`、`agentStop`、`subagentStart`、`subagentStop`、`errorOccurred`、`notification`、`permissionRequest`、`preCompact`。
  - 出典: 同上（reference の表）。概念ページには "sessionStart / sessionEnd / userPromptSubmitted / preToolUse / postToolUse / agentStop / subagentStop / errorOccurred" の説明がある（[Hooks for GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/hooks)）。
  - エイリアス（`SessionStart`、`PreToolUse`、`Stop` など）が使える。"Runtime names such as postToolUse and aliases such as PostToolUse are accepted."（agent-scoped hooks の節）
- カスタムエージェントの frontmatter に `hooks` を書くとそのエージェント選択中だけ動く（CLI のみ）。
  - "Declare a hooks event map in a custom agent's frontmatter to run command or HTTP hooks only while that agent is selected." 同じ出典。
- 状態（VS Code）。公開プレビュー。
  - "Visual Studio Code, where the hooks experience is in public preview. Supported events and configuration depend on the agent running the session. See Agent hooks in VS Code." — [Hooks for GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/hooks)
  - VS Code Docs 側の表記は "Agent hooks is in preview and might change before it becomes generally available." — [Configure agent hooks in Visual Studio Code](https://code.visualstudio.com/docs/copilot/customization/hooks)（後継 URL: https://code.visualstudio.com/docs/agent-customization/hooks。日付の記載なし）
  - GitHub Docs の cheat sheet の表では VS Code が "P"（under preview）、Visual Studio・JetBrains・Eclipse・Xcode は ✗、GitHub.com と CLI は ✓。
- 導入時期: 確認できず（今回開いたページに記載なし）。

#### 1-3. MCP サーバー設定
- CLI の個人設定は `~/.copilot/mcp-config.json`。プロジェクト設定は `.mcp.json` または `.github/mcp.json`。同名なら project が優先。
  - "mcp-config.json: Defines MCP (Model Context Protocol) servers available at the user level." / "Project-level MCP configurations (in .mcp.json or .github/mcp.json) take precedence over user-level definitions when server names conflict."
  - キーは `mcpServers`。値は `$VAR`、`${VAR}`、`${VAR:-default}` の展開に対応。
  - 出典: [GitHub Copilot CLI configuration directory](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)（日付の記載なし）
- VS Code の現行ドキュメントでは、Copilot harness 用の MCP 設定先は `~/.copilot/mcp-config.json`（`COPILOT_HOME` があれば `$COPILOT_HOME/mcp-config.json`）とワークスペース直下の `.mcp.json`。
  - "For new Copilot configurations, use these native destinations, not .vscode/mcp.json or profile mcp.json. Those files use the deprecated Local harness's editor-managed servers format."
  - ワークスペース直下 `.mcp.json` の案内は Experimental 設定 `chat.mcp.workspaceRootConfig.enabled` で有効化される（"Experimental"）。
  - 出典: [MCP Configuration（VS Code Docs、Markdown 版）](https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md)（日付の記載なし）
- クラウドエージェントとコードレビューは、GitHub.com のリポジトリ設定で MCP を設定する。
  - "GitHub.com supports MCP servers configured at the repository level. The configuration applies to Copilot cloud agent, automations and Copilot code review. The GitHub MCP server and Playwright MCP server are configured by default."
  - 出典: [Model Context Protocol (MCP)](https://docs.github.com/en/copilot/concepts/customizations/mcp)（日付の記載なし）
- カスタムエージェント内の `mcp-servers` プロパティ。出典は上記 cheat sheet と、VS Code の [Custom Agent File Reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md) の frontmatter 表（"mcp-servers | Object or null | Agent-scoped MCP server definitions..."）。

#### 1-4. `.github/workflows/copilot-setup-steps.yml` と `copilot-code-review.yml`
- クラウドエージェントの環境は `.github/workflows/copilot-setup-steps.yml` で設定する。形式は GitHub Actions のワークフロー。`copilot-setup-steps` という単一のジョブが必須。
  - "You can customize Copilot's environment by creating a special GitHub Actions workflow file, located at .github/workflows/copilot-setup-steps.yml within your repository."
  - "This customization applies only when Copilot runs on GitHub Actions. It doesn't apply to sessions that run in a cloud sandbox."
  - 出典: [Configure the development environment for agents on GitHub Actions](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/customize-the-agent-environment)（日付の記載なし）
- コードレビュー専用の `copilot-code-review.yml`（新しい名前）。
  - "By default, Copilot code review reuses your copilot-setup-steps.yml file, but you can also create a dedicated copilot-code-review.yml file to configure Copilot code review's environment independently of Copilot cloud agent."
  - 同じ出典。置き場所（`.github/workflows/` 想定）はこの文では明示されておらず、確認できず。
  - 変更履歴: 2026-07-17「Copilot code review now utilizes a firewall, custom setup steps, and independent runner configurations.」— [GitHub Changelog 2026-07-17](https://github.blog/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/)

#### 1-5. プラグイン（`plugin.json`、`marketplace.json`）
- CLI のコマンド: `copilot plugin install|uninstall|list|update|enable|disable`、`copilot plugin marketplace add|list|browse|update|remove`。マーケットプレース名は `marketplace.json` の名前で決まる。
  - "The marketplace's own name, from its marketplace.json manifest, becomes its registration key"
  - 出典: [GitHub Copilot CLI plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)（日付の記載なし）
- CLI のインストール先: `~/.copilot/installed-plugins/<marketplace>/<plugin>/`。直接インストールは `_direct` 配下。
  - 出典: [Agent plugins in VS Code](https://code.visualstudio.com/docs/copilot/customization/agent-plugins)（日付の記載なし）。CLI 構成ディレクトリの表にも `installed-plugins/` がある。
- VS Code のプラグイン形式は4種類を認識する。
  - 表: Agent Plugins 1.0 は `plugin.json` で `$schema` が `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`、Copilot は `plugin.json`、Claude は `.claude-plugin/plugin.json`、Legacy OpenPlugin は `.plugin/plugin.json`。
  - "Agent Plugins 1.0 defines skills and MCP servers as portable component types. Other capabilities are client-specific..." / "VS Code reads Copilot-specific components from the com.github.copilot namespace"
  - 出典: [Agent Plugin Authoring Reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md)（日付の記載なし）
- 有効化は VS Code 設定 `chat.plugins.enabled`。
- 状態と変更。
  - 2026-10-28: "Repository plugin defaults and enterprise-managed plugin controls are now generally available in VS Code, Copilot CLI, and the GitHub Copilot app." — [GitHub Changelog](https://github.blog/changelog/2026-10-28-repository-plugin-defaults-and-enterprise-plugin-controls-generally-available/)
  - 2026-11-18: "Team customizations are generally available for organization teams." — [GitHub Changelog](https://github.blog/changelog/2026-11-18-customize-github-copilot-for-your-team/)
  - 2026-11-16: `strictPluginOnlyCustomization` 管理設定。対象は "skills, custom agents, hooks, MCP servers, and executable Copilot extensions" — [GitHub Changelog](https://github.blog/changelog/2026-11-16-control-where-github-copilot-customizations-come-from/)
- リポジトリ側でマーケットプレースと既定プラグインを定義できる（上記 2026-10-28 の記事）。そのファイルのパス名は今回確認できず。

#### 1-6. Copilot CLI の設定ファイルと環境変数
- `~/.copilot/` の一覧（公式表）。`agents/`、`config.json`、`copilot-instructions.md`、`extensions/`、`hooks/`、`ide/`、`installed-plugins/`、`instructions/`、`logs/`、`lsp-config.json`、`mcp-config.json`、`mcp-oauth-config/`、`mcp-secrets/`、`permissions-config.json`、`plugin-data/`、`providers.json`、`session-state/`、`command-history-state/`、`session-store.db`、`settings.json`、`skills/`。
  - 出典: [GitHub Copilot CLI configuration directory](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)（日付の記載なし）
- `config.json` と `settings.json` の役割が変わっている。
  - "User-editable settings are stored in settings.json. These settings were originally stored in config.json. Any user settings in config.json are ignored. That file is used to store internal state, such as installed plugins and trusted folders."
  - 解釈: 依頼文にある `~/.copilot/config.json` を「設定ファイル」として紹介すると、現行ドキュメントと食い違う。ユーザーが編集するのは `settings.json`。
- リポジトリ設定: `.github/copilot/settings.json`（コミットする）と `.github/copilot/settings.local.json`（"typically gitignored and user specific"）。`copilot config --repo` / `--local` で書き込める。リポジトリで上書きできるキーは限定される（"only repo-overridable keys can be written there"）。
  - `.claude/settings.json` と `.claude/settings.local.json` も共通部分を読む。"The CLI also reads .claude/settings.json and .claude/settings.local.json for the shared cross-tool subset of repository settings (such as companyAnnouncements, disableAllHooks, enabledPlugins, extraKnownMarketplaces, and hooks)."
  - 出典: 同上。
- そのほかの個人用ファイル: `lsp-config.json`（LSP サーバー定義）、`providers.json`（BYOK のプロバイダとモデル。平文で資格情報を持つので「Do not commit the file」）、`extensions/`（個人用拡張）、`permissions-config.json`。
- 環境変数（今回の原文で確認できたもの）: `COPILOT_HOME`（設定ディレクトリ）、`COPILOT_CACHE_HOME`、`COPILOT_PROVIDERS_CONFIG`、旧 `COPILOT_PROVIDER_*`、`COPILOT_EDITOR`。ほかに、VS Code Docs が "Standalone GitHub Copilot CLI ... separately supports additional instruction directories through COPILOT_CUSTOM_INSTRUCTIONS_DIRS" と記す（[Migrate Existing Customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md)）。全リストは確認できず。
- 管理者向けの policy hooks、managed settings（`strictPluginOnlyCustomization`、`allowManagedHooksOnly` など）は、個人・チームの運用対象ではない（同じ hooks reference）。

#### 1-7. `CLAUDE.md` / `GEMINI.md` / `.claude/` の互換
- GitHub Docs: エージェント指示は "AGENTS.md, CLAUDE.md or GEMINI.md files"。コードレビューは "AGENTS.md, CLAUDE.md, GEMINI.md or REVIEW.md files"（`ci-support-agents-all` と `ci-support-ccr-only` の reusables）。
  - 出典: [github/docs data/reusables/copilot/ci-support-agents-all.md](https://raw.githubusercontent.com/github/docs/main/data/reusables/copilot/ci-support-agents-all.md)、[ci-support-ccr-only.md](https://raw.githubusercontent.com/github/docs/main/data/reusables/copilot/ci-support-ccr-only.md)
  - リポジトリ指示ページ: "Alternatively, you can use a single CLAUDE.md or GEMINI.md file stored in the root of the repository."（[add-repository-instructions の raw Markdown](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions.md)）
- スキル: `.claude/skills/<skill-name>/SKILL.md` と `.agents/skills/...`、個人は `~/.agents/skills/...` も読む（上記 cheat sheet）。
- VS Code: カスタムエージェントは `.claude/agents`（Claude 形式）も対象。指示は harness ごとに読むファイルが違う。
  - 表: Copilot harness は `.github/copilot-instructions.md` または `AGENTS.md`（targeted は `.github/instructions/**/*.instructions.md` または入れ子の `AGENTS.md`）、Anthropic Claude harness は `CLAUDE.md` または `.claude/CLAUDE.md`（`.claude/rules`）、OpenAI Codex harness は `AGENTS.md`。
  - 出典: [Custom instructions reference（VS Code Docs）](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md)、[Custom Agent File Reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference.md)（日付の記載なし）
  - 注意: "Choosing a Claude model in a Copilot session, for example, doesn't switch to the Claude harness." — [Use custom instructions in VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- 解釈: `CLAUDE.md` を Copilot が読む範囲は「GitHub 側のサーフェス（クラウドエージェント、コードレビュー、CLI）」と「VS Code で Claude harness を選んだとき」で別物。VS Code の Copilot harness の表には `CLAUDE.md` が出ない（Local harness の行には出る）。

#### 1-8. ツールセット（`*.toolsets.jsonc`）、`*.chatmode.md`、VS Code 設定ベースの指示
- ツールセット: Copilot harness では非対応。"Tool sets: deprecated and not supported in the Copilot harness." — [Migrate Existing Customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md)。`*.toolsets.jsonc` というファイル名自体は今回の原文で確認できず（"User-defined tool sets are deprecated" の記述のみ）。
- `*.chatmode.md`: 今回開いた GitHub Docs と VS Code Docs の現行ページに記述なし。関連する記述は、設定 `chat.modeFilesLocations` が "deprecated"（同上）。custom agents の frontmatter で `infer` が "Deprecated"（custom-agent-file-reference）。chat modes → custom agents への改名日付は確認できず。
- 設定ベースの指示（`github.copilot.chat.*.instructions`）。
  - 現行の VS Code Docs は "Local harness settings" として `github.copilot.chat.codeGeneration.useInstructionFiles`（`.github/copilot-instructions.md` を含める）などを列挙。
  - 生成物向けの設定（レビュー、コミットメッセージ、PR 説明）: `github.copilot.chat.reviewSelection.instructions`、`github.copilot.chat.commitMessageGeneration.instructions`（Experimental）、`github.copilot.chat.pullRequestDescriptionGeneration.instructions`（Experimental）。
  - 出典: [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md)
  - `github.copilot.chat.codeGeneration.instructions`（settings に直接書く旧方式）は今回の現行ページに見当たらず、確認できず。

#### 1-9. コンテンツ除外と `.copilotignore`
- コンテンツ除外は Copilot Business / Enterprise の機能で、ファイルではなくリポジトリ・組織の設定で定義する。`.copilotignore` は公式ページに出ない。
  - "You can configure content exclusion to make Copilot ignore certain files." / "Organizations with a Copilot Business or Copilot Enterprise plan." / "Repository administrators, organization owners, and enterprise owners can configure content exclusion."
  - 出典: [Content exclusion for GitHub Copilot](https://docs.github.com/en/copilot/concepts/context/content-exclusion)（日付の記載なし）
  - "Content exclusion is not a filesystem security boundary and cannot guarantee prevention of every form of file access."
  - 対応の表（原文の描画で記号が欠落）。Copilot CLI、Copilot in the cloud、Copilot code review の行は、インライン補完が "Not applicable"。Chat and agent 列の記号はテキスト化できず。確認できず（要ブラウザ確認）。
- `.copilotignore` が公式に存在するか: 今回の検索・ページ内検索で公式の記述は見つからなかった。確認できず（存在しないと断定はしない）。

#### 1-10. Copilot Memory と Copilot Spaces
- Copilot Memory: 基本はクラウドサービスで、ファイルではない。Experimental でリポジトリ内ファイルも選べる。
  - "Use Copilot Memory to store repository facts and user preferences in the cloud. An Experimental local-storage option stores repository facts in the working tree instead."
  - "you can store repository memories in .github/copilot-memories.jsonl instead of the cloud memory service" / 設定 `chat.copilot.memory.local.enabled`（既定オフ）。
  - "The file is part of the working tree and can be included in commits"
  - 出典: [Use memory with agents in VS Code](https://code.visualstudio.com/docs/agents/run/memory.md)（日付の記載なし）
- Copilot Spaces: GitHub.com 上の機能で、ファイル形式の設定ではない。ファイルやフォルダを「追加」するコンテキスト機能。
  - 検索結果の要約: "Attached files load in full" と "GitHub files ... are automatically updated as they change"。Spaces の docs ページ（`concepts/context/spaces`）を直接開けておらず、原文の引用は確認できず。URL のみ: https://docs.github.com/en/copilot/concepts/context/spaces
  - ファイルベースでないという結論は、解釈。

#### 1-11. 組織レベル（`.github-private`）
- カスタムエージェントの組織定義: "`/agents/AGENT-NAME.md` in the organization's `.github` or `.github-private` repository (org-level), `/agents/AGENT-NAME.md` in a designated `.github-private` repository (enterprise-level)" — 上記 cheat sheet。
- 組織の custom instructions は GitHub の UI で設定する（ファイルではない）。"Organization custom instructions are currently supported for sessions running on the GitHub website (in cloud sandboxes or on GitHub Actions) and for Copilot code review. They are not supported in local client sessions."（[response customization の概念ページ](https://docs.github.com/en/copilot/concepts/prompting/response-customization) の要約。原文そのままでなく WebFetch による要約のため、要再確認）
  - VS Code 側: "Organization instructions are managed on GitHub rather than in a repository file."（[Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference.md)）
- `.github-private` の中身の全一覧（スキル、フック等）は確認できず。

#### 1-12. 新しいサーフェスと概念
- "GitHub Copilot app"（デスクトップアプリ）が、hooks、MCP、プラグインの対象サーフェスに加わっている（[Hooks for GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/hooks)、[MCP](https://docs.github.com/en/copilot/concepts/customizations/mcp)）。依頼者の指定サーフェスに含まれないが、読者が目にする。
- VS Code は "agent harness"（Copilot / Claude / Codex / Local）の概念を導入した。どのファイルを読むかは harness で決まる（1-7、1-8）。
- 自動化（Copilot automations）: 2026-10-28 に複数の更新（[Create and manage Copilot automations in VS Code](https://github.blog/changelog/2026-10-28-create-and-manage-copilot-automations-in-visual-studio-code/) ほか）。プラグイン内の "automation templates" は VS Code 固有で、ポータブルではない（[Agent Plugin Authoring Reference](https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md)）。ファイル仕様は今回詳細確認できず。

### Inferences
- 依頼者の7ファイルは「指示・プロンプト・エージェント・スキル」の系統は押さえているが、実行系（hooks、MCP、setup steps）と配布系（プラグイン、マーケットプレース）、CLI 設定が抜けている。
- 組み込み機器の部門の運用では、`.github/hooks/*.json`、MCP 設定、`copilot-setup-steps.yml`（クラウドエージェントを使う場合）が追加候補になる。ただし hooks の VS Code 版は公開プレビュー。
- `REVIEW.md` が依頼者の7つに入っていたのは妥当。コードレビュー専用で、公式の根拠は1-1 の cheat sheet ではなく 2026-07-17 の changelog と code review docs。

### Gaps
- hooks、プラグインの導入日: 今回開いたページに記載なし。
- リポジトリでマーケットプレース・既定プラグインを定義するファイルのパス: 確認できず。
- `*.toolsets.jsonc` の公式記述、`*.chatmode.md` の現行記述、`.copilotignore`: 確認できず。
- `COPILOT_*` 環境変数の完全な一覧: 確認できず。
- `.github-private` の中身の全一覧、Spaces の原文: 確認できず。
- コンテンツ除外の対応表の ○× は、描画から欠落して読み取れなかった。

## 2. サーフェス × ファイル種別の対応表

### Takeaway
GitHub Docs には公式の対応表が2つある。「custom instructions の種類 × 環境」（`custom-instructions-support`）と「機能 × IDE・サーフェス」（cheat sheet）。どちらも JetBrains・Eclipse・Xcode は、ほとんどが "P"（preview）。hooks は VS Code でも "P"。これらの表に CLI の個人ファイルや `.claude/` の細部は載らないので、VS Code Docs と CLI Docs で補う必要がある。

### Cited Findings

#### 2-1. 公式表A: IDE and surface support（cheat sheet、原文の表）
記号: ✓ = supported、✗ = not supported、P = under preview。出典: [Copilot customization cheat sheet（raw Markdown）](https://raw.githubusercontent.com/github/docs/main/content/copilot/reference/customization-cheat-sheet.md)（日付の記載なし。取得日 2026-12-13）

| Feature | VS Code | Visual Studio | JetBrains IDEs | Eclipse | Xcode | GitHub.com | Copilot CLI |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Custom instructions | ✓ | ✓ | P | P | P | ✓ | ✓ |
| Prompt files | ✓ | ✓ | P | ✗ | P | ✗ | ✗ |
| Custom agents | ✓ | ✓ | P | P | P | ✓ | ✓ |
| Subagents | ✓ | ✗ | P | P | P | ✗ | ✓ |
| Agent skills | ✓ | ✓ | P | ✗ | ✗ | ✓ | ✓ |
| Hooks | P | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ |
| MCP servers | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

- 原文の注記: "For the full Copilot feature matrix, see /copilot/reference/copilot-feature-matrix#features-by-ide." / "GitHub recommends using the latest stable IDE, Copilot CLI, and Copilot extension versions".
- 解釈上の注意: 列は "GitHub.com" であり、クラウドエージェントとコードレビューを区別していない。この表に、依頼者が求める「コードレビュー」「クラウドエージェント」の列はない。

#### 2-2. 公式表B: custom instructions の種類 × 環境（custom-instructions-support）
出典: [Support for different types of custom instructions（raw Markdown と reusables）](https://raw.githubusercontent.com/github/docs/main/content/copilot/reference/custom-instructions-support.md)（公開 URL: https://docs.github.com/en/copilot/reference/custom-instructions-support。日付の記載なし）

記号の定義（reusables の原文）:
- Personal: "Personal instructions."
- Repository-wide: "Repository-wide instructions (using the .github/copilot-instructions.md file)."
- Organization: "Organization instructions."
- Path-specific: "Path-specific instructions (using .github/instructions/**/*.instructions.md files)."
- Agent（all）: "Agent instructions (using AGENTS.md, CLAUDE.md or GEMINI.md files)."
- Agent（agents-only）: "Agent instructions (using an AGENTS.md file)."
- Agent（コードレビュー）: "Agent instructions (using AGENTS.md, CLAUDE.md, GEMINI.md or REVIEW.md files)."

表（原文の構造を行列に直したもの。◯ = 列挙されている、— = 列挙なし）:

| 環境 | 機能 | Personal | Repo-wide | Path-specific | Agent 指示 | Organization |
|---|---|:-:|:-:|:-:|---|:-:|
| GitHub.com | Copilot Chat | ◯ | ◯ | — | — | ◯ |
| GitHub.com | クラウドエージェント | — | ◯ | ◯ | AGENTS/CLAUDE/GEMINI | ◯ |
| GitHub.com | コードレビュー | — | ◯ | ◯ | AGENTS/CLAUDE/GEMINI/REVIEW | ◯ |
| VS Code | Chat | — | ◯ | ◯ | AGENTS.md のみ | — |
| VS Code | クラウドエージェント | — | ◯ | ◯ | AGENTS/CLAUDE/GEMINI | — |
| VS Code | コードレビュー | — | ◯ | — | — | — |
| Visual Studio | Chat | — | ◯ | ◯ | — | — |
| Visual Studio | コードレビュー | — | ◯ | — | — | — |
| JetBrains | Chat | ◯ | ◯ | ◯ | — | — |
| JetBrains | クラウドエージェント | — | ◯ | ◯ | AGENTS/CLAUDE/GEMINI | — |
| JetBrains | コードレビュー | — | ◯ | ◯ | — | — |
| Eclipse | Chat | — | ◯ | — | — | — |
| Eclipse | クラウドエージェント | — | ◯ | ◯ | AGENTS/CLAUDE/GEMINI | — |
| Eclipse | コードレビュー | 原文: "Custom instructions are currently not supported." | | | | |
| Xcode | Chat | — | ◯ | ◯ | — | — |
| Xcode | クラウドエージェント | — | ◯ | ◯ | AGENTS/CLAUDE/GEMINI | — |
| Xcode | コードレビュー | — | ◯ | ◯ | — | — |
| Copilot CLI | （全体） | ◯（`~/.copilot/copilot-instructions.md` または `~/.copilot/instructions/**/*.instructions.md`） | ◯ | ◯ | AGENTS/CLAUDE/GEMINI | — |

- JetBrains の原文補足: "In JetBrains IDEs, you can manage supported customizations from the Agent Customizations editor."
- 対応表の元データのうち、VS Code の「コードレビュー」行は Repository-wide のみ。一方、GitHub.com のコードレビューは path-specific と `REVIEW.md` 等を含む。つまり同じコードレビューでも、起動する環境で読むファイルが異なる、と表は示している（解釈）。
- Eclipse のコードレビュー行は原文が空欄でなく「not supported」と明記している。
- 注意: 表A（cheat sheet）では VS Code の Custom instructions が ✓、表B では VS Code Chat の Agent 指示が "AGENTS.md のみ"。表A は ✓ をまとめて示しており、表B で細目が分かれる。

#### 2-3. 概念ページの記述（response customization）
- WebFetch の要約によると、`Organization custom instructions are currently supported for sessions running on the GitHub website (in cloud sandboxes or on GitHub Actions) and for Copilot code review. They are not supported in local client sessions.` とある（要約のため、原文での再確認が必要）。出典: [response-customization](https://docs.github.com/en/copilot/concepts/prompting/response-customization)（日付の記載なし。リダイレクト先 URL は未確認）。

#### 2-4. VS Code Docs と CLI Docs による補足（ファイル種別 × サーフェス）

| ファイル | VS Code（Copilot harness） | Copilot CLI | クラウドエージェント | コードレビュー | 出典 |
|---|---|---|---|---|---|
| `.github/copilot-instructions.md` | 読む | 読む | 読む | 読む | 表B、VS Code reference |
| `*.instructions.md` | 読む（`.github/instructions/**`） | 読む（個人は `~/.copilot/instructions/**`） | 読む | 読む（GitHub.com） | 表B、CLI 構成ディレクトリ |
| `AGENTS.md` | 読む（入れ子も） | 読む | 読む | 読む | 表B、VS Code reference |
| `CLAUDE.md` | Claude harness で読む | 読む | 読む | 読む | 表B、VS Code reference |
| `*.prompt.md` | Local harness のみ（"legacy and Local-only"） | 非対応（表A ✗） | 非対応（表A GitHub.com ✗） | 確認できず | VS Code overview、表A |
| `*.agent.md` | 読む（`.github/agents`、`~/.copilot/agents`） | 読む（`~/.copilot/agents/`） | 読む | 確認できず | custom-agent-file-reference、CLI 構成ディレクトリ |
| `SKILL.md` | 読む | 読む | 読む | head branch の skills を読む | cheat sheet、code review docs |
| `REVIEW.md` | 確認できず | 確認できず | 表B に列挙なし | 読む | code review docs、changelog 2026-07-17 |
| hooks（`.github/hooks/*.json`） | 公開プレビュー | 読む | 読む（一部のイベント） | 確認できず | hooks 概念ページ |
| MCP 設定 | `~/.copilot/mcp-config.json`、`.mcp.json` | `~/.copilot/mcp-config.json`、`.mcp.json`、`.github/mcp.json` | リポジトリ設定 | リポジトリ設定 | MCP 概念ページ、VS Code MCP reference |
| `copilot-setup-steps.yml` | 対象外（クラウド用） | 対象外 | Actions 上のセッションのみ | 既定で再利用 | customize-the-agent-environment |
| `.github/copilot/settings.json` | 確認できず | 読む | 確認できず | 確認できず | CLI 構成ディレクトリ |

- `VS Code × REVIEW.md`、`CLI × REVIEW.md` は確認できず（表B の VS Code コードレビュー行にも REVIEW.md はない）。
- JetBrains、Eclipse、Xcode、Visual Studio の個別ファイル（`*.agent.md` のパスなど）は今回確認できず。表A と表B の範囲のみ。

### Inferences
- 「サーフェスごとに読むファイルが違う」は公式表から直接言える。VS Code の Chat は `AGENTS.md` のみで `CLAUDE.md` は表B で列挙されない。
- 読者（VS Code と CLI を使う）にとっては、2サーフェスの差は主に次の点。`*.prompt.md` は VS Code の Local harness のみ。個人ファイルは CLI が `~/.copilot/`、VS Code の Copilot harness も `~/.copilot/` を共有する（VS Code reference の User instructions の表）。

### Gaps
- cheat sheet と表B の公開版 docs.github.com の描画表の発行日は確認できず。raw Markdown は main の現在内容。
- JetBrains 等のファイル別の詳細パス、Visual Studio の hooks 以外の詳細: 確認できず。
- Copilot Chat on GitHub.com の `.github/instructions/` 対応: 表B に「Path-specific」の記載なし。

## 3. チームでコミットするものと個人のホームに置くもの

### Takeaway
公式ドキュメント上、リポジトリ側は `.github/` 配下（instructions、hooks、agents、skills、`copilot/settings.json`）と `AGENTS.md`、`.mcp.json`。個人側は `~/.copilot/` 配下。これは公式の記述から読み取れる分類で、公式が「チームはこれをコミットすべき」と一覧で述べているわけではない。

### Cited Findings
- リポジトリ設定と個人用設定の分離が明文化されている。
  - `.github/copilot/settings.json`: 共有。`.github/copilot/settings.local.json`: "Create .github/copilot/settings.local.json in the repository for personal overrides that should not be committed. Add this file to .gitignore."（[CLI 構成ディレクトリ](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)）
- 個人用の場所（原文）: `~/.copilot/copilot-instructions.md`、`~/.copilot/instructions/`、`~/.copilot/agents/`、`~/.copilot/skills/`（または `~/.agents/skills/`）、`~/.copilot/hooks/`、`~/.copilot/mcp-config.json`、`~/.copilot/settings.json`、`~/.copilot/providers.json`（"Do not commit the file to a repository or share it without removing credentials"）。
- プロジェクト（共有）の場所（原文）: `.github/copilot-instructions.md`、`.github/instructions/`、`.github/prompts/`、`.github/agents/`、`.github/skills/`（または `.claude/skills/`、`.agents/skills/`）、`.github/hooks/*.json`、`AGENTS.md`、`.mcp.json`（または `.github/mcp.json`）、`.github/workflows/copilot-setup-steps.yml`。出典: cheat sheet、CLI 構成ディレクトリ、MCP の記述。
- VS Code の個人用指示は Settings Sync の対象。ただし移行したファイルは対象外: "The migrated files are not included in Settings Sync."（[Migrate Existing Customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md)）
- 実験的な `.github/copilot-memories.jsonl` は、コミットされうる点に注意が必要: "can be included in commits, including commits made by the agent or the Agents window. Review its contents before committing"（[Use memory with agents in VS Code](https://code.visualstudio.com/docs/agents/run/memory.md)）
- `.github/copilot/settings.json` と `.github/hooks/*.json` にはコマンドを実行する設定が入りうる。VS Code は repository hooks の実行に信頼済みワークスペースを要求する（hooks 設定の移行手順に "Local execution requires setting(chat.useHooks) and a trusted workspace" とあるのはカスタムエージェント内 hooks の記述）。

### Inferences
- 「チームで共有」と「個人」を分ける判断は、`~/.copilot/` と `.github/` の対応から作れる。組み込みの部門が最初にコミットするのは、`.github/copilot-instructions.md`、`*.instructions.md`、`AGENTS.md`、スキル、hooks が候補（公式が推奨しているという意味ではない）。

### Gaps
- 公式に「チームで共有すべきファイル一覧」と明言した記述: 確認できず。

## 4. 直近12か月の名称・用語の変更（ファイル名、設定に影響するもの）

### Takeaway
最も影響が大きいのは、VS Code の Local harness の廃止予定（2027年2月削除）と、Copilot harness への移行。ファイルの読み先が変わる。`coding agent → cloud agent` の改名日付と `excludeAgent` の値は今回の原文で確認できなかった。

### Cited Findings
- VS Code の Local harness は非推奨。2026-11-16 の changelog。
  - "Visual Studio Code 1.146 deprecates the Local harness ... The Local harness will be removed in February 2027." / "Its replacement, the Microsoft Copilot harness, is built into VS Code and has been the default for new sessions since VS Code 1.143."
  - 出典: [VS Code retires the Local harness in February 2027](https://github.blog/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027/)
  - 影響: Local harness の入力（`.vscode/mcp.json`、プロンプトファイル、ツールセット、チャット参加者）はコピーされない。VS Code Docs は "Prompt files ... legacy and Local-only. Use agent skills for new work." と述べる（[Customize agents for your workflow](https://code.visualstudio.com/docs/agent-customization/overview.md)）。
- VS Code の docs URL が `/docs/copilot/customization/...` から `/docs/agent-customization/...` と `/docs/agents/...` へ移動している（llms.txt の現行 URL。旧 URL も現在開ける）。出典: [VS Code llms.txt](https://code.visualstudio.com/llms.txt)。移動の日付は確認できず。
- `~/.copilot/config.json` → `~/.copilot/settings.json`（ユーザー設定の移動）: 上記 1-6。日付は確認できず。
- CLI の `copilot plugins` は `copilot plugin` の旧名エイリアス: "copilot plugins (plural) is a legacy alias for copilot plugin"（[CLI plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)）。
- CLI の `--config-dir` は非推奨で `COPILOT_HOME` を使う: "This option is deprecated. Use COPILOT_HOME instead."（同上）。
- 設定の非推奨: `chat.agentSkillsLocations`（deprecated）、`chat.modeFilesLocations`（deprecated）、`chat.agentFilesLocations` と `chat.instructionsFilesLocations`（"not deprecated"）。出典: [Migrate Existing Customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md)。
- 用語: 現行 docs は "Copilot cloud agent"（略称 "Copilot in the cloud"）を使用（例: [hooks reference](https://docs.github.com/en/copilot/reference/hooks-configuration) の "Copilot in the cloud"）。"coding agent" からの改名日付は今回の原文で確認できず。
- `excludeAgent`: 今回開いた現行ページの検索で出現せず、確認できず。
- ブランド変更: "Microsoft Copilot harness"、"GitHub Copilot app" の新語が登場している（上記）。

### Inferences
- 学習会資料で `chat modes` や `.vscode/mcp.json` を紹介する場合は、現行ドキュメントでは「Local harness 向けの旧形式」として扱われる点を明記する必要がある。

### Gaps
- cloud agent への改名日、`excludeAgent` の値と廃止の経緯、chat modes → custom agents の日付: 確認できず。

## 5. 直近3か月（2026-09-13 以降）の変更

### Takeaway
プラグイン配布の GA、VS Code の Local harness 廃止予告、コードレビューのカスタマイズ強化が中心。以下は GitHub Changelog の一覧（`changelog/feed/` を取得し、題名で絞った結果）と本文を読んだもの。

### Cited Findings
全 URL は https://github.blog/changelog/ 配下。

- 2026-12-12 Decision models in GitHub Copilot CLI and SDK（`.../2026-12-12-decision-models-in-github-copilot-cli-and-sdk/`）— 本文は未読。
- 2026-12-09 Create and edit Word, Excel and PowerPoint files in the GitHub Copilot app（本文は未読）。
- 2026-11-30 Automation and more in GitHub Copilot for JetBrains（`2026-11-30-automation-and-more-in-github-copilot-for-jetbrains`）— 本文は未読。
- 2026-11-18 Customize GitHub Copilot for your team: "Team customizations are generally available for organization teams."（本文確認済み）
- 2026-11-17 GitHub Copilot app, Microsoft Ignite releases: Azure DevOps 連携（public preview）、browser use（public preview）、GHES 対応 GA（本文確認済み）。
- 2026-11-17 GitHub Copilot CLI adds Microsoft Entra sign-in as a preview（題名のみ）。
- 2026-11-16 Control where GitHub Copilot customizations come from: `strictPluginOnlyCustomization`（本文確認済み）。
- 2026-11-16 VS Code retires the Local harness in February 2027（本文確認済み）。
- 2026-10-28 Repository plugin defaults and enterprise plugin controls generally available（本文確認済み）。
- 2026-10-28 Copilot automations 関連: Build shared workflows for your team with Copilot automations / Create and manage Copilot automations in VS Code / New tools, triggers, and cost controls / Copilot automations now learn from outcomes（題名のみ）。
- 2026-10-28 Agent merge watches and fixes pull requests in the cloud（題名のみ）。
- 2026-10-28 Copilot code review: merge with confidence with Max and approvals（題名のみ）。
- 2026-10-28 GitHub Agentic Workflows generally available（題名のみ）。
- 2026-10-22 Custom skills, agents, and MCP servers in usage metrics API（題名のみ）。
- 2026-10-07 Discover local models in GitHub Copilot CLI（題名のみ）。
- 2026-10-01 Dynamic workflows in Copilot CLI and the Copilot app（題名のみ）。
- 2026-09-25 Agentic autofix now uses Copilot Memory（題名のみ）。
- 2026-09-18 Copilot code review: an improved review experience（検索結果の題名のみ）。
- 2026-09-17 Agentic CLI customizations now in the usage metrics API（題名のみ）。
- 2026-12-09 Severity filters for Copilot code review、2026-11-17 Copilot code review adaptive effort, secret detection and more（題名のみ）。
- 6か月以内でやや古いが関連: 2026-07-17 Copilot code review customization and configurability improvements — "Custom instructions are now read from the head branch of the pull request instead of the base branch. This includes copilot-instructions.md, *.instructions.md, agent skills, and AGENTS.md." / "Copilot code review now reads REVIEW.md, GEMINI.md, and CLAUDE.md files from your repository"（本文確認済み）。2026-06-18 "Copilot code review: AGENTS.md support and UI improvements"（検索結果の題名のみ）。2026-08-24 Copilot harness GA in Copilot for JetBrains（URL のみ確認）。
- VS Code リリースノート: 今回の調査でリリースノートの本文は開いていない。changelog の記述から、1.143 で Copilot harness が新規セッションの既定、1.146 で Local harness の非推奨（2026-11-16 changelog）。それ以外の項目は確認できず。
- docs の更新日: VS Code overview ページは "Last updated: 12/9/2026"（WebFetch の抽出結果）。

### Inferences
- この3か月の変更は「ファイルが増えた」より「どの harness・サーフェスがどのファイルを読むか」「配布と管理（プラグイン、マーケットプレース、管理設定）」が中心。

### Gaps
- 上記「題名のみ」の記事の本文、VS Code 1.143〜1.14x のリリースノート本文、Copilot CLI の releases/changelog: 未確認。
- 本調査の changelog 一覧は題名のキーワード絞り込みによる。網羅ではない。

## 6. 「完全な1つの一覧」が作れるかへの反証・留意点

### Takeaway
単一の完全な一覧は作れない。公式の2つの表（cheat sheet と instructions support）が互いに粒度が違い、VS Code Docs は harness ごとに別の表を持ち、プレビューや非推奨が混在する。

### Cited Findings
- 公式表の間に粒度の差: cheat sheet は VS Code の Custom instructions を ✓ とするだけだが、`custom-instructions-support` は VS Code Chat の Agent 指示を "AGENTS.md" のみとする（上記 2-1、2-2）。
- 表の凡例が異なる: cheat sheet は ✓/✗/P、instructions support は列挙式。
- cheat sheet に載らない公式ファイルがある。`REVIEW.md`（reusables と changelog にある）、`copilot-setup-steps.yml`（別ページ）、`.github/copilot/settings.json`（CLI 構成ディレクトリ）、`copilot-code-review.yml`（setup ページ）。
- VS Code Docs は harness 依存: "The harness determines which instruction files it reads." / "Don't rely on a universal precedence order: combination rules differ by harness."（[Use custom instructions in VS Code](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)）
- 同じ機能名でも GitHub Docs と VS Code Docs で表記が異なる。例: hooks の VS Code 側は "Preview"、`.github/hooks/*.json` の対象サーフェスは CLI とクラウドエージェント。
- hooks の説明に "Do not assume that the same events, input, or output work unchanged across surfaces."（[Hooks for GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/hooks)）
- プレビュー・Experimental: hooks（VS Code、public preview）、`.mcp.json` のワークスペース直下案内（Experimental 設定）、`.github/copilot-memories.jsonl`（Experimental）、Customization Marketplace（Preview）、Copilot connectors（public preview）、JetBrains・Eclipse・Xcode の多くが "P"。
- 非推奨・撤去予定: Local harness（2027年2月）、プロンプトファイル（"legacy"）、ツールセット、chat participants（"deprecated and not supported in the Copilot harness"）。
- ドキュメント側の移動が頻繁: VS Code の URL 体系変更、`config.json` → `settings.json`。

### Inferences
- 資料では「一覧を1つ示す」より、「公式の cheat sheet を入口にし、サーフェスごとの差を表で示す」ほうが、検証可能。

### Gaps
- GitHub Docs の feature matrix（`copilot-feature-matrix#features-by-ide`）は未確認。
- 各 IDE（JetBrains 等）固有ドキュメントの個別ファイル仕様は未確認。

## 7. 依頼者の前提（7ファイルが Copilot のカスタマイズファイル）への賛否の証拠

### 支持する証拠
- cheat sheet は `.github/copilot-instructions.md`、`.github/instructions/*.instructions.md`、`AGENTS.md`、`.github/prompts/*.prompt.md`、`.github/agents/`、`SKILL.md` を挙げる（1-1）。
- `REVIEW.md` はコードレビューの公式の読み込み対象（2026-07-17 changelog、code review docs: "Copilot code review also reads custom instructions from CLAUDE.md, GEMINI.md, and REVIEW.md files in your repository, if they exist."）。

### 反証・不足する証拠
- 指示系の拡張: `CLAUDE.md`、`GEMINI.md`、`~/.copilot/copilot-instructions.md`、`~/.copilot/instructions/`。
- 実行・接続・環境: hooks、MCP 設定、`copilot-setup-steps.yml`、`copilot-code-review.yml`。
- 配布・設定: プラグイン（`plugin.json`、`marketplace.json`）、`.github/copilot/settings.json`、`~/.copilot/settings.json`。
- 依頼者の7つのうち `*.prompt.md` は、VS Code では "legacy and Local-only"、2027年2月に Local harness が削除される（4章）。学習会資料に載せるなら状態を明記する必要がある。

### Gaps
- 「7つで十分」と述べる公式の記述は見つからなかった。
