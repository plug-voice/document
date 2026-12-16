# 5. ハーネス

人は LLM を直接操作しておらず、GitHub Copilot を介して使っている。

## 5.1 ハーネス

LLM をコンテキストとツールにつなぎ、AI エージェントとして動かすソフトウェアを、ハーネスと呼ぶ[^1]。GitHub Copilot は、このハーネスに当たる。

<picture>
  <source media="(max-width: 600px)" srcset="img/harness-narrow.png 2x">
  <img src="img/harness.png" alt="人は、ハーネス（GitHub Copilot）にプロンプトを入力し、回答を受け取る。ハーネスは、LLM を、コンテキスト（ファイル、カスタム指示、会話の履歴）とツール（ファイルの読み書き、コマンドの実行）につなぐ。ハーネスは LLM にリクエストを送り、LLM は回答かツールの呼び出しを返す">
</picture>

<div class="supplement" markdown>

ハーネスという語が指す範囲は、話し手によって異なる[^2]。この資料では、Visual Studio Code Docs の定義に合わせる。

</div>

## 5.2 プロンプトから回答まで

LLM が返すのは、回答か、ツールの呼び出しのどちらかである。ファイルの読み書きやコマンドの実行は、ハーネスが行い、その結果を LLM に送る[^1][^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/agent-loop-narrow.png 2x">
  <img src="img/agent-loop.png" alt="人、ハーネス、LLM のやり取り。人が「CAN の受信フィルタを追加して」と入力する。ハーネスは、指示、コンテキスト、ツールの定義、プロンプトを LLM に送る。LLM は、ツールの呼び出し「can_driver.c を読む」を返す。ハーネスは、ファイルを読み、それまでの履歴とファイルの内容を LLM に送る。LLM は、ツールの呼び出し「can_driver.c を編集する」を返す。ハーネスは、承認を確認してファイルを編集し、それまでの履歴と編集の結果を LLM に送る。LLM は、回答「受信フィルタを追加しました」を返し、ハーネスが人に回答を返す">
</picture>

ハーネスは、LLM にリクエストを送るたびに、それまでの履歴をまとめて送り直している（1.4）。

## 5.3 GitHub Copilot

VS Code と GitHub Copilot CLI は、画面は違っても、同じ Copilot ハーネスで動いている[^1]。これまでの章で説明した履歴の送り直し、圧縮、サブエージェントは、このハーネスの機能である。

<picture>
  <source media="(max-width: 600px)" srcset="img/copilot-harness-narrow.png 2x">
  <img src="img/copilot-harness.png" alt="VS Code、GitHub Copilot CLI、GitHub Copilot app は、共通のランタイムで動く Copilot ハーネスを使う。Copilot ハーネスの機能は、リクエストの準備（5.2）、ツールの実行と承認（5.2）、会話の履歴の管理（1.4）、圧縮（4.2）、サブエージェント（4.3）である">
</picture>

## 5.4 モデルとハーネス

モデルとハーネスは、別のものである。Copilot ハーネスで Claude のモデルを選んでも、ハーネスは Copilot のままである[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/model-harness-narrow.png 2x">
  <img src="img/model-harness.png" alt="Copilot ハーネスの中で、モデルピッカーでモデル（Claude Sonnet 5.5、GPT-6.1 Terra、Claude Opus 5.5、GPT-6.3 Astra）を切り替える。モデルを切り替えても、ハーネスは変わらない">
</picture>

モデルを切り替えても、セッション、圧縮、サブエージェントの使い方は変わらない。

<div class="key-message" markdown>

人が操作しているのは**ハーネス**で、履歴の送り直し、ツールの実行、圧縮は、LLM ではなくハーネスが行う。モデルを切り替えても、ハーネスは変わらない。

</div>

[^1]: [Understand agent harnesses（Visual Studio Code Docs、2026年12月15日）](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
[^2]: 渡邉洋平「[Agentic Codingとハーネスエンジニアリング ——AIの自走性能を最大化するためのしくみと考え方](https://gihyo.jp/article/2026/10/agentic-coding-and-harness-engineering)」（gihyo.jp、2026年10月2日）
[^3]: [Tool use with Claude（Claude Platform Docs）](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
