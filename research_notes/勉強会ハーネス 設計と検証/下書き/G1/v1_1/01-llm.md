# 1. LLM とは

LLM は、次のトークンを予測するモデルである。会話の内容は保持しない。

## 1.1 LLM

LLM（大規模言語モデル）は、大量の文章で学習し、入力された文章の次に来るトークンを予測するモデルである[^glossary]。Copilot で選択できる Claude や GPT は、どれも LLM である。

<div class="fig fig-flow" markdown data-title="次のトークンの予測（説明のための例）">

1. **入力**：「UART は、シリアル」
2. **LLM**：次に来るトークンを予測する
3. **出力**：「通信」

</div>

<div class="supplement" markdown>

Claude は、次の単語を予測する学習の後に、質問や指示に適切に答えるための調整も受けている。

</div>

## 1.2 トークン

トークンは、LLM が文章を処理する単位である。単語、単語の一部、文字などが1つのトークンになる。同じ文章でも、トークン数はモデルによって異なる。

トークンには、LLM に送信する入力トークンと、LLM が生成する出力トークンがある。

| 種類 | `uart-driver` の例 |
| --- | --- |
| 入力トークン | 調査の依頼文、会話の履歴、受信処理のソースコード |
| 出力トークン | 原因の説明、修正後のコード |

Copilot の料金（2章）も、コンテキストウィンドウの上限（3章）も、トークン数で数える。

## 1.3 会話の履歴

LLM は、会話の内容を保持しない。会話が続いているように見えるのは、ハーネス（4章）である Copilot が毎回、それまでの履歴全体を送信しているためである。

<div class="fig fig-talk" markdown data-title="2回目の依頼では、1回目の依頼と回答も送信する">

1. **人** → **Copilot**：「受信データが欠ける原因を調べて」
2. **Copilot** → **LLM**：依頼1を送信する
3. **LLM** → **Copilot**：回答1「受信バッファがあふれている」
4. **Copilot** → **人**：回答1を表示する
5. **人** → **Copilot**：「それを修正して」
6. **Copilot** → **LLM**：依頼1、回答1、依頼2を送信する
7. **LLM** → **Copilot**：回答2「バッファの処理を修正する」

</div>

LLM が回答に使えるのは、学習した知識と、そのとき送信された内容だけである。「それを修正して」だけを送信しても、LLM には「それ」が何かわからない。

<div class="supplement" markdown>

Anthropic と OpenAI の API の公式ページも、リクエストは既定で1回ごとに独立していると説明している[^messages][^state]。図では、ソースコードの読み取りなどの処理を省略している。

</div>

<div class="key-message" markdown>

LLM は会話の内容を保持しない。会話が続いているように見えるのは、**ハーネスが毎回、履歴全体を送信している**ためである。

</div>

[^glossary]: Anthropic「[Glossary](https://platform.claude.com/docs/en/about-claude/glossary)」（用語集、英語）
[^messages]: Anthropic「[Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)」（英語）
[^state]: OpenAI「[Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)」（英語）
