# 2. モデルの4段階

この章を読むと、Copilot の一覧に並ぶモデルの、どれを選べばよいかがわかる。

<div class="key-message" markdown>

モデルは、**作業の難しさ**に合う段階を選ぶ。<br>単価は、最上位と最下位で**80倍**違う。

</div>

## 2.1 Anthropic と OpenAI は、モデルを4段階で出している

一覧に並ぶ名前は、ばらばらに見えるが、決まりがある。Anthropic（Claude を出している会社）と OpenAI（GPT を出している会社）は、どちらもモデルを4段階に分けて出している。上の段階ほど、難しい作業に向き、単価が高い。

| 段階 | Anthropic | OpenAI |
| --- | --- | --- |
| 最上位 | Claude Fable 5.2 | GPT-6.3 Astra |
| 2番目 | Claude Opus 5.6 | GPT-6.2 Sol |
| 3番目 | Claude Sonnet 5.6 | GPT-6.1 Terra |
| 最下位 | Claude Haiku 5.5 | GPT-6 Luna |

名前のうち、Opus や Sol が段階を表し、5.6 や 6.2 の数字が版を表す。版は数週間から数か月で新しくなるが、段階の名前は続けて使われている。だから、**段階の名前を覚えておけば、一覧を読める**。

なお、Google の Gemini は、4段階ではなく3段階である。

## 2.2 段階ごとの用途は、公式に発表されている

どの段階を何に使うかは、各社が公式ページに書いている[^anthropic-models][^openai-models]。次の表は、その要約である。

| 段階 | Anthropic の公式の用途 | OpenAI の公式の用途 |
| --- | --- | --- |
| 最上位 | **Fable**：高度な推論（回答の前に考えること）と、長時間のエージェント作業（LLM が自分で手順を進める作業） | **Astra**：最も難しい仕事。複雑な推論とコーディング |
| 2番目 | **Opus**：エージェントによる長時間のコーディングと、知識を扱う仕事 | **Sol**：日常の仕事の標準。コーディングから、エージェントを大規模に動かす用途まで |
| 3番目 | **Sonnet**：速さと賢さの両立。範囲のはっきりしたコーディング | **Terra**：図や画面を見て考える作業、コンピューターの操作、自然な文章 |
| 最下位 | **Haiku**：分類、抽出、振り分けなど、速さが要る大量の作業 | **Luna**：範囲を絞った、大量の作業 |

**エージェント**は、ファイルを読んだりコマンドを実行したりしながら、自分で手順を進めるように動く LLM である。Copilot に「原因を調べて直して」と頼むと、裏の LLM は、このように動く。

同じ行に並ぶモデルが、同じ能力だという意味ではない。たとえば、同じ3番目の段階でも、Sonnet の主な用途は、不具合の修正などのコーディングで、Terra の主な用途は、図や画面を扱う作業である。

## 2.3 単価は、最上位と最下位で80倍違う

料金は、LLM に送ったトークン（**入力**）と、LLM が作ったトークン（**出力**）の量で決まる。次の表は、100万トークンあたりの公式の単価である[^anthropic-price][^openai-price]。

| 段階 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 最上位 | Fable：8ドル / 40ドル | Astra：8ドル / 40ドル |
| 2番目 | Opus：4ドル / 20ドル | Sol：2ドル / 10ドル |
| 3番目 | Sonnet：2ドル / 10ドル | Terra：1ドル / 5ドル |
| 最下位 | Haiku：0.10ドル / 0.50ドル | Luna：0.10ドル / 0.50ドル |

2026年12月31日に取得した、標準の単価である。1回に送る量がとても多いと、単価が上がるモデルもある。

**この8つのモデルは、Copilot の課金も同じ単価である**[^copilot-price]。Copilot は、使ったトークンの料金を AI クレジットに換算して数える。1クレジットは0.01ドルである。

`uart-driver` の調査で、ソースファイルとログを合わせて、10万トークンを LLM に送ったとする。1回送るときの入力の料金は、段階によって、次のように変わる。

<div class="fig fig-band" markdown data-title="10万トークンを1回送るときの、入力の料金（Anthropic の場合）">

- **Fable**
    - 入力：80クレジット
- **Opus**
    - 入力：40クレジット
- **Sonnet**
    - 入力：20クレジット
- **Haiku**
    - 入力：1クレジット

</div>

1章で見たとおり、履歴は毎回送り直されるので、この料金は送るたびにかかる。

## 2.4 2番目の段階から始めて、上げ下げする

4段階のどれにするかは、作業の難しさで決める。難しい作業を下の段階に任せると、やり直しが増えやすい。簡単な作業を上の段階に任せると、料金だけが増える。

`uart-driver` の仕事に当てはめると、次のようになる。公式の用途をもとに、この資料で割り当てたものである。

| 作業の例 | 選ぶ段階 | Anthropic / OpenAI |
| --- | --- | --- |
| 受信ログから、エラーの行を抜き出して分類する | 最下位 | Haiku / Luna |
| 原因がわかっている不具合を、`uart_rx.c` の中だけで直す | 3番目 | Sonnet / Terra |
| 受信データが欠ける原因を、いくつものファイルを読んで調べ、直す | 2番目 | Opus / Sol |
| 2番目の段階で調べても、原因がわからない | 最上位 | Fable / Astra |

**迷ったら、2番目の段階から始める**。Anthropic は、ほとんどの作業を Opus から始めるように勧めている。OpenAI も、モデルの選び方のページで、多くの用途では Sol から始めるように勧めている[^anthropic-choose][^openai-choose]。そこから、回答が不十分なら1つ上げ、十分なら、次の似た作業で1つ下げてみる。

契約のプランや、会社の管理者の設定によっては、使えないモデルがある。そのときは、使えるモデルの中から、近い段階を選ぶ。

## 2.5 やってみる：今のモデルの段階を確かめる

1. 今のモデルを確かめる。Copilot CLI では `/model` を実行する。VS Code では、チャットの入力欄にあるモデルの選択欄を見る
2. そのモデルが、2.1 の表のどの段階かを調べる
3. 次に頼む作業を、2.4 の表に当てはめる。段階が合っていなければ、同じ画面でモデルを切り替える

ログの整理のような簡単な作業があれば、それを最下位の段階で試すとよい。結果が十分なら、その作業は、これからも最下位の段階に任せられる。

[^anthropic-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（英語）。現行のモデルの一覧と、それぞれの用途がある。
[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（英語）。現行のモデルの一覧と、それぞれの用途がある。
[^anthropic-price]: Anthropic「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」（英語）。Haiku 5.5 は、入力が10万トークンを超えると、単価が上がる。
[^openai-price]: OpenAI「[Pricing](https://developers.openai.com/api/docs/pricing)」（英語）。4つのモデルとも、入力が27万2,000トークンを超えると、単価が上がる。
[^copilot-price]: GitHub Docs「[Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語）。Copilot で使えるモデルの単価の一覧がある。古い版のモデルには、Copilot での単価が、各社の単価と違うものもある。
[^anthropic-choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（英語）。作業の例から、モデルを選べる。
[^openai-choose]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（英語）。作業の例から、モデルを選べる。
