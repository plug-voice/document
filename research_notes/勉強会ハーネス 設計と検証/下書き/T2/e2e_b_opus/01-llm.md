# 1. LLM とは

この章を読むと、Copilot の中で何が答えているのかと、頼むたびに何が LLM に送られているのかがわかる。

## 1.1 LLM は、文章の続きを予測する

Copilot に質問すると、LLM（Large Language Model、大規模言語モデル）が答えを作る。LLM は、大量の文章で学習したプログラムで、渡された文章に続く言葉を予測する[^glossary]。Copilot のモデルの一覧に並ぶ GPT や Claude は、どれも LLM である。

たとえば、次の文章を渡すと、LLM は続きとしてふさわしい言葉をつないでいく。

<div class="fig fig-map" markdown data-title="渡された文章の続きを作る（例）">

| 渡す文章 | LLM が作る続き |
| --- | --- |
| 温度センサーの値が、起動直後だけ異常に高い。考えられる原因は、 | 最初の測定が終わる前に、値を読んでいることである |

</div>

質問に答えるのも、コードを書くのも、この予測の積み重ねである。

ここから、使うときの注意が1つ出てくる。LLM が作るのは「続きとして、もっともらしい文章」であり、正しいとは限らない。上の例の原因も、コードを読み、実機で確かめるまでは仮説である。

## 1.2 LLM は、会話を覚えていない

Copilot と話していると、相手が前の話を覚えているように見える。しかし、LLM は回答を返すと、その会話の内容を忘れる。GPT を作る OpenAI も、Claude を作る Anthropic も、LLM とのやり取りは、基本は1回ごとに独立していると説明している[^stateless]。

それでも会話が続くのは、Copilot が毎回、それまでの履歴の全体を送り直しているからである。

<div class="fig fig-talk" markdown data-title="2回目の依頼では、1回目のやり取りも一緒に送られる">

1. **人** → **Copilot**：起動直後だけ温度が高い。原因を調べて
2. **Copilot** → **LLM**：1回目の依頼を送る
3. **LLM** → **Copilot**：測定が終わる前に値を読んでいる
4. **人** → **Copilot**：では、直して
5. **Copilot** → **LLM**：1回目の依頼と回答に、「では、直して」を付けて送る

</div>

もし「では、直して」だけが送られたら、LLM には何を直すのかがわからない。履歴が一緒に届くので、「測定の完了を待つように直す」と判断できる。

## 1.3 送る量は、会話が進むほど増える

毎回、履歴の全体を送るので、短い依頼を1つ足すだけでも、送る量は前より多くなる。

<div class="fig fig-band" markdown data-title="1回に送る量（帯の長さはイメージ）">

- **1回目**
    - 新しい依頼：10
- **2回目**
    - **それまでの履歴**：25
    - 新しい依頼：10
- **3回目**
    - **それまでの履歴**：60
    - 新しい依頼：10

</div>

履歴に入るのは、人の発言と LLM の回答だけではない。Copilot が読んだファイルの中身や、実行したコマンドの出力も入る[^github-context]。Copilot がドライバのソースコードを読み、ビルドを実行してログが出れば、その中身も次から毎回送られる。

このことが、残りの章の土台になる。送る量は料金に響き（[2章](02-models.md)）、多すぎると回答の質が落ちる（[3章](03-context-window.md)）。

## 1.4 この章のあとにすること

次に Copilot に頼むときは、**LLM は、送られた文章に書かれていない事情を知らない**と考えて、依頼を書く。自分の頭の中にだけある条件を、文章にして渡す。

<div class="fig fig-compare" markdown data-title="温度センサーの不具合を頼むとき">

| 事情が伝わらない依頼 | 事情が伝わる依頼 |
| --- | --- |
| 温度がおかしいので直して | 温度センサーのドライバが、起動直後だけ異常に高い温度を返す。2回目からは正しい。初期化と最初の読み取りの順番を調べて |

</div>

[^glossary]: Anthropic「[Glossary](https://platform.claude.com/docs/en/about-claude/glossary)」（用語集、英語）の「LLM」と「Pretraining（事前学習）」
[^stateless]: OpenAI「[Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)」（会話の状態の管理、英語）、Anthropic「[Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)」（Messages API の使い方、英語）
[^github-context]: GitHub「[Managing context for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management)」（コンテキスト＝LLM が回答を作るときに参照する情報の管理、英語）
