# GitHub Copilot の常時読み込みカスタム指示ファイル（copilot-instructions.md / *.instructions.md / AGENTS.md）

調査日: 2026-12-13。取得方法: 公式ページを curl で原文取得（GitHub Docs は日付表示なし、VS Code Docs の更新日は WebFetch 結果の「12/9/2026」のみ）。以下の引用はすべて原文（英語）のまま。日本語は筆者の要約・解釈。

## 0. 用語と前提（先に読む）

### Takeaway
2026-12 時点の公式ドキュメントは、この3つを「リポジトリのカスタム指示」の3種類（repository-wide / path-specific / agent instructions）として並べて説明している。ただし、どのサーフェス（機能）が何を読むかは一致せず、「優先順位は全体で共通ではない」と明記されている。VS Code 側のドキュメントは 2026-10 以降「ハーネス（harness）」を軸に書き直されており、旧 `chat.useAgentsMdFile` などの設定は「Local ハーネス」限定で、Local ハーネスは 2027-02 に廃止予定。

### Cited Findings
- GitHub Docs は repository custom instructions を3種類に分けている。"Repository-wide custom instructions, which apply to all requests made in the context of a repository. These are specified in a copilot-instructions.md file in the .github directory of the repository." / "Path-specific custom instructions, which apply to requests made in the context of files that match a specified path. These are specified in one or more NAME.instructions.md files within or below the .github/instructions directory in the repository." / "Agent instructions, which are similar to repository-wide custom instructions, but are currently not supported by all Copilot features. These are specified in files called AGENTS.md, CLAUDE.md, or GEMINI.md." — [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)（日付の記載なし）
- 日本語版の名称: 「リポジトリ全体のカスタム指示」「パス固有のカスタム指示」「エージェント命令」。原文: "リポジトリのカスタム命令には、主に次の 3 種類があります。 リポジトリ全体のカスタム指示。… パス固有のカスタム指示。… エージェント命令は、リポジトリ全体のカスタム命令に似ていますが、現在のところ、Copilot のすべての機能ではサポートされていません。" — [GitHub Copilot のカスタム指示（日本語）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/custom-instructions)（日付の記載なし。日本語版は機械翻訳調で、`.github` と `copilot-instructions.md` の語順が崩れている箇所がある。引用するなら英語原文を優先）
- AGENTS.md はカスタムエージェント定義ではない。"agent instruction files, such as AGENTS.md, provide instructions to supported AI agents. They are different from custom agent definition files stored in .github/agents, which define specialized agents and their configuration." — 同上（英語版）
- カスタム指示は「毎回の送信に付く」前提で書くよう案内されている。"Because the instructions are sent with every chat message, they should be broadly applicable to most requests you will make in the context of the repository." — 同上（英語版）
- 守られる保証はない。"Due to the non-deterministic nature of AI, Copilot may not always follow your custom instructions in exactly the same way every time they are used." — 同上
- VS Code Docs も同様に "Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls. They don't apply to inline suggestions as you type." — [Use custom instructions in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)（WebFetch 取得時の更新日表示: 12/9/2026。旧 URL `/docs/copilot/customization/custom-instructions` も同内容へ到達）
- VS Code は「どの指示ファイルを読むかは、モデルではなくハーネスが決める」と書き直されている。"The selected agent harness, not the language model, determines instruction support." — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)（日付の記載なし）
- Copilot ハーネスが 2026-11-04 時点の VS Code 1.143 以降の新規セッションで既定。"The Copilot harness is our latest agent harness and has been the default for new sessions since VS Code 1.143." / "As of this release, the Local harness is deprecated and will be removed in three months (February 2027)" — [VS Code 1.146 release notes（2026-11-11）](https://code.visualstudio.com/updates/v1_146)。1.149（2026-12-02）でも "The Local harness is deprecated and will be removed in February 2027." — [VS Code 1.149](https://code.visualstudio.com/updates/v1_149)

### Inferences
- 勉強会資料で「VS Code の設定名」を書く場合、`chat.useAgentsMdFile` 等は廃止予定の Local ハーネスの設定だと明記しないと、読者が現行（Copilot ハーネス）の挙動と取り違える。
- 公式ドキュメントの語は「harness」「surface」「feature」が混在する。資料では GitHub 側の用語（Copilot Chat / cloud agent / code review / CLI）を主にするのが安全。

### Gaps
- GitHub Docs の各ページの最終更新日は HTML から取得できなかった（日付の記載なし）。

---

## 1. .github/copilot-instructions.md

### Takeaway
公式名は "repository-wide custom instructions"（日本語「リポジトリ全体のカスタム指示」）。パスは `.github/copilot-instructions.md` 一つ。「リポジトリのコンテキストの全リクエスト」に自動で付く。読むサーフェスは広い（VS Code、Visual Studio、JetBrains、Eclipse、Xcode、Copilot CLI、cloud agent、code review、GitHub.com の Copilot Chat）。コードレビューの文字数制限は現行公式ドキュメントで確認できず。

### Cited Findings
- パス・名称: "These are specified in a copilot-instructions.md file in the .github directory of the repository." / "Repository-wide custom instructions apply to all requests made in the context of a repository." — [Adding repository custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)（日付の記載なし）
- 作成手順: "In the root of your repository, create a file named .github/copilot-instructions.md. Create the .github directory if it does not already exist. Add natural language instructions to the file, in Markdown format." — 同上
- 保存後すぐ有効: "The instructions in the file(s) are available for use by Copilot as soon as you save the file(s). Instructions are automatically added to requests that you submit to Copilot." — 同上
- 使用の確認方法: "expand the list of references at the top of a chat response in the Chat panel and check whether the .github/copilot-instructions.md file is listed." — 同上（GitHub.com の Copilot Chat）。IDE 版は "If custom instructions were added to the prompt that was sent to the model, the .github/copilot-instructions.md file is listed as a reference." — [Adding repository custom instructions … in your IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide)
- 対応サーフェス一覧（Support matrix）— [Support for different types of custom instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support)（日付の記載なし）。copilot-instructions.md（"Repository-wide instructions (using the .github/copilot-instructions.md file)"）が列挙されているのは次のとおり。
  - GitHub.com: Copilot Chat、Copilot cloud agent、Copilot code review
  - Visual Studio Code: Copilot Chat、Copilot cloud agent、Copilot code review
  - Visual Studio: Copilot Chat、Copilot code review
  - JetBrains IDEs: Copilot Chat、cloud agent、code review
  - Eclipse: Copilot Chat、cloud agent（code review は "Custom instructions are currently not supported."）
  - Xcode: Copilot Chat、cloud agent、code review
  - Copilot CLI: "Repository-wide instructions (using the .github/copilot-instructions.md file)."
- VS Code Docs でも Copilot ハーネスのプロジェクト指示として記載: 表の Copilot 行 "`.github/copilot-instructions.md` or `AGENTS.md`" — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- VS Code（Local ハーネス）では設定 `github.copilot.chat.codeGeneration.useInstructionFiles` が "Include `.github/copilot-instructions.md`" に対応 — 同上。GitHub Docs 側の説明: 設定画面の "Code Generation: Use Instruction Files" のチェックで有効/無効（既定は有効）— [IDE 版ページ](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide)
- Visual Studio の設定名: "Enable custom instructions to be loaded from .github/copilot-instructions.md files and added to requests." — 同 IDE 版ページ
- コードレビューでの有無: "Custom instructions are enabled for Copilot code review by default but you can disable, or re-enable, them in the repository settings on GitHub.com." / トグル名 "Use custom instructions when reviewing pull requests" — [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
- コードレビューは PR の head ブランチから読む（2026-07-17 公開）。"Custom instructions are now read from the head branch of the pull request instead of the base branch. This includes copilot-instructions.md, *.instructions.md, agent skills, and AGENTS.md." — [Copilot code review: Customization and configurability improvements（2026-07-17）](https://github.blog/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/)。現行ドキュメントにも同旨あり（上記 how-to ページの Note）
- 書くべき内容の公式推奨（GitHub Docs）: "Provide an overview of the project you're working on, including its purpose, goals, and any relevant background information. Specify the coding standards and conventions that should be followed, such as naming conventions, formatting rules, and best practices. Include any specific tools, libraries, or frameworks that are used in the project, along with any relevant version numbers or configurations." — [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- 避けるべき内容: "Requests to refer to external resources when formulating a response / Instructions to answer in a particular style / Requests to always respond with a certain level of detail"（大規模で多様なリポジトリでは問題になりうる、という文脈）— 同上
- cloud agent に生成させる場合のプロンプト例に "Instructions must be no longer than 2 pages." がある（ファイル自体の上限ではなく、生成用プロンプトの制約）— [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
- Copilot CLI では `@` + 相対パスで他ファイルを取り込める。"In .github/copilot-instructions.md, AGENTS.md, or CLAUDE.md, use @ followed by a relative path to include another file." "Absolute paths and paths beginning with ~/ are not loaded. File references are not expanded in GEMINI.md or *.instructions.md files." — [Adding custom instructions for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)

### Inferences
- 「毎回読み込まれる」は GitHub Docs の "added to requests" / "sent with every chat message" が根拠。ただしコードレビュー等ではリポジトリ設定のトグルで止められる。
- 文字数制限: コードレビューに「4,000 文字まで」という制限を述べた現行の公式ページは見つからなかった（code review 概念ページ、how-to、カスタム指示概念ページを検索）。資料に書く場合は根拠なしなので書かない。

### Gaps
- コードレビューの文字数制限（例: 4,000 文字）: 確認できず。
- VS Code・Visual Studio・JetBrains で「ファイルサイズ上限」の記載: 確認できず。
- cloud agent の `copilot-instructions.md` 自動生成の詳細（新規 UI）は公式ページで手順確認のみ。changelog 2025-08-06 の存在は検索結果で確認したが本文は未読。

---

## 2. *.instructions.md（path-specific custom instructions）

### Takeaway
公式名は "path-specific custom instructions"（日本語「パス固有のカスタム指示」）。置き場所は `.github/instructions/` 配下（サブフォルダ可）、CLI では `$HOME/.copilot/instructions/**/*.instructions.md` と `COPILOT_CUSTOM_INSTRUCTIONS_DIRS` も。GitHub Docs が書く frontmatter は `applyTo` と `excludeAgent` の2つ。VS Code Docs はさらに `name`・`description` を記載。GitHub.com ではパス固有指示は cloud agent と code review のみ対応。

### Cited Findings
- パス: "NAME.instructions.md files within or below the .github/instructions directory" / "Optionally, create subdirectories of .github/instructions to organize your instruction files." / "The file name must end with .instructions.md." — [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
- `applyTo`: "At the start of the file, create a frontmatter block containing the applyTo keyword. Use glob syntax to specify what files or directories the instructions apply to." / "You can specify multiple patterns by separating them with commas." 例 `applyTo: "**/*.ts,**/*.tsx"` — 同上
- 繰り返し使われる glob 例: "`*` - will all match all files in the current directory. `**` or `**/*` - will all match all files in all directories. `src/**/*.py` - will recursively match all .py files in the src directory." — 同上
- `excludeAgent`: "Optionally, to prevent the file from being used by either Copilot cloud agent or Copilot code review, add the excludeAgent keyword to the frontmatter block. Use either "code-review" or "cloud-agent"." / "If the excludeAgent keyword is not included in the front matter block, both Copilot code review and Copilot cloud agent will use your instructions." — 同上
  - 値の食い違い: 2025-11-12 の changelog は `excludeAgent: "coding-agent"` と記載。"Set excludeAgent: "code-review" to hide your instructions file from Copilot code review. Set excludeAgent: "coding-agent" to hide your instructions file from Copilot coding agent." — [Copilot code review and coding agent now support agent-specific instructions（2025-11-12）](https://github.blog/changelog/2025-11-12-copilot-code-review-and-coding-agent-now-support-agent-specific-instructions/)。現行ドキュメントは "cloud-agent"（製品名が coding agent から cloud agent に変更されたため。名称変更そのものを述べた一次情報は今回未確認）。資料では現行ドキュメントの `"code-review"` / `"cloud-agent"` を採用すること。
- CLI での扱い: "Path-specific instruction files with excludeAgent: "cloud-agent" are also ignored by Copilot CLI." — [Adding custom instructions for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- VS Code Docs の frontmatter 表（`name`/`description`/`applyTo`）: "`name` … Display name in the UI. Defaults to the file name. / `description` … Describes the relevant task. In Local sessions, the agent can use it to decide whether to load the file on demand. / `applyTo` … One or more comma-separated glob patterns for matching files. Use `**` for all files. There is no default pattern." — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- 適用の仕方（VS Code）: "For Local sessions, omitting both `description` and `applyTo` leaves the file available for manual attachment rather than automatic activation. A description is not an additional condition that must match before `applyTo` takes effect." / "In Copilot sessions, `applyTo` targets files the agent works with." / "Don't use a description as a substitute for a pattern when you need file-scoped guidance." — 同上
- パターンの基準: "For repository instruction files, patterns are relative to the workspace or project root, not the directory containing the instructions file." — 同上
- `excludeAgent` の扱い（VS Code）: "Files shared with other Copilot features can also use feature-specific fields such as `excludeAgent`. Check GitHub's instruction support reference … rather than assuming these fields switch the VS Code harness." — 同上
- 手動添付: "Sessions that support instruction attachments offer **Add Context** > **Instructions** in the chat input." — 同上
- 再帰探索: "The editor searches instruction directories recursively, so `.github/instructions` can contain subfolders for languages, teams, or modules." — 同上
- CLI の置き場所表: "$HOME/.copilot/instructions/**/*.instructions.md — Modular user-level instructions." / ".github/instructions/**/*.instructions.md — Modular repository instructions, discovered in the standard locations but not intermediate directories." / "Directories listed in COPILOT_CUSTOM_INSTRUCTIONS_DIRS — Additional AGENTS.md and *.instructions.md files. Separate multiple directories with commas." / "If you set the COPILOT_HOME environment variable, Copilot CLI uses that directory instead of $HOME/.copilot for both user-level instruction locations." — [CLI ページ](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)（日本語版: https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions も同内容を確認）
- CLI の適用: "Path-specific instructions are included only when their applyTo value matches a file that Copilot CLI is working with." — 同上
- ユーザープロファイル（VS Code Local ハーネス）: "Local: Instructions in the VS Code user profile, created through the Agent Customizations editor" / "Harness user folders are separate from VS Code profile storage and don't roam through Settings Sync." — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- VS Code の Copilot ハーネスの個人用: "~/.copilot/copilot-instructions.md for general guidance; ~/.copilot/instructions/**/*.instructions.md for modular instructions" — 同上
- 追加の探索場所設定: "The `chat.instructionsFilesLocations` setting adds search locations. It remains supported … GitHub Copilot CLI and the GitHub Copilot app don't inherit editor settings." — 同上
- サーフェス別対応（GitHub.com）: "Currently, on GitHub.com, path-specific custom instructions are only supported for Copilot cloud agent and Copilot code review." — [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)。support matrix では path-specific 対応: VS Code の Copilot Chat・cloud agent、Visual Studio の Copilot Chat、JetBrains の Chat・cloud agent・code review、Xcode の Chat・cloud agent・code review、Copilot CLI。**VS Code の code review と Visual Studio の code review は repository-wide のみ記載**（path-specific の記載なし）、Eclipse の Chat も repository-wide のみ — [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- 2025-07-23 に cloud agent が `.instructions.md` に対応（検索結果のタイトルのみ確認、本文未読）— [changelog 2025-07-23](https://github.blog/changelog/2025-07-23-github-copilot-coding-agent-now-supports-instructions-md-custom-instructions/)（半年超前。現行ドキュメントの support matrix で現在も成り立つことは確認済み）
- code review の使い分け表: "Path-specific *.instructions.md — Best for: Always-on rules for specific paths, file types, or directories / Activation: Automatic when the changed files match the instruction scope" — [Code review 概念ページ](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)

### Inferences
- GitHub Docs の frontmatter は `applyTo` と `excludeAgent` のみ。`description` と `name` は VS Code Docs にのみ記載（GitHub Docs の repository instructions ページには出てこない）。「`description` による適用」は VS Code の Local ハーネスの説明であり、Copilot ハーネス・CLI・cloud agent でも同様かは、一次情報で確認できず。
- 「常時読み込み」と言えるのは `applyTo: "**"` を指定した場合。VS Code Docs の記述では `applyTo` なしかつ `description` なしだと自動適用されず手動添付になる（Local）。

### Gaps
- `~/.copilot/instructions/` の frontmatter 仕様（`applyTo` の基準パス等）: 確認できず。
- CLI で `description` が使われるか: 確認できず（CLI ページに記載なし）。
- Visual Studio / JetBrains での `name`・`description` の扱い: 確認できず。
- "coding agent" → "cloud agent" の改称を述べた一次情報: 今回未確認。

---

## 3. AGENTS.md（および CLAUDE.md / GEMINI.md）

### Takeaway
AGENTS.md は GitHub 固有ではなく、複数エージェント共通のオープン形式。2025-12 に OpenAI から Linux Foundation 傘下の Agentic AI Foundation に寄贈された。Copilot は cloud agent・code review・CLI・VS Code で読み、ネストした AGENTS.md は「最も近いものが優先」と GitHub Docs に書かれている。CLAUDE.md / GEMINI.md は cloud agent・code review・CLI が読むが、VS Code の Copilot Chat 行は AGENTS.md のみ記載。

### Cited Findings
- 由来・ガバナンス: "AGENTS.md is now stewarded by the Agentic AI Foundation under the Linux Foundation." / "AGENTS.md emerged from collaborative efforts across the AI software development ecosystem, including OpenAI Codex, Amp, Jules from Google, Cursor, and Factory." — [agents.md](https://agents.md/)（日付の記載なし）
- 同サイトの位置づけ: "A simple, open format for guiding coding agents" / "Think of AGENTS.md as a README for agents" / 対応エージェント一覧に "Coding agent from GitHub Copilot" と "VS Code" が含まれる — 同上
- ネスト: "Agents automatically read the nearest file in the directory tree, so the closest one takes precedence" — 同上
- Linux Foundation の発表（検索結果の要約のみ確認、本文未読）: Agentic AI Foundation の発足は 2025-12-09、創設時の寄贈は MCP、goose、AGENTS.md — [Linux Foundation press release](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)（半年超前の出来事。agents.md サイトの現行記述で現在も stewarded と確認）
- Copilot（GitHub Docs）: "You can create one or more AGENTS.md files, stored anywhere within the repository. When Copilot is working, the nearest AGENTS.md file in the directory tree will take precedence." / "Alternatively, you can use a single CLAUDE.md or GEMINI.md file stored in the root of the repository." — [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
- cloud agent の AGENTS.md 対応（2025-08-28）: "You can create a single AGENTS.md file in the root of your repository. You can also create nested AGENTS.md files which apply to specific parts of your project." / "Alongside AGENTS.md, the agent continues to support GitHub's .github/copilot-instructions.md and .github/instructions/**.instructions.md formats, plus CLAUDE.md and GEMINI.md files." — [Copilot coding agent now supports AGENTS.md custom instructions](https://github.blog/changelog/2025-08-28-copilot-coding-agent-now-supports-agents-md-custom-instructions)（半年超前。現行 support matrix で cloud agent の AGENTS.md / CLAUDE.md / GEMINI.md 対応が現在も成り立つことを確認。注: `/changelog/2026-06-23-...` という URL は同じ 2025-08-28 の記事へ到達し、日付表示は "August 28, 2025"）
- Support matrix での AGENTS.md 系の対応（"Agent instructions"）— [Support matrix](https://docs.github.com/en/copilot/reference/custom-instructions-support)
  - GitHub.com: cloud agent は "(using AGENTS.md, CLAUDE.md or GEMINI.md files)"、code review は "(using AGENTS.md, CLAUDE.md, GEMINI.md or REVIEW.md files)"。GitHub.com の Copilot Chat には Agent instructions の行なし
  - VS Code: Copilot Chat は "(using an AGENTS.md file)" のみ。cloud agent は AGENTS.md / CLAUDE.md / GEMINI.md。VS Code の code review 行は repository-wide のみ
  - Visual Studio: Agent instructions の行なし
  - JetBrains / Eclipse / Xcode: cloud agent のみ AGENTS.md / CLAUDE.md / GEMINI.md（JetBrains の code review・Chat は記載なし）
  - Copilot CLI: "Agent instructions (using AGENTS.md, CLAUDE.md or GEMINI.md files)."
- code review の拡張（2026-07-17）: "Copilot code review now reads REVIEW.md, GEMINI.md, and CLAUDE.md files from your repository" — [changelog 2026-07-17](https://github.blog/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/)（この changelog より前の support matrix 古版と、現行 matrix の記載は整合）
- CLI の探索: "Unless noted in the table below, Copilot CLI discovers repository and agent instruction files in the standard locations: the repository root, the current working directory, intermediate directories between them, and any directories nested in the path of a file it is working on." / "CLAUDE.md — Agent instructions, discovered in the standard locations. Copilot CLI also uses .claude/CLAUDE.md." / "GEMINI.md — Agent instructions, discovered in the standard locations." — [CLI ページ](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- VS Code（Copilot ハーネス）: "Discovers AGENTS.md at the repository root, working directory, intermediate directories, and along paths to files it works with. Applicable instructions are combined." — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)。同ページは "`AGENTS.md` is a cross-agent instruction format. … its discovery rules differ by harness."
- VS Code（Local ハーネス）の設定: "Workspace-root `AGENTS.md` is included when `chat.useAgentsMdFile` is on. Nested files require both that setting and `chat.useNestedAgentsMdFiles`." / "Local nested-file discovery is experimental and off by default. … These Local settings don't change Copilot or Codex discovery." / CLAUDE.md は `chat.useClaudeMdFile`: "Local checks the workspace-root `CLAUDE.md`, `.claude/CLAUDE.md`, `~/.claude/CLAUDE.md`, and `CLAUDE.local.md`." — 同上
- GitHub Docs（IDE 版 VS Code タブ）の注記: "Support of AGENTS.md files outside of the workspace root is currently turned off by default. For details of how to enable this feature, see Use custom instructions in VS Code in the VS Code documentation." — [IDE 版ページ](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide)（VS Code Docs の現行版は上記のとおり Local ハーネス限定の設定として説明。両者の更新時期にずれがある可能性）
- VS Code の CLAUDE.md 扱い（Copilot ハーネス）: 指示ファイル表の Copilot 行に CLAUDE.md は含まれない（"Copilot: `.github/copilot-instructions.md` or `AGENTS.md`"）。CLAUDE.md は "Anthropic Claude" ハーネス（Claude Code）の行にある — 同上
- VS Code の GEMINI.md: VS Code Docs の指示ファイル表に記載なし（確認できず）。

### Inferences
- 「Copilot は CLAUDE.md / GEMINI.md も読む」は、cloud agent・code review（2026-07-17 以降）・CLI で成り立つ。VS Code の Copilot Chat（Copilot ハーネス）では support matrix 上 AGENTS.md のみ。資料で「読む」と一括りにしてはいけない。
- nested の「最も近いものが優先（take precedence）」と、CLI/VS Code の「適用可能なものを結合（combined）」は表現が異なる。GitHub Docs repository ページと VS Code/CLI ページで食い違って読めるため、資料では引用元を分けて書くのが安全。

### Gaps
- Linux Foundation / OpenAI の原文は検索結果の要約のみで未読。agents.md の現行表記（stewarded）は確認済み。
- AGENTS.md の仕様バージョンや正式な「標準化」状況は確認できず。
- cloud agent での nested AGENTS.md の読み込みの詳細: 2025-08-28 changelog のみ。

---

## 4. 同時に存在する場合の関係（優先順位・マージ・競合）

### Takeaway
公式は「全サーフェス共通の優先順位はない」と明言。GitHub.com の Copilot Chat だけは優先順位が定義されている（個人 > パス固有 > リポジトリ全体 > エージェント指示 > 組織）。それ以外（CLI、VS Code、Visual Studio など）は、該当するファイルを結合し、競合を避けるよう求めている。

### Cited Findings
- "Precedence depends on the client and feature. Most surfaces and clients, including Copilot CLI, Visual Studio Code and Visual Studio, combine applicable instruction files without defining a general precedence order." — [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)（日付の記載なし）。日本語: 「Copilot CLI、Visual Studio Code、Visual Studioを含むほとんどのサーフェスとクライアントは、一般的な優先順位を定義せずに、適用可能な命令ファイルを結合します。」
- GitHub.com の Copilot Chat: "all relevant instructions are provided to Copilot. The order of precedence, from highest to lowest, is: Personal instructions / Repository custom instructions: Path-specific instructions in any applicable .github/instructions/**/*.instructions.md file; Repository-wide instructions in .github/copilot-instructions.md; Agent instructions, such as instructions in an AGENTS.md file / Organization custom instructions" — 同上
- 簡易版: "Personal instructions take the highest priority. Repository instructions come next, and then organization instructions are prioritized last. However, all sets of relevant instructions are provided to Copilot." — [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)（個人・組織の how-to ページにも同文）
- 競合の扱い: "Whenever possible, try to avoid providing conflicting sets of instructions." — 同上
- パス固有 + リポジトリ全体: "If the path you specify matches a file that Copilot is working on, and a repository-wide custom instructions file also exists, then the instructions from both files are used." — 同上
- CLI: "When multiple applicable user-level and repository instruction files exist, Copilot CLI combines their instructions. It removes duplicate copies of identical user-level copilot-instructions.md, repository-wide, and agent instructions, but does not define a general precedence order between these files. Avoid conflicting instructions." — [CLI ページ](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- VS Code: "There is no precedence rule that applies across all harnesses. Copilot combines applicable user and repository instructions without a general precedence order between instruction files. Local can include multiple applicable instruction files. Avoid contradictory rules rather than relying on their order." / "Don't rely on a universal precedence order: combination rules differ by harness." / 競合時: "If a personal instruction requests one library and the repository requires another, remove or narrow the conflicting personal rule." — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)、[Use custom instructions in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
- 同じ内容の重複は CLI が排除。"If your repository already has a project instructions file, open it instead of creating a competing copy." — VS Code Docs（同 Use custom instructions）
- 複数ハーネスを使う場合: "If your team uses multiple harnesses, choose a shared supported format where possible and keep any separate copies consistent." — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)

### Inferences
- 「3つが全部同時に読まれるか」: GitHub Docs の記述（結合する、重複は CLI が除去）から、少なくとも CLI と cloud agent・VS Code（Copilot ハーネス）では同時に読み込まれる。ただし cloud agent の「結合」を明言する一文は今回の取得ページに見当たらず（changelog の "continues to support" のみ）。

### Gaps
- cloud agent・code review での複数ファイルの順序・競合時の挙動: 公式の明記を確認できず。

---

## 5. 個人・組織レベルの指示と CLI のユーザー指示

### Takeaway
個人の指示（GitHub.com 設定）は GitHub.com の Copilot Chat のみ。CLI は `~/.copilot/` のファイル。組織指示は 2026-04-02 に GA で、GitHub.com の Copilot Chat、code review、cloud agent で有効。ローカルのクライアントセッションでは非対応と明記されているが、VS Code Docs には組織指示のプロバイダ設定があり、記述が揃っていない。

### Cited Findings
- 個人: "Personal custom instructions are only supported for GitHub Copilot Chat in GitHub." / "Personal custom instructions apply to every conversation you have on the GitHub website" — [Adding personal custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-personal-instructions)（日付の記載なし）。GA は 2025-03-06 — [changelog](https://github.blog/changelog/2025-03-06-personal-custom-instructions-for-copilot-are-now-generally-available-on-github-com/)（タイトルのみ確認。半年超前、現行 how-to が現在も同旨）
- 個人（他クライアント）: "Personal instructions configured on GitHub.com apply to GitHub Copilot Chat in GitHub. Other clients, such as Copilot CLI, use local files for personal instructions." — [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- CLI のユーザー指示: "$HOME/.copilot/copilot-instructions.md — User-level instructions that apply across repositories." / "$HOME/.copilot/instructions/**/*.instructions.md — Modular user-level instructions." — [CLI ページ](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)。support matrix: "Personal instructions (using ~/.copilot/copilot-instructions.md or ~/.copilot/instructions/**/*.instructions.md files)."
- JetBrains の Copilot Chat にも "Personal instructions" の行あり（support matrix）。
- 組織: "Organization custom instructions for GitHub Copilot, first introduced in April 2025, are now generally available." / "Organization custom instructions are applied across: Copilot Chat on github.com / Copilot code review / Copilot cloud agent" — [Copilot organization custom instructions are generally available（2026-04-02）](https://github.blog/changelog/2026-04-02-copilot-organization-custom-instructions-are-generally-available/)（半年超前。現行 how-to ページで同旨を確認）
- 組織の対応範囲（現行）: "Organization custom instructions are currently supported for sessions running on the GitHub website (in cloud sandboxes or on GitHub Actions) and for Copilot code review. They are not supported in local client sessions." / "Organization custom instructions can only be configured for organizations with a Copilot Business or Copilot Enterprise subscription." — [Adding organization custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-organization-instructions)
- 組織指示の設定場所: "In the left sidebar, click Copilot then click Custom instructions." — 同上
- 食い違い: VS Code Docs は "Organization instructions are managed on GitHub rather than in a repository file. Their availability depends on the client and feature, so don't assume that signing in makes them available to every harness. Local has an organization instruction provider controlled by `github.copilot.chat.organizationInstructions.enabled`, which is on by default." と書く — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)。GitHub Docs の "not supported in local client sessions" と並べると、VS Code の扱いは一次情報だけでは断定できない。
- VS Code 個人指示: "Copilot: ~/.copilot/copilot-instructions.md …" と、Settings Sync で同期されない旨（"Harness user folders are separate from VS Code profile storage and don't roam through Settings Sync."）— 同上

### Inferences
- 「個人 > リポジトリ > 組織」の順序は GitHub.com の Copilot Chat の話であり、CLI や VS Code には当てはまらない（前節）。

### Gaps
- VS Code の Copilot ハーネスで組織指示が実際に効くか: GitHub Docs（非対応）と VS Code Docs（Local のみプロバイダあり、"Verify discovery for your account and session in the Agent Customizations editor."）で、一次情報どうしが整合せず確認できず。
- 個人の指示の GA/プレビュー状態: GA（2025-03-06 changelog のタイトル）。CLI のユーザー指示ファイルの GA/プレビュー表示は確認できず。

---

## 6. 役割の違い：公式の推奨と反証

### Takeaway
「3ファイルの役割は明確に分かれる」を支持する公式の一文はある（code review ページの使い分け表）。一方で、VS Code Docs は copilot-instructions.md と AGENTS.md を同じ「プロジェクト指示」として並べ、どちらを選ぶかの推奨を書かない。copilot-instructions.md の廃止・置き換えを示す記述は見つからなかった。

### Cited Findings（支持側）
- code review ページに使い分け表がある。"Use .github/copilot-instructions.md for repository-wide rules specific to Copilot, use path-specific *.instructions.md files under .github/instructions/ for rules that apply only to certain files or directories, use AGENTS.md for standing rules you want to share across AI tools and agents, and use skills for task-specific workflows that Copilot runs on demand." 表: "copilot-instructions.md: Repository-wide, always-on rules for Copilot / Path-specific: Always-on rules for specific paths, file types, or directories / AGENTS.md: Always-on rules shared across AI agents / Rule: "Copilot, always know this for this repository" / "Copilot, always know this when working in these paths" / "Any agent, always know this"" — [About GitHub Copilot code review（概念ページ）](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)（日付の記載なし。見出し "Choosing between custom instructions, AGENTS.md, and skills"）。この表は code review 向けの記述。
- agents.md の主張: "Rather than introducing another proprietary file, we chose a name and format that could work for anyone." — [agents.md](https://agents.md/)
- GitHub Docs は AGENTS.md を repository-wide と同種として定義: "Agent instructions, which are similar to repository-wide custom instructions" — [概念ページ](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)

### Cited Findings（反証・弱い側）
- VS Code Docs は両者を並列に提示し、選択基準を書かない。"Copilot | `.github/copilot-instructions.md` or `AGENTS.md`" / "Start with project instructions for rules that apply broadly. Use targeted instructions for guidance needed only in part of your codebase." — [Use custom instructions in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)。新規作成 UI でも "choose the project instruction file offered for your harness, such as `AGENTS.md` or `CLAUDE.md`"。
- 複数ツールを使う場合の推奨は「共有フォーマットを選び、コピーを一致させる」のみ: "choose a shared supported format where possible and keep any separate copies consistent." — [Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
- GitHub Docs は「優先順位は共通でない」と述べ、役割の違いより「競合を避ける」を促す（上記 4 節）。
- GitHub Docs の概念ページは AGENTS.md を "currently not supported by all Copilot features" とし、対応サーフェスが異なる（support matrix）。
- copilot-instructions.md の廃止・非推奨を示す記述: 今回確認したページ（概念、how-to、IDE 版、CLI 版、support matrix、VS Code Docs、changelog、CLI changelog）には見当たらなかった。逆に VS Code の Local ハーネスの設定 `github.copilot.chat.codeGeneration.useInstructionFiles` はまだ現行表に載る。非推奨と明記されているのは Local ハーネスと、設定ベースの code generation / test generation 指示（"Settings-based code generation and test generation instructions are deprecated. Use instruction files for those scenarios instead."）。
- GitHub / Microsoft がどちらを推奨するかの明示的な文: 確認できず（上記 code review ページの使い分け表が最も近い）。

### Inferences
- 資料で「役割分担」を書くなら、根拠は code review 概念ページの表と GitHub Docs の3種分類。「どれを選ぶべきか」の公式推奨はないので、「推奨」と書かず「公式ドキュメントはこう使い分ける例を示している」にとどめるのが安全。
- 組み込み開発部門で複数のエージェントを使う場合の実務判断（AGENTS.md に共通ルール、copilot-instructions.md に Copilot 固有）は筆者の解釈であり、公式の推奨ではない。

### Gaps
- Microsoft / GitHub のブログ等で copilot-instructions.md と AGENTS.md の選択を直接論じた一次情報: 今回は未検索（時間制約）。

---

## 7. 直近3か月（2026-09-13 以降）の変更

### Takeaway
GitHub Docs の指示ファイル仕様自体（パス・frontmatter キー）に新規キー追加は見つからなかった。変化の中心は (a) VS Code のハーネス構成への移行と Local ハーネスの廃止予告、(b) Copilot CLI の指示まわりの更新（`/instructions`、`copilot instruction list`、`.claude/rules` 対応、COPILOT_CUSTOM_INSTRUCTIONS_DIRS の修正）。

### Cited Findings
- VS Code 1.143（既定が Copilot ハーネスに）、1.144（2026-10-28）、1.146（2026-11-11）で Local ハーネス廃止予告。"Local harness deprecation: Move to the Copilot harness before the Local harness is removed in February 2027." — [VS Code 1.146](https://code.visualstudio.com/updates/v1_146)。1.144: "By default, agents are now powered by the Copilot harness, the same harness used in Copilot Code Review, the Copilot CLI, the Copilot App, and Copilot Cloud sessions. Write agent customizations once and use them consistently across all these experiences." — [VS Code 1.144（2026-10-28）](https://code.visualstudio.com/updates/v1_144)
- VS Code 1.145〜1.149 のリリースノートを `AGENTS.md` / `.instructions.md` / `copilot-instructions` / custom instruction で検索した範囲では、指示ファイルの形式変更の記載は見つからなかった（1.147 に assisted permissions 用の別設定 `chat.permissions.assisted.instructions` あり。無関係）。
- VS Code Docs の指示ページは 2026-12-09 付（WebFetch 結果）で、Agent Customizations エディタ（コマンド **Chat: Open Customizations**）で `+` から AGENTS.md や CLAUDE.md を作る手順に変わっている — [Use custom instructions in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)。"Create instructions in the Agent Customizations editor, then test their effect in a new chat before adding more targeted guidance."
- Copilot CLI（[changelog](https://github.com/github/copilot-cli/blob/main/changelog.md)、各行の版と日付は同ファイルの見出し）
  - 1.0.85（2026-09-16）: "Add `copilot instruction list` and `copilot lsp list`, replacing `copilot plugins list --kind instruction` and `--kind lsp`"
  - 1.0.86（2026-09-17）: "Custom agents can opt into repository instruction files (AGENTS.md, copilot-instructions.md, CLAUDE.md) by setting `include-custom-instructions: true` in their frontmatter."
  - 1.0.89（2026-09-28）: "Add support for Claude Code rule files in .claude/rules as custom instructions"
  - 1.0.100（2026-10-19）: "Path-specific instruction files in the repository root .github/instructions are now applied automatically when the agent reads or edits a matching file"
  - 1.0.106/1.0.107（2026-11-05/06）: "A ~/ directory in skillDirectories, COPILOT_SKILLS_DIRS or COPILOT_CUSTOM_INSTRUCTIONS_DIRS now resolves to your home directory, so its skills and instructions load." / "Instruction files whose frontmatter is not valid YAML now keep an applyTo or paths list and excludeAgent, instead of applying to every file, to none, or to an agent they exclude" / "@-imports in AGENTS.md, CLAUDE.md and copilot-instructions.md now follow Markdown code fence rules" / "Plugin rules with `alwaysApply: false` now stay out of the prompt until you enable them in `/instructions`"
  - 1.0.109（2026-11-10）: "Text typed after /init now reaches the model as extra guidance for the generated instructions file"（`/init` の使用ヒントは `[suppress|<instructions>]`）
  - 1.0.110（2026-11-12）: "/context shows loaded custom instructions as a separate token count instead of including them in System Prompt"
  - 1.0.115（2026-11-23）: "Read project instructions from .claude/CLAUDE.md at the repository root and in the working directory"
  - 1.0.120（2026-12-03）: "`/env` correctly reports that no custom instructions are loaded when you start Copilot CLI with `--no-custom-instructions`."
  - 1.0.123（2026-12-08）: "Running Copilot CLI sessions keep their custom instructions when you start or resume another session."
- CLI の `/instructions` コマンド: "Use the /instructions command to view the instruction files discovered for the current session and enable or disable individual files." — [CLI ページ](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- CLI で変更を反映するには: "Changes you make to custom instructions files are not immediately available for use in active CLI sessions. To apply your changes, exit the current session and then either resume it (for example, run copilot --continue), or start a new session (for example, use /new from within an interactive session)." — 同上
- GitHub Changelog: 2026-09-13 以降で指示ファイル仕様そのものを変えた記事は、検索では見つからなかった（2026-07-17 の code review 記事と 2026-04-02 の組織指示 GA が直近の関連記事。いずれも 3 か月より前）。
- 関連だが 3 か月より前: 2026-07-17 の code review の head ブランチ読み取りと REVIEW.md / GEMINI.md / CLAUDE.md 対応（現行 support matrix で成り立つことを確認）。

### Inferences
- 資料に載せる「最近の変更」は、(1) VS Code の Copilot ハーネス化と Local 廃止予告、(2) CLI の `.claude/rules` / `.claude/CLAUDE.md` 対応と `/instructions`・`copilot instruction list` が事実として確認できる。
- CLI の `/init`（指示ファイル生成）は 1.0.109 / 1.0.85 の記載から存在は確認できるが、何を生成するか（`.github/copilot-instructions.md` か AGENTS.md か）は今回の取得範囲では確認できず。

### Gaps
- VS Code 1.140〜1.142 より前、および Copilot CLI の `/init` 初出時期: 未確認。
- GitHub Changelog の 2026-09-13 以降の全 Copilot 記事の網羅: 検索ベースのため網羅性は保証できない。
- VS Code の「チャットカスタマイズエディタ」の導入時期: 公式ドキュメント上の記述（Agent Customizations editor）は確認済みだが、導入リリースは未確認。

---

## 参照した主な一次情報（取得日 2026-12-13、日付は記載があるもののみ）
- https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions（日付の記載なし）
- https://docs.github.com/en/copilot/reference/custom-instructions-support（日付の記載なし）
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions（日付の記載なし。`/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions` から転送）
- https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide（日付の記載なし）
- https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions（日付の記載なし）／日本語版 https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-organization-instructions、.../add-personal-instructions（日付の記載なし）
- https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review（日付の記載なし）
- https://code.visualstudio.com/docs/agent-customization/custom-instructions、https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference（前者は WebFetch 表示で 12/9/2026、後者は日付の記載なし）
- https://code.visualstudio.com/updates/v1_144（2026-10-28）、v1_145（2026-11-04）、v1_146（2026-11-11）、v1_147（2026-11-18）、v1_148（2026-11-25）、v1_149（2026-12-02）
- https://github.com/github/copilot-cli/blob/main/changelog.md（取得時点の最新 1.0.125、2026-12-11）
- https://github.blog/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/（2026-07-17）
- https://github.blog/changelog/2026-04-02-copilot-organization-custom-instructions-are-generally-available/（2026-04-02）
- https://github.blog/changelog/2025-11-12-copilot-code-review-and-coding-agent-now-support-agent-specific-instructions/（2025-11-12）
- https://github.blog/changelog/2025-08-28-copilot-coding-agent-now-supports-agents-md-custom-instructions（2025-08-28）
- https://agents.md/（日付の記載なし）
- https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation（未読。検索結果要約のみ）

## 資料作成時の注意（調査者の解釈）
- 半年超前の出典（2025-03/07/08/11 の changelog、2025-12 の AAIF 発表）は、現行ドキュメントで内容が引き続き成り立つことを個別に確認した箇所のみ「現在も成り立つ」と記した。確認していないもの（2025-07-23、2025-03-06、AAIF 発表）はタイトル・検索結果のみのため、資料で引用するなら原文の再確認が必要。
- 「各ファイルを読むサーフェス」は support matrix（公式表）をそのまま使うのが最も確実。VS Code の挙動は設定名よりハーネス別に書く。
