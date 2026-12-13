# 3. Copilot への接続

GitHub Copilot には、VS Code と Copilot CLI のどちらでも、起動コマンドか URL を設定して MCP サーバーを接続する。

## 3.1 VS Code

VS Code では、コマンドパレットから **MCP: Add Server** を実行し、案内に従って追加する[^1]。ローカルのサーバーは **Command (stdio)** を選び、起動コマンドを入力する。fetch サーバーの起動コマンドは `uvx mcp-server-fetch` である[^2]。

```mermaid
graph LR
    A["MCP: Add Server"] --> B{"サーバーの場所"}
    B -- ローカル --> C["Command (stdio)<br>起動コマンドを入力"]
    B -- リモート --> D["HTTP<br>URL を入力"]
    C --> E["サーバー ID を入力"]
    D --> E
```

手動で設定するときは、ワークスペースのルートに `.mcp.json` を置く[^3]。

```json title=".mcp.json"
{
  "mcpServers": {
    "fetch": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mcp-server-fetch"]
    }
  }
}
```

<div class="supplement" markdown>

Copilot Business と Copilot Enterprise では、組織の MCP ポリシーが既定で無効である。管理者が有効にしないと使えない[^2]。

</div>

## 3.2 Copilot CLI

Copilot CLI では、対話モードで `/mcp add` を実行し、名前、種類、コマンドか URL を入力する[^4]。

## 3.3 設定ファイル

設定の保存先は、VS Code のワークスペースの `.mcp.json` と、Copilot CLI の `~/.copilot/mcp-config.json` である[^3][^4]。

```mermaid
graph LR
    P["プロジェクトの .mcp.json"] --> V[VS Code]
    U["~/.copilot/mcp-config.json"] --> L[Copilot CLI]
```

<div class="key-message" markdown>

MCP サーバーの接続は、**起動コマンドか URL を1つ設定するだけ**であり、以降は AI が必要なときにツールを呼び出す。

</div>

[^1]: [MCP サーバーの追加と使用（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
[^2]: [モデル コンテキスト プロトコル (MCP) サーバーを使用した GitHub Copilot チャットの拡張（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/extend-copilot-chat-with-mcp)
[^3]: [MCP configuration reference（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
[^4]: [GitHub Copilot CLI 用の MCP サーバーを追加する（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)
