# 1 LLM とは

<div class="key-message" markdown>

LLM は、渡された文章の**続きを作る**モデルです。会話は**覚えていません**。

</div>

## 続きを予測して、文章を作る

LLM（大規模言語モデル）は、大量の文章で学習したモデルです。学習の土台は、「ここまでの文章の次に来る語」を予測することです。[^glossary] 文章を作るときも、続きを少しずつ足していきます。

<div class="fig fig-flow" markdown data-title="LLM が文章を作る流れ">

1. **読む**：渡された文章を、全部読む
2. **予測する**：次に来る語を予測する
3. **足す**：予測した語を、文章の最後に足す
4. **繰り返す**：回答が終わるまで、1から3を繰り返す

</div>

ただし、私たちが使うモデルは、この学習のあとに、質問に答えたり指示に従ったりするように調整されています。[^glossary]

## トークンは、文章を数える単位

LLM は、文章を**トークン**という単位に分けて処理します。トークンは、単語や、単語の一部、文字などに当たります。[^glossary]

トークンは、これから何度も出てきます。**料金**（2章）も、**一度に読める量**（3章）も、トークンで数えるからです。

同じ文章でも、トークン数はモデルや言語によって変わります。「日本語の1文字は何トークン」という決まった換算はできません。

## LLM が使える情報は、2つだけ

<div class="fig fig-compare" markdown>

| 学習した知識 | 渡された情報 |
| --- | --- |
| 学習に使われた、大量の文章から得た知識 | 依頼と一緒に渡された、文章やファイル |
| 例：C 言語の文法、有名なライブラリの使い方 | 例：自社のコード、製品の仕様書、ビルドのログ |
| 学習した時期より後のことは知らない | 渡せば、最新のことも社内のことも使える |

</div>

今のモデルが学習しているのは、2026年5〜6月ごろまでの情報です。[^cutoff] 社内だけにあるコードや仕様は、**渡さなければ LLM にはわかりません**。

## 会話は覚えていない

LLM は、1回ごとに独立して動きます。前のやりとりは、LLM の中には残りません。[^stateless]

それでも会話が続くのは、Copilot などのソフトウェアが、**それまでの履歴を毎回全部、送り直している**からです。

<div class="fig fig-map" markdown data-title="3回やりとりしたときに、LLM に送られるもの">

| 何回目か | LLM に送られるもの |
| --- | --- |
| 1回目の質問 | 質問1 |
| 2回目の質問 | 質問1＋回答1＋質問2 |
| 3回目の質問 | 質問1＋回答1＋質問2＋回答2＋質問3 |

</div>

会話が長くなるほど、LLM が毎回読む量は増えます。3章と4章の話は、すべてここから始まります。

## 間違えることも、答えが変わることもある

- **もっともらしい間違いを書くことがあります**。これを**ハルシネーション**と呼びます。減らす方法はありますが、なくすことはできません。[^hallucination]
- **同じことを頼んでも、答えが変わることがあります**。[^glossary]

LLM が書いたコードも、人が書いたコードと同じように、ビルド、テスト、レビューで確かめてください。レジスターのアドレスやタイミングの値は、データシートと照らし合わせます。

## この章のまとめ

- LLM は、渡された文章の続きを予測して、文章を作る
- 自社のコードや仕様は、渡さなければ使えない
- 会話が続くのは、履歴を毎回全部、送り直しているから

次の章では、モデルごとの用途と料金の違いを見ます。

[^glossary]: Anthropic「[Glossary](https://platform.claude.com/docs/en/about-claude/glossary)」（英語、2026-12-16 確認）。
[^cutoff]: 2章の表にある8つのモデルの場合です。Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」、OpenAI「[Models](https://developers.openai.com/api/docs/models)」（いずれも英語、2026-12-16 確認）。
[^stateless]: Anthropic「[Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)」、OpenAI「[Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)」（いずれも英語、2026-12-16 確認）。
[^hallucination]: Anthropic「[Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)」（英語、2026-12-16 確認）。
