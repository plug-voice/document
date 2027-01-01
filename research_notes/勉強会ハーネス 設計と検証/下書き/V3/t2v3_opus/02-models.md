# 2. LLM の4段階

OpenAI と Anthropic は、性能と単価の異なる4段階の主要なモデルを提供し、段階ごとの用途を公式に発表している。

## 2.1 公式の用途

上の段階のモデルは難しい作業に、下の段階のモデルは大量の作業に向いている。

| 段階 | OpenAI | Anthropic |
| --- | --- | --- |
| 1（最上位） | **GPT-6.3 Astra**<br>最も難しい作業向けの主力モデル | **Claude Fable 5.2**<br>高度な推論が必要な作業と、エージェントに長時間任せる作業 |
| 2 | **GPT-6.2 Sol**<br>コーディングなど、日常の作業向けの標準のモデル | **Claude Opus 5.6**<br>エージェントによる長時間のコーディングと、調査や資料作成などの知識労働 |
| 3 | **GPT-6.1 Terra**<br>画像の読み取り、画面の操作、自然な文章の作成に向いた高速なモデル | **Claude Sonnet 5.6**<br>速度と性能のバランスが最もよいモデル |
| 4（最下位） | **GPT-6 Luna**<br>内容が決まった作業を大量に処理するための、最も効率のよいモデル | **Claude Haiku 5.5**<br>分類、抽出、振り分けなど、大量で速さが必要な作業 |

<div class="supplement" markdown>

エージェントは、LLM がツールを使いながら作業を進める仕組みである（4章）。

</div>

## 2.2 単価

最上位と最下位の単価の差は、両社とも**80倍**である。料金は、LLM に入力したトークンと、LLM が出力したトークンの数で決まる。表の単価は「入力 / 出力」の順で、100万トークンあたりの金額である。

| 段階 | OpenAI | Anthropic |
| --- | --- | --- |
| 1（最上位） | GPT-6.3 Astra<br>$8 / $40 | Claude Fable 5.2<br>$8 / $40 |
| 2 | GPT-6.2 Sol<br>$2 / $10 | Claude Opus 5.6<br>$4 / $20 |
| 3 | GPT-6.1 Terra<br>$1 / $5 | Claude Sonnet 5.6<br>$2 / $10 |
| 4（最下位） | GPT-6 Luna<br>$0.10 / $0.50 | Claude Haiku 5.5<br>$0.10 / $0.50 |

<div class="supplement" markdown>

2027年1月1日時点の、入力が10万トークン以下の場合の単価である。GitHub Copilot でこれらのモデルを使うときの単価も、表と同額である。

</div>

表の単価で計算すると、入力が10万トークン、出力が1万トークンの作業の料金は、最上位のモデルで1.20ドル、最下位のモデルで0.015ドルになる。

## 2.3 段階の選択

モデルは、作業の難しさと量に合わせて選択する。次の表は、公式の用途を UART ドライバーの作業に当てはめた例である。

| 作業 | 段階 | 当てはまる公式の用途 |
| --- | --- | --- |
| 複数のドライバーが関係し、原因の見当が付かない不具合の調査 | 1 | 最も難しい作業、高度な推論が必要な作業 |
| 受信処理の不具合の調査と修正 | 2 | コーディング |
| 修正内容の報告書の作成 | 3 | 自然な文章の作成 |
| 大量の受信ログの分類 | 4 | 内容が決まった作業の大量の処理、分類 |

迷った場合に最初に使うモデルとして、OpenAI は GPT-6.3 Astra を、Anthropic は Claude Opus 5.6 を勧めている。

<div class="supplement" markdown>

詳細（英語）：[OpenAI のモデル一覧](https://developers.openai.com/api/docs/models)、[Anthropic のモデル一覧](https://platform.claude.com/docs/en/models/overview)、[GitHub Copilot の単価](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

</div>
