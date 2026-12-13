# 2. 仕組み

AI は、クライアントを介してサーバーのツールを呼び出す。

## 2.1 ツールの呼び出し

クライアントは、`tools/list` でツールの一覧を取得する。AI がツールを選ぶと、`tools/call` で名前と引数を送り、結果を受け取る[^1]。

```mermaid
sequenceDiagram
    participant AI as AI
    participant C as クライアント
    participant S as fetch サーバー
    C->>S: tools/list
    S-->>C: fetch ツールの名前、説明、入力
    AI->>C: fetch を選択（URL を指定）
    C->>S: tools/call
    S-->>C: ページの内容
    C->>AI: ページの内容
```

## 2.2 接続の方式

仕様が定める接続の方式は、stdio と Streamable HTTP の2つである[^2]。

```mermaid
graph LR
    subgraph stdio
        A[クライアント] -- "標準入出力" --> B["サーバー<br>クライアントが起動した<br>ローカルのプロセス"]
    end
    subgraph Streamable HTTP
        C[クライアント] -- "HTTP POST" --> D["サーバー<br>URL で公開"]
    end
```

stdio は、クライアントがサーバーを起動するので、起動コマンドを設定する。Streamable HTTP は、サーバーの URL を設定する。

## 2.3 承認

ローカルのサーバーは PC の上でコードを実行でき、ツールは利用者の権限でサービスにアクセスできる[^3]。仕様は、ツールの呼び出しを拒否できる人を常に置くことを推奨している[^1]。VS Code は、サーバーの起動やツールの呼び出しの前に承認を求める[^3]。

<div class="key-message" markdown>

AI は、クライアントを介してツールを呼び出す。**ツールを使えるようにするには、サーバーの起動コマンドか URL を、クライアントに設定する。**

</div>

[^1]: [Tools（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
[^2]: [Transports の Overview（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
[^3]: [Add and use MCP servers in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
