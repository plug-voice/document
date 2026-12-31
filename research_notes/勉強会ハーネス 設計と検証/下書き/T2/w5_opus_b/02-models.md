# 2. 各社の LLM

この章を読むと、Anthropic と OpenAI が出している4段階のモデルの用途と単価がわかり、自分の作業に合うモデルを選べるようになる。なお、各社が名前を付けて提供している1つ1つの LLM を、この資料では「モデル」と呼ぶ。

!!! note "モデル名と単価は、2026年12月16日時点のものである"
    新しいモデルは、数週間ごとに出る。番号よりも、段階の名前（Opus、Sol など）と選び方を覚えておくと、長く使える。

## 2.1 2社とも、4段階のモデルを出している

Anthropic と OpenAI は、性能と価格の違う4段階のモデルを出し、それぞれの用途を公式に発表している。どちらの表も、上ほど高性能で高く、下ほど安い。

**Anthropic（Claude）**[^claude]

| モデル | 公式の用途（要旨） |
| --- | --- |
| Fable 5.2 | 高度な推論と、長時間のエージェント作業 |
| Opus 5.5 | 長時間のコーディングと、知識を使う作業 |
| Sonnet 5.5 | 速さと賢さの両立。範囲のはっきりした作業 |
| Haiku 5.5 | 分類や抽出など、大量で速さが要る作業 |

**OpenAI（GPT）**[^gpt]

| モデル | 公式の用途（要旨） |
| --- | --- |
| GPT-6.3 Astra | 最も難しい作業 |
| GPT-6.2 Sol | コーディングなど、日常の作業 |
| GPT-6.1 Terra | 画像の読み取り、画面の操作、自然な文章 |
| GPT-6 Luna | 範囲を絞った、大量の作業 |

表にある「エージェント」は、LLM がファイルを読む、コマンドを実行するといった手順を重ねて、作業を進める使い方のことである。Copilot のエージェントモードや Copilot CLI が、これに当たる。

Copilot では、Google などのモデルも選べる。4段階なのは、この2社の話である。

## 2.2 いちばん上といちばん下では、単価が80倍違う

LLM の単価は、送った量（入力）と、LLM が書いた量（出力）のそれぞれに、100万トークンあたりのドルで決まっている。Copilot も、この単価で計算し、**AI クレジット**（1クレジット＝0.01ドル）を消費する[^price]。

次の表の右端は、入力が10万トークン、出力が1万トークンの作業を1回したときの費用を、計算した例である。

| モデル | 入力の単価 | 出力の単価 | 作業1回の例 |
| --- | --- | --- | --- |
| Fable 5.2、Astra | 8ドル | 40ドル | 120クレジット |
| Opus 5.5 | 4ドル | 20ドル | 60クレジット |
| Sonnet 5.5、Sol | 2ドル | 10ドル | 30クレジット |
| Terra | 1ドル | 5ドル | 15クレジット |
| Haiku 5.5、Luna | 0.10ドル | 0.50ドル | 1.5クレジット |

同じ作業でも、選ぶモデルで費用が大きく変わる。ビルドの警告を分類するような単純な作業を Fable に頼むと、Haiku で足りたはずの作業に80倍を払うことになる。逆に、難しい不具合の調査を Haiku に頼み、何度もやり直せば、安さは消えてしまう。

## 2.3 作業の難しさから、最初のモデルを選ぶ {#first-model}

迷ったら、**Claude なら Opus、GPT なら Sol** から始める。どちらも、その会社がモデルの選び方のページで、出発点として勧めているモデルである[^start]。作業の難しさがはっきりしているときは、次の表を目安にする。公式の用途を、組み込み機器の開発の作業に当てはめたものである。

<div class="wrap-first" markdown>

| 作業の例 | Claude | GPT |
| --- | --- | --- |
| ビルドの警告を、種類ごとに分ける | Haiku | Luna |
| 原因のわかっているバグを直し、単体テストを足す | Sonnet | Sol |
| オシロスコープの画面の画像から、波形を説明させる | Sonnet | Terra |
| 複数のモジュールにまたがるリファクタリングをする | Opus | Sol |
| 再現しにくい不具合を、ドライバーからアプリまで追う | Opus（足りなければ Fable） | Astra |

</div>

選ぶときに見るのは、「手順が決まっているか」と「考える範囲が広いか」である。手順が決まっていて範囲が狭いほど下の段階で足り、原因がわからず範囲が広いほど上の段階が要る。

## 2.4 段階を変える前に、考える深さを変える

結果が物足りないとき、すぐに上の段階へ変える必要はない。同じモデルのまま、**考える深さ（effort）**を上げる方法がある。

最近の LLM は、答える前に、手順を考えたり、答えを見直したりする。effort は、この考える量を、`low`、`medium`、`high` などで指定する設定である。Anthropic は、モデルを変えるより effort を調整するほうが、よい手段であることが多いと説明している[^effort]。

たとえば、割り込みとタスクの競合の原因を Opus に聞き、答えが表面的だったとする。まず effort を `high` に上げて聞き直し、それでも足りなければ Fable に変える。

考えた分のトークンも、出力として課金される。いつも最大にするのではなく、足りないときだけ上げる。

## 2.5 この章を読んだらすること

Copilot で、モデルと effort を選ぶ場所を確かめる。

| すること | VS Code | Copilot CLI |
| --- | --- | --- |
| モデルを選ぶ | チャットの入力欄にあるモデル名を押す | `/model` と入力する |
| effort を選ぶ | モデル名の横の矢印を押す | `/model` で、モデルと一緒に選ぶ |

次に、今日の作業を1つ選び、2.3 の表で最初のモデルを決めて使ってみる。一覧に出てこないモデルは、組織の管理者が使えないように設定していることがある。

[^claude]: [Anthropic のモデル一覧](https://platform.claude.com/docs/en/models/overview)、[モデルの選び方](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)（どちらも英語）。
[^gpt]: [OpenAI のモデル一覧](https://developers.openai.com/api/docs/models)（英語）。
[^price]: [GitHub の料金の説明](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)（英語）。表は標準の単価である。作業1回の例は、この資料での計算で、同じ内容を送り直したときの割引は入れていない。
[^start]: Claude は [Anthropic の選び方](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)、GPT は [OpenAI の選び方](https://developers.openai.com/api/docs/guides/model-selection)（どちらも英語）による。別の出発点を勧めるページもあり、[GitHub のモデルの比較](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)（英語）は、迷ったら Terra としている。
[^effort]: [Anthropic のモデルの選び方](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)（英語）。
