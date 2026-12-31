# 2. 各社の LLM

この章を読むと、Anthropic と OpenAI のモデルの4つの段階について、公式の用途と単価がわかる。自分の作業を、どのモデルで始めるかを決められるようになる。

<div class="key-message" markdown>
上から2番目で始める。足りなければ、**段階より先に effort を上げる。**
</div>

モデル名と単価は、2026年12月16日に調べたものである。数週間で新しい版に替わることがあるので、使うときは、リンク先で最新の値を確かめる。

## 2.1 Anthropic と OpenAI は、4段階のモデルを出している

作業には、難しいものと、簡単だが数が多いものがある。すべてを最も賢いモデルに任せると、費用がかかりすぎる。そこで両社は、賢さと単価の違うモデルを4段階で用意し、それぞれの用途を公式に示している。

次の2つの表は、単価の高い順に並べてある。右端の列は、公式の用途に合わせてこの資料で考えた例である。

**Anthropic のモデル（Claude）**[^claude-models]

| モデル | 公式の用途 | 組み込み開発での例 |
| --- | --- | --- |
| Fable 5.2 | 高度な推論と、長時間のエージェント作業 | 複数の RTOS タスクにまたがる、再現条件のわからない不具合の調査 |
| Opus 5.5 | 長時間のコーディングと、知識を使う作業 | ドライバ層の設計から実装、テストまで |
| Sonnet 5.5 | 速さと賢さの、最もよい組み合わせ | 原因のわかっているバグの修正、関数の追加 |
| Haiku 5.5 | 分類や抽出など、大量で速さが必要な作業 | 数百件のログや静的解析の警告の分類 |

**OpenAI のモデル（GPT）**[^openai-models]

| モデル | 公式の用途 | 組み込み開発での例 |
| --- | --- | --- |
| GPT-6.3 Astra | 最も難しい作業 | 複数の RTOS タスクにまたがる、再現条件のわからない不具合の調査 |
| GPT-6.2 Sol | コーディングなど、日常の作業 | ドライバの実装、バグの修正、テストの追加 |
| GPT-6.1 Terra | 画像の読み取り、画面の操作、自然な文章 | タイミングチャートの画像の読み取り、手順書の下書き |
| GPT-6 Luna | 範囲を絞った、大量の作業 | 数百件のログや静的解析の警告の分類 |

表の「エージェント」は、LLM がファイルの読み書きやコマンドの実行を繰り返しながら、作業を進める使い方である。

公式の用途は、選ぶときの出発点であり、利用の制限ではない。また、4段階なのはこの2社の場合である。GitHub Copilot の料金表は、各社のモデルを Powerful、Versatile、Lightweight の3つに分類している[^copilot-price]。

## 2.2 単価は、最上位と最下位で80倍違う

Copilot の料金は、使ったトークンの量に、モデルごとの単価を掛けて決まる。計算した料金は、AI クレジット（1クレジットは0.01ドル）で数える[^copilot-price]。

次の表は、100万トークンあたりの単価である。入力は LLM に送る分、出力は LLM が作る分を指す。Copilot での単価は、各社が直接売る場合と同じである。

| 単価の順 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 1番目 | Fable 5.2：8ドル / 40ドル | Astra：8ドル / 40ドル |
| 2番目 | Opus 5.5：4ドル / 20ドル | Sol：2ドル / 10ドル |
| 3番目 | Sonnet 5.5：2ドル / 10ドル | Terra：1ドル / 5ドル |
| 4番目 | Haiku 5.5：0.10ドル / 0.50ドル | Luna：0.10ドル / 0.50ドル |

同じ作業でも、どのモデルを選ぶかで、消費するクレジットはこれだけ変わる。次の図は、入力10万トークン、出力1万トークンの作業を、単価だけで計算した値である。

<div class="bars" markdown>

