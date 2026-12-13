# 3. Copilot への接続

GitHub Copilot には、VS Code と Copilot CLI のどちらでも、起動コマンドか URL を設定して MCP サーバーを接続する。

## 3.1 VS Code

VS Code では、コマンドパレットで **MCP: Add Server** を実行し、サーバーの種類を選んで、起動コマンドか URL を入力する[^1]。fetch サーバーは、**Command (stdio)** を選び、起動コマンドに `uvx mcp-server-fetch` を入力する[^2]。

![VS Code で MCP: Add Server を実行した画面。追加するサーバーの種類として、Command (stdio)、HTTP (HTTP or Server-Sent Events) などが表示されている](img/vscode-add-server.png){ width="620" }

<div class="supplement" markdown>

Copilot Business と Copilot Enterprise では、「Copilot の MCP サーバー」のポリシーが既定で無効である。管理者が有効にするまで、MCP は使えない[^3]。

</div>

## 3.2 Copilot CLI

Copilot CLI では、対話モードで `/mcp add` を実行し、フォームにサーバーの名前、種類、起動コマンドを入力する[^4]。

![Copilot CLI で /mcp add を実行した画面。Add MCP Server のフォームの Name に fetch、Type に STDIO、Command に uvx mcp-server-fetch を入力している](img/cli-mcp-add.png){ width="700" }

## 3.3 設定ファイル

MCP サーバーの設定は、JSON のファイルにも書ける。プロジェクトのルートの `.mcp.json` と、ホームディレクトリの `~/.copilot/mcp-config.json` は、VS Code[^5] と Copilot CLI[^4] の両方が読み込む。

```mermaid
graph LR
    V[VS Code] --- P["プロジェクトの<br>.mcp.json"]
    V --- U["ホームディレクトリの<br>~/.copilot/mcp-config.json"]
    P --- L[Copilot CLI]
    U --- L
```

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

`.vscode/mcp.json` は以前の形式で[^5]、Copilot CLI は読み込まない[^4]。新しく作成しない。

</div>

<div class="key-message" markdown>

MCP サーバーは、**起動コマンドか URL を設定するだけ**で接続できる。設定ファイルは、VS Code と Copilot CLI で共有できる。

</div>

[^1]: [Add and use MCP servers in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
[^2]: [Fetch MCP Server（modelcontextprotocol/servers）](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch)
[^3]: [モデル コンテキスト プロトコル (MCP) サーバーを使用した GitHub Copilot チャットの拡張（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/extend-copilot-chat-with-mcp)
[^4]: [GitHub Copilot CLI 用の MCP サーバーを追加する（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)
[^5]: [MCP configuration reference（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
