# 2. モデルの4段階

Anthropic と OpenAI は、モデルを4段階で提供し、段階ごとの用途と単価を公表している。

## 2.1 4つの段階

両社の現行のモデルは、単価の高い順に次の4段階に分かれる。

| 段階 | Anthropic | OpenAI |
| --- | --- | --- |
| 最上位 | Claude Fable 5.2 | GPT-6.3 Astra |
| 2番目 | Claude Opus 5.6 | GPT-6.2 Sol |
| 3番目 | Claude Sonnet 5.6 | GPT-6.1 Terra |
| 最下位 | Claude Haiku 5.5 | GPT-6 Luna |

Fable や Astra が段階の名前で、数字はバージョンである。この資料では、段階の名前で説明する。

## 2.2 公式の用途

上の段階は難しく長い作業、下の段階は範囲の決まった大量の作業に向いている[^a-models][^a-choose][^o-models][^o-choose]。

| Anthropic | 公式の用途 | 作業の例 |
| --- | --- | --- |
| Fable | 高度な推論と、長時間のエージェント作業 | 数時間続く作業、多段階の調査 |
| Opus | 長時間のエージェントによるコーディングと知識労働 | 大規模なリファクタリング、複雑なシステムの開発 |
| Sonnet | 速度と賢さを最もよく両立 | バグの修正、対象を絞ったコードの生成 |
| Haiku | 分類や抽出など、速さが必要な大量の作業 | 大量のデータの処理、サブエージェント（3.3）の作業 |

| OpenAI | 公式の用途 | 作業の例 |
| --- | --- | --- |
| Astra | 最も難しいプロジェクト | 既存のアプリの拡張、研究の検証 |
| Sol | コーディングなどの日常の作業 | コードの作成とテスト、文書の作成 |
| Terra | 視覚的な推論、正確なコンピューター操作、自然な文章 | 要約の作成、範囲の狭いバグの修正 |
| Luna | 範囲の決まった大量の作業 | 既存のファイルの編集、項目の抽出 |

## 2.3 単価

単価は、最上位と最下位で**80倍**の差がある。

| 段階 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 最上位 | Fable：$8 / $40 | Astra：$8 / $40 |
| 2番目 | Opus：$4 / $20 | Sol：$2 / $10 |
| 3番目 | Sonnet：$2 / $10 | Terra：$1 / $5 |
| 最下位 | Haiku：$0.10 / $0.50 | Luna：$0.10 / $0.50 |

<div class="supplement" markdown>

各社の公式の API 単価で、100万トークンあたりのドル（2026年12月31日取得）[^a-price][^o-price]。1回の入力が一定の量を超えると、Haiku（10万トークン超）と OpenAI の4モデル（27.2万トークン超）は単価が上がる。

</div>

この8つのモデルは、Copilot の課金も同じ単価である。Copilot では、料金を AI クレジット（1クレジット＝0.01ドル）に換算する[^c-price]。たとえば、入力10万トークン、出力1万トークンの作業は、Fable では120クレジット、Haiku では1.5クレジットになる。

<div class="supplement" markdown>

送信した履歴のうち、LLM の側で再利用された分（キャッシュ）には、入力より低い単価が適用される。上の計算には含めていない。

</div>

## 2.4 段階の選択

段階は、作業の難易度に合わせて選択する。OpenAI は、必要な品質を満たす範囲で最も軽い設定を使うことを勧めている[^o-choose]。

| `uart-driver` の作業 | 段階 |
| --- | --- |
| 受信ログからエラーの行を抜き出す | 最下位（Haiku、Luna） |
| 原因がわかっている不具合を、1つの関数の中で修正する | 3番目（Sonnet、Terra） |
| 受信データが欠ける原因を調査し、修正する | 2番目（Opus、Sol） |
| 2番目の段階で解決できなかった不具合を調査する | 最上位（Fable、Astra） |

<div class="supplement" markdown>

公式の用途をもとに、この資料で割り当てた例である。

</div>

モデルは、Copilot CLI では `/model`、VS Code ではチャットの入力欄にあるモデルの選択メニューで切り替える。

<div class="supplement" markdown>

Fable 5.2 と Opus 5.6 は、組織の設定によっては使用できない。Fable 5.2 は、既定で無効になっている[^c-models]。

</div>

<div class="key-message" markdown>

単価は最上位と最下位で80倍の差がある。**作業の難易度に合った段階**を選択する。

</div>

[^a-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（モデルの一覧、英語）
[^a-choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（モデルの選び方、英語）
[^o-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（モデルの一覧、英語）
[^o-choose]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（モデルの選び方、英語）
[^a-price]: Anthropic「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」（単価、英語）
[^o-price]: OpenAI「[Pricing](https://developers.openai.com/api/docs/pricing)」（単価、英語）
[^c-price]: GitHub「[Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（Copilot の単価、英語）
[^c-models]: GitHub「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（Copilot の対応モデル、英語）
