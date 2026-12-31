# 6. まとめと最初の一歩

この章を読むと、ここまでの要点と、明日からの Copilot の使い方がわかる。

## 6.1 LLM は、渡された文章だけを読んで、続きを書く

<div class="key-message" markdown>

結果を変えるのは、**モデルの選び方**と、**コンテキストの使い方**である。

</div>

LLM は、コンテキストウィンドウに入っている文章だけを読む。人が操作しているのはハーネスであり、ハーネスがその中身を組み立てている。だから、人が変えられるのは、どのモデルに読ませるかと、何を読ませるかの2つである。

| 疑問 | 答え |
| --- | --- |
| [AI は、なぜ正しそうな誤りを書くのか](01-llm.md) | 渡された文章と学習した知識だけで、もっともらしい続きを書くから |
| [どのモデルを選べばよいのか](02-models.md) | 4段階の用途を見て、作業の難しさに合わせる。迷ったら2段目 |
| [会話が長いと、なぜ答えが悪くなるのか](03-context-window.md) | 読める量に上限があり、渡す文章が増えるほど正確さが落ちるから |
| [上限に、どう対処するのか](04-context-operations.md) | コンパクト、セッションの切り替え、マルチエージェントを使い分ける |
| [コンテキストウィンドウの中身は、だれが決めているのか](05-harness.md) | Copilot などのハーネスが、依頼にほかの文章を足して組み立てている |

## 6.2 明日からの使い方は、4つの手順である

`uart-driver` の不具合の修正を頼むなら、次のように進める。

<div class="fig fig-flow vertical" markdown>

1. **モデルを選ぶ**：原因がわからない不具合なので、2段目の Sol か Opus を選ぶ
2. **資料と一緒に頼む**：受信処理のファイルと、不具合が出たときのログを示す
3. **使用量を見る**：調査が長引いたら確かめ、修正に入る前にコンパクトを行う
4. **セッションを切り替える**：不具合を直して送信の機能に移るときに、新しく始める

</div>

## 6.3 詳しく知りたいときは、公式の説明を読む

| 知りたいこと | 読むもの |
| --- | --- |
| コンテキストの管理 | [GitHub Docs「GitHub Copilot のコンテキストの管理」](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management) |
| Copilot CLI の上手な使い方 | [GitHub Docs「GitHub Copilot CLI のベスト プラクティス」](https://docs.github.com/ja/copilot/how-tos/copilot-cli/cli-best-practices) |
| Copilot で選べるモデル | [GitHub Docs「GitHub Copilot でサポートされている AI モデル」](https://docs.github.com/ja/copilot/reference/ai-models/supported-models) |
| Copilot の料金 | [GitHub Docs「GitHub Copilot のモデルと価格設定」](https://docs.github.com/ja/copilot/reference/copilot-billing/models-and-pricing) |
| ハーネスのしくみ | [OpenAI「Codex エージェントループの展開」](https://openai.com/ja-JP/index/unrolling-the-codex-agent-loop/) |

## 6.4 最初の一歩は、使用量を見ることである

1. いつもの Copilot のセッションで、コンテキストの使用量を表示する。Copilot CLI では `/context` と入力し、VS Code では入力欄の近くの小さな円にマウスを重ねる
2. 次に話題が変わったら、新しいセッションを始める。Copilot CLI では `/new`、VS Code のチャットでは `/clear` と入力する
