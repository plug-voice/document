# 2 各社の LLM

<div class="key-message" markdown>

いちばん上と下の段階では、**単価が80倍**違います。作業に合わせて選びます。

</div>

## OpenAI と Anthropic は、4段階で出している

両社とも、性能と価格の違う4つのモデルを並べ、それぞれの用途を公式に示しています。上の行ほど、難しい作業に向き、高価です。表の中の**エージェント**は、頼まれた目標に向けて、ファイルの編集やコマンドの実行まで自分で進めるしくみです。Copilot のエージェント機能も、これに当たります。

単価は、100万トークンあたりの米ドルです。Copilot で使うときも同じ単価です[^copilot-price]。「1回の例」は、入力5万トークン、出力2,000トークンを LLM に1回送ったときの費用を、Copilot のクレジットで計算したものです（1クレジットは0.01ドル）。

**Anthropic（Claude）**[^anthropic-models]

| モデル | 公式の用途（要約） | 入力 / 出力 | 1回の例 |
| --- | --- | --- | --- |
| Fable 5.2 | 高度な推論と、長時間にわたるエージェントの作業 | 8 / 40 | 48 |
| Opus 5.5 | 長く続くコーディングと、知識を使う作業 | 4 / 20 | 24 |
| Sonnet&nbsp;5.5 | 速さと賢さの両立。範囲のはっきりした開発作業 | 2 / 10 | 12 |
| Haiku&nbsp;5.5 | 分類や抽出など、大量で速さが必要な作業 | 0.10 / 0.50 | 0.6 |

**OpenAI（GPT）**[^openai-models]

| モデル | 公式の用途（要約） | 入力 / 出力 | 1回の例 |
| --- | --- | --- | --- |
| <span style="white-space:nowrap">GPT-6.3 Astra</span> | 最も難しい作業 | 8 / 40 | 48 |
| <span style="white-space:nowrap">GPT-6.2 Sol</span> | コーディングから大規模なエージェントまで、日常の作業 | 2 / 10 | 12 |
| <span style="white-space:nowrap">GPT-6.1 Terra</span> | 画像の理解、正確なコンピューター操作、自然な文章 | 1 / 5 | 6 |
| <span style="white-space:nowrap">GPT-6 Luna</span> | 範囲を絞った、大量の作業 | 0.10 / 0.50 | 0.6 |

段階の数は、会社によって違います。たとえば Google の Gemini 4 は3段階です。Copilot の料金ページは、各社のモデルを Powerful、Versatile、Lightweight の3つに分けています。

### Copilot では、使ったトークンの分だけクレジットが減る

Copilot の料金は、2026年6月から、使ったトークンの量で決まります。モデルごとの単価で計算し、**AI クレジット**として差し引きます。入力中に出るコード補完は、クレジットを使いません。

会社の契約では、クレジットの枠を組織で共有します。使えるモデルも、管理者が制限していることがあります。

## まず、中くらいの段階から始める

作業ごとの出発点を、次のように考えてください。公式の用途をもとに、この資料で整理したものです。

| 作業 | 出発点にするモデル |
| --- | --- |
| 形の決まった小さな作業を、たくさん行う | GPT-6 Luna、Haiku 5.5 |
| **範囲のはっきりした修正や、テストの追加**（迷ったら、ここから） | GPT-6.1 Terra、Sonnet&nbsp;5.5 |
| 複数のファイルにまたがる、長い開発や改修 | GPT-6.2 Sol、Opus 5.5 |
| 上のモデルでも解けなかった難問 | GPT-6.3 Astra、Fable 5.2 |

「迷ったら」の勧めは、公式の中でも分かれています。GitHub は GPT-6.1 Terra[^github-compare]、Anthropic は Opus 5.5、OpenAI の選び方のページは GPT-6.2 Sol です。この資料では、Copilot の利用者に向けた GitHub の勧めに合わせました。

## 足りないときは、段階より先に「考える深さ」を上げる

多くのモデルでは、答える前にどれだけ考えるかを選べます。これを **effort** と呼び、`low`、`medium`、`high` などの値があります。深く考えるほど品質は上がりやすく、そのぶんトークンも使います。

Anthropic は、モデルを替えるより effort を調整するほうがよいことが多い、と説明しています[^choosing]。そこで、答えが期待に届かないときは、次の順で試します。

<div class="fig fig-flow" markdown>

1. **渡す情報を見直す**：仕様、制約、エラーの全文が伝わっているか
2. **effort を上げる**：同じモデルのまま、1つ上の値にする
3. **段階を上げる**：「出発点」の表で、1つ下の行のモデルにする

</div>

反対に、楽にできている作業は、effort や段階を下げると費用を減らせます。

### 切り替えの操作

| 使う場所 | 操作 |
| --- | --- |
| VS Code | チャットの入力欄にあるモデル名を押して選ぶ。effort は、モデル名の横の矢印から選ぶ |
| Copilot CLI | `/model` と入力して選ぶ |

どちらでも **Auto** を選べます。Auto にすると、Copilot が作業の複雑さなどを見て、モデルを選びます。料金は、選ばれたモデルの単価で計算されます。

[^copilot-price]: [GitHub「How model pricing works」](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)。Copilot で使えるモデルの単価の一覧です。3章で説明するとおり、入力が長いと単価が上がるモデルがあります。
[^anthropic-models]: [Anthropic「Models overview」](https://platform.claude.com/docs/en/models/overview)、[「Pricing」](https://platform.claude.com/docs/en/about-claude/pricing)。
[^openai-models]: [OpenAI「Models」](https://developers.openai.com/api/docs/models)、[「Pricing」](https://developers.openai.com/api/docs/pricing)、[「Model selection」](https://developers.openai.com/api/docs/guides/model-selection)。
[^github-compare]: [GitHub「AI model comparison」](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)。作業の種類ごとに、向くモデルを挙げています。
[^choosing]: [Anthropic「Choosing the right model」](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)。
