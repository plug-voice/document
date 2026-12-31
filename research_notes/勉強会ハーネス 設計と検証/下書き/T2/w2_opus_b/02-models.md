# 2 各社の LLM

<div class="key-message" markdown>

**標準のモデルから始めて**、足りないときだけ上げます。単価の差は、最大80倍です。

</div>

## Anthropic と OpenAI は、4段階で出している

どちらの会社も、性能と価格の違う4つのモデルを並べ、それぞれの用途を公式に発表しています。表の上ほど、単価の高いモデルです。

単価は、100万トークンあたりのドルです。「入力」は LLM が読む量に、「出力」は LLM が書く量にかかります。Copilot で使うときの単価も、この表と同じです。[^copilot-price]

### Anthropic（Claude）

| モデル | 公式の用途（要旨） | 入力 | 出力 |
| --- | --- | --- | --- |
| Fable 5.2 | 難しい思考が要る作業、何時間も続くエージェント作業 | $8 | $40 |
| Opus 5.5 | 長く続くコーディング、大規模なリファクタリング | $4 | $20 |
| Sonnet&nbsp;5.5 | 速さと賢さの両立。バグ修正など、範囲の決まった作業 | $2 | $10 |
| Haiku 5.5 | 分類や抽出など、大量で速さが要る作業 | $0.10 | $0.50 |

出典：用途と単価[^anthropic-models][^anthropic-price]

### OpenAI（GPT）

| モデル | 公式の用途（要旨） | 入力 | 出力 |
| --- | --- | --- | --- |
| GPT-6.3 Astra | 最も難しい作業 | $8 | $40 |
| GPT-6.2 Sol | コーディングなど、日常の作業全般 | $2 | $10 |
| GPT-6.1 Terra | 画像の読み取り、画面の操作、自然な文章 | $1 | $5 |
| GPT-6 Luna | 範囲を絞った、大量の作業 | $0.10 | $0.50 |

出典：用途と単価[^openai-models][^openai-price]

用途は、選び始めるときの目安です。ほかの作業に使ってはいけない、という意味ではありません。

!!! info "ほかの会社のモデルと、Copilot の分類"

    「4段階」は、Anthropic と OpenAI の場合です。Google の Gemini 4 は、Carbon、Neon、Hydrogen の3つです。[^google]

    Copilot では、Google、Microsoft、Moonshot AI、xAI のモデルも選べます。[^supported]

    Copilot は、各社のモデルを次の3つに分類しています。[^copilot-price]

    | Copilot の分類 | 当てはまるモデル |
    | --- | --- |
    | Powerful（高性能） | Fable、Opus、Astra、Sol |
    | Versatile（汎用） | Sonnet、Terra |
    | Lightweight（軽量） | Haiku、Luna |

## Copilot では、読み書きした量だけ料金がかかる

Copilot は2026年6月から、使ったトークンの量で課金しています。単位は **AI クレジット**で、1クレジットは0.01ドルです。[^billing]

例として、LLM が5万トークンを読み、2,000トークンを書いた場合を計算します。

<div class="bars" markdown>

| モデル | 1回の呼び出しで使う AI クレジット |
| --- | --- |
| Fable 5.2、Astra | <meter min="0" max="48" value="48"></meter> 48 |
| Opus 5.5 | <meter min="0" max="48" value="24"></meter> 24 |
| Sonnet 5.5、Sol | <meter min="0" max="48" value="12"></meter> 12 |
| Terra | <meter min="0" max="48" value="6"></meter> 6 |
| Haiku 5.5、Luna | <meter min="0" max="48" value="0.6"></meter> 0.6 |

</div>

この例は、単価の表からの計算です。同じ内容を読み直すときの割引（キャッシュ）は含めていません。

- 人が1回頼む間に、LLM は何度も呼び出されます（5章）。実際の料金は、その合計です。
- 入力がとても長いと、単価が上がるモデルがあります。Haiku 5.5 は入力が10万トークンを超えると、入力も出力も5倍です。OpenAI の4つは27万2,000トークンを超えると、入力が2倍、出力が1.5倍です。[^copilot-price]
- エディターでのコード補完は、AI クレジットを使いません。[^copilot-price]
- 会社の契約（Business、Enterprise）では、クレジットの枠を組織で共有します。[^org-billing]
- 会社の契約では、管理者の設定によって、選べないモデルもあります。[^org-models]

