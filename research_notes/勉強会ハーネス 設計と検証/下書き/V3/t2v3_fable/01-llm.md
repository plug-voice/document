# 1. LLM とは

LLM（Large Language Model、大規模言語モデル）は、入力された文章の続きを予測して出力するモデルである。

## 1.1 続きの予測

LLM は、大量の文章で学習し、次に来る語を予測する。予測した語を入力の末尾に加え、また次の語を予測する。この繰り返しで、文章やソースコードを出力する。

<div class="fig fig-map" markdown data-title="1語ずつ予測して、文章を作る">

| 入力 | 予測した語 |
| --- | --- |
| UART で受信したデータを | 格納 |
| UART で受信したデータを格納 | する |

</div>

出力には、事実と異なる内容が含まれることがある。

<div class="supplement" markdown>

出典：[Glossary（用語集、Anthropic、英語）](https://platform.claude.com/docs/en/about-claude/glossary)

</div>

## 1.2 トークン

トークンは、LLM が文章を処理する単位である。1つの語がそのまま1トークンになることも、語の一部や1文字が1トークンになることもある。

LLM に関する次の2つの値は、文字数ではなくトークン数で数える。

| 値 | 数え方 | 説明する章 |
| --- | --- | --- |
| 利用料金の単価（入力、出力） | 100万トークンあたりの金額 | 2章 |
| コンテキストウィンドウのサイズ | 1回の回答で扱える、入力と出力の合計トークン数 | 3章 |

## 1.3 会話の履歴

LLM は、会話の内容を記憶していない。会話を続けるときは、それまでの履歴の全体が、毎回、入力として渡される。

次の表は、見本のプロジェクト `uart-driver` で、UART ドライバーの受信処理の不具合を GitHub Copilot に調査させ、修正させる例である。

| 回 | 開発者の指示 | LLM に渡される入力 |
| --- | --- | --- |
| 1回目 | 「受信データが欠落する原因を調べて」 | 指示1 |
| 2回目 | 「その原因を修正して」 | 指示1、回答1、**指示2** |
| 3回目 | 「修正した箇所のテストを書いて」 | 指示1、回答1、指示2、回答2、**指示3** |

2回目の「その原因」が LLM に伝わるのは、1回目の指示と回答も入力に含まれているからである。履歴は、LLM ではなく GitHub Copilot が保存し、毎回 LLM に渡している（4章）。

<div class="supplement" markdown>

出典：[Using the Messages API（Anthropic、英語）](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)、[Conversation state（会話の状態、OpenAI、英語）](https://developers.openai.com/api/docs/guides/conversation-state)

</div>

## 1.4 LLM が使える情報

LLM が回答に使えるのは、学習した知識と、入力された内容だけである。

<div class="fig fig-compare" markdown>

| 学習した知識 | 入力された内容 |
| --- | --- |
| C 言語の文法や、UART の一般的な仕組みなど | `uart-driver` のソースコード、受信ログ、開発者の指示など |
| 会話をしても変わらない | 指示のたびに変わる |

</div>

回答の誤りを訂正しても、LLM が学習し直すわけではない。訂正が反映されるのは、その訂正が履歴に残っている間だけである。

<div class="key-message" markdown>

LLM は会話を記憶していない。回答の質は、**毎回の入力に何が含まれているか**に左右される。

</div>
