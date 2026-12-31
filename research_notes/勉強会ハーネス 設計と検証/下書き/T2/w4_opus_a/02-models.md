# 2 各社の LLM

この章を読むと、OpenAI と Anthropic のモデルの違いと単価がわかり、作業に合うモデルを選べるようになる。

<div class="key-message" markdown>

迷ったら、上から**2番目の段階**から始める。

</div>

## 2.1 OpenAI と Anthropic は、4段階のモデルを出している

どちらの会社も、性能と価格の違う4つのモデルを出し、それぞれの用途を公式に発表している。次の表は、上ほど高性能で、単価も高い。

**Anthropic（Claude）**[^anthropic-models]

| モデル | 公式の用途 |
| --- | --- |
| Fable 5.2 | 高度な推論と、長時間のエージェント作業 |
| Opus 5.5 | 長時間のコーディングと、知識を使う作業 |
| Sonnet 5.5 | 速さと賢さの両立。範囲の決まった作業 |
| Haiku 5.5 | 分類や抽出など、大量で速さが要る作業 |

**OpenAI（GPT）**[^openai-models]

| モデル | 公式の用途 |
| --- | --- |
| GPT-6.3 Astra | 最も難しい作業 |
| GPT-6.2 Sol | コーディングを含む、日常の作業 |
| GPT-6.1 Terra | 画像の読み取り、画面の操作、自然な文章 |
| GPT-6 Luna | 範囲の決まった、大量の作業 |

「エージェント作業」とは、LLM がファイルを読む、ビルドするといった操作を、自分で続けて進める作業である。

2つの表の同じ行のモデルが、同じ性能という意味ではない。また、段階の数は会社によって違い、Google の Gemini 4 は3段階である。

## 2.2 単価は、最上位と最下位で80倍違う

Copilot の料金は、使ったトークンの数に、モデルごとの単価を掛けて決まる。支払いの単位は**AI クレジット**で、1クレジットは0.01ドルである。[^copilot-price]

単価は、入力（LLM に送る文章）と出力（LLM が作る文章）で違う。次の表の右端は、LLM を1回呼び、5万トークンを送って5,000トークンが返ってきたときの費用である。

| モデル | 入力の単価 | 出力の単価 | 1回の費用の例 |
| --- | --- | --- | --- |
| Fable 5.2 | 8ドル | 40ドル | 60クレジット |
| Opus 5.5 | 4ドル | 20ドル | 30クレジット |
| Sonnet 5.5 | 2ドル | 10ドル | 15クレジット |
| Haiku 5.5 | 0.10ドル | 0.50ドル | 0.75クレジット |
| GPT-6.3 Astra | 8ドル | 40ドル | 60クレジット |
| GPT-6.2 Sol | 2ドル | 10ドル | 15クレジット |
| GPT-6.1 Terra | 1ドル | 5ドル | 7.5クレジット |
| GPT-6 Luna | 0.10ドル | 0.50ドル | 0.75クレジット |

単価は、100万トークンあたりの金額である。費用の例は単価からの計算で、割引は入れていない。

1つの依頼で、Copilot は LLM を何回も呼ぶ（理由は[5章](05-harness.md)で説明する）。上の表の差は、呼んだ回数だけ広がる。そのため、簡単な作業まで最上位のモデルに任せると、結果はほとんど変わらないのに、費用だけが増える。

なお、入力中に出るコード補完は、AI クレジットを使わない。

## 2.3 作業の難しさで、段階を選ぶ

段階は、作業の範囲がどれだけ決まっているかで選ぶ。何を直すかが決まっている作業は、下の段階でもできる。原因を探すところから任せる作業には、上の段階が要る。

| 作業の例 | Anthropic | OpenAI |
| --- | --- | --- |
| 大量のログを、エラーの種類ごとに分類する | Haiku | Luna |
| CRC を計算する関数に、単体テストを足す | Sonnet | Terra |
| 通信の取りこぼしの原因を探して直す | Opus | Sol |
| Opus や Sol で解けない不具合を調べる | Fable | Astra |

この割り当ては、公式の用途を、組み込み開発の作業に当てはめたものである。

どれにするか迷ったら、Opus か Sol から始める。両社とも、モデルの選び方の説明で、この2つを出発点に勧めている。[^choose-anthropic][^choose-openai] 結果に余裕があれば1つ下げ、足りなければ1つ上げる。

費用を抑えたいときは、Terra から始めてもよい。GitHub は、迷ったら Terra から始めるよう勧めている。[^choose-github]

## 2.4 段階を上げる前に、考える深さを上げる

多くのモデルは、回答する前に「考える」。どれくらい深く考えるかの設定を、**effort** という。

結果が足りないときは、モデルを替える前に、同じモデルで effort を1つ上げてみる。Anthropic は、モデルを替えるより effort の調整のほうが良いことが多いと説明している。[^choose-anthropic] 単価を変えずに、足りない分だけ考えさせることができるからである。

ただし、考えた分のトークンも、出力として料金がかかる。関数の名前を変えるような作業では、effort を上げても費用が増えるだけである。いつも最大にしておくのではなく、足りないときに上げる。

<div class="fig fig-flow" markdown data-title="結果が足りないときの順番">

1. **依頼文を直す**：足りない情報や条件を書き足す
2. **effort を上げる**：同じモデルで、深く考えさせる
3. **段階を上げる**：Opus から Fable、Sol から Astra に替える

</div>

## 2.5 この章を読んだらすること

いま自分が使っているモデルを確かめ、次の作業に合わせて選び直す。

- **VS Code**：チャットの入力欄にあるモデルの名前を選ぶ。effort は、一覧のモデル名の横から選ぶ[^vscode-models]
- **Copilot CLI**：`/model` と入力する

一覧に出ないモデルは、会社の管理者が使えない設定にしている場合がある。

[^anthropic-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（英語。モデルの一覧と用途。2026年12月16日確認）
[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（英語。モデルの一覧。各モデルのページに用途がある。2026年12月16日確認）
[^copilot-price]: GitHub Docs「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語。Copilot で使えるモデルの単価の表。最新の単価はここで確かめる。2026年12月16日確認）
[^choose-anthropic]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（英語。モデルと effort の選び方。2026年12月16日確認）
[^choose-openai]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（英語。モデルと effort の選び方。2026年12月16日確認）
[^choose-github]: GitHub Docs「[AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)」（英語。作業の種類ごとのおすすめ。2026年12月16日確認）
[^vscode-models]: VS Code Docs「[Language models](https://code.visualstudio.com/docs/copilot/customization/language-models)」（英語。モデルと effort を切り替える画面の説明。2026年12月16日確認）
