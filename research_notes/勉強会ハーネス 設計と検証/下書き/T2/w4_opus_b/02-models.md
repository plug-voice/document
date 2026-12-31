# 2 各社の LLM

この章を読むと、OpenAI と Anthropic の LLM が4つの段階に分かれている理由と、作業に合わせた選び方がわかる。

<div class="key-message" markdown>

モデルは、名前や新しさではなく、**作業の難しさ・範囲・量**で選ぶ。

</div>

## 2.1 OpenAI と Anthropic は、4つの段階を用意している

難しい作業ができる LLM ほど、単価が高い。すべての作業に高い LLM を使うと、お金がかかりすぎる。そこで両社は、能力と単価の違う LLM を4つの段階に分け、それぞれの用途を公式に示している。[^a-models][^o-models]

下の表に**エージェント**という言葉が出てくる。LLM が、ファイルを読んだり、コマンドを実行したりしながら、作業を自分で進めるしくみのことである（[5章](05-harness.md)で説明する）。

| 段階 | Anthropic の LLM と公式の用途 | OpenAI の LLM と公式の用途 |
| --- | --- | --- |
| 1（最上位） | **Fable 5.2**<br>深く考える必要がある作業、長く続くエージェントの作業 | **GPT-6.3 Astra**<br>最も難しい仕事 |
| 2 | **Opus 5.5**<br>エージェントによる長時間のコーディング、調査や資料の作成 | **GPT-6.2 Sol**<br>コーディングなどの日常の仕事、多数のエージェントの運用 |
| 3 | **Sonnet 5.5**<br>速さと賢さの両立。バグの修正など、範囲がはっきりした作業 | **GPT-6.1 Terra**<br>図や画面の読み取り、画面の操作、自然な文章 |
| 4（最下位） | **Haiku 5.5**<br>分類、抽出、振り分けなど、大量で速さが要る作業 | **GPT-6 Luna**<br>範囲を絞った、大量の作業 |

名前に付く数字は世代を表し、数週間から数か月で変わる。覚えるなら、Opus や Sol といった段階の名前と、その用途を覚える。なお、段階の数は会社によって違い、Google の Gemini 4 は3段階である。

## 2.2 単価は、最上位と最下位で80倍違う

Copilot の料金は、使ったトークンの数と、モデルごとの単価で決まる。[^pricing] 次の表は、100万トークンあたりの単価である。Copilot の単価は、各社が公開している単価と同じである。

| 段階 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 1（最上位） | Fable 5.2：8 / 40 ドル | GPT-6.3 Astra：8 / 40 ドル |
| 2 | Opus 5.5：4 / 20 ドル | GPT-6.2 Sol：2 / 10 ドル |
| 3 | Sonnet 5.5：2 / 10 ドル | GPT-6.1 Terra：1 / 5 ドル |
| 4（最下位） | Haiku 5.5：0.10 / 0.50 ドル | GPT-6 Luna：0.10 / 0.50 ドル |

Copilot は、この料金を **AI クレジット**（1クレジット＝0.01ドル）に換算して、契約の利用枠から引く。ソースコードを数本渡して修正を頼み、入力が5万トークン、出力が5,000トークンになったとすると、消費するクレジットは次のとおりである。

<div class="bars" markdown>

| モデル | 1回で消費するクレジット |
| --- | --- |
| Fable 5.2、GPT-6.3 Astra | <meter min="0" max="60" value="60"></meter>60 |
| Opus 5.5 | <meter min="0" max="60" value="30"></meter>30 |
| Sonnet 5.5、GPT-6.2 Sol | <meter min="0" max="60" value="15"></meter>15 |
| GPT-6.1 Terra | <meter min="0" max="60" value="7.5"></meter>7.5 |
| Haiku 5.5、GPT-6 Luna | <meter min="0" max="60" value="0.75"></meter>0.75 |

</div>

