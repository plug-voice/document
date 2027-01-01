# 1. LLM とは

この章を読むと、LLM が何をするモデルなのかと、Copilot が前の会話を覚えているように答える理由がわかる。

## 1.1 LLM とトークン

LLM（大規模言語モデル）は、大量の文章で学習し、送られた文章の続きを予測するモデルである。Copilot の回答やコードは、この LLM が作っている。

LLM が文章を扱う単位を「トークン」と呼ぶ。トークンは、1つの単語のこともあれば、単語の一部や1文字のこともある。LLM は、次に続くトークンを予測してつなげることを繰り返し、文章やコードを作る。

<div class="fig fig-flow" markdown data-title="LLM が、コードの続きを作る流れ">

1. **文章を受け取る**：`if (rx_head >=`
2. **続きを予測する**：`RX_BUF_SIZE`
3. **つなげて、また予測する**：`RX_BUF_SIZE` の次は `)`

</div>

<div class="supplement" markdown>

トークンの区切りは、説明のために簡単にしている。実際の区切りは、モデルによって違う。

</div>

トークンは、LLM の料金（2章）と、LLM が1回に参照できる量（3章）を数える単位でもある。

## 1.2 LLM が使える情報

LLM が回答に使えるのは、学習した知識と、そのとき送られた文章だけである。

| 情報 | `uart-driver` の不具合を直す場合の例 |
| --- | --- |
| 学習した知識 | C 言語の文法、UART の一般的な仕組み、リングバッファの作り方 |
| 送られた文章 | 依頼の文、`uart_rx.c` の中身、それまでの会話 |

社内だけで使っている `uart-driver` のコードは、学習した知識には入っていない。ソースコードを送らなければ、LLM は `uart-driver` の中身を知らないまま答えることになる。

会話も同じである。前に話した内容も、送らなければ LLM には伝わらない。

## 1.3 会話の履歴

LLM は会話を覚えていない。1回ごとの呼び出しは独立していて、前の呼び出しの内容は LLM に残らない。

それでも会話が続くのは、Copilot が毎回、それまでの履歴の全体を送り直しているからである。例えば、不具合を直してもらった後に「直した所のテストも書いて」と頼んだとする。この文だけでは、「直した所」がどこなのかわからない。Copilot が1回目の依頼と回答も一緒に送るので、LLM は正しく答えられる。

<div class="fig fig-talk" markdown data-title="2回目の依頼では、1回目のやり取りも送られる">

1. **人** → **Copilot**：「受信を続けると、データが欠けることがある。直して」
2. **Copilot** → **LLM**：1回目の依頼
3. **LLM** → **Copilot**：1回目の回答
4. **Copilot** → **人**：「`uart_rx.c` の判定を直しました」
5. **人** → **Copilot**：「直した所のテストも書いて」
6. **Copilot** → **LLM**：1回目の依頼 ＋ 1回目の回答 ＋ 2回目の依頼
7. **LLM** → **Copilot**：2回目の回答（テストのコード）

</div>

<div class="supplement" markdown>

Copilot がファイルを読む動きは省いている。4章（4.2）で説明する。

</div>

<div class="key-message" markdown>

Copilot が前の会話を覚えているように見えるのは、**履歴の全体が毎回送り直されている**からである。

</div>

<div class="supplement" markdown>

Anthropic と OpenAI は、LLM を呼び出す API の説明で、呼び出しは前の状態を持たず、会話を続けるには履歴を送ると書いている。詳しくは [Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)（Anthropic、英語）と [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)（OpenAI、英語）にある。

</div>

## 1.4 新しい会話での頼み方

Copilot では、ひと続きの会話を「セッション」と呼ぶ。送り直されるのは、同じセッションの履歴である。新しいセッションを始めると、前のセッションでのやり取りは送られない。

新しいセッションで前の作業の続きを頼むときは、前の会話で決まったことを依頼の文に書く。

<div class="fig fig-compare" markdown>

| 前の会話がないと伝わらない | 新しいセッションでも伝わる |
| --- | --- |
| 「直した所のテストも書いて」 | 「`uart_rx.c` で、書き込み位置をバッファの先頭に戻す判定を直した。この判定のテストを書いて」 |

</div>
