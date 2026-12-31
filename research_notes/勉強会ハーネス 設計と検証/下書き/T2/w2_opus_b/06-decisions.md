# 6 場面ごとの判断

<div class="key-message" markdown>

迷ったら、「次の作業に、**今までの会話が要るか**」を考えます。

</div>

この章は、作業中に見返すための早見表です。1〜5章の内容をもとに、この資料としての目安をまとめました。

## セッションの判断

```mermaid
flowchart TD
    Q1{今までの会話が<br>次の作業に要る？}
    Q2{行き詰まっている？<br>何度も圧縮した？}
    Q3{コンテキストが<br>埋まってきた？}
    A1[切り替える]
    A2[要点をファイルに書いて<br>切り替える]
    A3[圧縮する]
    A4[続ける]
    Q1 -->|要らない| A1
    Q1 -->|要る| Q2
    Q2 -->|はい| A2
    Q2 -->|いいえ| Q3
    Q3 -->|はい| A3
    Q3 -->|いいえ| A4
```

| 場面 | 判断 | 理由 |
| --- | --- | --- |
| 別の機能の設計を始める | 切り替える | 前の機能の履歴は要らない |
| 同じ機能のテストを書く | 続ける | 実装の内容と、決めたことが役に立つ |
| 使用量が70%を超えた | 作業の区切りで圧縮する | 自動の圧縮を待たずに、残すことを選べる |
| 2回直させても直らない | 要点を書いて切り替える | 失敗した履歴が、次の回答に影響する |
| 何度も圧縮した | 要点を書いて切り替える | 大事な情報が、要約で落ちているかもしれない |
| 長いログから原因を探す | サブエージェントに任せる | ログでメインの会話を埋めない |

操作は、[4章](04-context-management.md)にあります。「70%」は、Copilot CLI の自動の圧縮（約80%）より前に動くための、この資料の目安です。

## モデルの判断

| 作業 | 例 | Claude | GPT |
| --- | --- | --- | --- |
| 簡単で、量が多い | ログの分類、決まった形への書き換え | Haiku | Luna |
| 範囲が決まっている | 原因がわかっているバグの修正、単体テストの追加 | Sonnet | Terra |
| 範囲が広い | 複数のファイルにまたがる実装、原因がわからない不具合の調査 | Opus | Sol |
| とても難しい | Opus や Sol で effort を上げても、解決しない問題 | Fable | Astra |

作業の難しさがわからないときは、GPT-6.1 Terra から始めます（GitHub の案内）。足りなければ、effort、段階の順に上げます。単価は、[2章](02-models.md)にあります。

!!! tip "モデルを上げる前に、確かめること"

    - 必要なファイルや仕様が、LLM に渡っていない
    - 関係のない履歴で、コンテキストが埋まっている

    どちらかに当てはまるなら、モデルを替えるより、情報を渡すか、セッションを切り替えるほうが先です。

## 今日からの一歩

<div class="fig fig-flow" markdown>

1. **見る**：今のセッションの使用量を見る。Copilot CLI なら `/context`、VS Code なら入力欄の表示
2. **切り替える**：次に別の作業を始めるとき、`/clear` と入力する
3. **選ぶ**：今使っているモデルの名前と単価を確かめ、簡単な作業で1つ軽いモデルを試す

</div>

## もっと知りたいとき

まず読むなら、日本語で読める次の2つです。

- GitHub Docs「[GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)」：圧縮、使用量の見方、続けるか切り替えるか
- GitHub Docs「[GitHub Copilot でサポートされている AI モデル](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)」：今選べるモデルの一覧

英語でもよければ、次の2つも役に立ちます。

- VS Code Docs「[Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)」：VS Code でのセッションと圧縮の操作
- VS Code Docs「[Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)」：ハーネスの説明