会社の契約（Copilot Business と Enterprise）では、利用枠を組織の全員で分け合う。[^org] ログの分類のような簡単な作業に最上位を使い続けると、ほかの人が使う分まで減らすことになる。

## 2.3 段階を上げる前に、考える深さを上げる

LLM は、答える前に考えることができる。どれだけ深く考えるかの設定を **effort** と呼び、`low`、`medium`、`high` などから選ぶ。effort を上げると、同じモデルのままで、答えの質を上げられる。考えた分も出力のトークンとして料金がかかるが、単価は変わらない。[^thinking]

Anthropic は、「effort の調整は、モデルを替えるよりよい手段であることが多い」と述べている。[^a-choose] 答えの質が足りないときは、次の順で試す。

<div class="fig fig-flow" markdown data-title="答えの質が足りないときに、試す順番">

1. **渡す情報を見直す**：必要なファイルや仕様が抜けていれば、足す
2. **effort を上げる**：同じモデルで、`medium` を `high` にする
3. **段階を上げる**：Sonnet なら Opus に、Terra なら Sol に替える

</div>

情報の不足を最初に確かめるのは、どれほど賢い LLM でも、渡されていない社内の仕様は知らないからである。反対に、簡単な作業で十分な答えが出ているなら、effort や段階を下げて、料金を抑える。

## 2.4 最初のモデルは、作業の難しさ・範囲・量で決める

2.1 の公式の用途を、組み込みの開発に当てはめると、次のようになる。

| 選ぶモデル | 作業の例 | 理由 |
| --- | --- | --- |
| Haiku / Luna | 試験のログ数千件を、「通信エラー」「電源の異常」などに分類する | 1件ずつの判断は簡単で、量が多い |
| Sonnet / Terra | 原因がわかっているドライバーのバグを直す。単体テストを足す | 直す範囲がはっきりしている |
| Opus / Sol | 別のマイコンに載せ替えるため、多数のファイルのハードウェア制御部分を書き換える | 作業が長く続き、ファイルどうしの関係も考える必要がある |
| Fable / Astra | RTOS、ドライバー、通信処理のどこが原因かわからない停止を、Opus / Sol で調べても解決しなかった | 多くの可能性を、さらに深く考えて比べる必要がある |

**どれを選ぶか迷ったら、段階3の Sonnet か Terra から始め、足りなければ 2.3 の順で上げる**。どこから始めるかの勧めは、公式でも分かれている。Anthropic は Opus、OpenAI は Sol、GitHub は Terra を勧める。[^a-choose][^o-choose][^gh-choose] この資料では、Copilot を提供する GitHub の勧めに合わせた。

選ぶ手間を省きたいときは、**Auto** も使える。作業の複雑さなどを見て、Copilot がモデルを選ぶ機能である。

## 2.5 やってみること：いつもの作業のモデルを決める

1. モデルの一覧を開く。VS Code では、チャットの入力欄にあるモデル名を選ぶ。Copilot CLI では、`/model` と入力する
2. 今週行う作業を1つ選び、2.4 の表から、最初に使うモデルを決める
3. effort は、変えずにそのまま使う。質が足りないときだけ上げる。VS Code では、一覧のモデル名の横にある矢印から選べる

一覧に出てこないモデルは、会社の管理者が使えないように設定している場合がある。

[^a-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（英語）。用途は要約した
[^o-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（英語）。用途は要約した
[^pricing]: GitHub Docs「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語）。クレジットの計算はこの資料で行った。使うトークンの数は、同じ依頼でもモデルによって変わる
[^org]: GitHub Docs「[Usage-based billing for organizations and enterprises](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises)」（英語）
[^thinking]: Anthropic「[Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)」、OpenAI「[Reasoning](https://developers.openai.com/api/docs/guides/reasoning)」（どちらも英語）
[^a-choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（英語）
[^o-choose]: OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（英語）
[^gh-choose]: GitHub Docs「[AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)」（英語）
