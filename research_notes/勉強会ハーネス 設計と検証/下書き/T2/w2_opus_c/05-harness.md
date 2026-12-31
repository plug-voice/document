# 5. ハーネス

会話の履歴を毎回送り、古い会話を圧縮する。この仕事をしているのは、LLM ではありません。LLM の外側にある、ハーネスです。

<div class="key-message" markdown>

Copilot を使うとき、あなたが操作しているのは、LLM ではなく**ハーネス**です。

</div>

## LLM を、ツールやファイルにつなぐ層

ハーネスは、LLM をファイルやツールにつなぎ、エージェントとして動かすソフトウェアです。LLM に送る内容を準備し、ツールを動かし、実行の許可を求めます。[^vs-harness]

LLM ができるのは、文章を返すことだけです。ファイルを開くのも、コマンドを実行するのも、ハーネスです。

<div class="fig fig-talk" markdown data-title="「ビルドエラーを直して」と頼んだとき">

1. **あなた** → **ハーネス**：「ビルドエラーを直して」と頼む
2. **ハーネス** → **LLM**：依頼に、基本の指示、ツールの定義、履歴を付けて送る
3. **LLM** → **ハーネス**：「ビルドのコマンドを実行して」と求める
4. **ハーネス** → **あなた**：実行してよいかを確かめる
5. **ハーネス** → **LLM**：許可を得て実行し、結果を履歴に足して、もう一度送る
6. **LLM** → **ハーネス**：次の操作を求めるか、最後の答えを返す
7. **ハーネス** → **あなた**：答えを表示する

</div>

3〜6は、最後の答えが出るまでくり返されます。[^codex-loop] **1回の依頼でも、LLM には何度も送られます**。エージェントの作業でトークンが早く増えるのは、このためです。

## 役割がわかると、直す場所がわかる

<div class="fig fig-compare plain" markdown>

| LLM の仕事 | ハーネスの仕事 |
| --- | --- |
| 次に何をするかを決める | 履歴を持ち、毎回送る |
| 答えやコードを書く | ファイルを読み、コマンドを実行する |
| 使うツールを選んで求める | 実行の許可を求める |
| 作業が終わったかを判断する | 会話を圧縮する |

</div>

うまくいかないときは、モデルを替える前に、どちらの問題かを考えます。

<div class="wrap-first" markdown>

| 困ったこと | 見直すもの | すること |
| --- | --- | --- |
| 考えが浅い、難しい問題が解けない | LLM | 考える量か、段階を上げる（2章） |
| 社内の規約や仕様を守らない | LLM に渡す情報 | 規約をカスタム指示に書く。仕様のファイルを読ませる |
| 前に決めたことを忘れる | 履歴 | 決めたことをファイルに書き、読ませる（4章） |

</div>

## GitHub Copilot は、ハーネス

VS Code の公式ドキュメントは、Copilot を「Copilot harness」と呼んでいます。VS Code の Copilot と Copilot CLI は、画面は違いますが、共通の基盤で動いています。[^vs-harness]

**モデルを選ぶことと、ハーネスを選ぶことは別です**。Copilot で Claude のモデルを選んでも、ハーネスは Copilot のままです。[^vs-harness] だから、モデルを替えても、`/compact` や `/clear` は同じように使えます。

<div class="supplement" markdown>

LLM を直接呼び出す方法もあります。各社の API を使うと、自分のプログラムから LLM に文章を送れます。その場合、履歴を持つことやツールの実行は、自分のプログラムで行います。[^api]

なお、「ハーネス」が指す範囲は、人によって少し違います。[^gihyo]

</div>

[^vs-harness]: VS Code「[Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)」（英語）。ハーネスの定義と、モデルとの違い。
[^codex-loop]: OpenAI「[Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop)」（英語、2026年1月23日）。同社の Codex を例に、くり返しの仕組みを説明している。
[^api]: Anthropic「[Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)」（英語）。
[^gihyo]: 技術評論社「[Agentic Coding とハーネスエンジニアリング](https://gihyo.jp/article/2026/10/agentic-coding-and-harness-engineering)」（日本語、2026年10月2日）。
