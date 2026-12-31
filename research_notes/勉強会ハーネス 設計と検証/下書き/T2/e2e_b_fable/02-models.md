# 2. モデルの4段階

この章を読むと、モデル（この資料では、LLM のこと）の一覧に並ぶ名前の読み方と、作業に合うモデルの選び方がわかる。

## 2.1 モデルの名前は、段階と版でできている

Copilot のモデルの一覧には、32個のモデルが載っている[^supported]。多く見えるのは、いくつもの会社のモデルが、古い版と一緒に並んでいるからである。

OpenAI と Anthropic の主なモデルの名前は、「段階」と「版」に分けて読める。段階は、性能と単価の違いを表す。版は、新しさを表す。

<div class="fig fig-compare plain" markdown data-title="名前の読み方">

| モデルの名前 | 段階 | 版 |
| --- | --- | --- |
| GPT-6.2 Sol | Sol | 6.2 |
| Claude Opus 5.6 | Opus | 5.6 |

</div>

段階は、どちらの会社も4つである。

- OpenAI：Astra、Sol、Terra、Luna
- Anthropic：Fable、Opus、Sonnet、Haiku

版は、短い間に新しくなる。Claude の Opus と Sonnet は、2026年12月21日に新しい版が出たばかりである。覚えるなら、版の番号ではなく、段階の名前がよい。

## 2.2 段階ごとの用途は、公式に示されている

どちらの会社も、段階ごとに、向いている作業を公開している。次の表は、その要点を日本語にしたものである[^use]。この資料では、4つの段階を、単価の高い順に、1段目、2段目、3段目、4段目と呼ぶ。

| 段 | OpenAI | Anthropic |
| --- | --- | --- |
| 1段目 | **Astra**：最も難しいプロジェクト | **Fable**：高度な推論（答える前に考えること）と、何時間も続く作業 |
| 2段目 | **Sol**：コーディングをはじめとする、日常の仕事 | **Opus**：長く続くコーディング、大規模なリファクタリング、複雑なシステムの開発 |
| 3段目 | **Terra**：画像の読み取り、パソコンの画面の操作、自然な文章を書くこと | **Sonnet**：不具合の修正など、範囲の決まったコーディング |
| 4段目 | **Luna**：対象を絞った作業を、大量にこなすこと | **Haiku**：分類や抽出など、大量で、速さが要る作業 |

同じ段でも、2社の用途は同じではない。たとえば3段目は、Terra が画像と文章、Sonnet が範囲の決まったコーディングである。選ぶときは、段の番号だけでなく、用途も見る。

## 2.3 単価は、1段目と4段目で80倍違う

次の表は、各社の API（プログラムから LLM を呼び出す窓口）の単価である。単位は、100万トークンあたりの米ドルである。「入力」は LLM に渡す文章、「出力」は LLM が書く文章を指す。

| モデル | 会社 | 入力 | 出力 |
| --- | --- | --- | --- |
| GPT-6.3 Astra | OpenAI | 8.00 | 40.00 |
| GPT-6.2 Sol | OpenAI | 2.00 | 10.00 |
| GPT-6.1 Terra | OpenAI | 1.00 | 5.00 |
| GPT-6 Luna | OpenAI | 0.10 | 0.50 |
| Claude Fable 5.2 | Anthropic | 8.00 | 40.00 |
| Claude Opus 5.6 | Anthropic | 4.00 | 20.00 |
| Claude Sonnet 5.6 | Anthropic | 2.00 | 10.00 |
| Claude Haiku 5.5 | Anthropic | 0.10 から | 0.50 から |
| Gemini（4つのモデル） | Google | 0.30〜4.00 | 2.50〜20.00 |
| Grok 4.7 | xAI | 2.00 | 6.00 |

表の単価は、2026年12月31日に、各社の公式ページで確かめたものである（Grok 4.7 だけは、12月16日に確かめた）[^price]。入力がとても長いときは、単価が上がるモデルがある（OpenAI の4つのモデル、Claude Haiku 5.5、Grok 4.7）。表の単価は、上がる前のものである。Claude Haiku 5.5 は、入力が10万トークンを超えると上がるので、公式の表に合わせて「から」を付けた。

たとえば、10万トークンを渡して、1万トークンの答えを受け取るとする。Astra では1.2ドル、Luna では0.015ドルになる。ログの分類のような簡単な作業を1段目に頼み続けると、この差が積み重なる。

Copilot の料金も、モデルごとの単価と、使ったトークンの量で決まる。Copilot での単価は、公式の[「GitHub Copilot のモデルと価格設定」](https://docs.github.com/ja/copilot/reference/copilot-billing/models-and-pricing)に載っている。

## 2.4 2段目から始めて、作業に合わせて変える

迷ったら、2段目の Sol か Opus から始める。OpenAI も Anthropic も、多くの作業の出発点として、この段階を勧めているからである[^start]。よい結果が出なければ1段目に上げ、作業が簡単なら3段目や4段目に下げる。

次の表は、公式の用途を、組み込み機器の開発の作業に当てはめた目安である。

| 作業 | OpenAI | Anthropic |
| --- | --- | --- |
| ログから、受信エラーの行を抜き出して分類する | Luna | Haiku |
| 測定結果のグラフを読み取って、報告の文章を書く | Terra | Sonnet |
| 原因のわかっている不具合を直す | Sol | Sonnet |
| 原因のわからない不具合を、調べて直す | Sol | Opus |
| ドライバー全体を、大きく書き直す | Sol | Opus |
| 2段目では解けなかった、難しい問題を調べる | Astra | Fable |

## 2.5 この章のあとですること

1. モデルの一覧を開く。VS Code では、チャットの入力欄にある、モデルの選択欄から開く。Copilot CLI では、`/model` と入力する
2. いま使っているモデルの段階を、名前から読み取る
3. 次の作業を2.4の表に当てはめ、段階が合っていなければ切り替える

一覧に目当てのモデルがないときは、組織の管理者が、使えるモデルを制限していることがある。

[^supported]: [GitHub Docs「GitHub Copilot でサポートされている AI モデル」](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)、2026年12月31日取得。
[^use]: OpenAI は、各モデルのページ（英語）による。[Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)、[Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)、[Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)、[Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)。Anthropic は、[「Choosing the right model」（合うモデルの選び方、英語）](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)と[「Models overview」（モデルの概要、英語）](https://platform.claude.com/docs/en/models/overview)による。いずれも2026年12月31日取得。
[^price]: 単価のページ（英語）：[OpenAI](https://developers.openai.com/api/docs/pricing)、[Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)、[Google](https://aistudio.google.com/docs/pricing)、[xAI](https://docs.grok.com/developers/models/grok-4.7)。
[^start]: [OpenAI「Model selection」（モデルの選択、英語）](https://developers.openai.com/api/docs/guides/model-selection)、[Anthropic「Choosing the right model」（合うモデルの選び方、英語）](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)。OpenAI の[モデルの一覧のページ（英語）](https://developers.openai.com/api/docs/models)には、迷ったら Astra を使うという案内もある。
