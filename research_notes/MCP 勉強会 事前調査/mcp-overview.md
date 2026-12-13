# MCP の概要と仕組み（調査日 2026-12-13、自分で調査。調査エージェントは使えなかった）

## MCP とは
- URL: https://modelcontextprotocol.io/docs/getting-started/intro
- 題名: What is the Model Context Protocol (MCP)?
- 公表日: ページに記載なし（仕様の版は 2026-07-28）
- 原文: "MCP (Model Context Protocol) is an open-source standard for connecting AI applications to external systems." / "Think of MCP like a USB-C port for AI applications."
- 反証・限界: 特になし。ページは Claude、ChatGPT、VS Code など複数のクライアントの対応を挙げている

## アーキテクチャ
- URL: https://modelcontextprotocol.io/specification/latest/architecture
- 題名: Architecture（仕様 2026-07-28）
- 原文: "The Model Context Protocol (MCP) follows a client-host-server architecture where each host can run multiple client instances." / "Each client is created by the host and communicates with exactly one server" / "Expose resources, tools and prompts via MCP primitives" / "Servers can be local processes or remote services"
- 原文: "Servers should not be able to read the whole conversation, nor 'see into' other servers"
- 注意: 2026-07-28 版は「ステートレス」で、initialize の握手を廃止。古い解説（握手、セッション）は版が違う

## ツール
- URL: https://modelcontextprotocol.io/specification/latest/server/tools
- 原文: "Tools in MCP are designed to be model-controlled" / tools/list で一覧、tools/call で実行 / "there SHOULD always be a human in the loop with the ability to deny tool invocations."
- inputSchema は JSON Schema。例: get_weather

## トランスポート
- URL: https://modelcontextprotocol.io/specification/latest/basic/transports
- 原文: "stdio: newline-delimited messages over the standard streams of a client-launched subprocess." / "Streamable HTTP: each message is an HTTP POST to a single MCP endpoint"
- JSON-RPC でメッセージを符号化する

# Copilot への接続

## VS Code
- URL: https://code.visualstudio.com/docs/copilot/customization/mcp-servers
- 原文: "run MCP: Add Server from the Command Palette to start the guided flow." / "choose Command (stdio) instead of HTTP and enter the publisher's launch command." 例 `npx -y @playwright/mcp@latest`（Node.js 18 以上）/ "Local MCP servers can run code on your machine, and tools can access services using your permissions." / "Don't enter passwords or API keys in these forms."
- URL: https://code.visualstudio.com/docs/agents/reference/mcp-configuration
- ワークスペースは `.mcp.json`（Copilot ハーネス、トップは mcpServers）。エディタ管理の `.vscode/mcp.json`（servers）は Local ハーネスで、2027年2月に削除予定。stdio は type, command, args, env。http は type, url, headers
- 注意: 2つの形式が併存。資料は `.mcp.json` に統一

## GitHub Docs（日本語）
- URL: https://docs.github.com/ja/copilot/how-tos/provide-context/use-mcp/extend-copilot-chat-with-mcp
- 題名: モデル コンテキスト プロトコル (MCP) サーバーを使用した GitHub Copilot チャットの拡張
- 原文: 組織や企業の MCP ポリシーは既定で無効。Copilot Business / Enterprise は管理者が有効化が必要。例 `{"servers": {"fetch": {"command": "uvx", "args": ["mcp-server-fetch"]}}}`
- 反証: この GitHub Docs の記述は `.vscode/mcp.json`（servers）で、VS Code Docs の新しい記述と形式が異なる

## Copilot CLI
- URL: https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers
- 題名: GitHub Copilot CLI 用の MCP サーバーを追加する
- 原文: 対話モードで `/mcp add`。`copilot mcp add` サブコマンドもある。ユーザー設定は `~/.copilot/mcp-config.json`。GitHub MCP サーバーは組み込み。例の stdio 相当の type は "local"
- 注意: VS Code 参照の portable 形式は type "stdio"。CLI の例は "local"。type の書き方は未確認
