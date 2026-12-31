# 3. コンテキストウィンドウ

この章を読むと、LLM に一度に渡せる量に上限があることと、会話が続くとそこが埋まっていく仕組みがわかる。何を渡し、何を渡さないかを決められるようになる。

<div class="key-message" markdown>
会話が続くとウィンドウは埋まる。**必要なものだけを入れる。**
</div>

## 3.1 LLM が一度に参照できる範囲である

コンテキストウィンドウは、LLM が答えを1つ作るときに、参照できる情報の範囲である。大きさには上限があり、トークンで数える。Anthropic は、これを LLM の「作業記憶」と説明している[^anthropic-cw]。以下では、単に「ウィンドウ」と書く。

[1.3](01-llm.md#13) の「渡された情報」が入る場所が、ウィンドウである。ウィンドウに入っていないことは、LLM には見えない。リポジトリに規約のファイルがあっても、それが読み込まれていなければ、LLM は規約を知らないまま書く。

## 3.2 自分の質問のほかに、多くのものが入る

ウィンドウに入るのは、自分が入力した文だけではない。ツールが加える指示や、LLM の答えも入る[^anthropic-cw]。

<div class="fig fig-nest" markdown data-title="ウィンドウに入るもの（不具合の調査を頼んだとき）">

- **コンテキストウィンドウ**：大きさに上限がある
    - **最初から入るもの**：頼む前から場所を取る
        - **ツールの指示**：Copilot が用意した、LLM への指示
        - **ツールの一覧**：ファイルの読み取りなど、使える機能の説明
        - **カスタム指示**：自分たちで書いた規約など
    - **会話で増えるもの**：やり取りのたびに増える
        - **質問と回答**：LLM が考えた過程も含む
        - **読んだファイル**：`uart_driver.c` など
        - **コマンドの結果**：ビルドのログなど

</div>

特に大きくなりやすいのは、読んだファイルとコマンドの結果である。全ファイルのビルドのログを貼ると、調べたいエラーが数行でも、残りの行がすべて場所を取る。

## 3.3 会話が続くと、埋まっていく

ツールは、会話の全体を毎回送り直す（[1.4](01-llm.md#14-llm)）。そのため、前に読んだファイルやログは、もう使わなくなっても、ウィンドウに残り続ける。

<div class="fig fig-band" markdown data-title="会話が続くと、空きが減る（大きさは説明のための例）">

- **始めた直後**
    - 最初から入るもの：15
    - **会話で増えるもの**：5
    - 空き：80
- **10回のやり取りのあと**
    - 最初から入るもの：15
    - **会話で増えるもの**：35
    - 空き：50
- **30回のやり取りのあと**
    - 最初から入るもの：15
    - **会話で増えるもの**：70
    - 空き：15

</div>

埋まっていくと、困ることが2つある。

- **入らなくなる**：上限に近づくと、Copilot は古い会話を自動で要約し、空きを作る。このとき、細かい内容が失われる（[4.3](04-manage-context.md#43)）
- **料金が増える**：短い質問を1つ送るだけでも、それまでの会話が入力として料金に加わる。前回と同じ部分は割引になるが、無料にはならない。入力が長くなると、単価そのものが上がるモデルもある[^copilot-price]

## 3.4 モデルの段階を上げても、大きさは変わらない

Anthropic と OpenAI の現行の4段階は、どのモデルもウィンドウが約100万トークンである[^claude-models][^openai-models]。英語なら、数十万語に当たる。

<div class="fig fig-compare plain" markdown data-title="段階を上げたとき">

| 変わるもの | 変わらないもの |
| --- | --- |
| 難しい作業をこなす力 | ウィンドウの大きさ |
| 単価と速さ | 会話を覚えていないこと |

</div>

だから、「入りきらないから、上の段階に替える」という判断は、現行の4段階では役に立たない。入りきらないときは、4章の方法で中身を減らす。

Copilot では、ウィンドウの大きさを、通常のサイズと100万トークンの拡張から選べるモデルがある。GitHub は、普段は通常のサイズを使い、複雑な作業でだけ拡張を使うよう勧めている[^copilot-models]。拡張すると、送るトークンが増え、消費するクレジットも増えるからである。

## 3.5 空きがあっても、詰め込むと精度が落ちる

ウィンドウに空きがあるなら、何でも入れてよさそうに見える。しかし、入っている量が増えるほど、LLM の答えの正確さと、必要な情報を拾い出す力は下がる。この現象を context rot（コンテキストの腐敗）と呼ぶ[^anthropic-cw]。

関係のない情報が多いと、必要な情報が埋もれるので、渡すものは作業に合わせて絞る。

<div class="fig fig-compare" markdown data-title="I2C の通信エラーの調査を頼むとき">

| 詰め込んだ渡し方 | 絞った渡し方 |
| --- | --- |
| マイコンのデータシートの全体 | I2C の章だけ |
| ビルドと実行のログの全体 | エラーの前後の数十行 |
| `src/` 以下のすべてのファイル | `i2c_driver.c` と、それを呼ぶファイル |

</div>

絞りすぎて必要な情報が抜けると、LLM は推測で補う。迷ったら、「この作業を同僚に頼むなら、何を渡すか」で決める。

## 3.6 この章のあとにすること

今使っているセッションで、ウィンドウの中身を見る。セッションとは、ひと続きの会話のことである。

| 使うツール | 見方 |
| --- | --- |
| VS Code | チャットの入力欄にある、使用量の表示にマウスを重ねる[^vscode-sessions] |
| Copilot CLI | `/context` を入力する[^cli-context] |

1. 全体の何割を使っているかを見る
2. 内訳で、いちばん大きいものを確かめる
3. それが今の作業に要らないものなら、次の4章の方法で減らす

[^anthropic-cw]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（英語）
[^claude-models]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」（英語）
[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（英語）
[^copilot-models]: GitHub「[GitHub Copilot でサポートされている AI モデル](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)」
[^vscode-sessions]: VS Code「[Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)」（英語）
[^cli-context]: GitHub「[GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)」
[^copilot-price]: GitHub「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語）
