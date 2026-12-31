# 1. LLM とは

LLM の答えは、なぜ毎回変わり、ときどき間違うのでしょうか。仕組みを知ると、理由と対策がわかります。

<div class="key-message" markdown>

LLM は、**渡された文章の続きを予測する**モデルです。前の会話を、自分では覚えていません。

</div>

## 続きを予測して、文章を作る

LLM（Large Language Model、大規模言語モデル）は、大量の文章で学習した AI のモデルです。学習では、まず「次に来る単語」の予測をくり返します。そのあと、人の指示に答えるように調整されます。[^glossary]

<div class="fig fig-flow" markdown data-title="文章ができるまで（説明用の例）">

1. **受け取る**：文章は「割り込み処理は、できるだけ」
2. **次を予測する**：「短く」が続きそうだ
3. **後ろに足す**：文章が「割り込み処理は、できるだけ短く」になる
4. **くり返す**：足した文章から、また次を予測する

</div>

LLM は、文章を「トークン」という単位に区切って扱います。トークンは、単語、単語の一部、文字などに当たります。**料金も、一度に扱える量も、トークンの数で決まります**。

「1トークンは約4文字」という目安は英語のものです。日本語の文章が何トークンになるかは、モデルによって違います。[^token]

## 使える情報は2つだけ

LLM が答えを作るときに使える情報は、次の2つです。

<div class="fig fig-compare" markdown>

| 学習した知識 | そのとき渡された情報 |
| --- | --- |
| C 言語の文法、一般的な RTOS の知識など | 質問、会話の履歴、読ませたソースコードなど |
| 学習した時点までの内容だけ | 社内の仕様や、今日のビルドログも渡せる |
| 変えるには、別のモデルを選ぶ（2章） | あなたが選べる（3章、4章） |

</div>

現行のモデルが学習したのは、2026年5月〜6月ごろまでの情報です。[^cutoff] 社内の仕様や、その後に出た情報は、渡さなければ使えません。

## 使う前に知っておく3つの性質

<div class="wrap-first" markdown>

| 性質 | 起きること | あなたがすること |
| --- | --- | --- |
| 会話を覚えていない | 前のやり取りは、もう一度渡さないと使えない。Copilot が代わりに毎回渡している[^stateless] | 会話の長さを管理する（3章、4章） |
| 同じ質問でも、答えが変わる[^glossary] | 前回と違うコードが出てくる | テストとレビューで確かめる |
| もっともらしい間違いを書く（ハルシネーション） | 実在しない関数やレジスターの名前を書く | データシートや仕様書と照らし合わせる |

</div>

ハルシネーションは、減らせますが、なくせません。[^hallucination] 動作や安全に関わるところは、必ず人が確かめてください。

次の章では、1つ目の選択である「どのモデルを使うか」を扱います。

[^glossary]: Anthropic「[Glossary](https://platform.claude.com/docs/en/about-claude/glossary)」（英語）。LLM、トークン、学習などの用語の定義。
[^token]: OpenAI「[What are tokens and how to count them?](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)」（英語）。トークンの数え方。
[^cutoff]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」、OpenAI「[Models](https://developers.openai.com/api/docs/models)」（どちらも英語）。モデルごとの Knowledge cutoff（知識の期限）。
[^stateless]: Anthropic「[Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)」、OpenAI「[Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)」（どちらも英語）。リクエストのたびに会話の履歴を送る仕組み。
[^hallucination]: Anthropic「[Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)」（英語）。ハルシネーションを減らす方法。
