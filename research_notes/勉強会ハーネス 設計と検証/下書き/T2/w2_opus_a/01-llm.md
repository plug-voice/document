# 1 LLM とは

<div class="key-message" markdown>

LLM は、文章の続きを予測するモデルです。**会話は覚えていません。**

</div>

## 続きを予測して、文章を作る

LLM（大規模言語モデル）は、大量の文章で学習し、「この文章の次に来る言葉」を予測できるようにしたモデルです[^glossary]。予測した言葉を文章に足し、また次を予測します。このくり返しで、説明文もプログラムも作ります。

<div class="fig fig-flow vertical" markdown data-title="文章ができるまで">

1. **受け取る**：「割り込み処理の中では、」
2. **次を予測する**：「長い」
3. **足して、また予測する**：「長い」「処理を」「避ける」
4. **できあがる**：「割り込み処理の中では、長い処理を避ける」

</div>

私たちが使う LLM は、このしくみを土台に、質問に答えたり、指示に従ったりするように調整されています。

### 文章は「トークン」で数える

LLM は、文章を**トークン**という細かい単位に分けて扱います。1トークンは、単語1つのことも、文字1つのこともあります。同じ文章でも、トークンの数はモデルによって変わります。

料金も、一度に扱える量も、トークンで数えます。2章と3章に出てくる数字は、すべてこの単位です。

## 使える情報は、2つだけ

LLM が答えに使えるのは、学習で得た知識と、その場で渡された情報の2つです。

<div class="fig fig-compare" markdown>

| 学習で得た知識 | その場で渡された情報 |
| --- | --- |
| C 言語の文法、有名な RTOS の使い方など、広く公開されていること | 自社の基板の仕様、社内のコーディング規約、いま開いているソースコード |
| 学習した時期より後のことは入っていない（現行のモデルは、2026年5〜6月ごろまで） | 渡せば、最新のことも社内のことも使える |

</div>

社内の仕様や、製品に固有の制約は、渡さないかぎり LLM には伝わりません。

## LLM は、前の会話を覚えていない

チャットでは、LLM が前のやり取りを覚えているように見えます。実際には、Copilot が**毎回、それまでの会話をすべて送り直しています**[^stateless]。

<div class="fig fig-talk" markdown data-title="2回目の依頼で、送られるもの">

1. **あなた** → **Copilot**：「この不具合を直して」
2. **Copilot** → **LLM**：「この不具合を直して」
3. **LLM** → **Copilot**：修正したコード
4. **あなた** → **Copilot**：「テストも書いて」
5. **Copilot** → **LLM**：「この不具合を直して」＋修正したコード＋「テストも書いて」

</div>

5番で、1回目の依頼と回答も一緒に送っています。だから LLM は、何のテストを書けばよいかがわかります。

この「毎回すべてを送り直す」しくみが、この資料全体の土台です。会話が長くなると費用が増えるのも、別の作業では会話を切り替えたほうがよいのも、これが理由です。

## もっともらしく、まちがえることがある

LLM は、事実でないことを、自然な文章で答えることがあります。これを**ハルシネーション**と呼びます。減らす方法はありますが、なくすことはできません[^hallucination]。同じことを頼んでも、答えが毎回同じになるとは限りません。

レジスターのアドレスやタイミングの値のように、まちがうと困るものは、データシートや実機で確かめてください。

[^glossary]: [Anthropic「Glossary」](https://platform.claude.com/docs/en/about-claude/glossary)。LLM、トークン、学習などの用語の説明です。
[^stateless]: LLM を呼び出す API の標準の動きです。[Anthropic「Using the Messages API」](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)、[OpenAI「Conversation state」](https://developers.openai.com/api/docs/guides/conversation-state)。
[^hallucination]: [Anthropic「Reduce hallucinations」](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)。減らすための指示の書き方も載っています。
