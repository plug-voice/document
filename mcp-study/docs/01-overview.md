# 1. MCP とは

MCP（Model Context Protocol）は、AI アプリケーションを外部のシステムにつなぐ、オープンソースの共通規格である[^1]。

## 1.1 共通規格

MCP には多くの AI アプリケーションが対応しており、一度作成したサーバーを、どの AI アプリケーションにも接続できる[^1]。

```mermaid
graph LR
    A["VS Code の Copilot"] -- MCP --> S["MCP サーバー"]
    B["Copilot CLI"] -- MCP --> S
    C["ほかの AI アプリケーション"] -- MCP --> S
    S --> X["外部のシステム"]
```

<div class="supplement" markdown>

公式ドキュメントは、MCP を AI アプリケーション向けの USB-C ポートにたとえている[^1]。

</div>

## 1.2 3つの役割

ホストである AI アプリケーションは、サーバーごとにクライアントを作成し、クライアントを介してサーバーと通信する[^2]。

```mermaid
graph LR
    H["ホスト<br>VS Code の Copilot"]
    H --> C1[クライアント A]
    H --> C2[クライアント B]
    C1 --> S1["サーバー A<br>ローカルのプロセス"]
    C2 --> S2["サーバー B<br>リモートのサービス"]
```

## 1.3 ツール

サーバーは、AI が呼び出せる機能をツールとして公開する。AI は、依頼の内容に応じてツールを選んで呼び出す[^3]。fetch サーバーを接続すると、AI は `fetch` ツールでデータシートの Web ページを取得できる[^4]。

| 項目 | fetch ツール |
| --- | --- |
| 名前 | `fetch` |
| 説明 | URL のページを取得し、内容を Markdown で返す |
| 入力 | `url` |

<div class="key-message" markdown>

MCP は、AI アプリケーションが**外部のシステムのツールを呼び出す**ための共通規格である。

</div>

[^1]: [What is the Model Context Protocol (MCP)?（Model Context Protocol）](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)
[^2]: [Architecture（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/architecture)
[^3]: [Tools（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
[^4]: [Fetch MCP Server（modelcontextprotocol/servers）](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch)
