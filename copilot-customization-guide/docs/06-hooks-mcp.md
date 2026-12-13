# 6. フックと MCP

必ず実行したい処理はフックに、外部のツールとの接続は MCP の設定に書く。どちらも、JSON で書く。

## 6.1 フック

カスタム指示やスキルに書いた内容を、Copilot が必ず守るとは限らない[^1]。フックは、ツールの実行の前後などのイベントで、指定したコマンドを実行する[^2][^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/hook-flow-narrow.png 2x">
  <img src="img/hook-flow.png" alt="フックが実行されるタイミング。Copilot がツールを実行する前に、preToolUse のフックが実行される。例は、危険なコマンドの拒否。Copilot がツールを実行した後に、postToolUse のフックが実行される。例は、フォーマッタの実行">
</picture>

```json title=".github/hooks/format.json"
{
  "version": 1,
  "hooks": {
    "postToolUse": [
      {
        "type": "command",
        "command": "make format",
        "timeoutSec": 30
      }
    ]
  }
}
```

## 6.2 MCP

MCP は、AI を外部のツールやデータに接続するための共通の規格である[^4]。接続先の MCP サーバーを、`.mcp.json` に書く[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/mcp-connection-narrow.png 2x">
  <img src="img/mcp-connection.png" alt="MCP による接続。Copilot は、.mcp.json に書いた MCP サーバー issue-tracker を介して、外部のツールであるチケット管理システムに接続する">
</picture>

```json title=".mcp.json"
{
  "mcpServers": {
    "issue-tracker": {
      "type": "http",
      "url": "https://issues.example.com/mcp"
    }
  }
}
```

MCP の設定は、ツールを使えるようにするだけなので、ツールの使い方はスキルに書く[^6]。

<div class="key-message" markdown>

カスタム指示、スキル、カスタムエージェントは、どれも Copilot への指示である。**指示だけではできないこと**を、フックと MCP の設定で補う。

</div>

[^1]: [Understand agent customization（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/customization)
[^2]: [GitHub Copilot 用のフック（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/hooks)
[^3]: [GitHub Copilotフックリファレンス（GitHub Docs）](https://docs.github.com/ja/copilot/reference/hooks-reference)
[^4]: [モデル コンテキスト プロトコル (MCP)（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/mcp)
[^5]: [MCP configuration reference（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
[^6]: [Copilotカスタマイズ機能の比較（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/comparing-customizations)
