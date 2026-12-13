# GitHub Copilot のコード・文書の取得方式（2026-12-13 時点）

調査日: 2026-12-13。引用は原文のまま。WebFetch は小型モデル経由の要約が混じるため、「引用」と書いたものは取得結果に含まれていた原文の断片で、全文の逐語確認は未了のものがある（各項で注記）。

## VS Code: ワークスペース検索（インデックス、#codebase、各ツール）

### Takeaway
VS Code は、GitHub / Azure DevOps リポジトリには「リモートのインデックス」で意味検索（セマンティック検索）を行う。それ以外（SVN のチェックアウトなど）には、アカウントのポリシーで有効にした場合に限り「外部取り込み」（ファイルを GitHub にアップロード）で意味検索を行う。インデックスがなくても grep・テキスト検索・ファイル検索は動く。GitHub Enterprise Server はリモートインデックスの対象外。

### Cited Findings
- 現行ドキュメントの日付は「12/9/2026」（ページ末尾の表示。「最終更新」と明示されてはいない）。 — [Workspace context（VS Code Docs）](https://code.visualstudio.com/docs/copilot/reference/workspace-context)
- リモート GitHub インデックス: "This index only needs to be built once per repository, which means it is often instantly available."／数十万ファイルの大規模リポジトリでは "might take some time if your repository contains hundreds of thousands of files."。GitHub アカウントでのサインインが必要。GitHub.com と GitHub Enterprise Cloud が対象で、GitHub Enterprise Server は対象外。 — 同上
- Azure DevOps: Microsoft アカウントでサインインすると、インデックスが自動で構築・維持される。 — 同上
- GitHub 以外・インデックスのないリポジトリやローカルフォルダ: 外部取り込み（external ingest）。"This uploads indexable workspace files to GitHub to make them searchable."。アカウントのポリシーに依存し、ワークスペースごとに有効化が必要。GHE.com と GitHub Enterprise Server では使えない。 — 同上
- 意味検索: "Finds code that matches the meaning of your question, not just exact keywords." インデックスが必要。`#codebase` で意味検索を強制できるが、エージェントは "automatically use semantic search when it makes sense"。インデックスがない場合も、grep、テキスト検索、ファイル検索、言語ツールは動く。 — 同上
- 対象外: 画像・PDF などのバイナリはインデックスされない。`files.exclude` と `.gitignore` の対象外ファイルも入らない。インデックスは "doesn't put the entire workspace into each model request."。 — 同上
- ファイル数の上限は、このページに記載なし。小さなプロジェクトは全体をコンテキストに直接読み込む場合がある（"For small projects, the entire workspace can be read directly into the agent's context"）。 — 同上
- `#githubRepo`（GitHub リポジトリの意味検索）と `#githubTextSearch`（リポジトリまたは組織のテキスト検索）が別ツールとして記載されている。 — 同上
- 2026-05-06 の changelog: "Semantic indexing now works in all workspaces." "Agents can also run grep-style searches across GitHub repositories and orgs with the new `githubTextSearch` tool." — [GitHub Copilot in Visual Studio Code, April releases（2026-05-06、github.blog は blog.github.com へ 301 転送）](https://blog.github.com/changelog/2026-05-06-github-copilot-in-visual-studio-code-april-releases/)
- 古い情報の再確認: 2025-03 の「リポジトリのインデックスが一般提供」（github.com の Chat を開くと自動作成）は検索結果の見出しのみ確認。内容は現行ドキュメントと矛盾しない（リモートインデックスは一度作ればよい）。 — [2025-03-12 changelog（本文は未取得）](https://github.blog/changelog/2025-03-12-instant-semantic-code-search-indexing-now-generally-available-for-github-copilot/)

### Inferences
- SVN のままの作業コピーは、GitHub / Azure DevOps ではないため、リモートインデックスの対象外。外部取り込みを組織が有効にしない限り、意味検索は使えず、grep とファイル検索になる（Git・GitHub 移行後はリモートインデックスの対象になる）。
- 組み込み C 開発では、全文検索（grep）が中心になり、意味検索は「補助」の位置づけと書ける。ただし日付確認済みの記述は上記のみ。

### Gaps
- 外部取り込みの対象ファイル数・サイズの上限、対象プラン: 記載なし。
- 「ローカルインデックス」という語は現行ページに出てこない（ページ側は「リモート」「外部取り込み」で説明）。

## VS Code: 添付ファイル・PDF・Word・Excel

### Takeaway
VS Code の「Add context to chat」は、ファイルチューザーで "text files or supported images" を添付できると記載し、PDF・docx・xlsx への言及はない。ワークスペースのインデックスも PDF などのバイナリを対象にしない。

### Cited Findings
- 日付 12/9/2026。"Use the file chooser to attach files outside your workspace."／"Type `#` followed by a file or folder name to mention it in your prompt."／"Chat supports vision capabilities, which means you can attach an image as context to your chat prompt."（画像は対応モデルのみ） — [Add context to chat（VS Code Docs）](https://code.visualstudio.com/docs/copilot/chat/copilot-chat-context)
- 同ページに PDF・docx・xlsx への言及はない（WebFetch の回答）。Local ハーネスは非推奨で、"Tool #-mentions (#codebase, #fetch, #read/...)" は Local ハーネスの機能として記載。Copilot ハーネスでは URL を直接貼ればエージェントが組み込みツールを選ぶ。 — 同上
- PDF などのバイナリは、ワークスペースのインデックスに含まれない。 — [Workspace context](https://code.visualstudio.com/docs/copilot/reference/workspace-context)
- Agent tools ページ（日付 12/9/2026）には検索ツール名の一覧がなく、"Names depend on the harness, and not every built-in tool supports a reference." と別リファレンスへの案内のみ。 — [Agent tools（VS Code Docs）](https://code.visualstudio.com/docs/copilot/agents/agent-tools)

### Inferences
- VS Code で .docx / .xlsx / PDF を直接読ませる公式の記述は見つからなかった。Markdown などテキストへ変換して置くのが安全。

### Gaps
- 添付したときの PDF の扱い（VS Code）: 記載を確認できず。
- 「ハーネス」（Local / Copilot）の定義と、ツール名一覧の原文は未取得（Agent tools の別リファレンス）。

## Copilot CLI: コード・ファイルの探し方

### Takeaway
CLI は、インデックスではなくエージェントのツール（grep、glob、ファイル読み取り）で探す。C++ だけは、言語サーバー用のシンボル索引（WCI）が既定で有効。PDF・画像は添付できる。docx・xlsx の記載は見つからない。

### Cited Findings
- 2025-11-18: "Copilot now searches your codebase more efficiently!"。ripgrep を内部に同梱し、コンテキストを探す grep と glob のツールを追加（WebFetch の要約。逐語は上の1文のみ確認）。画像は @ 参照に加え、貼り付けとドラッグ＆ドロップで追加可能。 — [GitHub Copilot CLI: New models, enhanced code search, and better image support（2025-11-18）](https://blog.github.com/changelog/2025-11-18-github-copilot-cli-new-models-enhanced-code-search-and-better-image-support/)（6か月超。現行 Docs に grep/glob の記述は見つからず、継続の確認は未了）
- 2026-09-22: "C++ code intelligence in GitHub Copilot CLI is now faster with support for whole codebase indexing." "Whole codebase indexing is enabled by default because its persistent symbol index helps the Microsoft C++ Language Server efficiently understand relationships across your entire project." 初回構築は大規模リポジトリで時間とメモリを使う。無効化後はセッションの再起動が必要。 — [Faster C++ code intelligence with whole codebase indexing（2026-09-22）](https://blog.github.com/changelog/2026-09-22-faster-c-code-intelligence-with-whole-codebase-indexing)
- 添付: "Image and PDF attachments are available on all Copilot plans and are enabled by default"。ファイルの参照は "use `@` followed by the relative path to the file"。日付なし。 — [Using GitHub Copilot CLI](https://docs.github.com/en/enterprise-cloud@latest/copilot/how-tos/copilot-cli/use-copilot-cli/overview)（このページに docx・xlsx の記載はない。対応形式の JPEG/PNG/GIF/WEBP/PDF/HEIC/HEIF は検索結果の要約のみで、原文未確認）
- 概要ページには、検索の仕組みの記載がない。"MCP servers allow you to give Copilot access to different data sources and tools." 日付なし。 — [About GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli)

### Inferences
- C 言語（組み込み）では WCI の対象外。CLI での探索は grep・glob・読み取りが中心と推測できるが、現行 Docs にその記述はなく、2025-11 の changelog 頼み。

### Gaps
- CLI の現行ドキュメントに、組み込みの検索ツール（grep、glob、view）の一覧を示すページを見つけられなかった。
- CLI が意味検索（埋め込み）のインデックスを使うかは、一次情報で確認できず。

## GitHub.com: Copilot Spaces、knowledge bases、コーディングエージェント

### Takeaway
knowledge bases は 2025-11-01 に廃止され、Spaces に置き換えられた。Spaces は、リポジトリ、ファイル、PR、Issue、アップロード、テキストをまとめたコンテキストで、Copilot Free を含む全ライセンスで使える。IDE からは GitHub MCP server 経由で、エージェントモードのみ、かつ既定では無効。クラウドエージェントは意味検索ツールを自動で使う。

### Cited Findings
- knowledge bases の廃止: "The deprecation date for Copilot knowledge bases has been updated from September 12th to November 1st, 2025." "Beginning November 1, 2025, GitHub Copilot knowledge bases will be retired and fully replaced by" Copilot Spaces。 — [Sunset notice: Copilot knowledge bases（2025-08-20）](https://blog.github.com/changelog/2025-08-20-sunset-notice-copilot-knowledge-bases/)。変換ボタン: [2025-10-17 changelog（検索結果の要約のみ）](https://github.blog/changelog/2025-10-17-copilot-knowledge-bases-can-now-be-converted-to-copilot-spaces)
- Spaces の定義: "Copilot Spaces let you organize the context that Copilot uses to answer your questions." 追加できるもの: "Spaces can include repositories, code, pull requests, issues, free-text content like transcripts or notes"。"GitHub files and other GitHub-based sources added to a space are automatically updated as they change." 日付なし。 — [About Copilot Spaces](https://docs.github.com/en/copilot/concepts/context/spaces)
- プラン: "Anyone with a Copilot license, including Copilot Free, can create and use Spaces." 利用は Chat の上限に計上。 — 同上
- 制限: 数値上限の記載なし。複数組織のデータや、非公開と組織のデータの混在は "it may not work correctly in Copilot in the cloud"。"Viewers can only see sources that they have access to." — 同上
- 追加方法: "You can add files, folders, and entire GitHub repositories." アップロードは "This includes images, text files, rich documents, and spreadsheets."（PDF・docx 等の個別の形式、サイズ上限の記載なし）。 — [Creating GitHub Copilot Spaces](https://docs.github.com/en/copilot/how-tos/provide-context/use-copilot-spaces/create-copilot-spaces)（日付なし）
- 検索の仕組み（埋め込み等）: 公式ページに記載なし。"The space's context will inform Copilot's responses."（内部の取得方式は不明）。 — [Using Copilot Spaces](https://docs.github.com/en/copilot/how-tos/provide-context/use-copilot-spaces/use-copilot-spaces)
- VS Code / CLI での利用: "Note that Spaces can only be used in agent mode in your IDE, since spaces are accessed via the GitHub MCP server." "The Spaces toolset is not included in the default configuration"（`X-MCP-Toolsets` ヘッダーで有効化）。"repository context and uploaded files are not supported" in the IDE。 — 同上
- クラウドエージェント: 2026-03-17 "Copilot coding agent works faster with semantic code search"。意味検索ツールで、完全一致ではなく意味でコードを探す。設定不要で、必要なときに自動で使う。GitHub の測定でタスク時間は約2%短縮（品質は変化なし）。要約からの記述で、逐語は "based on meaning rather than relying on exact text matches" のみ確認。 — [changelog（2026-03-17）](https://blog.github.com/changelog/2026-03-17-copilot-coding-agent-works-faster-with-semantic-code-search/)（6か月超。現行 Docs での継続確認は未了）

### Inferences
- Spaces を IDE から使うと、Space のリポジトリ参照とアップロードファイルは使えない。文書の取り込みには向かない。Space の中のテキスト・GitHub 上のファイルが中心になる。
- 旧 knowledge bases の話は、廃止済みと書けば足りる（紹介しない）。

### Gaps
- Spaces の取得方式（埋め込みかどうか）、サイズ・件数の上限、Business / Enterprise での有効化ポリシー（現行）: 公式ページに記載なし。
- Spaces が「公開プレビュー」か GA か: 今回確認したページに表示なし。
- クラウドエージェントの現行ドキュメントでのコンテキスト探索の説明: 未取得。

## MCP（GitHub MCP server、Azure AI Search / Foundry IQ、ベクター DB）

### Takeaway
CLI と VS Code のどちらも MCP サーバーを追加でき、文書検索を外部サービスに任せられる。GitHub MCP server は CLI に組み込み済み。Azure AI Search の knowledge base（Foundry IQ）は、リモート MCP サーバーとして公開され、MCP サーバー側は 2026-06 に GA と書かれている（Microsoft の記事）。

### Cited Findings
- CLI: "In interactive mode, enter `/mcp add`." 設定は `~/.copilot/mcp-config.json`。"The GitHub MCP server is built into Copilot CLI and is already available without any additional configuration." 日付なし。 — [Adding MCP servers for Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)
- VS Code: Customizations エディター（Chat: Open Customizations > MCP Servers）で追加。"Workspace-root `.mcp.json`, when offered in the guided flow."。"Availability also depends on organization policy."（12/9/2026） — [MCP servers（VS Code Docs）](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)。Work IQ の公式ページは VS Code の `vscode:mcp/install` リンクを案内。
- Foundry IQ: Azure AI Search 上の knowledge base を MCP で接続（エンドポイントは `{search_service_endpoint}/knowledgebases/{knowledge_base_name}/mcp`、ツールは `knowledge_base_retrieve`）。Foundry Agent Service 向けの手順の要約。 — [Connect Foundry IQ（Microsoft Learn）](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect)（本文は未取得。検索結果の要約）。2026-06-02 の記事が knowledge bases の GA と、"any MCP-compatible host" 向けの Foundry IQ MCP server に言及（[devblogs 2026-06-02](https://devblogs.microsoft.com/foundry/?p=2502)、要約のみ）。
- 公式の範囲: GitHub MCP server と Work IQ（Microsoft）は公式。Foundry IQ は Microsoft の公式 MCP だが、VS Code / CLI からの接続手順の公式ページは未確認。ベクター DB 系 MCP サーバー（Qdrant、Pinecone 等）は未調査。

### Inferences
- Copilot の取得は「エージェントのツール呼び出し」が基本で、MCP は文書検索サーバーをツールとして差し込む手段。社内文書の RAG は、MCP 経由の外部検索サービス（例: Azure AI Search）で実現できる、という整理ができる。

### Gaps
- Azure AI Search MCP の一次情報（Learn 本文）の逐語確認、Microsoft Learn MCP の確認、ベクター DB MCP の公式性は未確認。

## Microsoft 365 / SharePoint / OneDrive の文書

### Takeaway
Work IQ（CLI と MCP サーバー）が、Microsoft の公式の手段で、Copilot CLI と VS Code から Microsoft 365 のデータ（文書、メール、会議など）にアクセスできる。ただし管理者の同意と課金設定が前提。

### Cited Findings
- "Microsoft Work IQ is a command-line interface (CLI) and Model Context Protocol (MCP) server that connects AI assistants to your Microsoft 365 Copilot data." "MCP server mode: Integrate with AI assistants like GitHub Copilot in VS Code or in the CLI". 更新日 2026-11-16。 — [Microsoft Work IQ CLI（Microsoft Learn）](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/cli)
- 一般提供: "After the General Availability of Work IQ on June 16, 2026, all customers using preview versions of Work IQ CLI must upgrade to a supported GA version." 同上
- 前提: Node.js、"A usage-based billing plan set up in Copilot Studio with an Azure subscription and resource group assigned"、課金プランへのユーザー割り当て、"Administrative consent for the Work IQ application in your Microsoft Entra tenant"。 同上
- 権限: "Work IQ can only access data you already have permission to view." "Work IQ doesn't store your Microsoft 365 data. It retrieves information on-demand when you make queries." 同上
- CLI への導入: `/plugin marketplace add github/copilot-plugins`、`/plugin install workiq@copilot-plugins`。MCP 設定は `npx -y @microsoft/workiq mcp`。 同上
- SharePoint の仕様書を要約して実装に使うシナリオが記載（Scenario 2）。Word・Excel・PDF の読み取り可否を個別の形式で述べた記述は、このページにない。 同上

### Inferences
- SharePoint の文書の利用は、「Microsoft 365 Copilot の課金・同意の整備」が条件。移行前の SVN 環境の部門では、導入のハードルが高い可能性がある。

### Gaps
- SharePoint MCP エンドポイントのプレビュー状況（検索結果の要約のみ、2026-11-06 の devblog）。Copilot connectors の説明は未調査。

## 比較: Claude Code の取得方式

### Takeaway
Claude Code の公式ドキュメントは、検索をツール（"Find files by pattern, search content with regex"）として説明し、インデックスや埋め込みには触れていない。

### Cited Findings
- "Search | Find files by pattern, search content with regex, explore codebases"。コンテキスト取得の手順は "Search for the relevant source files／Read those files to understand the code"。日付なし。 — [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- MCP: "MCP tool definitions are deferred by default and loaded on demand via tool search"（同上）。

### Gaps
- 「インデックスを使わない」と明言する一次情報は、今回のページにない（記載がないだけ）。

## 矛盾・注意点
- 第三者記事は、knowledge bases の廃止を 2025-09-12 としたが、GitHub の公式 changelog は 2025-11-01 に延期したと記載（公式を採用）。
- WebFetch の要約では、公式ページの日付が取れないものが多い（「日付なし」と記録）。
- 本調査では次を原文で確認できていない: CLI の grep・glob の現行ドキュメント、Spaces の取得方式、PDF・docx・xlsx の VS Code での扱い。資料へ書く前に、これらは再確認すること。