## 選び方：モデルより先に、考える深さを上げる

モデルとは別に、回答の前にどれだけ考えるかも選べます。これを **effort** と呼びます。上げるほどよく考えますが、使うトークンも増えます。

Anthropic は、モデルを替えるより effort を調整するほうがよいことが多い、と説明しています。OpenAI は、必要な品質に届く、いちばん軽い設定を勧めています。[^anthropic-choose][^openai-choose]

そこで、次の順に試します。

<div class="fig fig-flow" markdown data-title="モデルを選ぶ順番">

1. **標準で始める**：下の表のモデルを、effort を変えずに使う
2. **effort を上げる**：考えが浅いと感じたら、同じモデルのまま上げる
3. **段階を上げる**：それでも足りなければ、上のモデルに替える

</div>

反対に、簡単な作業を何度も繰り返すなら、下の段階のモデルを試します。

「標準」は、案内によって違います。迷ったときは、次のどれかで始めてください。

| 選び方 | 公式が勧める出発点 |
| --- | --- |
| Copilot で、とにかく1つ選ぶ | GPT-6.1 Terra。日常のコーディングにも使える、バランスのよいモデル（GitHub の案内[^github-choose]） |
| Claude から選ぶ | Opus 5.5（Anthropic の案内[^anthropic-choose]） |
| GPT から選ぶ | GPT-6.2 Sol、effort は medium（OpenAI の案内[^openai-choose]） |
| 自分では選ばない | Auto。作業の複雑さなどから、Copilot が自動で選ぶ[^auto] |

作業ごとの選び方は、[6章](06-decisions.md)にまとめています。

## 切り替える操作

| 使う場所 | モデルの切り替え | effort の変更 |
| --- | --- | --- |
| VS Code | チャット入力欄の、モデル名の一覧から選ぶ | モデル名の横の矢印から選ぶ（対応するモデルだけ） |
| Copilot CLI | `/model` と入力する | `/model` と入力する |

出典：VS Code と Copilot CLI の公式ドキュメント[^vscode-models][^cli]

## 最新の情報を確かめる { #latest }

- 選べるモデル：GitHub Docs「[GitHub Copilot でサポートされている AI モデル](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)」（日本語）
- Copilot での単価：GitHub Docs「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語。表だけでもわかります）

## この章のまとめ

- 段階の違いは、得意な作業と単価の違い
- 標準のモデルから始め、effort、段階の順に上げる
- 料金は「読み書きした量 × 単価」で決まる

次の章では、この「読む量」の上限と、増えると起きることを見ます。

[^copilot-price]: GitHub Docs「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語、2026-12-16 確認）。
[^anthropic-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」と、そこからリンクされている各モデルのページ（英語、2026-12-16 確認）。
[^anthropic-price]: Anthropic「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」（英語、2026-12-16 確認）。
[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」と、そこからリンクされている各モデルのページ（英語、2026-12-16 確認）。
[^openai-price]: OpenAI「[Pricing](https://developers.openai.com/api/docs/pricing)」（英語、2026-12-16 確認）。
[^google]: Google「[Gemini models](https://aistudio.google.com/docs/models)」（英語、2026-12-16 確認）。
[^supported]: GitHub Docs「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（英語、2026-12-16 確認）。
[^billing]: GitHub Changelog「[Updates to GitHub Copilot billing and plans](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/)」（英語、2026-06-01 公開）。以前の課金方式が残る、個人向けの年額プランもあります。
[^org-billing]: GitHub Docs「[Usage-based billing for organizations and enterprises](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises)」（英語、2026-12-16 確認）。
[^org-models]: GitHub Docs「[Managing the availability of models in an organization](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-default-models)」（英語、2026-12-16 確認）。
[^anthropic-choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（英語、2026-12-16 確認）。
[^openai-choose]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（英語、2026-12-16 確認）。なお、同じ OpenAI でも、モデル一覧のページは「迷ったら Astra」と案内しています。この資料では、選び方を説明したページに合わせました。
[^github-choose]: GitHub Docs「[AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)」（英語、2026-12-16 確認）。
[^auto]: GitHub Docs「[About auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)」（英語、2026-12-16 確認）。
[^vscode-models]: VS Code Docs「[Language models in VS Code](https://code.visualstudio.com/docs/copilot/customization/language-models)」（英語、2026-12-16 確認）。
[^cli]: GitHub Docs「[Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)」（英語、2026-12-16 確認）。
