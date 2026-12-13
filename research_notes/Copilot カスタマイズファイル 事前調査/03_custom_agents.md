# GitHub Copilot カスタムエージェント（*.agent.md）事前調査（調査日 2026-12-13）

調査方法の注記
- GitHub Docs は、公開ページ（docs.github.com）と、同一内容の原文 Markdown（github.com/github/docs の main ブランチ、`https://raw.githubusercontent.com/github/docs/main/content/copilot/...`）の両方を読んだ。引用は原文 Markdown のもの。`{% data variables... %}` などの変数は製品名（Copilot、カスタム エージェント等）の置き換えで、引用では `[...]` に直さず原文のまま残した。
- VS Code Docs は `https://code.visualstudio.com/docs/...` の `.md` 版（原文）を読んだ。ページの `ms.date` は 3 ページとも `12/9/2026`（2026-12-09）。
- GitHub Docs のページには更新日の表示がなく、`git log` も取得できなかった。そのため GitHub Docs の日付はすべて「日付の記載なし」とする。
- VS Code Docs は 2026 年後半に大きく再編され、旧 URL（`/docs/copilot/customization/custom-agents`）は `/docs/agent-customization/custom-agents` に移っている。「Local ハーネス」「Copilot ハーネス」という新しい区分が導入されている。
- 取得できず確認していないもの: Copilot CLI のリリースノート（github/copilot-cli の releases）、Visual Studio / JetBrains / Eclipse / Xcode 各ドキュメントの個別ページ、Copilot code review・GitHub Mobile でのカスタムエージェントの扱い。

---

## 1. 配置場所（パス）と現在の位置づけ

### Takeaway
リポジトリは `.github/agents/`、ユーザーは Copilot CLI・VS Code とも `~/.copilot/agents/`、組織・エンタープライズは `.github` / `.github-private` リポジトリの `agents/` フォルダ。Claude 形式（`.claude/agents/*.md`）は VS Code と Copilot CLI が読む。VS Code の「プロファイルフォルダ」は Local ハーネス用で、Local ハーネスは廃止予定。組織・エンタープライズ共有は GitHub Docs 上で「public preview」の注記が付いている。

