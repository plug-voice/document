# 2. モデルの4段階

この章を読むと、Copilot のモデルの一覧に並ぶ名前の読み方と、自分の作業に合うモデルの選び方がわかる。

<div class="key-message" markdown>

モデルは**4つの段階**に分けて見て、作業の難しさに合う段階を選ぶ。

</div>

## 2.1 モデルの名前は、段階と世代に分けて読む

Copilot の一覧に名前が多いのは、同じ段階のモデルが、新旧の世代で並んでいるからである。名前を「段階」（賢さと単価の違い）と「世代」（新しさの違い）に分けると、見るところが減る。

| 一覧に出る名前 | 段階 | 世代 |
| --- | --- | --- |
| Claude Opus 5.6 | Opus | 5.6 |
| Claude Opus 5.5 | Opus | 5.5 |
| GPT-6.3 Astra | Astra | 6.3 |
| GPT-6 Astra | Astra | 6 |

Claude は Anthropic 社の、GPT は OpenAI 社のモデルである。段階の名前は、次の4つずつを覚えればよい。

- **Anthropic**：Fable、Opus、Sonnet、Haiku
- **OpenAI**：Astra、Sol、Terra、Luna

選ぶときは、先に段階を決め、その中で数字の大きい（新しい）ものを選ぶ。新しい世代のほうが、単価が高いとは限らない。たとえば Astra は、GPT-6 より新しい GPT-6.3 のほうが、単価が安い。

世代は数週間から数か月で入れ替わるが、段階の名前はそれより長く使える。覚えるのは段階だけでよい。

## 2.2 各社は、段階ごとに用途と単価を公表している

次の2つの表は、2026年12月31日の時点で最新のモデルを、単価の高い順に並べたものである。用途は、公式の説明を日本語に訳して短くした。単価は、100万トークンあたりの金額（ドル）で、LLM に渡す文章（入力）と、LLM が書く文章（出力）に分かれている。Copilot で使うときの単価も、これと同じである。[^price]

**Anthropic**[^anthropic]

| モデル | 公式の用途 | 単価（入力 / 出力） |
| --- | --- | --- |
| Fable 5.2 | 難しい推論（答える前に考えること）と、AI が自分で進める、何時間も続く作業 | 8 / 40 |
| Opus 5.6 | 長く続くコーディング、大規模なリファクタリング | 4 / 20 |
| Sonnet 5.6 | 範囲のはっきりしたコーディング、不具合の修正 | 2 / 10 |
| Haiku 5.5 | 分類や抽出など、数が多く、速さが要る作業 | 0.10 / 0.50 |

**OpenAI**[^openai]

| モデル | 公式の用途 | 単価（入力 / 出力） |
| --- | --- | --- |
| GPT-6.3 Astra | 最も難しい仕事、複雑なコーディング | 8 / 40 |
| GPT-6.2 Sol | 日常の仕事、コードを書いてテストする作業 | 2 / 10 |
| GPT-6.1 Terra | 図や画面の読み取り、自然な文章を書くこと、範囲の狭い不具合の修正 | 1 / 5 |
| GPT-6 Luna | 範囲の決まった、数の多い作業 | 0.10 / 0.50 |

2社の段階は、上から順に1対1で対応するわけではない。Sol は上から2番目だが、単価は Sonnet と同じである。他社のモデルと比べるときは、順番ではなく、用途と単価を見る。

## 2.3 段階が違うと、同じ量でも費用は最大80倍違う

Copilot の費用は、使ったトークンの量に、モデルの単価を掛けて決まる。その金額を、AI クレジット（1クレジットは0.01ドル）に換算して、契約に含まれる毎月の枠から引く。[^price]

次の図は、LLM に5万トークンを渡し、5千トークンの答えを受け取ったときの消費を、2.2 の単価で計算したものである。

<div class="bars bars-focus" markdown>

| モデル | 消費する AI クレジット |
| --- | --- |
| Fable 5.2、GPT-6.3 Astra | <meter min="0" max="60" value="60"></meter> 60 |
| Opus 5.6 | <meter min="0" max="60" value="30"></meter> 30 |
| **Sonnet 5.6、GPT-6.2 Sol** | <meter min="0" max="60" value="15"></meter> 15 |
| **GPT-6.1 Terra** | <meter min="0" max="60" value="7.5"></meter> 7.5 |
| Haiku 5.5、GPT-6 Luna | <meter min="0" max="60" value="0.75"></meter> 0.75 |

</div>

いちばん上の段階は、いちばん下の段階の80倍の AI クレジットを使う。ログの分類のような簡単な作業まで上の段階に頼むと、枠が早くなくなる。

反対に、難しい不具合を下の段階に頼むと、直らないまま何度もやり直すことがある。そのため、いつも安いものを選ぶのではなく、作業に合わせて選ぶ。

なお、コードを書いている途中に出る補完は、AI クレジットを使わない。段階を選ぶのは、チャットや、エージェント（ファイルの書き換えやコマンドの実行まで進める AI）に頼むときである。

## 2.4 作業の難しさと広さで、段階を選ぶ

次の表は、2.2 の公式の用途を、組み込み機器の開発の作業に当てはめたものである。

<div class="rows-focus" markdown>

| 頼む作業 | Anthropic | OpenAI |
| --- | --- | --- |
| テストのログから、エラーの行を抜き出して分類する | Haiku | Luna |
| 回路図の画像から、ピンの接続を読み取る | Sonnet | Terra |
| **直す範囲がわかっている不具合を直す** | Sonnet | Terra |
| ドライバの全体を、新しいマイコンに合わせて書き直す | Opus | Astra |
| 原因のわからない不具合を、割り込みや DMA まで範囲を広げて、長時間調べる | Fable | Astra |

</div>

`spi-flash-driver` の不具合は、「書き込みの直後に読み出したとき」と場面が絞れていて、直す範囲も狭い。そこで、Sonnet か Terra を選ぶ。直してみて、原因がほかのドライバや割り込みにも広がっているとわかったら、上の段階に替える。

選ぶのに迷ったら、Anthropic なら Opus、OpenAI なら Sol から始める。どちらも、各社がモデルの選び方のページで、出発点として勧めている段階である。[^start]

## 2.5 この章を読んだら、すること

次に Copilot に作業を頼むとき、頼む前にモデルの一覧を開く。

1. 一覧を開く。VS Code では、チャットの入力欄にある、モデルの選択欄から開く。Copilot CLI では、`/model` と入力する。
2. これから頼む作業が、2.4 の表のどの行に近いかを決める。
3. その段階の中で、いちばん新しい世代のモデルを選ぶ。

選びたいモデルが一覧にないときは、契約のプランに含まれていないか、会社の管理者が有効にしていない可能性がある。特に Fable 5.2 と Opus 5.6 は、管理者が有効にするまで使えないことがある。[^supported] そのときは、一覧にある近い段階で始めるか、管理者に聞く。

合う段階を選んでも、長く会話を続けると、答えは悪くなる。[3章](03_context_window.md)で、その理由と直し方を説明する。

[^price]: GitHub「[Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語、2026-12-31 確認）。一度に渡す文章がとても長いとき（Haiku 5.5 は10万トークン、OpenAI の4つは27万2千トークンを超えたとき）は、単価が上がる。
[^anthropic]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」（英語、2026-12-31 確認）
[^openai]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」「[Pricing](https://developers.openai.com/api/docs/pricing)」（英語、2026-12-31 確認）
[^start]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」、OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（英語、2026-12-31 確認）
[^supported]: GitHub「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（英語、2026-12-31 確認）
