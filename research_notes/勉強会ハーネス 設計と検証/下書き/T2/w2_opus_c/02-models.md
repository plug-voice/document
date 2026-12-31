# 2. 各社の LLM

Copilot では、いろいろな会社のモデルを選べます。この章では、モデルの段階、用途、単価を知り、選び方を決めます。

<div class="key-message" markdown>

**中間の段階**から始めます。足りなければ**考える量**を上げ、それでも足りなければ**段階**を上げます。

</div>

## Anthropic と OpenAI は、4段階で出している

どちらの会社も、性能と価格の違う4つのモデルを出し、段階ごとの用途を公式に説明しています。用途は、選ぶときの出発点です。ほかの作業に使えないわけではありません。

表の「エージェント」は、LLM が自分で手順を決め、ファイルの編集やコマンドの実行を続ける使い方です。単価は、100万トークンあたりのドルです。

### Anthropic

| モデル | 公式の用途 | 入力 | 出力 |
| --- | --- | --- | --- |
| Fable&nbsp;5.2 | 深く考える必要がある難しい作業。何時間も続くエージェントの作業 | $8 | $40 |
| Opus&nbsp;5.5 | 長く続くエージェントのコーディング。大規模なリファクタリング、複雑なシステムの開発 | $4 | $20 |
| Sonnet&nbsp;5.5 | 速さと賢さの両立。バグの修正など、範囲の決まったコーディング | $2 | $10 |
| Haiku&nbsp;5.5 | 分類、抽出、振り分けなど、速さが必要な大量の作業 | $0.10 | $0.50 |

出典：Anthropic のモデル一覧と料金のページ[^an-models]

### OpenAI

| モデル | 公式の用途 | 入力 | 出力 |
| --- | --- | --- | --- |
| GPT-&#8288;6.3&nbsp;Astra | 最も難しい仕事。複雑なコーディング、調査など | $8 | $40 |
| GPT-&#8288;6.2&nbsp;Sol | 日常の作業の標準。コーディングから、エージェントの大規模な運用まで | $2 | $10 |
| GPT-&#8288;6.1&nbsp;Terra | 画像の読み取り、正確なコンピューター操作、自然な文章。速くて効率がよい | $1 | $5 |
| GPT-&#8288;6&nbsp;Luna | 範囲を絞った、大量の作業 | $0.10 | $0.50 |

出典：OpenAI のモデル一覧と料金のページ[^oa-models]

段階の数は、会社によって違います。Google の Gemini 4 は、Carbon、Neon、Hydrogen の3段階です。[^google]

GitHub は、各社のモデルを Powerful、Versatile、Lightweight の3つに分けています。[^gh-price]

## 段階が違うと、料金は最大80倍違う

Copilot の料金も、使ったトークンの数で決まります。モデルごとの単価は、上の表と同じです。消費した分は「AI クレジット」で数え、1クレジットは0.01ドルです。[^gh-price]

次のグラフは、入力10万トークン、出力1万トークンの作業を、単価から計算したものです。

<div class="bars" markdown>

| モデル | 消費する AI クレジット |
| --- | --- |
| Fable&nbsp;5.2 | <meter min="0" max="120" value="120"></meter>120 |
| GPT-&#8288;6.3&nbsp;Astra | <meter min="0" max="120" value="120"></meter>120 |
| Opus&nbsp;5.5 | <meter min="0" max="120" value="60"></meter>60 |
| Sonnet&nbsp;5.5 | <meter min="0" max="120" value="30"></meter>30 |
| GPT-&#8288;6.2&nbsp;Sol | <meter min="0" max="120" value="30"></meter>30 |
| GPT-&#8288;6.1&nbsp;Terra | <meter min="0" max="120" value="15"></meter>15 |
| Haiku&nbsp;5.5 | <meter min="0" max="120" value="1.5"></meter>1.5 |
| GPT-&#8288;6&nbsp;Luna | <meter min="0" max="120" value="1.5"></meter>1.5 |

</div>

実際の消費は、モデルが考えた量や、履歴の割引（3章）で変わります。料金について、次のことも知っておいてください。

- エディターのコード補完は、AI クレジットを消費しません。[^gh-price]
- 会社の契約（Business、Enterprise）では、利用者ごとの枠を組織でまとめて共有します。[^gh-org]
- 入力が長いと、単価が上がるモデルがあります。Haiku 5.5 は10万トークン、OpenAI の4モデルは27.2万トークンを超えたときです。[^gh-price]

## 段階とは別に、「考える量」も選べる

最近のモデルは、答える前に考えます。どれだけ考えるかの設定を、effort と呼びます。上げると、難しい問題に強くなります。その代わり、考えた分も出力として課金されます。[^thinking]

Anthropic は、「モデルを替えるより、effort を調整するほうがよいことが多い」と述べています。[^an-choose] そこで、次の順に試します。

<div class="fig fig-flow" markdown data-title="モデルの選び方">

1. **中間の段階で始める**：迷ったら GPT-6.1 Terra。複雑な開発は GPT-6.2 Sol か Opus 5.5
2. **考える量を上げる**：同じモデルのまま、effort を1つ上げる
3. **段階を上げる**：まだ足りなければ、Fable 5.2 か GPT-6.3 Astra にする

</div>

1つ目のモデルは、各社が最初に勧めているものです。

- GitHub（Copilot の利用者向け）：GPT-6.1 Terra[^gh-compare]
- OpenAI（API の利用者向け）：GPT-6.2 Sol[^oa-choose]
- Anthropic（API の利用者向け）：Opus 5.5[^an-choose]

逆に、簡単な作業がうまくいっているなら、軽いモデルに下げます。選んだモデルで品質が足りていれば、それより上げる必要はありません。

### 設定する場所

| 使うもの | モデル | 考える量（effort） |
| --- | --- | --- |
| VS Code[^vs-model] | チャット入力欄のモデル名を選ぶ | モデル名の横の矢印から選ぶ |
| Copilot CLI[^cli] | `/model` と入力して選ぶ | `/model` の画面で選ぶ |

組織の設定によっては、選べないモデルがあります。

モデルの選択を Copilot に任せる「Auto」もあります。作業の複雑さとモデルの稼働状況から、Copilot がモデルを選びます。料金は、選ばれたモデルの単価で決まります。[^auto]

[^an-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（用途とサイズの一覧）、「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」（単価）。どちらも英語。
[^oa-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（用途とサイズの一覧）、「[Pricing](https://developers.openai.com/api/docs/pricing)」（単価）。どちらも英語。
[^google]: Google「[Gemini models](https://aistudio.google.com/docs/models)」（英語）。
[^gh-price]: GitHub「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語）。Copilot で使えるモデルの単価と分類の一覧。
[^gh-org]: GitHub「[Usage-based billing for organizations and enterprises](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises)」（英語）。
[^thinking]: Anthropic「[Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)」、OpenAI「[Reasoning](https://developers.openai.com/api/docs/guides/reasoning)」（どちらも英語）。
[^an-choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（英語）。必要なことから最初のモデルを選ぶ表がある。
[^gh-compare]: GitHub「[AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)」（英語）。作業の種類ごとに勧めるモデルの表がある。
[^oa-choose]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（英語）。考える量は medium から始めるよう勧めている。同社のモデル一覧のページは、迷ったら Astra と案内している。
[^vs-model]: VS Code「[Language models in VS Code](https://code.visualstudio.com/docs/copilot/customization/language-models)」（英語）。
[^cli]: GitHub「[Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)」（英語）。コマンドの一覧。
[^auto]: GitHub「[About auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)」（英語）。
