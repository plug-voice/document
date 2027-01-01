# 1. LLM とは

LLM は、次のトークンを予測するモデルで、会話の内容を保持しない。

## 1.1 次のトークンの予測

LLM（大規模言語モデル）は、大量の文章を学習し、入力された文章に続くトークンを予測するモデルである。トークンは、LLM が文章を処理する単位で、単語や単語の一部、文字などに対応する。

予測したトークンを入力の末尾に加え、次のトークンを予測する。この繰り返しで、文章を生成する。

<div class="fig fig-map" markdown data-title="文章が生成される流れ（区切り方は説明用の例）">

| LLM への入力 | 予測したトークン |
| --- | --- |
| 受信データが欠落する原因は、 | バッファ |
| 受信データが欠落する原因は、バッファ | の |
| 受信データが欠落する原因は、バッファの | あふれ |

</div>

<div class="supplement" markdown>

製品として提供されている LLM は、この学習の後に、質問に回答し、指示に従うための調整を受けている。[^glossary]

</div>

## 1.2 会話の内容を保持しない LLM

LLM が回答に使用できるのは、学習した知識と、その回に送信された内容だけである。前の回の会話は、LLM には残らない。

次の図は、不具合の原因を調査させた後に、「修正して」と指示した場合の比較である。

<div class="fig fig-compare" markdown>

| 今回の指示だけを送信した場合 | 履歴も送信した場合 |
| --- | --- |
| 送信する内容：「修正して」 | 送信する内容：調査の指示、調査の結果、「修正して」 |
| LLM は、何を修正するのかを判断できない | LLM は、受信バッファの処理を修正すると判断できる |

</div>

<div class="supplement" markdown>

Anthropic と OpenAI は、LLM を呼び出す API の説明で、リクエストは既定では互いに独立していて、前の会話の状態を引き継がないと述べている。[^stateless]

</div>

## 1.3 会話が続いているように見える理由

会話が続いているように見えるのは、Copilot が毎回、会話の履歴全体を送信しているためである。Copilot のように、LLM を動作させるソフトウェアを「ハーネス」と呼ぶ（4章）。

<div class="fig fig-band" markdown data-title="LLM に送信する内容（長さは説明用の例）">

- **1回目**「受信データが欠落する原因を調査して」
    - **今回の指示**：12
- **2回目**「修正して」
    - 履歴：30
    - **今回の指示**：12
- **3回目**「テストを追加して」
    - 履歴：62
    - **今回の指示**：12

</div>

履歴には、人の指示と LLM の回答のほかに、Copilot が読み取ったファイルの内容や、実行したコマンドの出力も含まれる。

今回の指示が短くても、会話が長くなるほど、送信するトークン数は増える。トークン数は、料金（2章）とコンテキストウィンドウ（3章）の両方に影響する。

<div class="key-message" markdown>

会話の内容を保持しているのは、LLM ではなく**ハーネス（Copilot）**である。

</div>

[^glossary]: Anthropic「[Glossary](https://platform.claude.com/docs/en/about-claude/glossary)」（英語）
[^stateless]: Anthropic「[Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)」、OpenAI「[Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)」（いずれも英語）
