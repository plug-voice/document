# 1. LLM とは

この章を読むと、LLM が何をしているのかと、LLM に「前に話したこと」が通じる理由がわかる。

<div class="key-message" markdown>

LLM は、渡された文章の続きを書いているだけで、会話を**覚えてはいない**。

</div>

## 1.1 LLM は、文章の続きを1語ずつ書く

LLM（Large Language Model、大規模言語モデル）は、大量の文章で学習し、文章の続きを予測できるようになった AI のモデルである。文章を渡すと、次に来る1語を予測して書く。書いた1語を文章に足し、また次の1語を予測する。これを、答えが終わるまで繰り返す。[^predict]

<div class="fig fig-map" markdown data-title="1語書くたびに、続きを予測し直す（説明のための見本）">

| LLM が読む文章 | 次に書く1語 |
| --- | --- |
| 書き込みの完了を待たずに読み出すと、 | 正しい |
| 書き込みの完了を待たずに読み出すと、正しい | 値が |
| 書き込みの完了を待たずに読み出すと、正しい値が | 返らない |

</div>

質問に答えたり、コードを書いたりするのも、同じ動きである。Copilot で使う LLM は、質問が来たら答えを続きとして書くように、調整されている。

ここでいう「1語」を、正確には**トークン**と呼ぶ。トークンは、単語や、単語をさらに細かく分けたものである。LLM が読み書きする量はトークンの数で数え、料金もその数で決まるので、2章と3章でもこの言葉を使う。

## 1.2 LLM は、渡されていないことを知らない

LLM が続きを書くときに使えるものは、2つしかない。学習で得た知識と、いま渡された文章である。

<div class="fig fig-compare" markdown data-title="LLM が使えるもの">

| 学習で得た知識 | いま渡された文章 |
| --- | --- |
| 世の中に広く知られたこと | あなたの仕事に固有のこと |
| 例：C 言語の文法、SPI 通信の一般的な手順 | 例：SPI フラッシュのドライバ `spi-flash-driver` のコード、不具合の症状、テストの結果 |

</div>

あなたの会社のコードや、今日のテストの結果は、学習した知識には入っていない。文章として渡して、初めて LLM に伝わる。

渡されていないことがあっても、LLM はそこで止まるとは限らない。もっともらしい続きを書いて、事実と違う答えになることがある。これを**ハルシネーション**（幻覚）と呼ぶ。[^hallucination] たとえば、フラッシュの型番を渡さずに書き込みの待ち時間を聞くと、別の部品の値を、正しい値のように答えることがありうる。

## 1.3 会話が続くのは、毎回、全部を渡し直しているからである

LLM は、答えを1回書き終えるたびに、それまでのやり取りを忘れる。それでも会話が続くのは、Copilot が、前の依頼と答えを毎回まとめて渡し直しているからである。[^stateless]

この資料では、SPI フラッシュのドライバ `spi-flash-driver` の不具合を、Copilot に直してもらう作業を例にする。書き込みの直後に読み出すと、正しい値が返らない、という不具合である。

<div class="fig fig-talk" markdown data-title="2回目の依頼では、1回目のやり取りも渡している">

1. **あなた** → **Copilot**：書き込みの直後に読み出すと、値が違う。原因は？
2. **Copilot** → **LLM**：1回目の依頼を渡す
3. **LLM** → **Copilot**：書き込みの完了を待っていない、と答える
4. **あなた** → **Copilot**：では、それを直して
5. **Copilot** → **LLM**：1回目の依頼、1回目の答え、2回目の依頼を、全部渡す

</div>

2回目の依頼にある「それ」が通じるのは、5番で1回目のやり取りも渡しているからである。もし「では、それを直して」だけを渡したら、LLM には何のことかわからない。

つまり、LLM の答えは、そのときに渡された文章で決まる。この見方が、3章と4章の土台になる。

## 1.4 この章を読んだら、すること

次に Copilot の答えがおかしいと感じたら、言い方を変えて聞き直す前に、**答えに必要な情報が LLM に渡っているか**を確かめる。

- 直したいファイルや、テストの結果を渡したか
- 自分の頭の中だけにある前提（部品の型番や、守りたい制約）を書いたか

足りないものがあれば、それを渡して、もう一度頼む。

情報が足りているのに答えが浅いときは、モデル（LLM の種類）が作業に合っていないことがある。[2章](02_models.md)で、モデルの選び方を説明する。

[^predict]: Anthropic「[Glossary](https://platform.claude.com/docs/en/about-claude/glossary)」（英語、2026-12-16 確認）、OpenAI「[Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)」（英語、2025-09-05）
[^hallucination]: Anthropic「[Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)」（英語、2026-12-16 確認）
[^stateless]: Anthropic「[Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)」、OpenAI「[Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)」（どちらも英語、2026-12-16 確認）
