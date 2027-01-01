# 2. 各社の LLM

Anthropic と OpenAI は、LLM を性能と単価の異なる4段階で提供し、段階ごとの用途を公式に示している。

この章のモデル名、用途、単価は、2027年1月1日に公式ページで確認した内容である。

## 2.1 4段階と公式の用途

上位の段階は難しい作業に、下位の段階は大量の作業に向いている。

### Anthropic

| 段階 | モデル名 | 公式の用途 |
| --- | --- | --- |
| 1（最上位） | Claude Fable 5.2 | 難しい推論と、長期にわたるエージェントの作業 |
| 2 | Claude Opus 5.6 | エージェントに長時間任せるコーディングと、調査や文書の作成 |
| 3 | Claude Sonnet 5.6 | 速度と賢さの両方が必要な作業 |
| 4（最下位） | Claude Haiku 5.5 | 分類、抽出、振り分けなど、大量で、速い応答が必要な作業 |

### OpenAI

| 段階 | モデル名 | 公式の用途 |
| --- | --- | --- |
| 1（最上位） | GPT-6.3 Astra | 最も難しいプロジェクトの、複雑な推論とコーディング |
| 2 | GPT-6.2 Sol | コーディングや、多数のエージェントを動かすことなど、日常の作業 |
| 3 | GPT-6.1 Terra | 画像を見て考える作業、PC の画面の正確な操作、自然な文章の作成 |
| 4（最下位） | GPT-6 Luna | 費用を抑えたい、大量の作業 |

エージェントは、ファイルの読み取りやコマンドの実行を繰り返して、作業を進める AI である。

<div class="supplement" markdown>

用途は、原文の要約である。出典：[Models overview（モデルの一覧、Anthropic、英語）](https://platform.claude.com/docs/en/models/overview)、[Models（モデルの一覧、OpenAI、英語）](https://developers.openai.com/api/docs/models)

GitHub Copilot では、Google などの LLM も選択できる。

</div>

## 2.2 単価

単価は、最上位と最下位で80倍の差がある。次の表は、100万トークンあたりの単価である。

| 段階 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 1（最上位） | Fable 5.2：**8ドル / 40ドル** | Astra：**8ドル / 40ドル** |
| 2 | Opus 5.6：4ドル / 20ドル | Sol：2ドル / 10ドル |
| 3 | Sonnet 5.6：2ドル / 10ドル | Terra：1ドル / 5ドル |
| 4（最下位） | Haiku 5.5：**0.10ドル / 0.50ドル** | Luna：**0.10ドル / 0.50ドル** |

<div class="supplement" markdown>

入力が長いと単価が上がるモデルがある。

出典：[Pricing（料金、Anthropic、英語）](https://platform.claude.com/docs/en/about-claude/pricing)、[Pricing（料金、OpenAI、英語）](https://developers.openai.com/api/docs/pricing)

</div>

例えば、入力が10万トークン、出力が1万トークンのリクエストは、Fable 5.2 では1.2ドル、Haiku 5.5 では0.015ドルになる。

GitHub Copilot の単価も、上の表と同じである。

<div class="supplement" markdown>

出典：[Models and pricing for GitHub Copilot（モデルと料金、英語）](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

</div>

## 2.3 モデルの選択

モデルは、作業の難しさと量に合わせて選択する。公式の用途を `uart-driver` の作業に当てはめると、次のようになる。

| 作業 | 段階 | モデルの例 |
| --- | --- | --- |
| 受信データが欠落する原因を調査し、修正する | 2 | Opus 5.6、Sol |
| 大量の受信ログから、エラーの行を抽出する | 4 | Haiku 5.5、Luna |

迷う場合に最初に使うモデルとして、Anthropic は Opus 5.6 を、GitHub は GPT-6.1 Terra を勧めている。

<div class="key-message" markdown>

モデルは、**作業の難しさと量に合う段階**（1〜4）から選択する。

</div>
