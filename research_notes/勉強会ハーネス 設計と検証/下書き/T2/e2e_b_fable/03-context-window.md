# 3. コンテキストウィンドウ

この章を読むと、会話が長くなるとなぜ答えが悪くなるのかと、いまの使用量の見方がわかる。

## 3.1 LLM が1回に読める量には、上限がある

LLM が1回の処理で扱える文章の範囲を、**コンテキストウィンドウ**と呼ぶ。大きさは、トークンの数で決まっている。LLM は、この範囲に入っている文章だけを読んで、続きを書く。

2章で見た OpenAI と Anthropic の8つのモデルは、どの段階も、上限が約100万トークンである[^size]。単価の高い段階を選んでも、読める量は増えない。

Copilot には、コンテキストウィンドウを、通常の大きさにするか、100万トークンの大きさにするかを選べるモデルがある。GitHub は、ふだんは通常の大きさを使うように勧めている[^copilot-size]。

## 3.2 指示、会話、ファイル、ツールの結果が、すべて入る

コンテキストウィンドウに入るのは、自分が書いた依頼だけではない。

何が入るのかを、次の例で見る。この例は、5章まで続けて使う。UART ドライバーの見本のリポジトリ `uart-driver` に、受信したデータがときどき欠ける不具合がある。その調査と修正を、Copilot に頼む。

<div class="fig fig-nest" markdown data-title="不具合を調べているときの、コンテキストウィンドウの中身">

- **コンテキストウィンドウ**：上限がある
    - **指示**：Copilot が初めから入れる指示と、使えるツール（LLM が作業に使う機能）の説明
    - **会話**：「受信したデータがときどき欠ける。原因を調べて」という依頼と、これまでの答え
    - **ファイル**：受信割り込みの処理や、受信バッファのソースコード
    - **ツールの結果**：ビルドの出力、テストのログ、検索の結果

</div>

ここでの**ツール**は、ファイルを読む、コマンドを実行するなど、LLM が作業に使う機能のことである。ツールの結果は、自分では入力していないので見落としやすい。長いログを1つ読ませると、そのログの文章も、コンテキストウィンドウに入る。

## 3.3 会話が続くと、中身は増え続ける

LLM は、前のやり取りを覚えていない。会話が続いて見えるのは、Copilot が、これまでの会話の全体を、毎回 LLM に渡し直しているからである[^stateless]。

そのため、やり取りのたびに、渡す文章が増える。`uart-driver` の調査が長引くと、次のように空きが減っていく。

<div class="fig fig-band" markdown data-title="調査が長引くと、空きが減る（増え方を示す例で、測った値ではない）">

- **調査の始め**
    - 指示：15
    - 会話：5
    - **ファイルとツールの結果**：10
    - 空き：70
- **原因を探す途中**
    - 指示：15
    - 会話：15
    - **ファイルとツールの結果**：35
    - 空き：35
- **長引いたとき**
    - 指示：15
    - 会話：25
    - **ファイルとツールの結果**：50
    - 空き：10

</div>

渡す文章が増えると、入力のトークンも増える。長い会話では、短い質問を1つ足すだけでも、それまでの全部が入力になる。

## 3.4 いっぱいになる前から、答えは悪くなる

会話が長くなると答えが悪くなる理由は、2つある。

<div class="fig fig-map" markdown>

| 起こること | 答えへの影響 |
| --- | --- |
| 渡す文章が増える | 必要な情報を見つけて正しく使う力が、落ちていく |
| 上限に近づく | 古い会話が要約に置き換えられ、細かい内容が抜ける |

</div>

1つ目は、上限に届く前から起こる。Anthropic は、トークンが増えるにつれて正確さが落ちる現象を、**context rot**（コンテキストの腐敗）と呼んで説明している[^rot]。コンテキストとは、コンテキストウィンドウに入っている文章のことである。

`uart-driver` の調査で、初めに「受信バッファの大きさは変えない」と決めたとする。その後、通信速度の設定を疑ってログをいくつも読ませたが、設定は原因ではなかった。このとき読ませたログはコンテキストウィンドウに残り、初めの決定はその中に埋もれる。その結果、LLM がバッファを大きくする修正を提案することがある。

2つ目では、決めたこと自体が要約から抜けることがある。このしくみは、4章で説明する。

つまり、読める量が大きいモデルを選んでも、何でも入れてよいことにはならない。いまの作業に要るものだけが入っている状態が、いちばんよい。

## 3.5 この章のあとですること

いつもの Copilot のセッション（ひと続きの会話）で、コンテキストの使用量を表示する。

| 使うもの | 操作 |
| --- | --- |
| Copilot CLI | `/context` と入力する |
| VS Code | チャットの入力欄の近くにある、小さな円にマウスを重ねる |

使っている量と、空きの量を見る[^show]。作業の始めと、長く続けた後の2回見ると、どれだけ増えるかがわかる。

[^size]: 正確には、OpenAI の4モデルが1,050,000トークン、Anthropic の4モデルが100万トークンである。[OpenAI「Models」（モデルの一覧、英語）](https://developers.openai.com/api/docs/models)、[Anthropic「Models overview」（モデルの概要、英語）](https://platform.claude.com/docs/en/models/overview)、2026年12月31日取得。
[^copilot-size]: [GitHub Docs「GitHub Copilot でサポートされている AI モデル」](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)。
[^stateless]: [Anthropic「Using the Messages API」（Messages API の使い方、英語）](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)、[OpenAI「Conversation state」（会話の状態、英語）](https://developers.openai.com/api/docs/guides/conversation-state)。
[^rot]: [Anthropic「Context windows」（コンテキストウィンドウ、英語）](https://platform.claude.com/docs/en/build-with-claude/context-windows)。日本語の解説には、[@IT「コンテキストの腐敗（Context Rot）とは？」](https://atmarkit.itmedia.co.jp/ait/articles/2512/04/news016.html)がある。
[^show]: [GitHub Docs「GitHub Copilot のコンテキストの管理」](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management)、[VS Code Docs「Manage agent sessions in VS Code」（VS Code でエージェントのセッションを管理する、英語）](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)。
