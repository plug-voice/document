# 2. 仕組み

クライアントは、サーバーからツールの一覧を取得し、AI が選んだツールを呼び出す[^1]。

## 2.1 ツールの呼び出し

クライアントは、`tools/list` でツールの名前と入力の形式を取得する。AI がツールを選ぶと、`tools/call` で名前と引数を送り、結果を受け取る[^1]。

```mermaid
sequenceDiagram
    participant AI as AI（モデル）
    participant C as クライアント
    participant S as fetch サーバー
    C->>S: tools/list
    S-->>C: fetch ツールの名前と入力の形式
    AI->>C: fetch を選択（URL を指定）
    C->>S: tools/call
    S-->>C: ページの内容
    C->>AI: 結果を渡す
```

## 2.2 接続の方式

メッセージは JSON-RPC で表す。メッセージを運ぶ方式は2つある[^2]。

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

仕様は、ツールの呼び出しを拒否できる人を常に置くよう求めている[^1]。ローカルのサーバーは、自分の PC でコードを実行し、自分の権限でサービスにアクセスする[^3]。

<div class="supplement" markdown>

VS Code の公式ドキュメントは、サーバーの信頼の確認や、ツールの承認の要求を、内容を理解したうえで承認するよう述べている[^3]。

</div>

<div class="key-message" markdown>

AI は、クライアントを介してツールを呼び出す。**ツールを使えるようにするには、サーバーの起動コマンドか URL を、クライアントに設定する。**

</div>

[^1]: [Tools（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
[^2]: [Transports（Model Context Protocol 仕様 2026-07-28）](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
[^3]: [MCP サーバーの追加と使用（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