### Cited Findings
- リポジトリ（cloud agent）: 「This will open a template agent profile called `my-agent.agent.md` in the `.github/agents` directory of your target repository.」「Note that the filename may only contain the following characters: `.`, `-`, `_`, `a-z`, `A-Z`, `0-9`.」 — [Creating custom agents for Copilot cloud agent（原文 Markdown: how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents.md）](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/create-custom-agents)（日付の記載なし）
- 組織: 「Organization-level custom agents are stored in the `/agents` directory of your organization's `.github` or `.github-private` repository. Both work the same way and make the custom agents available to all members of the organization, regardless of whether they have access to the repository itself.」 — [Preparing to use custom agents in your organization](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/prepare-for-custom-agents)（日付の記載なし）
- 組織・エンタープライズ共有の位置づけ: 同ページ冒頭に「Copilot custom agents are in public preview and subject to change.」（公開ページで確認。原文は `custom-agents-preview-note` の再利用文）。
- エンタープライズ: 「Enterprise-level custom agents are defined in a `.github-private` repository within an organization in your enterprise.」 — [Preparing to use custom agents in your enterprise（原文 Markdown: how-tos/administer-copilot/manage-for-enterprise/manage-agents/prepare-for-custom-agents.md）](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-agents/prepare-for-custom-agents)（日付の記載なし）
- 組織・エンタープライズのファイルパス: 「If you are creating an organization or enterprise-level custom agent, delete the `.github/` portion of the file path to move your template to the root `agents` directory.」 — 上記 create-custom-agents ページ
- 優先順位（同名時）: 「the lowest level configuration overrides higher-level configurations. This means that a repository-level agent would take precedence over an organization-level agent, and the organization-level agent would override an enterprise-level agent.」 — [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)（日付の記載なし）。重複判定は「The configuration file's name (minus `.md` or `.agent.md`) is used for deduplication between levels」。
- Copilot CLI のユーザー・プロジェクト: 「**Project** (`.github/agents/`)」「**User** (`~/.copilot/agents/`)」「If personal and repository custom agents have the same ID, the personal agent is used.」 — [Creating and using custom agents for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli)（日付の記載なし）
- Copilot CLI の読み込み優先順位表: User `~/.copilot/agents/`（1 最優先）、Project `.github/agents/`（2）、Project `.claude/agents/`（3）、Added root（`--add-dir` 配下の `.github/agents/` と `.claude/agents/`）、Plugin `<plugin>/agents/`、Remote「Organization or enterprise agents」（6 最低）。「Every project `.github/agents/` directory is loaded before any project `.claude/agents/` directory.」 — [Copilot CLI command reference（Custom agent locations）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#custom-agents-reference)（日付の記載なし）
- VS Code の配置表: Workspace `.github/agents`（`.agent.md` または `.md`）、Workspace（Claude format）`.claude/agents`、User (Copilot) `~/.copilot/agents`、User (Anthropic Claude) `~/.claude/agents`。 — [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)（ms.date 2026-12-09）
- VS Code の「プロファイルフォルダ」: 「The **Local** harness stores user-level custom agents in VS Code profile storage, separate from harness user folders such as `~/.copilot/agents` and `~/.claude/agents`.」 同ページ。Copilot ハーネスについては「The Copilot harness does not read custom agents and instructions stored in VS Code profile user data. User customization migration copies agents to `~/.copilot/agents` and instructions to `~/.copilot/instructions`」 — [Migrate existing customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)（ms.date の確認は未実施）
- VS Code の組織レベル: 「VS Code automatically detects organization-level custom agents to which your account has access.」「Discovery of organization-level custom agents is enabled by default. To stop showing them in chat, set `github.copilot.chat.organizationCustomAgents.enabled` to `false`.」 — Custom agent file reference
- Claude 形式: 「Agent files in `.claude/agents` use plain `.md` files and the Claude subagents format.」 フィールドは name / description / tools / disallowedTools / model / permissionMode / skills / mcpServers / hooks / memory。「When Local loads a Claude-format agent, it maps supported Claude tool and model names to their VS Code equivalents. This compatibility does not make all Claude runtime features available in Local.」 — Custom agent file reference
- GitHub 公式の一覧表（cheat sheet）の書き方: 「`.github/agents/AGENT-NAME.md` (repository), `/agents/AGENT-NAME.md` in the organization's `.github` or `.github-private` repository (org-level), `/agents/AGENT-NAME.md` in a designated `.github-private` repository (enterprise-level), or user profile」 — [Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)（日付の記載なし）

### Inferences（調査者の解釈）
- 勉強会資料では「リポジトリ `.github/agents/*.agent.md`、ユーザー `~/.copilot/agents/`」を標準として書ける（CLI と VS Code の Copilot ハーネスで共通）。「VS Code のプロファイルフォルダ」は Local ハーネス限定で、Local ハーネスは廃止予定（5 節参照）なので、新規資料では勧めない方が安全。
- cheat sheet は `.agent.md` を書かず `AGENT-NAME.md` と書いており、CLI の記述（`.agent.md` または `.md`）と表記が揺れる。

### Gaps
- 組織・エンタープライズ共有が「public preview」である点は、組織向け準備ページの注記に基づく。GA に変わったことを示す記述は確認できず。
- ユーザーレベルの GitHub.com（cloud agent）側の置き場所は確認できず（cheat sheet の「user profile」のみ）。
- Copilot CLI が `~/.claude/agents` を読むかは確認できず（CLI の優先順位表に記載がない）。

---

## 2. 名称の変遷（chat modes → custom agents）と日本語表記

### Takeaway
VS Code 1.106（2025-11-12）で「chat modes」が「custom agents」に改称され、`.github/agents/*.agent.md` に移った。旧 `.chatmode.md`（`.github/chatmodes`）は当時は引き続き動作した。現在の VS Code リファレンスは「rename them to `.agent.md`」と書く。GitHub Docs 日本語版の用語は「カスタム エージェント」「エージェント プロファイル」。

### Cited Findings
- 「Chat modes have been renamed to custom agents throughout VS Code to better align with terminology used in other environments.」「When you create custom agents, the definition files are now located in `.github/agents` in your workspace. These files can use the `.agents.md` suffix and can also be used as GitHub Copilot Cloud Agents and CLI Agents.」「If you have existing custom chat modes (`.chatmode.md` files in `.github/chatmodes`), they continue to work and are automatically treated as custom agents.」 — [Visual Studio Code October 2025 (version 1.106)](https://code.visualstudio.com/updates/v1_106)（Release date: November 12, 2025。原文 Markdown は vscode-docs の release-notes/v1_106.md）。注意: 原文は接尾辞を「`.agents.md`」と誤記している（正しくは `.agent.md`）。
- 現行の VS Code リファレンス: 「Custom agents were previously known as custom chat modes. If you have `.chatmode.md` files, rename them to `.agent.md` and place them in a supported custom agent location.」「The older `chat.modeFilesLocations` setting is deprecated.」 — Custom agent file reference（ms.date 2026-12-09）
- GitHub 側の公開: 「Custom agents for GitHub Copilot make it easy for users and organizations to specialize their Copilot coding agent (CCA) through simple, file-based configurations.」「By adding a configuration file under .github/agents in any repository or in the agents folder in the {org}/.github or {org}/.github-private repository, you can define agent personas」「Custom agents work across Copilot coding agent in github.com, the Copilot CLI, and will be coming to a future release of Visual Studio Code.」 — [Custom agents for GitHub Copilot（GitHub Changelog）](https://blog.github.com/changelog/2025-11-27-custom-agents-for-github-copilot/)。ページ上の表示日付は「October 28, 2025」（URL のスラッグは 2025-11-27 だが、同内容の 2025-10-28 スラッグも存在する。日付の食い違いに注意）。
- 日本語: [カスタム エージェント（docs.github.com/ja）](https://docs.github.com/ja/copilot/concepts/customizations/custom-agents) の見出しは「カスタム エージェント」、本文は「Custom agents は、特定のタスクとワークフローに合わせて調整した Copilot エージェントの特殊なバージョンです。」「エージェント プロファイルは、YAML frontmatter を含む Markdown ファイルです。」（機械翻訳のため、本文中に英語の「Custom agents」が混在）。日付の記載なし。

### Inferences
- 公式の改称時期は 2025-10 末〜11 月。資料では「VS Code 1.106（2025 年 11 月）で改称」と書ける。
- 日本語の用語は「カスタム エージェント」（中黒・空白の入れ方は公式が「カスタム エージェント」とスペースを入れている）。ファイル自体は「エージェント プロファイル」とも呼ばれる。

### Gaps
- `.chatmode.md` を「現在も読み込むか」は、1.106 時点の記述（動作する）はあるが、2026-12 時点のドキュメントは「rename them」としか書かず、現在も読むかは確認できず。
- VS Code の日本語ドキュメントでの訳語は確認していない。

---

## 3. フロントマター項目（現在文書化されているもの）と対応先

### Takeaway
項目一覧は 3 つの公式文書（GitHub の configuration reference、VS Code の file reference、Copilot CLI の command reference）で内容が異なる。共通は `name` / `description` / `tools` / `model` / `mcp-servers`。`handoffs` は VS Code の Local ハーネス限定で GitHub.com では無視される。`agents`（許可サブエージェント）も Local 限定。

### Cited Findings
GitHub Docs: [Custom agents configuration](https://docs.github.com/en/copilot/reference/custom-agents-configuration)（日付の記載なし）
- 表の対象: 「the properties that you can configure for agent profiles in GitHub.com, the Copilot CLI, and supported IDEs (unless otherwise noted).」
- `name`: 「Display name for the custom agent. Optional.」 未設定時は「the name will default to the filename (without the `.md` or `.agent.md` suffix)」（create-custom-agents ページ）。
- `description`: 「**Required** string」「Description of the custom agent's purpose and capabilities」
- `target`: 「Target environment or context for the custom agent (`vscode` or `github-copilot`). If unset, defaults to both environments.」
- `tools`: 「List of tool names the custom agent can use. Supports both a comma separated string and yaml string array. If unset, defaults to all tools.」 空リスト `tools: []` は全ツール無効。別名: `execute` / `read` / `edit` / `search` / `agent` / `web` / `todo`（`web` と `todo` は cloud agent では「Currently not applicable」）。
- `model`: 「Model to use when this custom agent executes. If unset, inherits the default model.」（create-custom-agents 共通文: 「you can also use the `model` property」は VS Code・JetBrains・Eclipse・Xcode 向けと記載。cloud agent での扱いは明記なし）
- `disable-model-invocation`: 「Disables Copilot in the cloud from automatically using this custom agent based on task context. When `true`, the agent must be manually selected.」 `infer: false` と同等、両方あれば `disable-model-invocation` が優先。既定 `false`。
- `user-invocable`: 「Controls whether this custom agent can be selected by a user. When `false`, the agent cannot be manually selected and can only be accessed programmatically.」 既定 `true`。
- `infer`: 「**Retired**. Use `disable-model-invocation` and `user-invocable` instead.」
- `mcp-servers`: 「**Not used in VS Code and other IDE custom agents.**」
- `metadata`: 「Allows annotation of the agent with useful data. **Not used in VS Code and other IDE custom agents.**」
- 無視される項目: 「The `argument-hint` and `handoffs` properties from VS Code and other IDE custom agents are currently not supported for Copilot in the cloud on GitHub.com. They are ignored to ensure compatibility.」
- 本文: 「The prompt can be a maximum of 30,000 characters.」
- `stdio` の対応: 「the `stdio` type used by Claude Code and VS Code is mapped to Copilot in the cloud's `local` type.」

VS Code: [Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)（ms.date 2026-12-09）の Header fields 表（一部、原文のまま）
- `name`: 「The agent's name in the UI. Defaults to the file name.」
- `description`: 「What the agent does and when to use it. Required by the Copilot schema.」
- `argument-hint`: 「Hint text that describes the input the agent expects. Shown in the Local chat input.」
- `agents`: 「Custom agents available as subagents. In Local, use `['*']` or omit the field to allow all available agents, or use `[]` to prevent subagent use. Include the `agent` tool set in `tools`.」（「These coordinator controls are Local-only.」）
- `model`: 「Preferred model or ordered list of alternatives. Selecting the agent uses the first available model.」 `model-policy`（`preferred` 既定 / `required`）、`reasoning-effort` もある。
- `skills`: 「Names of skills to load into the agent's context in Copilot.」
- `include-custom-instructions` / `strict-tools-list` / `deferred-tool-loading`: Copilot スキーマ項目。
- `user-invocable`: 「Whether the agent appears in the agents dropdown in Local and Copilot. Defaults to `true`.」
- `disable-model-invocation`: 「Whether to prevent other agents from invoking this agent as a subagent. Defaults to `false`.」（Local で `agents` に明示列挙した場合は例外）
- `infer`: 「**Deprecated.**」
- `target`: 「Override the harness used to interpret the file in the editor: `vscode` for Local or `github-copilot` for Copilot. ... This doesn't switch the session's harness.」
- `mcp-servers`: 「Agent-scoped MCP server definitions recognized by Copilot file editing.」
- `handoffs`: 「Suggested transitions to another agent after a response in Local.」
- `hooks`: 「Hook event map scoped to this agent. Supported by Local and Copilot, including plugin-provided agents.」
- 重要な注意（エディタ補完と実行時の差）: 「Editor schema support doesn't guarantee runtime support. When converting agent files to SDK custom-agent configuration, including plugin-provided agents, VS Code doesn't forward `model-policy`, `mcp-servers`, `github`, `deferred-tool-loading`, `strict-tools-list`, or `include-custom-instructions`.」
- 「The editor identifies attributes that aren't supported by the effective target. For example, Local doesn't accept `skills` or `mcp-servers`, and Copilot doesn't accept `handoffs`, `agents`, `argument-hint`, or `advancedOptions`.」

Copilot CLI: [Copilot CLI command reference – Custom agent frontmatter fields](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference#custom-agents-reference)（日付の記載なし）
- 表の項目: `description`（Yes）、`include-custom-instructions`、`infer`（「Allow auto-delegation by the main agent. Default: `true`.」）、`mcp-servers`、`model`、`models`、`modelPolicy`、`name`（「You can also use this value to select the agent, for example with `--agent`.」）、`reasoningEffort`、`tools`（既定 `["*"]`）。
- CLI の表には `user-invocable` / `disable-model-invocation` / `target` / `handoffs` が載っていない（スキル用の表にだけ `user-invocable` / `disable-model-invocation` がある）。

### Inferences
- 同じ概念の項目名が文書ごとに異なる:
  - モデル方針: VS Code は `model-policy` / `reasoning-effort`（ハイフン）、CLI リファレンスは `modelPolicy` / `reasoningEffort`（キャメル）。ただし CLI の how-to 記事の例は `model-policy: required` と書く。
  - 自動委任の制御: GitHub 設定リファレンスは `infer` を「Retired」、VS Code は「Deprecated」とするが、CLI リファレンスの表は `infer` を現役項目として載せ、`disable-model-invocation` は載せていない。
- 資料に書く場合は「共通で安全な項目は `name` / `description` / `tools` / `model`」とし、それ以外は対応先を表で示すのが正確。

### Gaps
- `metadata` は GitHub 側のみ。VS Code では未使用と明記。
- JetBrains / Visual Studio / Eclipse / Xcode でどの項目が有効かは個別に確認できず。

---

## 4. 使い方（選択・呼び出し・サブエージェント・ハンドオフ）

### Takeaway
手動選択（VS Code のエージェントドロップダウン、CLI の `/agent`・`--agent`、cloud agent のドロップダウン）と、`description` に基づく自動委任（サブエージェント）の 2 系統。ハンドオフは VS Code Local ハーネス限定。

### Cited Findings
- VS Code: 「Select the intended harness from the Session Target control, then choose your custom agent from the Agent dropdown. ... The custom agent remains selected until you switch agents.」「Another agent can also invoke a custom agent as a subagent. Delegation is optional. You don't need it to use the reviewer yourself.」 — [Custom agents in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-agents)（ms.date 2026-12-09）
- VS Code の表示制御: 「To keep a custom agent available as a subagent without listing it in the Agent dropdown, set `user-invocable: false` in its YAML frontmatter」「Subagent invocation is controlled separately by `disable-model-invocation`.」 同ページ。
- VS Code のサブエージェントでの description の役割: 「The `description` helps the main agent choose the helper.」 — [Use subagents](https://code.visualstudio.com/docs/agents/run/subagents)（ms.date 2026-12-09）
- ハンドオフ: 「Handoffs connect agents into a workflow with suggested next steps. After a chat response completes, handoff buttons let you switch to another agent with the conversation context and a pre-filled prompt.」 ただし「Custom-agent handoffs are supported only in the Local harness. 」「The Local harness is deprecated and will be removed in February 2027.」 — Custom agents in VS Code
- Copilot CLI の 4 通り: 「**Slash command** Enter `/agent` in interactive mode」「**Explicit instruction** Tell Copilot to use a specific agent.」「**By inference** Use a prompt that's likely to trigger the use of a particular agent based on the description in the agent file.」「**Programmatically** `copilot --agent security-auditor --prompt "Check /src/app/validator.go"`」。ID はファイル名から拡張子を除いたもの、サブディレクトリは `--` でつなぐ。`name` の値でも指定可。 — Creating and using custom agents for GitHub Copilot CLI
- CLI の自動選択: 「When you prompt Copilot to carry out a task it may choose to use one of your custom agents, if Copilot determines that the agent's expertise is a good fit for the task.」 同ページ。
- cloud agent: 「When prompting Copilot cloud agent with a task on GitHub.com, use the dropdown menu in the agents panel or agents tab to select your custom agent instead of the default Copilot cloud agent.」「When assigning Copilot cloud agent to an issue, you can select your custom agent from the dropdown menu」「When Copilot opens pull requests, it will note which custom agent was used to complete the work in the pull request description.」 — create-custom-agents（cloud agent）ページ（reusable `custom-agents-using`）
- 選択とバージョン: 「When you assign a custom agent to a task, the custom agent will be instantiated using the latest version of the agent profile for that repository and branch.」 — Custom agents configuration
- 公式の使い分け表（cheat sheet）: カスタムエージェントの起動方法は「Manual: select from the agent dropdown in your IDE, on GitHub, or in Copilot CLI」、向く用途「Projects or processes with distinct stages that need specialized capabilities or strict handoffs」、例「React reviewer agent, read-only auditing agent」。サブエージェントは「Automatic, or reference a subagent directly in your prompt」。 — Copilot customization cheat sheet

### Inferences
- cheat sheet は「Manual」と書くが、CLI・VS Code・cloud agent の文書は description に基づく自動委任（`infer` / `disable-model-invocation` で制御）を書いており、公式文書間で不一致。

### Gaps
- Visual Studio / JetBrains での選択方法の原文は確認できず。

---

## 5. コンテキスト分離・指示ファイル・スキルとの関係

### Takeaway
サブエージェントとして動くときは独立したコンテキストウィンドウを持つが、公式は「別コンテキストはサブエージェント化の利点であって、カスタムエージェントの要件ではない」と明記。Copilot CLI ではリポジトリ指示がサブエージェントに既定で渡らない。

### Cited Findings
- 「When the main agent delegates work to a custom agent, that work is carried out by a subagent with its own context window. This lets the specialist focus on its assigned task without cluttering the main agent's context. You can also select a custom agent for the session directly.」 — Creating and using custom agents for GitHub Copilot CLI
- 「A custom agent is a **definition of a specialist**. A subagent is **an agent doing delegated work** in a separate context window.」「Separate context lets a subagent focus on its assigned task without adding every intermediate detail to the main conversation. ... These are benefits of delegation, not properties that require you to create a custom profile.」 — [Custom agents（概念）](https://docs.github.com/en/copilot/concepts/customizations/custom-agents)（日付の記載なし）
- 「Separate context is a benefit of running an agent as a subagent, not a requirement for using a custom agent.」 — [Comparing Copilot customization features](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations)（日付の記載なし）。一方 cheat sheet は「Specialist persona with its own instructions, tool restrictions, and context」と書く（食い違い）。
- VS Code: 「A subagent performs a focused task in its own context and returns a result to the main agent.」「Local subagents receive the delegated task and applicable instructions, not the main conversation history. Each invocation is stateless」 — Use subagents
- 指示ファイルとの関係（VS Code Copilot ハーネス）: 「the agent's instructions are added to your custom instructions and take precedence if they conflict.」 — Custom agents in VS Code。リファレンスでは本文は「added after your custom instructions」。
- CLI（セッション用に選択した場合）: 「A custom agent that you select yourself—with `--agent` or `/agent`—follows your repository's custom instructions by default, unless you use `--no-custom-instructions`.」 — Creating and using custom agents for GitHub Copilot CLI
- CLI（サブエージェントの場合）: 「the subagent does not follow your repository's custom instructions by default. This keeps the subagent focused on the specific task it was given.」 `include-custom-instructions: true` で有効化。表: 「Custom agent spawned as a subagent | Only with `include-custom-instructions: true`」（対象は `copilot-instructions.md`、`AGENTS.md`、`CLAUDE.md`）。 — Copilot CLI command reference
- スキル: VS Code では `skills` で「Names of skills to load into the agent's context in Copilot.」。VS Code の使い分け: 「Put project-wide conventions in custom instructions, and put one-time requirements in your prompt. For reusable workflows with supporting scripts or resources, consider an agent skill.」 — Custom agents in VS Code

### Inferences
- 資料で「カスタムエージェント＝独立コンテキスト」と書くのは言い過ぎ。独立するのは「サブエージェントとして委任された場合」。セッションで選択した場合はメインの会話として動く。

### Gaps
- cloud agent・VS Code でサブエージェント実行時にリポジトリ指示が渡るかは確認できず（CLI のみ記述あり）。
- カスタムエージェント有効時に、`skills` 未指定でもスキルが自動で使われるかの原文は確認できず。

---

## 6. 対応サーフェス

### Takeaway
公式は VS Code、Visual Studio、JetBrains（preview）、Eclipse（preview）、Xcode（preview）、GitHub.com（cloud agent）、Copilot CLI、GitHub Copilot app を挙げる。Copilot code review・GitHub Mobile での対応は確認できず。

### Cited Findings
- 「You can use custom agents with: The GitHub Copilot app. Copilot CLI. Copilot cloud agent on GitHub.com, including the agents tab and panel, issue assignment, and pull requests. Supported IDEs, including Visual Studio Code, Visual Studio, JetBrains IDEs, Eclipse, and Xcode.」「Custom agents in JetBrains IDEs and Xcode are in public preview.」 — Custom agents（概念）
- 対応表（✓ 対応、P プレビュー）: Custom agents は VS Code ✓、Visual Studio ✓、JetBrains P、Eclipse P、Xcode P、GitHub.com ✓、Copilot CLI ✓。Subagents は Visual Studio ✗、GitHub.com ✗。Prompt files は GitHub.com ✗、Copilot CLI ✗。Agent skills は Eclipse ✗、Xcode ✗。 — Copilot customization cheat sheet
- 「Custom agents are in public preview for JetBrains IDEs, Eclipse, and Xcode, and subject to change.」 — Custom agents configuration（reusable `custom-agents-ide-preview`）
- Visual Studio: 「Organization-level custom agents: GitHub organization and enterprise owners can publish custom agents for use across repositories in their organization. Visual Studio automatically detects these agents」（Insiders で確認と案内） — [GitHub Copilot in Visual Studio — August update](https://github.blog/changelog/2026-08-28-github-copilot-in-visual-studio-august-update-2)（2026-08-28）
- 比較記事のカスタムエージェント対応: 「GitHub Copilot app, Copilot CLI, Copilot cloud agent, VS Code, Visual Studio, JetBrains IDEs, Eclipse, and Xcode. Supported profile properties depend on the surface.」。カスタム指示の対応には「Copilot code review」と「Copilot Chat on GitHub.com」が含まれるが、カスタムエージェントの列挙には含まれない。 — Comparing Copilot customization features

### Inferences
- Copilot code review と GitHub Mobile は、カスタムエージェントの対応先として列挙されていない（「対応しない」と明記する記述は未確認）。

### Gaps
- Eclipse の preview は表と configuration reference に記載、「概念」ページは JetBrains と Xcode のみ記載で、公式文書間に差がある。
- 「GitHub Mobile」でのカスタムエージェント選択は確認できず。

---

## 7. カスタムエージェント vs スキル・プロンプトファイル・カスタム指示（公式の使い分け）

### Takeaway
公式の線引き: 指示は「常に効く共通ルール」、スキルは「特定種類のタスクの手順＋同梱ファイル」、カスタムエージェントは「ツール制限・モデルを持つ再利用可能な役割」、プロンプトファイルは「1 回ずつ起動する定型プロンプト（VS Code Local 限定・レガシー）」。

### Cited Findings
- 概念: 「Use a custom agent when you need a reusable role with a particular approach and toolset. If you only need task-specific instructions and resources, a skill can be a simpler choice.」 — Custom agents（概念）
- 比較記事（GitHub Docs）: カスタム指示は「These tell Copilot **how to behave** in general.」、スキルは「These tell Copilot **how to handle a specific kind of task**.」、カスタムエージェントは「These **define specialized roles**, with instructions and tools for particular tasks. For example, a custom agent might act as a React reviewer, a docs writer, or a test generator.」。選択表: 「I want a reusable specialist with a particular approach and toolset. | A custom agent」「I want a repeatable workflow for a particular kind of task. | Agent skills」「I want Copilot to follow our repository conventions. | Custom instructions」。「Start with the smallest customization that solves your problem.」 — Comparing Copilot customization features
- 使うべきでない場合: 「You only need task-specific instructions and resources. A skill may be enough.」「You do not need specialization and the default agent performs the task well.」 同ページ。スキル側にも「You need a reusable specialist with a particular toolset. Consider a custom agent.」
- 公式の例: 「a documentation specialist that follows your writing standards, or a reviewer that can read and search files but does not need editing tools.」（概念ページ）、「test-specialist」「implementation-planner」（`tools: ["read", "search", "edit"]`）（cloud agent ページの例）、「Reviewer」「Planner」（VS Code）、CLI の「security-auditor」。コミュニティ集は [github/awesome-copilot の agents](https://github.com/github/awesome-copilot/tree/main/agents)（公式ドキュメントが「community collection」として案内）。
- VS Code の使い分け: 「Create a custom agent when a recurring role needs its own instructions, tools, or output format.」「Keep shared project conventions in instructions, task-specific steps in skills, and role-specific guidance in custom agents. Avoid repeating the same rules across them, which makes updates harder and can introduce contradictions.」 — [Agent customization concepts](https://code.visualstudio.com/docs/agents/concepts/customization)（ms.date 2026-12-09）
- 振る舞いの確実さ: 「Custom agents | Mixed. Role instructions are model-driven. Supported tool restrictions are applied by the harness, subject to harness compatibility.」 同ページ。「A 'do not edit' instruction alone is not a permission boundary.」（Custom agents in VS Code）
- プロンプトファイル: 「Prompt files run only in **Local** harness sessions ... The Local harness is deprecated and will be removed by **February 2027**. ... For new reusable workflows, create an agent skill.」「Prompt files are legacy and Local-only.」 — [Use prompt files in VS Code](https://code.visualstudio.com/docs/agent-customization/prompt-files) / [Customize agents overview](https://code.visualstudio.com/docs/agent-customization/overview)。GitHub 側の対応表でも Prompt files は GitHub.com ✗、CLI ✗。
- `AGENTS.md`: 「`AGENTS.md` is a cross-agent instruction format. It is not a custom agent definition」 — [Custom instructions reference（VS Code）](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- 指示ファイル（GitHub cheat sheet）: `.github/copilot-instructions.md`、`.github/instructions/*.instructions.md`、`AGENTS.md`、プロンプトファイルは `.github/prompts/*.prompt.md`、スキルは `.github/skills/<name>/SKILL.md` 等。

### Inferences
- 資料の整理案（公式文言に沿う）: 指示＝常時効く共通ルール／スキル＝必要時に読み込む手順と同梱資料／カスタムエージェント＝役割＋ツール制限＋モデル／プロンプトファイル＝手動起動の定型（Local 限定のレガシー）。

### Gaps
- 「どの場面でスキルでなくエージェントにするか」の判断基準は、公式は「再利用可能な役割・ツール制限があるか」程度の記述にとどまり、数値基準や詳細な判定フローは確認できず。

---

## 8. サードパーティエージェント（Claude、Codex 等）との関係

### Takeaway
`*.agent.md` がサードパーティエージェントに適用されるという記述は確認できず。VS Code では Claude ハーネスは `.claude/agents` の Claude 形式を使う。

### Cited Findings
- GitHub のサードパーティコーディングエージェント解説は、割り当て場所（Agents タブ、Issue、PR、GitHub Mobile、VS Code）と対応エージェントを述べるのみで、`.agent.md` の言及なし（原文 Markdown を grep して該当なしを確認）。 — [Third-party coding agents](https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)（日付の記載なし。「Third-party coding agents are currently in public preview.」）
- cheat sheet のカスタム指示の行: 「`AGENTS.md` (third-party agents)」。
- VS Code: 「**Claude** uses its own agent format and runtime behavior.」「**Copilot cloud agent** has a separate configuration reference.」 — Custom agent file reference

### Gaps
- Agent HQ という名称の公式ページは今回取得できず（確認できず）。サードパーティエージェントにカスタムエージェントを渡せるかは確認できず。

---

## 9. 直近 3 か月（2026-09-13 以降）の変更

### Takeaway
カスタムエージェント専用の GitHub Changelog 記事は見つからなかった。VS Code 側で、Copilot ハーネスが既定化し（1.140、2026-09-30）、Local ハーネス廃止予告（2027 年 2 月）が出ており、ハンドオフ等が影響を受ける。

### Cited Findings
- VS Code 1.140（2026-09-30）: 「The Copilot harness adds exciting new agent functionality to VS Code ... It's powered by the Copilot SDK, so its behavior and capabilities are consistent with other Copilot products, including the standalone GitHub Copilot app and the Copilot CLI.」「In this release, it might already be the default selection for you.」 — [VS Code 1.140 release notes](https://code.visualstudio.com/updates/v1_140)（Date: 2026-09-30）
- VS Code 1.144（2026-10-28）: 「Richer editing for GitHub Copilot custom agents」「When your `.agent.md` file has no `target` attribute, the editor now uses the active customization harness to provide matching completions, hovers, and diagnostics.」 — [VS Code 1.144 release notes](https://code.visualstudio.com/updates/v1_144)
- VS Code 1.145（2026-11-04）: 「Use workspace custom agents: Choose a custom agent from the selected workspace when you create or edit a local automation.」 — [VS Code 1.145 release notes](https://code.visualstudio.com/updates/v1_145)
- 「The Local harness is deprecated and will be removed in February 2027. Move your workflows to the Copilot harness before then.」 — Custom agents in VS Code（ms.date 2026-12-09）
- 1.136（2026-09-02、期間の少し前）のコントリビューター欄に「Support reasoning effort in custom agent files」。 — [VS Code 1.136 release notes](https://code.visualstudio.com/updates/v1_136)
- Visual Studio（2026-08-28、期間の前）で組織レベルのカスタムエージェント対応（6 節）。

### Gaps
- 2026-09-13 以降の GitHub Changelog でカスタムエージェント専用記事は検索で見つからなかった（週次まとめ 2026-10-09、2026-11-16 を確認したが言及なし）。
- Copilot CLI のリリースノートは未確認。VS Code 1.146〜1.151 のカスタムエージェント関連は 1.146〜1.150 に該当記述なし（grep）。

---

## 10. 反証・限界（「カスタムエージェントは他と明確に異なる役割を持つ」という前提に対して）

### Takeaway
役割の線引きは公式が示す（再利用可能な役割＋ツール制限）。一方で、スキルとの重なり、文書間の不一致、サーフェス別の差が大きい。

### Cited Findings
- 裏付け（役割は別）: 比較表「I want a reusable specialist with a particular approach and toolset. | A custom agent」。「You only need task-specific instructions and resources. A skill may be enough.」 — Comparing Copilot customization features
- 反証 1（スキルとの重なり）: 公式がスキルで足りる場合は「simpler choice」と書き、「Start with the smallest customization that solves your problem.」とする。`skills` フィールドでエージェントがスキルを読み込める一方、VS Code は「An agent can use skills as part of its work.」と書く。 — Custom agents（概念）、Agent customization concepts
- 反証 2（ツール制限は絶対ではない）: 「A 'do not edit' instruction alone is not a permission boundary.」「Tool restrictions differ by harness」 — Custom agents in VS Code
- 反証 3（サーフェス間でプロパティが違う）: 「A profile's properties can behave differently or be ignored between environments.」 — Custom agents（概念）。具体例は 3 節（`handoffs` 無視、`mcp-servers` は IDE で未使用、「Editor schema support doesn't guarantee runtime support」）。
- 反証 4（公式文書間の不一致）: (a) cheat sheet は起動方法を「Manual」、他は自動委任あり。(b) cheat sheet は「its own ... context」、比較記事は「not a requirement」。(c) `infer` の扱い（3 節）。(d) 項目名の表記（`model-policy` と `modelPolicy`）。(e) Eclipse の preview 記載の有無（6 節）。
- 反証 5（将来性）: `handoffs` は Local ハーネス限定で、Local は 2027 年 2 月に削除予定。VS Code は新しい Copilot ハーネスへ移行中で、ファイルの解釈が `target` とハーネスで変わる（`.agent.md` の同じファイルが、読み込み先で別の項目セットになる）。
- 反証 6（成熟度）: 組織・エンタープライズ共有、JetBrains・Eclipse・Xcode は public preview（1 節、6 節）。
- 反証 7（ビルトインとの関係）: Copilot CLI には `explore`、`task`、`general-purpose`、`code-review`、`research`、`rubber-duck`、`security-review` の組み込みエージェントがあり、「You do not need to define a custom agent for every specialist task.」 — Custom agents（概念）

### Inferences
- 資料では「役割（ツール制限・モデル・再利用可能なペルソナ）が違う」とは言えるが、「選び方が明確」とまでは言いにくい。公式自身が「まず最小の手段から。スキルで足りることが多い」と案内している。

### Gaps
- 「スキルとエージェントの重複を問題視する第三者の評価」は一次情報では確認できず。