| モデル | 消費するクレジット |
| --- | --- |
| Fable 5.2、Astra | <meter min="0" max="120" value="120"></meter>120 |
| Opus 5.5 | <meter min="0" max="120" value="60"></meter>60 |
| Sonnet 5.5、Sol | <meter min="0" max="120" value="30"></meter>30 |
| Terra | <meter min="0" max="120" value="15"></meter>15 |
| Haiku 5.5、Luna | <meter min="0" max="120" value="1.5"></meter>1.5 |

</div>

ただし、1回の安さだけでは決めない。安いモデルで何度もやり直せば、その分のトークンも料金になる。比べるのは、作業が終わるまでの合計である。

## 2.3 迷ったら、Opus か Sol で始める

Anthropic と OpenAI は、モデルの選び方のページで、どちらも上から2番目の段階から始めるよう勧めている。

- **Anthropic**：ほとんどの作業は、Opus 5.5 から始める[^claude-choose]
- **OpenAI**：ほとんどの作業は、GPT-6.2 Sol から始める[^openai-choose]

最上位から始めないのは、2番目の段階で足りる作業が多く、足りるなら費用が半分以下で済むからである。最下位から始めないのは、設計や不具合の調査では、やり直しが増えやすいからである。

最初から別の段階を選んでよいのは、作業の性質がはっきりしているときである。

- **定型で数が多い作業**：Haiku か Luna で始める。例は、警告の一覧を種類ごとに分ける作業である
- **範囲と直し方が決まっている作業**：Sonnet で始める。例は、戻り値の確認漏れを直す作業である
- **画像を読む作業**：Terra で始める。例は、オシロスコープの画面から波形の乱れを探す作業である

## 2.4 足りないときは、段階を替える前に effort を上げる

effort は、LLM が答える前にどれだけ考えるかの設定である。同じモデルのまま、考える量だけを変えられる。Anthropic は、モデルを替えるより effort を調整するほうがよい場合が多いと述べている[^claude-choose]。

結果が足りないときは、次の順に試す。

<div class="fig fig-flow" markdown data-title="結果が足りないときの順番">

1. **情報を足す**：渡していない規約、ヘッダー、エラーの全文がないかを見直す
2. **effort を上げる**：同じモデルで、もっと考えさせる
3. **段階を上げる**：Opus なら Fable、Sol なら Astra に替える

</div>

最初に情報を見直すのは、渡していない情報は、どれだけ賢いモデルでも知らないからである（[1.3](01-llm.md#13)）。

effort も、上げるほどよいわけではない。考えた分も出力のトークンとして料金になり、時間もかかる。GitHub も、普段は通常の設定を使い、複雑な作業でだけ上げるよう勧めている[^copilot-models]。結果に満足できたら、次は1つ下げて試す。

モデルと effort は、次の場所で変える。

| 使うツール | 変え方 |
| --- | --- |
| VS Code | チャットの入力欄のモデル名を押して選ぶ。effort は、モデル名の横の矢印から選ぶ[^vscode-models] |
| Copilot CLI | `/model` を入力して選ぶ[^cli-ref] |

選びたいモデルが出ないときは、組織の管理者が使えるモデルを制限していることがある。

## 2.5 この章のあとにすること

1. VS Code か Copilot CLI でモデルの一覧を開き、Opus か Sol が使えるかを確かめる
2. 今週の作業を1つ選び、Opus か Sol の通常の effort で頼む
3. 同じ種類の作業を、次は1つ下の段階で頼み、結果が足りるかを比べる。足りるなら、その作業は下の段階で続ける

[^claude-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（英語）
[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（英語）
[^copilot-price]: GitHub「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語）
[^claude-choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（英語）
[^openai-choose]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（英語）
[^copilot-models]: GitHub「[GitHub Copilot でサポートされている AI モデル](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)」
[^vscode-models]: VS Code「[Language models in VS Code](https://code.visualstudio.com/docs/copilot/customization/language-models)」（英語）
[^cli-ref]: GitHub「[Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)」（英語）
