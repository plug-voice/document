# Copilot（VS Code・CLI）のコード検索と文書読み取り: 公式ドキュメントでの再確認

調査日: 2026-12-13。取得方法は curl による公式ページの HTML 取得と本文抽出（要約モデルを介さない）。引用は原文のまま。VS Code Docs の GitHub 上の Markdown 原本（microsoft/vscode-docs）は、この環境から raw.githubusercontent.com が 404 を返し、gh もリポジトリ未許可のため、取得できなかった。代わりに公開ページを直接取得した。github/docs の原本も同様に未取得（公開ページを使用）。
VS Code Docs のページ日付は HTML の `ms.date` メタ（いずれも 12/9/2026）。ページ末尾にも同じ日付が表示される。

## VS Code「Workspace context」ページの逐語確認

### Takeaway
03 の記述は、すべて現行ページの原文で裏付けられた。意味検索はインデックスが必須で、GitHub / Azure DevOps はリモートのインデックス、それ以外は外部取り込み（external ingest）で、インデックスがなくても grep とテキスト検索は動き、PDF などのバイナリはインデックスされない。ページの URL は移動しており、旧 URL は転送される。

### Cited Findings
- URL の転送: `https://code.visualstudio.com/docs/copilot/reference/workspace-context` は `https://code.visualstudio.com/docs/agents/reference/workspace-context` へ転送される。ページ日付 12/9/2026（ms.date）。左メニューの項目名は「Workspace Context」、ページ見出しの上の語は「How Copilot understands your workspace」。 — [Workspace context](https://code.visualstudio.com/docs/agents/reference/workspace-context)
- 組み込みの検索ツール表: "Semantic search (#codebase) — Finds code that matches the meaning of your question, not just exact keywords. Requires a workspace index." "Text search — Searches file content for text matches, such as specific keywords." "Grep — Searches for exact text or regex patterns across files. Works without an index." "File search — Finds files by name or glob pattern." "Usages", "List directory", "Read file" も同じ表にある。 — 同上
- 小規模・大規模: "These tools work for any workspace size. For small projects, the entire workspace can be read directly into the agent's context. For larger projects, the agent selects the most efficient search strategy based on your project size and available resources." — 同上
- インデックスの位置づけ: "An index helps find relevant snippets; it doesn't put the entire workspace into each model request." "This iterative approach lets the agent follow relationships across the codebase. It doesn't guarantee that every relevant file is found." — 同上
- 意味検索はインデックスが必要: "Semantic search requires an index so that it can run quickly, even on very large codebases. Copilot maintains supported indexes automatically when indexing is available for your workspace. Availability depends on the repository host, your account's policies, and workspace settings." — 同上
- GitHub: "GitHub repositories: GitHub indexes the GitHub repositories in your workspace. Sign in with your GitHub account to use them. This index only needs to be built once per repository, which means it is often instantly available. ... This is fast for small and medium-sized projects, but might take some time if your repository contains hundreds of thousands of files. Remote indexing works for repositories hosted on GitHub.com or GitHub Enterprise Cloud. It is not supported for GitHub Enterprise Server." — 同上
- Azure DevOps: "Azure DevOps repositories: Indexes are automatically built and maintained. Sign in with your Microsoft account in VS Code for Copilot to start using the index." — 同上
- GitHub 以外・ローカルフォルダ: "Other workspaces: For local folders and repositories without a supported GitHub or Azure DevOps repository index, Copilot can use external ingest. This uploads indexable workspace files to GitHub to make them searchable. It must be permitted by your account's policy and enabled for the workspace." — 同上
- 外部取り込みの条件: "External ingest is available on github.com, but not on GHE.com or GitHub Enterprise Server." 組織ポリシー「Semantic indexing for non-GitHub repositories」: "Ask your organization or enterprise owner to set the Semantic indexing for non-GitHub repositories policy to Enabled. For GitHub Copilot Business and Enterprise, leaving the policy Unconfigured keeps the feature unavailable." ワークスペース設定は `github.copilot.chat.workspace.codeSearchExternalIngest.enabled`。 — 同上
- インデックスがないときのフォールバック: "If an index is still building or unavailable because of policy or workspace settings, agents can still search your code with text search, grep, file search, and language intelligence. These tools don't require a semantic index. You can also reference important files explicitly to help the agent find relevant code." — 同上
- バイナリの除外: "VS Code indexes relevant text files that are part of your current project. This is not limited to specific file types or programming languages. VS Code automatically skips some common file types that are typically not relevant, such as .tmp or .out files." "The workspace index also excludes files that are excluded from VS Code by the files.exclude setting or by a .gitignore file." "Binary files, such as images or PDFs, are not indexed." — 同上
- 除外設定と grep の関係: ".gitignore: excludes files from text search, grep, and the semantic index." "search.exclude: excludes files from text search and grep while keeping them visible in the Explorer." "When an agent searches your workspace with text search or grep, every match returned becomes part of the conversation context, even if the agent never opens the file." — 同上
- `#githubRepo` と `#githubTextSearch`: "Semantic Search GitHub Repository (#githubRepo) — Semantic search a GitHub repository for relevant source code snippets." "GitHub Text Search (#githubTextSearch) — Text search a GitHub repository or organization for files containing specific keywords or code patterns." — 同上
- GitHub 側の説明（非 GitHub リポジトリのセマンティックインデックス）: "Copilot in Visual Studio Code can use semantic indexing for workspace files from repositories hosted outside GitHub, such as GitLab and local repositories. This feature uploads your data to GitHub to make it searchable." "This feature is controlled by policy and is disabled by default." インデックス作成: "initial indexing can take up to 60 seconds for a large repository"、"There is no limit to how many repositories you can index." 日付なし。 — [Indexing repositories for GitHub Copilot（GitHub Docs）](https://docs.github.com/en/copilot/concepts/prompting-and-context/repository-indexing)
- 2026-05-06 changelog（6か月以内）: "Semantic indexing now works in all workspaces." は検索結果で確認済み。現行ページ（12/9/2026）でも外部取り込みの記述として継続している。 — [changelog 2026-05-06](https://github.blog/changelog/2026-05-06-github-copilot-in-visual-studio-code-april-releases/)

### Inferences
- SVN の作業コピーは GitHub / Azure DevOps ではないので、Git・GitHub への移行前は、外部取り込みが組織のポリシーで有効でない限り意味検索を使えず、grep・テキスト検索・ファイル検索で探すことになる。移行後は GitHub のリモートインデックスの対象になる。
- C の組み込みコードベースは、関数名・マクロ名など正確な語で grep できる。ページの Tips も "Use code terms: use function names, class names, and concepts that appear in your code so the agent can find exact matches." と書いている（同ページ）。
- 外部取り込みは「ファイルを GitHub にアップロード」するので、社外にコードを出せない部門では、ポリシー設定が論点になる。

### Gaps
- ファイル数・サイズの上限（外部取り込み）: 現行ページに記載なし。
- 「ローカルインデックス」という語はページに出てこない（03 の指摘どおり）。
- microsoft/vscode-docs の Markdown 原本は取得できなかった。公開ページの本文は上のとおり取得済み。

## PDF・docx・xlsx の扱い（VS Code と Copilot CLI）

### Takeaway
VS Code の公式ドキュメントに、PDF・Word・Excel を読めるという記述はなく、PDF はインデックス対象外と明記されている。添付できるものは「text files or supported images」。Copilot CLI は、PDF と画像を添付でき、PDF は対応するモデルを使う場合に限られる。docx と xlsx を個別の形式として挙げたドキュメントはない（CLI の変更履歴に、Office 文書を「ネイティブに読むモデル」を前提にした記述が1件ある）。

### Cited Findings
- VS Code の添付: "Use the file chooser to attach files outside your workspace, such as a log file, screenshot, or UI mockup from your desktop." "Choose one or more files, including text files or supported images, and then select Attach." "If the selected session supports only image attachments, Files filters the chooser to supported images." ページ日付 12/9/2026。転送後の URL。 — [Add context to chat](https://code.visualstudio.com/docs/chat/copilot-chat-context)（旧 `/docs/copilot/chat/copilot-chat-context` から転送）
- VS Code の同ページ、Tools ページ（`/docs/agents/reference/tools-reference`）、コンテキストの概念ページ（`/docs/agents/concepts/context`）、ツールの概念ページ、`/docs/agents/run/tools` の本文に、"pdf"、"docx"、"xlsx"、"office"、"excel" の語は出現しない（5ページを全文検索）。 — [Tools reference](https://code.visualstudio.com/docs/agents/reference/tools-reference)（12/9/2026）ほか上記
- VS Code の読み取りツール: "#read/readFile — Read a file." "#search/fileSearch — Find files by a glob pattern." "#search/textSearch — Find text in files." "#search/codebase — Find relevant code with workspace code search." — 同上
- Copilot CLI の添付: "Attach images and PDFs — You can attach images and PDFs to your prompts when using a model that supports image input." 対応形式: JPEG、PNG、GIF、WEBP、PDF (.pdf)、HEIC、HEIF。"Image and PDF attachments are available on all Copilot plans and are enabled by default, with no policy required to turn the feature on or off." 方法: "Reference the file in your prompt using @ followed by the path to the file." / ドラッグ＆ドロップ / クリップボードから貼り付け。日付なし。 — [Using GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/overview)
- CLI の `@`: "To add a specific file to your prompt, use @ followed by the relative path to the file. ... This adds the contents of the file to your prompt as context for Copilot." — 同上
- CLI のコマンドリファレンス: "--attachment PATH — Attach a file to the initial prompt (can be used multiple times). Image files are accepted, but sending them successfully requires the selected model and organization policy to allow vision input." "@ FILENAME — Include file contents in the context." 日付なし。 — [Command-line commands（CLI command reference）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- CLI の変更履歴（Office 文書）: v1.0.108（2026-11-09）"Attaching an empty PDF or Office document no longer fails the turn on models that read documents natively; the empty file is passed as a file reference instead." v1.0.121（2026-12-04）"PDF attachments are estimated from their decoded size like the Copilot API's own estimate, so large or scanned PDFs no longer trigger premature conversation compaction" v1.0.108 "PDF attachments on Grok 4.7 and Grok 4.6 fall back to file references instead of failing the turn"（モデルがネイティブ PDF 非対応なら file reference になる）。 — [copilot-cli changelog.md](https://raw.githubusercontent.com/github/copilot-cli/main/changelog.md)

### Inferences
- VS Code では、PDF・docx・xlsx を読ませる公式の手段は確認できない。テキスト（Markdown など）に変換して置くのが、公式の記述の範囲で確実。
- CLI の PDF 添付は「対応モデルを使う場合」の機能。ファイルの内容を取り込むのではなく、モデルに渡す。ワークスペースに置いた大量の PDF を検索する用途には使えない。
- CLI の変更履歴の "Office document" は「ネイティブに読むモデルでは」の副次的な記述で、docx・xlsx を公式にサポートするという根拠にはならない。

### Gaps
- VS Code の「添付した PDF の扱い」を述べた記述は見つからなかった。
- CLI の docx・xlsx の対応可否を述べた公式ドキュメントのページは見つからなかった。

## Copilot CLI の検索ツールとインデックス

### Takeaway
CLI の組み込みツールに、ファイル検索の `glob`、内容検索の `grep`（別名 `rg`）、読み取りの `view` がある（現行コマンドリファレンスの表）。ripgrep の同梱（2025-11-18）は現在も有効で、環境変数 `USE_BUILTIN_RIPGREP` で切り替えられる。さらに、大規模リポジトリでは自動で trigram インデックス型の `tgrep` に切り替わる（2026-08〜）。意味検索（embedding）は、GitHub のコードインデックスを使う `semantic_search` が、オンラインのセッションで既定で有効になっている（2026-10-19〜。公式 Docs の本文ではなく CLI の changelog の記述）。

### Cited Findings
- ツール名の表: "File operation tools: ... view — Read files or directories" "Other tools: glob — Find files matching patterns" "grep (or rg) — Search for text in files" "web_fetch — Fetch and parse web content" "task — Run subagents"。これらは `--available-tools` / `--excluded-tools` に指定できる名前。日付なし。 — [Command-line commands](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- 2025-11-18 changelog（公開日 2025-11-18。ページの更新メタは 2026-12-10）: "Copilot now searches your codebase more efficiently! We've bundled ripgrep into Copilot CLI and added grep and glob tools to quickly and powerfully find the right context." — [GitHub Copilot CLI: New models, enhanced code search, and better image support](https://blog.github.com/changelog/2025-11-18-github-copilot-cli-new-models-enhanced-code-search-and-better-image-support/)（github.blog から転送）
- 現行でも成り立つ根拠: "USE_BUILTIN_RIPGREP — Set to false to use the system ripgrep instead of the bundled version." — [Command-line commands](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- tgrep: "USE_TGREP — Set to true to always use tgrep, a trigram-indexed search engine, even outside a Git repository or on a virtualized or network filesystem ..., or false to always use ripgrep. ... When unset, Copilot CLI automatically switches from ripgrep to tgrep only inside a Git repository, on a non-virtualized filesystem, and once it reaches the file-count threshold set by TGREP_FILE_COUNT_THRESHOLD." "TGREP_FILE_COUNT_THRESHOLD — Minimum file count for automatic tgrep indexed search ...; default: 10000 on Windows, 50000 elsewhere" — 同上
- tgrep の導入履歴: v1.0.79（2026-08-10）"Large monorepos now use tgrep (trigram-indexed grep for fast regex search in large codebases) instead of ripgrep"。v1.0.89（2026-09-28）"Configure automatic indexed search activation with TGREP_FILE_COUNT_THRESHOLD"。v1.0.108（2026-11-09）"Add /index commands and enable managed shared tgrep indexing by default for eligible repositories"。 — [copilot-cli changelog.md](https://raw.githubusercontent.com/github/copilot-cli/main/changelog.md)
- tgrep の仕様: "Trigram-indexed grep with a client/server architecture for fast regex search in large codebases." "tgrep is integrated into GitHub Copilot CLI to power fast grep searches across large repositories." "Indexes can lag filesystem changes." 日付なし。 — [microsoft/tgrep README](https://raw.githubusercontent.com/microsoft/tgrep/main/README.md)
- 意味検索（CLI）: v1.0.100（2026-10-19）"Enable semantic code search by default for online sessions."。v1.0.109（2026-11-10）"The search subagent's semantic_search tool now tells the model it returns up to 5 excerpts from GitHub's code index for the repository, instead of claiming to search the local workspace and return its full contents when small."。v1.0.108 "Allow semantic code search to find renamed repositories when the checkout still uses the old name"。 — [copilot-cli changelog.md](https://raw.githubusercontent.com/github/copilot-cli/main/changelog.md)
- C++ の WCI（2026-09-22）は 03 の記載のとおり。C には適用されない（C++ 言語サーバー用）。 — [changelog 2026-09-22](https://blog.github.com/changelog/2026-09-22-faster-c-code-intelligence-with-whole-codebase-indexing)（03 で確認済み、今回は再取得せず）
- 実験機能（検索ではなくスキルと MCP の選択）: v1.0.5（2026-03-13）"Add experimental embedding-based dynamic retrieval of MCP and skill instructions per turn"、v1.0.66（2026-06-30）"Add persisted dynamicRetrieval setting (and --dynamic-retrieval skills=<on|off> flag) to enable or disable embeddings-based retrieval of skills"。コードや文書の検索ではない。 — 同 changelog.md
- CLI の概念ページ「Repository indexing」は GitHub Docs の「Prompting and context」にあるが、CLI への言及はなく、"Once an index has been created for a repository, it can be used by: Copilot Chat in GitHub and Visual Studio Code / Copilot cloud agent" と記載（CLI は含まれない）。 — [Indexing repositories for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/repository-indexing)

### Inferences
- 03 の Gaps（CLI の検索ツール一覧がない）は、コマンドリファレンスの表で解消した。公式 Docs に、CLI の意味検索を説明する本文はない。CLI の意味検索は changelog でのみ確認でき、GitHub のコードインデックスに依存する（GitHub 上のリポジトリで、オンラインのとき）。SVN のままの作業コピーでは、grep・glob・view が主になる。
- 意味検索の上限は、"up to 5 excerpts"（1回の呼び出しで返す抜粋数）。
- 50000 ファイル未満の通常の組み込みプロジェクトでは、ripgrep が使われる。

### Gaps
- `semantic_search` を説明する公式 Docs の本文は見つからなかった（changelog の1行のみ）。対象プランや、オフライン時の挙動は未確認。
- tgrep の「managed shared indexing」の対象条件（"eligible repositories"）の定義は未確認。

## Copilot Spaces

### Takeaway
Spaces は、リポジトリを添付した場合は検索して関連部分だけを取り出し、個別のファイルを添付した場合は全文をコンテキストウィンドウに載せる、と公式に書かれている。IDE からは GitHub MCP server 経由で、エージェントモードのみ。IDE ではリポジトリのコンテキストとアップロードしたファイルが使えない。サイズ・件数の上限と、GA / プレビューの表示は、ページにない。

### Cited Findings
- 取得方式（原文）: "Attach a repository: When you attach a repository, Copilot doesn't load the entire project into memory. Instead, it searches the repository and retrieves only the most relevant content for your question. This is best for large-scale use cases, such as answering questions across all documentation in a repository." "Attach individual files: When you attach a file, its full contents are loaded into Copilot's context window and considered for every query in that space. This is best when you want Copilot to consistently prioritize a specific document or a small set of files." 日付なし。 — [Creating GitHub Copilot Spaces](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/copilot-spaces/create-copilot-spaces)（旧 `/how-tos/provide-context/use-copilot-spaces/create-copilot-spaces` から転送）。03 の Gap「取得方式は記載なし」は、このページで解消。
- 追加できるもの: "Add files and repositories: You can add files, folders, and entire GitHub repositories." "Upload a file: You can upload files directly from your local machine. This includes images, text files, rich documents, and spreadsheets." "Add text content". "Spaces will always refer to the latest version of the code on the main branch of the repository." — 同上
- 個別の形式（PDF・docx・xlsx）や、サイズ・件数の上限は、このページと概要ページに記載なし（"rich documents" と "spreadsheets" のみ）。ページ本文から "Usage limits" は、サイドバーの別ページ名で、Spaces の上限ではない。 — 同上、および [About GitHub Copilot Spaces](https://docs.github.com/en/copilot/concepts/prompting-and-context/spaces)
- 概要: "Copilot Spaces let you organize the context that Copilot uses to answer your questions. Spaces can include repositories, code, pull requests, issues, free-text content like transcripts or notes, images, and file uploads." "Anyone with a Copilot license, including Copilot Free, can create and use Spaces." 日付なし。旧 `/concepts/context/spaces` から転送。 — [About GitHub Copilot Spaces](https://docs.github.com/en/copilot/concepts/prompting-and-context/spaces)
- 使える場所: "You can use Copilot Spaces in Copilot Chat in GitHub. You can also leverage Copilot Spaces in your IDE, using the GitHub MCP server in your IDE to access context from your spaces." 使用量: "Questions you submit in a space count as Copilot Chat requests and consume AI credits based on the model used and the number of tokens processed." — 同上
- IDE からの利用: "You can also access the information and context from Spaces directly in your IDE using the GitHub MCP server." "When using Spaces in your IDE, repository context and uploaded files are not supported. You will have access to all other sources, including text content added via 'Add text content', GitHub files, issues, pull requests, and instructions from the space." "The Spaces toolset is not included in the default configuration, so you must explicitly enable it using the X-MCP-Toolsets header." 設定例: `"url": "https://api.githubcopilot.com/mcp/"`, `"headers": {"X-MCP-Toolsets": "default,copilot_spaces"}`。別 URL: `https://api.githubcopilot.com/mcp/x/copilot_spaces`（Spaces のツールのみ）。"Note that Spaces can only be used in agent mode in your IDE, since spaces are accessed via the GitHub MCP server." ツール名: `get_copilot_space`、`list_copilot_spaces`。日付なし。 — [Using GitHub Copilot Spaces in your IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/use-copilot-spaces)（旧 `/how-tos/provide-context/use-copilot-spaces/use-copilot-spaces` から転送）
- 制約: "If your Spaces includes data from multiple organizations or mixes private and organization data, it may not work correctly in Copilot in the cloud." — [About GitHub Copilot Spaces](https://docs.github.com/en/copilot/concepts/prompting-and-context/spaces)
- CLI: CLI コマンドリファレンスの左メニューに「Spaces」の項目はあるが、CLI から Spaces を使う手順の記述は、今回取得した本文には見つからなかった。GitHub MCP server は CLI に組み込み済み（下の MCP の節）。

### Inferences
- 文書を Spaces に使う場合: 「リポジトリを添付」＝検索型、「個別ファイルを添付」＝全文を毎回コンテキストに載せる型。IDE からは、どちらの方式でもリポジトリ添付とアップロードファイルが使えないので、IDE で使うなら、GitHub 上のファイル（個別ファイル）・Issue・PR・テキスト・指示が対象になる（個別ファイルの扱いが全文か検索かは、IDE 側の記述なし）。
- Spaces の IDE 利用は CLI でも GitHub MCP server を介すはずだが、CLI の記述は見つかっていない（推測）。

### Gaps
- サイズ・件数の上限、対応ファイル形式の個別一覧、GA / プレビューの表示: 記載なし。
- Business / Enterprise で Spaces を管理者が無効にできるか: 今回のページには記載なし。

## MCP の接続方法と、Microsoft Learn MCP・Foundry IQ

### Takeaway
VS Code は、ユーザー全体の設定（Copilot Global。Copilot CLI と共有）かワークスペース直下の `.mcp.json` に書く。CLI は `~/.copilot/mcp-config.json`、ワークスペースの `.mcp.json`、`.github/mcp.json` で、`/mcp add` でも追加できる。Microsoft Learn MCP server は認証不要で、VS Code の公式手順に例として載っている。Foundry IQ（Azure AI Search）の knowledge base は、1つずつがリモート MCP サーバーで、GitHub Copilot からも呼べると Microsoft Learn に書かれている。ただし最新の動作（回答の合成）は preview の API バージョン `2026-11-01-preview` に依存する。

### Cited Findings
- VS Code の MCP 追加の手順: "Run Chat: Open Customizations from the Command Palette ... select MCP Servers. Select Add Server (+) in the User group." "Select Global, then Copilot Global. This personal configuration is shared across your workspaces and compatible Copilot experiences on the same host, including Copilot CLI." 例: Microsoft Learn MCP は "https://learn.microsoft.com/api/mcp"。ページ日付 12/9/2026。 — [Add and use MCP servers in VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers)（旧 `/docs/copilot/customization/mcp-servers` から転送）
- VS Code の設定ファイル: "Configure MCP servers for the Copilot harness with the portable mcpServers format." "Workspace-root .mcp.json, offered when the Experimental chat.mcp.workspaceRootConfig.enabled ..."（実験的設定）。"For new Copilot configurations, use these native destinations, not .vscode/mcp.json or profile mcp.json. Those files use the deprecated Local harness's ..." 日付 12/9/2026。 — [MCP Configuration（VS Code Docs）](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
- VS Code の注意: "Copilot connectors is in preview and might change before it becomes generally available." "Customization Marketplace (Preview)"、"GitHub Feed is Experimental"。"Availability also depends on organization policy." — [Add and use MCP servers in VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- CLI の設定: "Configure persistent servers in ~/.copilot/mcp-config.json. Use --additional-mcp-config to add servers for a single session." `/mcp add`: "Add a server to the user configuration. Writes to ~/.copilot/mcp-config.json." 読み込み優先順位（高い順）: `--additional-mcp-config`、プラグインのサーバー、"Workspace servers—.mcp.json and .github/mcp.json loaded from the working directory upward to the Git root; requires the folder to be trusted"、`~/.copilot/mcp-config.json`。日付なし。 — [Command-line commands](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- GitHub MCP server の組み込み: 03 の引用（"The GitHub MCP server is built into Copilot CLI and is already available without any additional configuration."）は、今回は再取得していない（03 のまま）。
- Microsoft Learn MCP server（ms.date 2026-05-05、updated_at 2026-05-22）: "The Microsoft Learn Model Context Protocol (MCP) Server enables clients like GitHub Copilot and other AI agents to bring trusted and up-to-date information directly from Microsoft's official documentation. It's a remote MCP server that uses streamable http. It allows agents to search through documentation, fetch a complete article, and search through code samples." エンドポイント: "https://learn.microsoft.com/api/mcp"。"There's no authentication required to access the Microsoft Learn MCP Server." "The Microsoft Learn MCP Server is publicly available. There's no charge to use the MCP server." "The MCP server contains publicly available documentation, not training or user profile information." — [Microsoft Learn MCP Server overview](https://learn.microsoft.com/en-us/training/support/mcp)
- Foundry IQ の knowledge base の MCP（ms.date 2026-11-23、updated_at 2026-12-05）: "In Foundry IQ, each knowledge base is a standalone MCP server that exposes the knowledge_base_retrieve tool. Any MCP-compatible client, including Foundry Agent Service, GitHub Copilot, Claude, and Cursor, can invoke this tool to query the knowledge base." エンドポイント: "https://<search-service-name>.search.windows.net/knowledgebases/<knowledge-base-name>/mcp?api-version=<api-version>"。"By using 2026-11-01-preview, the knowledge base returns synthesized answers when the underlying knowledge base is configured with a supported model and a compatible reasoning effort. By using 2026-04-01, retrieval is always minimal and extractive, and the connection returns grounding data only." 認証: "Pass a bearer token in the Authorization header (recommended)"、または admin key。 — [Query Knowledge Base via API or MCP - Foundry IQ (Azure AI Search)](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-retrieve)（「Call the MCP endpoint」の節）
- 同ページの状態: "Features or capabilities marked (preview) in this article are in Public Preview"。knowledge base のクエリ作成自体は、安定版 API `2026-10-01` を使うと記載（"Use the latest stable package for 2026-10-01"）。 — 同上
- Foundry Agent Service 向けの手順（ms.date 2026-12-11）: "Model-backed query planning and answer synthesis are generally available in Search REST API 2026-10-01." 接続は "project connection (preview)"。"knowledge_base_retrieve — MCP tool for agent integration. This is the only tool currently supported for use with Foundry Agent Service." — [Connect a Foundry IQ (Azure AI Search) knowledge base to Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect)（Foundry Agent Service 向けで、VS Code / CLI の手順ではない）
- Azure MCP Server（ms.date 2026-09-17、updated_at 2026-10-16）: "Each Azure AI Search knowledge base exposes a native MCP endpoint for direct retrieval." — [Azure MCP Server tools for Azure AI Search](https://learn.microsoft.com/en-us/azure/developer/azure-mcp-server/tools/azure-ai-search)

### Inferences
- VS Code と CLI の MCP は、Copilot Global（`~/.copilot/mcp-config.json` と共有）に書けば同じ設定が使える（VS Code の記述から）。部門で共有するなら、ワークスペース直下の `.mcp.json`（VS Code では実験的設定、CLI ではフォルダの信頼が必要）。
- Foundry IQ の knowledge base を VS Code / CLI から呼ぶ公式の手順書は見つからなかった。公式に確認できるのは、「GitHub Copilot を含む MCP クライアントが呼べる」という記述と、エンドポイントの URL 形式と認証方法まで。

### Gaps
- VS Code / CLI から Foundry IQ の knowledge base に接続する、設定ファイルの具体例（公式）は見つからなかった。
- 03 の devblog 2026-06-02 の「knowledge bases GA」は、今回は再確認していない。上の Learn の記述は、回答の合成（API `2026-10-01`）は GA、MCP の最新動作と Agent Service との接続は preview の機能を含む、という状態を示す。
- ベクター DB 系 MCP サーバーの公式性は未調査。

## 現状の状態（preview・非推奨・削除予定）

### Takeaway
資料に書くときに注意が要るのは、Local ハーネスと `.vscode/mcp.json` の非推奨、Copilot connectors と Customization Marketplace の preview、ワークスペース直下の `.mcp.json` の実験的設定、Foundry IQ の preview API。

### Cited Findings
- Local ハーネス（VS Code）: "For context pickers that apply only to the deprecated Local harness, see Local harness context options (Deprecated)." "User-defined tool sets are deprecated and are not supported in the Copilot harness." — [Add context to chat](https://code.visualstudio.com/docs/chat/copilot-chat-context)、[Tools reference](https://code.visualstudio.com/docs/agents/reference/tools-reference)（12/9/2026）
- `.vscode/mcp.json` とプロファイルの `mcp.json`: "For new Copilot configurations, use these native destinations, not .vscode/mcp.json or profile mcp.json. Those files use the deprecated Local harness's ..." — [MCP Configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
- Copilot connectors: preview。Customization Marketplace: Preview。GitHub Feed: Experimental。ワークスペース直下の `.mcp.json` の提示: 実験的設定。 — [Add and use MCP servers in VS Code](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
- knowledge bases（旧 Copilot knowledge bases）: 2025-11-01 に廃止、Spaces に置換（03 で確認済み）。
- Foundry IQ: 上の MCP の節のとおり、preview 機能を含む。
- Work IQ: 03 のとおり 2026-06-16 に GA（今回は再確認していない）。
- Spaces: GA / preview の表示なし。

### Inferences
- 資料に書く VS Code の MCP は、Copilot ハーネスの設定（`mcpServers`、Copilot Global、ワークスペース直下の `.mcp.json`）を基準にし、`.vscode/mcp.json` は書かない。

### Gaps
- 非推奨の Local ハーネスの削除予定日は、今回確認したページには記載がなかった（`*.prompt.md` の削除予定は別資料の前提に記載済み）。

## 6か月以上前の情報の再確認
- 2025-11-18 の ripgrep の changelog: 現行の CLI コマンドリファレンス（`grep (or rg)`、`USE_BUILTIN_RIPGREP`）で成り立つ。ただし、大規模リポジトリ（50000 ファイル以上など）では tgrep に切り替わる点が新しい。
- 2025-03 のリポジトリインデックス GA: 現行の GitHub Docs「Indexing repositories」（日付なし）の記述と矛盾しない。
- 03 の引用の更新: VS Code のページ URL が `/docs/copilot/...` から `/docs/agents/...` と `/docs/chat/...`、`/docs/agent-customization/...` に移動した。GitHub Docs の Spaces のページも、上のとおり移動した。資料の脚注には、転送先の URL を使うこと。
