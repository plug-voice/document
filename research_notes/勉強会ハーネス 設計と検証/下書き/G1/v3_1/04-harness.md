# 4. ハーネス

人は LLM を直接操作していない。人と LLM の間にハーネス（Copilot）があり、送信する内容の組み立て、ツールの実行、コンテキストウィンドウの管理を行っている。

## 4.1 Copilot は人と LLM の間にあるハーネスである

ハーネスは、LLM をファイルやツールにつなぎ、作業を進行させるソフトウェアである。[^harness]

<div class="fig fig-compare plain" markdown data-title="uart-driver の作業での分担">

| 開発者 | Copilot（ハーネス） | LLM |
| --- | --- | --- |
| 不具合の調査と修正を依頼する | 依頼、履歴、ツールの定義をまとめて送信する | 次に必要な操作を判断する |
| ファイルの変更やコマンドの実行を承認する | ファイルの読み書きやコマンドを実行する | 使用するツールを指定する |
| 結果を確認する | 履歴を保存し、コンテキストウィンドウを管理する | 回答を生成する |

</div>

VS Code の Copilot と Copilot CLI は、主要な機能に共通の実行基盤を使用している。Copilot で Claude のモデルを選択しても、ハーネスは Copilot のままである。

## 4.2 ファイルを読み取るのは LLM ではなく Copilot である

**ツール**は、ファイルの読み取りやコマンドの実行など、ハーネスが LLM に提供する機能である。LLM が行うのは使用するツールの指定までで、Copilot がツールを実行し、結果を履歴に加えて LLM に再び送信する。

<div class="fig fig-talk" markdown data-title="1回の依頼で行われる処理">

1. **開発者** → **Copilot**：「受信データが欠落する原因を調査し、修正して」
2. **Copilot** → **LLM**：依頼とツールの定義
3. **LLM** → **Copilot**：`uart_rx.c` の読み取りを要求
4. **Copilot** → **Copilot**：ファイルを読み取り、内容を履歴に追加
5. **Copilot** → **LLM**：ツールの定義、依頼、ファイルの内容
6. **LLM** → **Copilot**：`uart_rx.c` の変更を要求
7. **Copilot** → **Copilot**：必要に応じて承認を求め、変更して結果を履歴に追加
8. **Copilot** → **LLM**：ツールの定義、ここまでの履歴全体
9. **LLM** → **Copilot**：原因と変更内容の説明
10. **Copilot** → **開発者**：説明を表示

</div>

開発者の依頼は1回だが、LLM への送信は3回である（手順2、5、8）。送信のたびに履歴が長くなるため、多くのファイルを調査する作業では、1回の依頼でもコンテキストウィンドウを大きく消費する。

## 4.3 モデルやセッションの操作は、Copilot への指示である

`/model` や `/compact` などのコマンドは、LLM への質問ではなく、Copilot への指示である。[^commands]

<div class="fig fig-map" markdown data-title="開発者の操作と Copilot の動作（Copilot CLI の例）">

| 開発者の操作 | Copilot の動作 |
| --- | --- |
| `/model` | 送信先のモデルを変更する |
| `/context` | コンテキストウィンドウの内訳を表示する |
| `/compact` | 保存している履歴を要約に置き換える |
| `/new` | 履歴を引き継がず、新しいセッションを始める |

</div>

開発者は、これらの操作で送信先と送信する内容を調整できる。資料全体の要点は、次の3つである。

1. 作業の難易度と単価から、モデルの段階を選択する。
2. 同じ作業の途中で履歴が増えたら、`/compact` を実行する。
3. 話題が変わったら、新しいセッションを始める。

まず、使用中のセッションで `/context` を実行し、Messages が占める割合を確認する。

[^harness]: VS Code「[Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)」（定義と、LLM との分担）
[^commands]: GitHub「[GitHub Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)」（コマンドの一覧）
