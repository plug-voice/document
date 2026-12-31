# 2. モデルの選び方

この章を読むと、モデル（Copilot で選べる、一つ一つの LLM）の一覧に並ぶ名前が何を表すのかと、自分の作業にどれを選べばよいのかがわかる。

## 2.1 OpenAI と Anthropic は、モデルを4段階で出している

一覧に名前がたくさん並ぶのは、会社の違いに加えて、同じ会社のモデルにも段階があるからである。OpenAI と Anthropic の現行のモデルは、どちらも4段階である。上の段階（1段階目がいちばん上）ほど難しい作業に向き、下の段階ほど安い。

各社が公式に示す用途は、次のとおりである[^anthropic-models][^openai-models]。

| 段階 | Anthropic（Claude） | OpenAI（GPT） |
| --- | --- | --- |
| 1段階目 | **Fable 5.2**<br>深く考える必要がある作業と、LLM が自分で判断しながら長く続ける作業 | **GPT-6.3 Astra**<br>最も難しいプロジェクト |
| 2段階目 | **Opus 5.6**<br>長時間のコーディングと、知識や情報を扱う仕事 | **GPT-6.2 Sol**<br>コーディングなど、日常の仕事 |
| 3段階目 | **Sonnet 5.6**<br>速さと賢さの両立 | **GPT-6.1 Terra**<br>図や画面の読み取り、画面の操作、読みやすい文章の作成 |
| 4段階目 | **Haiku 5.5**<br>分類や抽出など、量が多く、速さも要る作業 | **GPT-6 Luna**<br>範囲のはっきりした、大量の作業 |

段階の番号は、この資料で付けたものである。番号が同じでも、2社のモデルの性能が同じという意味ではない。なお、Google のモデルの Gemini 4 は、3段階である。

名前の数字は世代を表し、新しい世代が出ると変わる。Opus や Sol のような**段階の名前**を覚えておくと、数字が変わっても選べる。

## 2.2 段階が変わると、単価が大きく変わる

料金は、LLM が読み書きした量で決まる。量を数える単位を**トークン**と呼ぶ。トークンは、単語や、単語の一部に当たる[^glossary]。LLM に送る分を入力、LLM が作る分を出力と呼び、それぞれに別の単価が決まっている。

次の表は、100万トークンあたりの単価（ドル）である。**2026年12月31日に、公式のページで確認した。** Copilot で使うときの単価も、これと同じである[^github-pricing]。

| 段階 | Anthropic（入力 / 出力） | OpenAI（入力 / 出力） |
| --- | --- | --- |
| 1段階目 | Fable 5.2：8&nbsp;/&nbsp;40 | GPT-6.3 Astra：8&nbsp;/&nbsp;40 |
| 2段階目 | Opus 5.6：4&nbsp;/&nbsp;20 | GPT-6.2 Sol：2&nbsp;/&nbsp;10 |
| 3段階目 | Sonnet 5.6：2&nbsp;/&nbsp;10 | GPT-6.1 Terra：1&nbsp;/&nbsp;5 |
| 4段階目 | Haiku 5.5：0.10&nbsp;/&nbsp;0.50 | GPT-6 Luna：0.10&nbsp;/&nbsp;0.50 |

1段階目と4段階目では、単価が80倍違う。たとえば、入力が10万トークン、出力が1万トークンの作業をこの単価で計算すると、1段階目では1.20ドル、4段階目では0.015ドルになる。

入力には、[1章](01-llm.md)で見た会話の履歴も含まれる。同じモデルでも、履歴が長いほど料金は上がる。繰り返し送る部分には割引があり、反対に、入力が長くなると単価が上がるモデルもある。正確な条件は、[GitHub の料金表（英語）](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)にある。

## 2.3 作業の難しさに合わせて、段階を選ぶ

いつも1段階目を選ぶと、簡単な作業にも高い単価を払うことになる。反対に、いつも4段階目を選ぶと、難しい作業でやり直しが増える。だから、作業ごとに段階を選ぶ。

目安は、**答えにたどり着くまでに、どれだけ考える必要があるか**である。公式の用途を、組み込み機器の開発に当てはめると、次のようになる。

| 作業の難しさ | 例 | 選ぶ段階 |
| --- | --- | --- |
| やり方が決まっている | 通信のログを、決まった形に整える | 4段階目<br>Haiku、Luna |
| 直す場所がわかっている | 初期化の関数に、測定の完了を待つ処理を足す | 3段階目<br>Sonnet、Terra |
| 原因がわからない | 起動直後だけ温度が高い原因を調べて直す | 2段階目<br>Opus、Sol |
| 2段階目でも解けない | センサー、通信、省電力の制御にまたがる不具合の原因を追う | 1段階目<br>Fable、Astra |

迷ったら、2段階目から始める。Anthropic は、ほとんどの作業を Opus から始めるように勧めている。OpenAI も、モデルの選び方のページで、多くの用途では Sol から始めるように勧めている[^choosing]。

始めたあとは、結果を見て段階を動かす。

<div class="fig fig-map" markdown data-title="結果を見て、段階を動かす">

| 2段階目を使った結果 | 次にすること |
| --- | --- |
| 十分にできた | 同じ種類の作業を、次は3段階目で試す |
| 条件を伝えても、解けない | 1段階目に上げる |

</div>

## 2.4 この章のあとにすること

Copilot CLI で `/model` を実行し、一覧を開く。今使っているモデルが、2.1の表のどの段階かを確かめる。次に、今日の作業の難しさを2.3の表に当てはめて、合う段階のモデルを選ぶ。

[^anthropic-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（モデルの一覧、英語）
[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（モデルの一覧、英語）
[^glossary]: Anthropic「[Glossary](https://platform.claude.com/docs/en/about-claude/glossary)」（用語集、英語）の「Tokens（トークン）」
[^github-pricing]: GitHub「[Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（モデルと料金、英語）
[^choosing]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」（モデルの選び方、英語）、OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（モデルの選び方、英語）
