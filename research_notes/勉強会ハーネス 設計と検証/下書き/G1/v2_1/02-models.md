# 2. モデルの4段階

この章を読むと、Anthropic と OpenAI のモデルの用途と単価がわかり、作業に合うモデルを選べるようになる。

## 2.1 モデルの名前と段階

Anthropic と OpenAI は、難しい作業向けから軽い作業向けまで、モデルを4段階に分けて出している。

| 段階 | Anthropic | OpenAI |
| --- | --- | --- |
| 最上位 | Claude Fable 5.2 | GPT-6.3 Astra |
| 2番目 | Claude Opus 5.6 | GPT-6.2 Sol |
| 3番目 | Claude Sonnet 5.6 | GPT-6.1 Terra |
| 最下位 | Claude Haiku 5.5 | GPT-6 Luna |

名前のうち、Opus や Sol が段階を表し、5.6 や 6.2 の数字が版を表す。版は次々に新しくなるので、段階の名前を覚えておけばよい。

<div class="supplement" markdown>

2026年12月31日時点の、両社の公式のモデル一覧による。Google の Gemini 4 は、Carbon、Neon、Hydrogen の3段階である。

</div>

## 2.2 公式の用途

両社は、段階ごとにどんな作業に向くかを公表している。

### Anthropic

| モデル | 用途 | 作業の例 |
| --- | --- | --- |
| Fable 5.2 | 高度な推論と、長く続く自律的な作業 | 何時間も続く作業、何段階もの調査 |
| Opus 5.6 | 長時間のコーディングと、知識を使う作業 | 大規模なリファクタリング、複雑なシステムの開発 |
| Sonnet 5.6 | 速さと賢さの両立 | 不具合の修正、範囲を絞ったコードの作成 |
| Haiku 5.5 | 速さが求められる大量の処理 | 分類、データの抽出 |

### OpenAI

| モデル | 用途 | 作業の例 |
| --- | --- | --- |
| GPT-6.3 Astra | 最も難しい作業 | 既存のアプリの拡張、研究の検証 |
| GPT-6.2 Sol | 日常の作業 | コードの作成とテスト、文書の作成 |
| GPT-6.1 Terra | 画像の理解、画面の操作、自然な文章 | アプリの操作、範囲を絞った不具合の修正 |
| GPT-6 Luna | 範囲の決まった大量の作業 | 既存のファイルの編集、項目の抽出 |

<div class="supplement" markdown>

公式の説明を日本語で要約した。原文は [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)（Anthropic、英語）と [Model selection](https://developers.openai.com/api/docs/guides/model-selection)（OpenAI、英語）にある。

</div>

## 2.3 単価

LLM の料金は、トークンの数で決まる。LLM に送るトークンを「入力」、LLM が作るトークンを「出力」と呼び、それぞれに単価がある。

| 段階 | Anthropic<br>入力 / 出力 | OpenAI<br>入力 / 出力 |
| --- | --- | --- |
| 最上位 | Fable 5.2<br>8ドル / 40ドル | GPT-6.3 Astra<br>8ドル / 40ドル |
| 2番目 | Opus 5.6<br>4ドル / 20ドル | GPT-6.2 Sol<br>2ドル / 10ドル |
| 3番目 | Sonnet 5.6<br>2ドル / 10ドル | GPT-6.1 Terra<br>1ドル / 5ドル |
| 最下位 | Haiku 5.5<br>0.10ドル / 0.50ドル | GPT-6 Luna<br>0.10ドル / 0.50ドル |

<div class="supplement" markdown>

100万トークンあたりの、両社の公式の API の単価である。2026年12月31日に取得した（[Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)、[OpenAI](https://developers.openai.com/api/docs/pricing)、どちらも英語）。1回の入力がとても長いと、単価が上がるモデルもある。

</div>

最上位と最下位では、単価が**80倍**違う。

この8つのモデルは、Copilot の課金も同じ単価である。Copilot では、料金を「AI クレジット」に換算し、1クレジットは0.01ドルになる。

例えば、`uart-driver` の不具合の調査で、入力が10万トークン、出力が5,000トークンだったとする。料金は、モデルによって次のように違う。

<div class="bars" markdown>

| モデル | 料金（AI クレジット） |
| --- | --- |
| Fable 5.2 | <meter value="100" max="100"></meter> 100 |
| Opus 5.6 | <meter value="50" max="100"></meter> 50 |
| Sonnet 5.6 | <meter value="25" max="100"></meter> 25 |
| Haiku 5.5 | <meter value="1.25" max="100"></meter> 1.25 |

</div>

<div class="supplement" markdown>

トークン数は説明のために作った例で、料金は上の単価から計算した。同じ内容を送り直した分には、もっと安い単価が使われることがある。

</div>

## 2.4 作業の例と選ぶ段階

モデルは、作業の難しさに合う段階から選ぶ。

| 作業の例 | 選ぶ段階 | 理由 |
| --- | --- | --- |
| `uart_rx.c` のコメントの書式をそろえる | 最下位<br>Haiku、Luna | することが決まっていて、判断が要らない |
| `uart-driver` の受信処理の不具合を直す | 3番目<br>Sonnet、Terra | 調べる範囲が、受信処理に絞られている |
| すべてのドライバを、新しいマイコンに対応させる | 2番目<br>Opus、Sol | 多くのファイルにまたがり、作業が長く続く |
| 2番目の段階で試しても、原因がわからない不具合を調べる | 最上位<br>Fable、Astra | 下の段階では足りないことがわかっている |

<div class="supplement" markdown>

公式の用途をもとに、この資料で割り当てた目安である。

</div>

回答が足りなければ、1つ上の段階に替える。Anthropic も、Fable 5.2 を使う場面の1つに、Opus 5.6 で足りないときを挙げている。反対に、下の段階で足りる作業に最上位を使うと、同じ結果に何倍もの料金がかかる。

## 2.5 モデルの確認と切り替え

モデルは、次の操作で確かめ、切り替えられる。

| 使う場所 | 操作 |
| --- | --- |
| Copilot CLI | `/model` を実行し、一覧から選ぶ |
| VS Code | チャットの入力欄にあるモデルの一覧から選ぶ |

<div class="supplement" markdown>

会社の設定や契約によって、使えないモデルがある。Fable 5.2 は、はじめは無効になっていて、管理者の設定が要る。Opus 5.6 も、会社によっては同じである。

</div>

今使っているモデルを確かめ、4段階のどれに当たるかを見る。今の作業に合っていなければ（2.4）、切り替える。
