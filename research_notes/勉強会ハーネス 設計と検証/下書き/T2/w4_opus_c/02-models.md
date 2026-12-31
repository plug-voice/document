# 2 各社の LLM

この章を読むと、OpenAI と Anthropic のモデルがどう分かれているかと、自分の作業にどれを選べばよいかがわかる。

## 2.1 OpenAI と Anthropic は、モデルを4段階で出している

2社とも、性能と単価の違う4つのモデルを並べ、それぞれの用途を公式に説明している。上の段階ほど難しい作業に向き、単価が高い。どちらの会社のモデルも、Copilot で選べる。

単価は、100万トークンあたりのドルである。入力は LLM に送る量、出力は LLM が書く量を指す。

**OpenAI**[^openai-models]

| 段階 | モデル | 公式の用途（要旨） | 入力 | 出力 |
| --- | --- | --- | --- | --- |
| 1（最上位） | GPT-6.3 Astra | 最も難しい仕事 | $8 | $40 |
| 2 | GPT-6.2 Sol | コーディングからエージェントまで、日常の作業 | $2 | $10 |
| 3 | GPT-6.1 Terra | 画像の読み取り、正確な画面操作、自然な文章 | $1 | $5 |
| 4 | GPT-6 Luna | 範囲の決まった、大量の作業 | $0.10 | $0.50 |

**Anthropic**[^anthropic-models]

| 段階 | モデル | 公式の用途（要旨） | 入力 | 出力 |
| --- | --- | --- | --- | --- |
| 1（最上位） | Claude Fable 5.2 | 高度な思考と、長時間のエージェント作業 | $8 | $40 |
| 2 | Claude Opus 5.5 | 長く続くコーディングと、知識を使う作業 | $4 | $20 |
| 3 | Claude Sonnet 5.5 | 速さと賢さの両立。不具合の修正など、範囲の決まった作業 | $2 | $10 |
| 4 | Claude Haiku 5.5 | 分類、抽出など、大量で速さが要る作業 | $0.10 | $0.50 |

用途は目安であり、ほかの作業に使えないという意味ではない。名前の数字は世代を表し、段階ごとに別々に新しくなる。覚えるなら、数字ではなく Sol や Opus といった段階の名前がよい。

## 2.2 段階を1つ間違えると、費用が何倍も変わる

Copilot の費用は、使ったトークンの数に、モデルごとの単価を掛けて決まる。単価は、2.1 の表と同じである[^copilot-price]。結果は AI クレジットという単位で引かれ、1クレジットは0.01ドルに当たる。

たとえば、ドライバーのソースとログを合わせて5万トークン送り、5千トークンの答えを受け取ると、1回の費用は次のようになる。

<div class="bars" markdown>

| モデル | 1回の費用（AI クレジット） |
| --- | --- |
| Fable、Astra | <meter min="0" max="60" value="60"></meter> 60 |
| Opus | <meter min="0" max="60" value="30"></meter> 30 |
| Sonnet、Sol | <meter min="0" max="60" value="15"></meter> 15 |
| Terra | <meter min="0" max="60" value="7.5"></meter> 7.5 |
| Haiku、Luna | <meter min="0" max="60" value="0.75"></meter> 0.75 |

</div>

最上位と最下位の差は80倍である。しかも、Copilot は1つの依頼の中で、LLM を何度も呼び出す（5章で説明する）。1回の差は小さくても、依頼が終わるまでには大きな差になる。

会社の契約（Business と Enterprise）では、クレジットの枠を組織の全員で共有する[^copilot-org]。ログの整理に最上位のモデルを使い続けると、難しい不具合を調べたい人の枠を減らすことになる。

## 2.3 迷ったら2番目の段階から始め、作業に合わせて上げ下げする

OpenAI は Sol から、Anthropic は Opus から始めることを勧めている[^select]。どちらも2番目の段階である。最上位は、2番目で足りないときに使う。

始めたあとは、作業の難しさで段階を変える。組み込みの開発なら、次のように分けられる。

| 段階 | 作業の例 | 理由 |
| --- | --- | --- |
| 4（Luna、Haiku） | 試験のログを、エラーの種類ごとに分ける | 判断が単純で、量が多い |
| 3（Terra、Sonnet） | 1つのファイルの不具合を直す。関数の単体テストを書く | 直す範囲が決まっている |
| 2（Sol、Opus） | 複数のモジュールにまたがる変更をする。ドライバーを設計する | 広い範囲のつながりを考える必要がある |
| 1（Astra、Fable） | 2番目の段階で調べても、タスク間の競合の原因がわからない | 2番目では足りないと確かめられた |

GitHub は、迷ったら3番目の Terra から始めるよう案内している[^github-select]。費用を抑えたいときや、範囲の狭い作業が多いときは、3番目から始めて、足りなければ上げてもよい。

## 2.4 段階を上げる前に、考える量を増やす

最近のモデルは、答える前に考える。どれくらい考えるかは、**effort**（考える量）という設定で変えられる。同じモデルでも、effort を上げると、よく考えてから答える。

答えが物足りないとき、すぐに上の段階へ替えたくなるが、Anthropic は、effort を調整するほうがよい手であることが多いと述べている[^effort]。そこで、次の順に試す。

<div class="fig fig-flow" markdown data-title="答えが物足りないときに試す順番">

1. **渡す情報を足す**：仕様、ログ、関係するファイルが抜けていないかを確かめる
2. **effort を上げる**：同じモデルのまま、考える量を増やす
3. **段階を上げる**：それでも足りなければ、1つ上のモデルにする

</div>

考える過程も出力として数えるので、effort を上げると費用が増える。いつも最大にするのではなく、必要な質に届く中で、いちばん軽い設定を使う。

effort は、VS Code ではモデルの選択欄で、モデル名の横から選ぶ。Copilot CLI では、`/model` でモデルと一緒に選ぶ[^operation]。

## 2.5 この章を読んだらすること

1. Copilot のモデルの選択欄（Copilot CLI では `/model`）を開き、今使っているモデルが、どの段階かを確かめる。会社の管理者が止めているモデルは、選べないことがある。
2. 今日の作業を1つ選び、2.3 の表で段階を決めて、そのモデルで頼む。
3. 答えが足りなかったら、2.4 の順に試し、どこで足りたかをメモする。次に同じ種類の作業をするときの出発点になる。

[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」「[Pricing](https://developers.openai.com/api/docs/pricing)」（英語、2026年12月16日確認）。入力がとても長いときは、単価が上がる。
[^anthropic-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」（英語、2026年12月16日確認）。Haiku は、入力が長いときに単価が上がる。
[^copilot-price]: GitHub Docs「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語、2026年12月16日確認）。Copilot で選べるモデルの単価がすべて載っている。Google などほかの会社のモデルも選べ、段階の数は会社によって違う。前と同じ内容を送った分は安くなるが、この節の計算には入れていない。
[^copilot-org]: GitHub Docs「[Usage-based billing for organizations and enterprises](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises)」（英語）。
[^select]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」、Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（どちらも英語）。OpenAI のモデルの一覧のページだけは、迷ったら Astra と案内している。この資料では、選び方を専門に説明するページに従った。
[^github-select]: GitHub Docs「[AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)」（英語）。
[^effort]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（英語）。
[^operation]: VS Code Docs「[Language models](https://code.visualstudio.com/docs/copilot/customization/language-models)」、GitHub Docs「[CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)」（どちらも英語）。
