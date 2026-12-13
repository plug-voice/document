# 1. MCP とは

MCP（Model Context Protocol）は、AI アプリケーションを外部のシステムにつなぐ、オープンソースの共通規格である[^1]。

## 1.1 共通規格

MCP は、AI アプリケーションと外部システムの接続の方法を共通にする。公式ドキュメントは、MCP を AI アプリケーション向けの USB-C ポートにたとえている[^1]。

## 1.2 3つの役割

ホストは GitHub Copilot のような AI アプリケーションで、クライアントを作成して管理する。クライアントは1つのサーバーとだけ通信する。サーバーは、ローカルのプロセスでも、リモートのサービスでもよい[^2]。

```mermaid
graph LR
    H["ホスト<br>VS Code の Copilot"]
    H --> C1[クライアント A]
    H --> C2[クライアント B]
    C1 --> S1["サーバー A<br>ローカルのプロセス"]
    C2 --> S2["サーバー B<br>リモートのサービス"]
```

## 1.3 ツール

サーバーは、ツール、リソース、プロンプトを公開できる[^2]。この資料では、最もよく使うツールを扱う。ツールは、名前、説明、入力の形式を持つ関数であり、AI がツールを選んで呼び出す[^3]。

```mermaid
graph LR
    T["fetch ツール"] --> N["名前: fetch"]
    T --> D["説明: URL のページを取得する"]
    T --> I["入力の形式: url（文字列）"]
```


<div class="supplement" markdown>

本書の例では、Web ページを取得する fetch サーバーを使う。データシートの Web ページを AI に読ませる場面を想定している。

</div>

<div class="key-message" markdown>

MCP は、AI アプリケーションが外部システムのツールを呼び出すための共通規格である。

</div>

[^1]: [What is the Model Context Protocol (MCP)?（Model Context Protocol）](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro)
[^2]: [Architecture（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/architecture)
[^3]: [Tools（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
