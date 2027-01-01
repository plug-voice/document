# 2. モデルの4段階

Anthropic と OpenAI は、用途と単価の異なるモデルを4段階で提供している。

## 2.1 公式の用途

両社は、段階ごとに用途を公表している。次の表は、単価の高い順に並べた要約である。

<div class="fit-narrow" markdown>

| 段階 | Anthropic | OpenAI |
| --- | --- | --- |
| 1（最上位） | **Fable 5.2**<br>高度な推論、数時間続く自律的な作業 | **GPT-6.3 Astra**<br>最も難しいプロジェクト、複雑なコーディング |
| 2 | **Opus 5.6**<br>大規模なリファクタリング、複雑なシステムの開発 | **GPT-6.2 Sol**<br>日常の作業、コードの作成とテスト |
| 3 | **Sonnet 5.6**<br>不具合の修正、範囲を絞ったコードの生成 | **GPT-6.1 Terra**<br>画像の理解、PC の画面操作、範囲の狭い不具合の修正 |
| 4（最下位） | **Haiku 5.5**<br>分類や抽出など、大量で速さが必要な作業 | **GPT-6 Luna**<br>既存ファイルの編集、項目の抽出など、範囲の決まった大量の作業 |

</div>

<div class="supplement" markdown>

最初に使用するモデルとして、Anthropic は Opus 5.6 を勧めている。OpenAI の案内は、モデルの選び方のページでは Sol、モデルの一覧のページでは Astra と分かれている。[^use]

</div>

## 2.2 単価

単価は、100万トークンあたりのドルで公表されている。「入力」は LLM に送信する内容、「出力」は LLM が生成する内容である。最上位と最下位の単価には、80倍の差がある。

| 段階 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 1（最上位） | Fable 5.2：$8 / $40 | GPT-6.3 Astra：$8 / $40 |
| 2 | Opus 5.6：$4 / $20 | GPT-6.2 Sol：$2 / $10 |
| 3 | Sonnet 5.6：$2 / $10 | GPT-6.1 Terra：$1 / $5 |
| 4（最下位） | Haiku 5.5：$0.10 / $0.50 | GPT-6 Luna：$0.10 / $0.50 |

<div class="supplement" markdown>

2026年12月31日に取得した、各社の API の標準の単価である。[^price] 1回の入力が長い場合は単価が上がる。Haiku 5.5 は10万トークンを超えると5倍になり、OpenAI の4モデルは27万2,000トークンを超えると入力が2倍、出力が1.5倍になる。

</div>

この8つのモデルは、Copilot の課金も同じ単価である。Copilot では、料金を「AI クレジット」に換算し、1クレジットは0.01ドルである。[^copilot] 次の表は、不具合の調査と修正で消費するクレジットの試算である。

<div class="bars" markdown>

| モデル | 消費する AI クレジット |
| --- | --- |
| Fable、Astra | <meter value="480" max="480"></meter> 480 |
| Opus | <meter value="240" max="480"></meter> 240 |
| Sonnet、Sol | <meter value="120" max="480"></meter> 120 |
| Terra | <meter value="60" max="480"></meter> 60 |
| Haiku、Luna | <meter value="6" max="480"></meter> 6 |

</div>

<div class="supplement" markdown>

入力の合計を50万トークン、出力の合計を2万トークンと仮定した。再送した内容に適用されるキャッシュの割引と、長い入力の割増は含まない。

</div>

## 2.3 作業に合わせた選択

モデルは、作業の難易度に合った段階から選択する。段階が高すぎると料金が無駄になり、低すぎると必要な品質の結果が得られない。

<div class="wrap-first" markdown>

| `uart-driver` での作業の例 | 段階 | モデル |
| --- | --- | --- |
| ログから受信エラーの行を抽出する | 4 | Haiku、Luna |
| 原因がわかっている不具合を修正する | 3 | Sonnet、Terra |
| 原因が不明な不具合を調査し、修正する | 2 | Opus、Sol |
| 段階2のモデルで解決できなかった不具合を調査する | 1 | Fable、Astra |

</div>

<div class="supplement" markdown>

公式の用途をもとに、この資料で割り当てた例である。

</div>

モデルは、Copilot CLI では `/model`、VS Code ではチャットの入力欄にあるモデルの選択欄で切り替える。

<div class="supplement" markdown>

契約しているプランや組織の設定によっては、使用できないモデルがある。Fable 5.2 は既定で無効であり、Opus 5.6 も組織の契約によっては既定で無効である。[^supported]

</div>

<div class="key-message" markdown>

モデルは、**作業の難易度**と**単価**で選択する。

</div>

[^use]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」「[Models overview](https://platform.claude.com/docs/en/models/overview)」、OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」「[Models](https://developers.openai.com/api/docs/models)」（いずれも英語）
[^price]: Anthropic「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」、OpenAI「[Pricing](https://developers.openai.com/api/docs/pricing)」（いずれも英語）
[^copilot]: GitHub「[Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語）
[^supported]: GitHub「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（英語）
