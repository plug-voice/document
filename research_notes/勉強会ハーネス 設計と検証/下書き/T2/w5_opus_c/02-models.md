# 2. 各社の LLM

この章を読むと、OpenAI と Anthropic のモデルの違いと単価がわかり、作業に合うモデルを選べるようになる。

<div class="key-message" markdown>
迷ったら**上から2番目**で始め、結果を見て上げ下げする。
</div>

モデルの名前と単価は、2026年12月16日に確認したものである。数週間で変わることがあるので、使うときは、リンク先で最新の値を確かめる。

## 2.1 モデルは、4つの段階に分かれている

OpenAI と Anthropic は、それぞれ4つの段階のモデルを出している[^models]。高い段階ほど難しい作業に向き、単価も高い。そのため、作業に合わせて使い分ける必要がある。

| 段階（単価の高い順） | Anthropic | OpenAI |
| --- | --- | --- |
| 1番目 | Claude **Fable** 5.2 | GPT-6.3 **Astra** |
| 2番目 | Claude **Opus** 5.5 | GPT-6.2 **Sol** |
| 3番目 | Claude **Sonnet** 5.5 | GPT-6.1 **Terra** |
| 4番目 | Claude **Haiku** 5.5 | GPT-6 **Luna** |

太字の部分が段階の名前で、数字は版である。版はすぐに新しくなるので、段階の名前で覚えるとよい。

4段階なのは、この2社の場合である。Copilot では Google などのモデルも選べるが、段階の数は会社によって違う。

## 2.2 段階ごとに、公式の用途が示されている

2社とも、どの段階を何に使うかを公式に説明している。次の表の「公式の用途」は、その要旨である。「組み込み開発での例」は、この資料で考えた。

表に出てくる**エージェント**とは、LLM がファイルを読み、コマンドを実行しながら、自分で作業を進める使い方である。

**Anthropic**

| 段階 | 公式の用途 | 組み込み開発での例 |
| --- | --- | --- |
| Fable | 高度な推論と、長時間のエージェント作業 | 再現しにくい不具合の原因を、長い時間をかけて調べる |
| Opus | 長時間のエージェントによるコーディングと知識作業 | ドライバ層を、新しいマイコン向けに作り替える |
| Sonnet | 速さと賢さの両立。範囲の決まったコーディング | I2C ドライバに、タイムアウト処理を足す |
| Haiku | 分類や抽出など、量が多く、速さが要る作業 | 受信ログを、エラーの種類ごとに分ける |

**OpenAI**

| 段階 | 公式の用途 | 組み込み開発での例 |
| --- | --- | --- |
| Astra | 最も難しい仕事 | 複数の基板にまたがる通信の不具合を追う |
| Sol | 日常の作業。コーディングからエージェントまで | 機能を追加し、単体テストを書く |
| Terra | 画像の読み取り、正確な画面操作、自然な文章 | 波形の画像を読み取り、報告の文章にする |
| Luna | 範囲を絞った、量の多い作業 | 多数の関数に、同じ形式のコメントを付ける |

用途は目安であり、それ以外の作業に使えないわけではない。

## 2.3 1番目と4番目では、単価が80倍違う

LLM の料金は、送った量（入力）と、返ってきた量（出力）に、それぞれの単価を掛けて決まる。次の表は、100万トークンあたりの単価（ドル）である[^prices]。

| 段階 | Anthropic<br>入力 / 出力 | OpenAI<br>入力 / 出力 |
| --- | --- | --- |
| 1番目 | Fable：8 / 40 | Astra：8 / 40 |
| 2番目 | Opus：4 / 20 | Sol：2 / 10 |
| 3番目 | Sonnet：2 / 10 | Terra：1 / 5 |
| 4番目 | Haiku：0.10 / 0.50 | Luna：0.10 / 0.50 |

Copilot でも、同じ単価で計算し、**AI クレジット**（1クレジット＝0.01ドル）に換算して、契約の枠から引く。例えば、ソースコードとログを合わせて10万トークン送り、1万トークンの答えを受け取ると、次のようになる。

<div class="bars" markdown>

| モデル | この依頼で使う AI クレジット |
| --- | --- |
| Fable、Astra | <meter min="0" max="120" value="120"></meter>120 |
| Opus | <meter min="0" max="120" value="60"></meter>60 |
| Sonnet、Sol | <meter min="0" max="120" value="30"></meter>30 |
| Terra | <meter min="0" max="120" value="15"></meter>15 |
| Haiku、Luna | <meter min="0" max="120" value="1.5"></meter>1.5 |

</div>

ログの分類のような簡単な作業に、1番目の段階を使うと、同じ結果に80倍を払うことになりかねない。反対に、難しい不具合を安いモデルに何度もやり直させると、費用も時間も余計にかかる。

## 2.4 迷ったら2番目で始め、結果を見て変える

最初の1つは、2番目の段階（Opus か Sol）にする。Anthropic は、ほとんどの作業を Opus から始めるよう勧めている。OpenAI のモデルの選び方のページも、Sol から始めるよう勧めている[^choose]。

そのあとは、結果を見て変える。このとき、段階のほかに、もう1つ変えられるものがある。答える前にどれだけ考えるかを決める **effort**（考える深さ）である。effort を上げると、同じモデルのまま、より深く考える。VS Code ではモデル名の横の矢印から、Copilot CLI では `/model` から変えられる。

<div class="fig fig-map" markdown data-title="結果を見て、次に変えるもの">
| 結果 | 次にすること |
| --- | --- |
| 必要な情報を渡していなかった | 情報を足して、同じモデルで頼み直す |
| 情報は渡したのに、検討が浅い | effort を上げる |
| effort を上げても足りない | 段階を1つ上げる |
| 十分にできた | 次の似た作業で、段階か effort を下げてみる |
</div>

段階より先に effort を変えるのは、Anthropic が「モデルを替えるより良い手段であることが多い」と説明しているためである。ただし、考えた分のトークンも出力として課金される。いつも最大にしておくのは無駄になる。

## 2.5 この章を読んだらすること

1. 今使っているモデルの名前と段階を確かめる。VS Code では、チャット入力欄のモデル名を見る。Copilot CLI では、`/model` を入力する
2. 簡単な作業を1つ選び、3番目か4番目の段階で試す。結果が十分なら、次からその段階を使う

使いたいモデルが一覧に出ないときは、会社の管理者が使えるモデルを制限している可能性がある。

[^models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」、OpenAI「[Models](https://developers.openai.com/api/docs/models)」（モデルの一覧と用途、どちらも英語）。
[^prices]: GitHub「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（Copilot での単価、英語）、Anthropic「[Pricing](https://platform.claude.com/docs/en/about-claude/pricing)」、OpenAI「[Pricing](https://developers.openai.com/api/docs/pricing)」（どちらも英語）。表は標準の単価である。入力がとても長いときに単価が上がるモデルや、繰り返し送る部分の割引もある。
[^choose]: Anthropic「[Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)」、OpenAI「[Model selection](https://developers.openai.com/api/docs/guides/model-selection)」（モデルの選び方、どちらも英語）。なお、OpenAI のモデル一覧のページは Astra を、GitHub の「[AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)」（英語）は Terra を、迷ったときの候補に挙げている。
