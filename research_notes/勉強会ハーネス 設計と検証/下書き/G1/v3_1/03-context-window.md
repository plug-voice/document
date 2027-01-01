# 3. コンテキストウィンドウ

LLM が1回に参照できる量には上限があり、履歴の送信で消費される。対策は、マルチエージェントによる作業の分割、コンパクトによる履歴の要約、セッションの切り替えの3つである。

## 3.1 コンテキストウィンドウは1回に参照できる範囲である

コンテキストウィンドウは、LLM が1回の回答を生成するときに参照できる範囲で、大きさに上限がある。送信した内容に加え、生成する回答も含む。[^window] 2章の8モデルの上限は、いずれも約100万トークンである。

## 3.2 会話を続けると、履歴が空きを消費する

履歴には、依頼と回答のほか、Copilot が読み取ったファイルやコマンドの出力も残る。履歴は毎回送信されるため、会話を続けるほど空きが減る。

<div class="fig fig-band" markdown data-title="uart-driver の作業中の変化（長さは説明用）">

- **開始時**
    - 指示とツール：12
    - 空き：88
- **原因の調査後**
    - 指示とツール：12
    - **履歴**：38
    - 空き：50
- **修正とテストの後**
    - 指示とツール：12
    - **履歴**：63
    - 空き：25

</div>

履歴が増えると、入力の料金も増える。さらに、トークン数が増えるにつれて、回答の正確さが低下する。[^window] 上限に余裕があっても、不要な履歴は減らすほうがよい。

## 3.3 内訳は `/context` で確認する { #33-context }

Copilot CLI で `/context` を実行すると、使用中のモデル、使用量と上限、次の内訳が表示される。[^manage]

| 表示 | 内容 |
| --- | --- |
| System Prompt | Copilot の基本の指示 |
| Custom Instructions | 利用者が用意した指示 |
| System Tools、MCP Tools | ツール（ファイルの読み取りなどの機能）の定義 |
| Messages | 会話の履歴 |
| Free Space | 空き |
| Buffer | 回答などのために確保された領域 |

VS Code では、チャットの入力欄にあるコンテキストウィンドウの表示にマウスポインターを合わせると、トークン数と内訳が表示される。[^vscode]

## 3.4 対策1：マルチエージェントで作業を分割する

マルチエージェントは、作業を別のコンテキストウィンドウに分け、結果だけを元の会話に戻す仕組みである。分けた作業は、サブエージェントが担当する。

<div class="fig fig-talk" markdown data-title="受信処理の調査を任せる例">

1. **元の会話** → **サブエージェント**：受信処理の調査を依頼
2. **サブエージェント** → **サブエージェント**：自分のウィンドウで多数のファイルを読み取る
3. **サブエージェント** → **元の会話**：原因の候補と該当箇所だけを報告

</div>

元の会話には、ファイルの内容が残らない。ただし、サブエージェントも LLM に送信するため、合計のトークン消費量は増える。[^subagent] 小さな修正は、元の会話で直接依頼すれば足りる。

## 3.5 対策2：コンパクトで履歴を要約する

コンパクトは、履歴を要約に置き換えて空きを増やす操作である。Copilot CLI でも VS Code でも `/compact` で実行し、残す内容を指定できる。

```text
/compact 受信データが欠落する原因と、修正方針を残す
```

コマンドの全出力や初期の細かい決定などは、要約で失われることがあり、元に戻せない。空きが少なくなると、コンパクトは自動でも実行される（Copilot CLI では、使用量が約80%に達したとき）。このため、重要な決定はファイルへ書き出しておく。

## 3.6 対策3：話題が変わったらセッションを切り替える

セッションは、履歴を共有する一続きの会話である。新しいセッションは、履歴がない状態で始まる。

| 状況 | 操作 |
| --- | --- |
| UART の修正に続けて、そのテストを書く | 同じセッションを続ける |
| UART の作業の途中で、履歴が増えた | `/compact` を実行する |
| UART の修正が終わり、SPI ドライバの作業を始める | 新しいセッションを始める |
| 調査の方向を誤った、またはコンパクトの繰り返しで情報が失われた | 新しいセッションを始める |

新しいセッションは、Copilot CLI では `/new`、VS Code ではチャットの `/clear` で始める。前の結論が必要な場合は、最初の依頼に書く。

[^window]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（定義と、精度の低下）
[^manage]: GitHub「[Managing context for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management)」（`/context`、コンパクト、セッションを切り替える場面）
[^vscode]: VS Code「[Manage agent sessions in VS Code](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)」（VS Code での操作）
[^subagent]: VS Code「[Use subagents in Visual Studio Code](https://code.visualstudio.com/docs/agents/run/subagents)」（仕組みと適した作業）
