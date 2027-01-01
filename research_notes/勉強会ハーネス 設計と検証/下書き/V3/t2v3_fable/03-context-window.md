# 3. コンテキストウィンドウ

コンテキストウィンドウは、LLM が1回の回答で参照できる文章の全体である。入力だけでなく、LLM の出力もこれに含まれる。

## 3.1 サイズの上限

コンテキストウィンドウのサイズには上限がある。上限は、2.1の表のモデルなら、会社ごとに共通である。

| 会社 | コンテキストウィンドウ | そのうち出力の上限 |
| --- | --- | --- |
| Anthropic | 100万トークン | 12.8万トークン |
| OpenAI | 105万トークン | 12.8万トークン |

<div class="supplement" markdown>

2027年1月1日に確認した値。

</div>

会話を続けると、履歴が増え、空きが減る。Copilot が読み取ったソースコードや、コマンドの出力も履歴に残る。

<div class="fig fig-band" markdown data-title="会話が続くと、空きが減る（割合は説明用の例）">

- **調査の開始時**
    - ツールの説明など：20
    - **履歴**：10
    - 空き：70
- **修正の完了時**
    - ツールの説明など：20
    - **履歴**：55
    - 空き：25

</div>

空きがあっても、不要な情報は少ないほうがよい。トークン数が増えると、回答の正確さが下がるからである。この現象を「context rot（コンテキストの腐敗）」と呼ぶ。

<div class="supplement" markdown>

出典：[Context windows（コンテキストウィンドウ、Anthropic、英語）](https://platform.claude.com/docs/en/build-with-claude/context-windows)

</div>

## 3.2 内訳の確認（`/context`）

Copilot CLI で `/context` を実行すると、コンテキストウィンドウの内訳を確認できる。1行目にモデル名と使用量、その下に次の項目ごとの使用量が表示される。

<div class="rows-focus" markdown>

| 表示 | 内容 |
| --- | --- |
| System Prompt（システムプロンプト） | Copilot に組み込まれた、LLM への指示 |
| Custom Instructions（カスタム指示） | 利用者が用意した指示（ある場合だけ） |
| System Tools（標準のツール） | Copilot に最初からあるツール（ファイルの読み取りなど）の説明 |
| MCP Tools（MCP のツール） | MCP サーバー（外部のツールを提供するプログラム）で追加したツールの説明 |
| **Messages（メッセージ）** | 会話の履歴 |
| **Free Space（空き）** | まだ使われていない範囲 |
| Buffer（予備） | LLM の回答用と余裕分として確保してある範囲 |

</div>

VS Code では、チャットの入力欄にある使用量の表示にマウスポインターを合わせると、内訳を確認できる。

## 3.3 マルチエージェント

マルチエージェントは、メインのエージェントが、別のコンテキストウィンドウを持つ「サブエージェント」に作業を任せる方法である。

<div class="fig fig-talk" markdown data-title="原因の調査をサブエージェントに任せる">

1. **メイン** → **サブエージェント**：受信処理の調査を任せる
2. **サブエージェント** → **メイン**：ソースコードとログを読み、調査の結果だけを返す

</div>

サブエージェントが読んだソースコードやログは、メインの履歴に残らない。ただし、サブエージェントも LLM にリクエストを送るので、合計のトークン数や費用が減るとは限らない。

## 3.4 圧縮（`/compact`）

圧縮は、会話の履歴を要約に置き換えて、空きを増やす操作である。

<div class="fig fig-compare plain" markdown>

| 圧縮の後も残る内容 | 失われることがある内容 |
| --- | --- |
| 会話の要点、開発者が出した指示、計画や ToDo リストの現在の内容 | メッセージの正確な文言、コマンドの出力の全文、会話の初めのほうで決めた細かいこと |

</div>

`/compact` と同じ行に、要約で重視する内容を書ける。

```text
/compact 受信データが欠落する原因と、修正の方針を中心にまとめる
```

Copilot CLI は、使用量が上限の約80%に達すると、自動で圧縮を始める。VS Code も、上限に近づくと自動で圧縮する。圧縮が完了すると元に戻せないので、レジスターの設定値など、正確に残す必要がある内容は、先にファイルに書き出しておく。

## 3.5 セッションの切り替え

セッションは、1つの履歴を使い続ける、ひと続きの会話である。同じ作業の間は続け、別の作業に移るときは切り替える。

| 状況 | 操作 | `uart-driver` での例 |
| --- | --- | --- |
| 同じ作業で、履歴が長くなった | 圧縮する | 調査が長引いたので、修正の前に圧縮する |
| 無関係な作業に移る | **切り替える** | 修正が終わり、別のドライバーの作業を始める |
| 圧縮を繰り返し、重要な内容が失われた | **切り替える** | 調査で分かった原因が、回答に反映されない |
| 作業の方向を誤った | **切り替える** | 誤った原因を前提に、修正を進めてしまった |

Copilot CLI でも VS Code でも、`/clear` で新しいセッションを開始する。新しいセッションに前の履歴は引き継がれないので、必要な内容は最初の指示に書く。

<div class="supplement" markdown>

出典：[Managing context for GitHub Copilot（コンテキストの管理）](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management)、[Manage agent sessions in VS Code（セッションの管理）](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)、[Use subagents in Visual Studio Code（サブエージェント）](https://code.visualstudio.com/docs/agents/run/subagents)（いずれも英語）

</div>

<div class="key-message" markdown>

マルチエージェント、圧縮、セッションの切り替えは、どれも**コンテキストウィンドウに必要な情報だけを残す**ための手段である。

</div>
