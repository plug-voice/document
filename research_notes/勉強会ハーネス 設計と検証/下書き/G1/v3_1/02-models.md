# 2. モデルの4段階

Anthropic と OpenAI はモデルを4段階で提供し、段階ごとの用途と単価を公表している。単価は最上位と最下位で80倍の差があるため、作業の難易度に合った段階を選択する。

## 2.1 各社は段階ごとに用途を公表している

次の表は、両社の現行の4モデルを単価の高い順に並べ、公式の用途を要約したものである。

Anthropic のモデル[^a-models]

| 段階 | モデル | 公式の用途 |
| --- | --- | --- |
| 1（最上位） | Claude Fable 5.2 | 高度な推論と、長時間にわたるエージェントの作業 |
| 2 | Claude Opus 5.6 | 長時間にわたるエージェントのコーディングと知識労働 |
| 3 | Claude Sonnet 5.6 | 範囲が明確なコーディング。速度と知能の両立 |
| 4（最下位） | Claude Haiku 5.5 | 分類や抽出など、大量で速さが必要な作業 |

OpenAI のモデル[^o-models]

| 段階 | モデル | 公式の用途 |
| --- | --- | --- |
| 1（最上位） | GPT-6.3 Astra | 最も難しい作業。複雑な推論とコーディング |
| 2 | GPT-6.2 Sol | コーディングを含む日常の作業 |
| 3 | GPT-6.1 Terra | 画像の理解、コンピューターの操作、文章の作成 |
| 4（最下位） | GPT-6 Luna | 範囲を限定した大量の作業 |

「エージェント」は、LLM がファイルの読み取りなどを繰り返しながら作業を進める使い方である。Copilot に不具合を調査させ、修正させる作業もこれに当たる。

## 2.2 単価は最上位と最下位で80倍の差がある

単価は、LLM に送信する入力と、LLM が生成する出力に分かれている。

公式の API 単価（100万トークンあたりのドル、2026年12月31日取得）[^price]

| 段階 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 1（最上位） | Fable 5.2：8 / 40 | Astra 6.3：8 / 40 |
| 2 | Opus 5.6：4 / 20 | Sol 6.2：2 / 10 |
| 3 | Sonnet 5.6：2 / 10 | Terra 6.1：1 / 5 |
| 4（最下位） | Haiku 5.5：0.10 / 0.50 | Luna 6：0.10 / 0.50 |

ただし、入力が10万トークンを超えると、Haiku 5.5 は 0.50 / 2.50 になる。OpenAI の4モデルは、27.2万トークンを超えると入力が2倍、出力が1.5倍になる。

この8モデルは、Copilot の課金も表と同じ単価で、AI クレジット（1クレジット = 0.01ドル）に換算される。[^copilot-price] 例えば、入力5万トークン、出力2,000トークンの送信1回は、最上位で48クレジット、最下位で0.6クレジットになる（再利用される入力の割引は含まない）。

## 2.3 段階は作業の難易度で選択する

難易度を判断しにくい作業は、2段階目から始める。Anthropic は Opus 5.6 から、OpenAI のモデル選択のページは Sol 6.2 から始めるように案内している。[^choose]

次の表は、公式の用途をもとに、この資料で作業を割り当てた例である。

| 作業の例 | 段階 | 選択の理由 |
| --- | --- | --- |
| 受信データが欠落する原因を、複数のファイルから調査して修正する | 2 | 複数の手順が必要である |
| 原因が判明している1つの関数を修正する | 3 | 範囲が明確である |
| 受信エラーのログを種類ごとに分類する | 4 | 単純な作業を大量に処理する |
| 2段階目で原因を特定できなかった不具合を調査する | 1 | 2段階目では能力が不足している |

モデルは、VS Code ではチャットの入力欄にあるモデルの一覧から、Copilot CLI では `/model` で変更する。契約プランや管理者の設定によっては、使用できないモデルがある。[^supported]

[^a-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（用途と仕様の一覧）
[^o-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（用途と仕様の一覧）
[^price]: Anthropic「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」、OpenAI「[Pricing](https://developers.openai.com/api/docs/pricing)」（OpenAI は Standard の単価）
[^copilot-price]: GitHub「[Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（Copilot の単価）
[^choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」、OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」。OpenAI のモデル一覧のページは、迷った場合に Astra 6.3 を勧めている。
[^supported]: GitHub「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（プランごとの対応）
