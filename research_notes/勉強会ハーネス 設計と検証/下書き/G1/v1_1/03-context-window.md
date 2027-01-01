# 3. コンテキストウィンドウ

コンテキストウィンドウには上限があり、会話が続くほど空きが減る。対策は3つある。

| 場面 | 対策 |
| --- | --- |
| 大量のファイルやログを調べる | マルチエージェント（3.3） |
| 同じ話題を続けたいが、空きが少ない | コンパクト（3.4） |
| 話題が変わった | セッションの切り替え（3.5） |

## 3.1 サイズの制限

コンテキストウィンドウは、LLM が1回に参照できる量である。送信された内容だけでなく、LLM が生成する回答も含む[^window]。Anthropic と OpenAI の現行の4段階では、どのモデルも約100万トークンである。

履歴は毎回すべて送信されるため（1.3）、会話が続くほど空きが減る。

<div class="fig fig-band" markdown data-title="会話が続くと、空きが減る（割合は説明のための例）">

- **1回目の依頼**
    - 指示とツールの定義：15
    - **履歴**：10
    - 空き：75
- **10回目の依頼**
    - 指示とツールの定義：15
    - **履歴**：60
    - 空き：25

</div>

上限に達していなくても、トークンが増えると回答の正確さは下がる。この現象を「context rot」と呼ぶ[^window]。

## 3.2 内訳の確認 { #32 }

コンテキストウィンドウの内訳は、Copilot CLI で `/context` を実行すると表示される。1行目が使用中のトークン数と上限で、その下に次の項目が並ぶ[^c-context]。Copilot での上限は、設定によって100万トークンより小さいことがある。

<div class="rows-focus" markdown>

| 表示 | 内容 |
| --- | --- |
| System Prompt | Copilot の基本の指示 |
| Custom Instructions | コーディング規約など、利用者が用意した指示 |
| System Tools | 標準のツールの定義 |
| MCP Tools | MCP サーバーで追加したツールの定義 |
| **Messages** | 会話の履歴 |
| **Free Space** | 空き |
| Buffer | LLM の回答などのために確保した領域 |

</div>

会話が続くと、Messages が増え、Free Space が減る。

VS Code では、チャットの入力欄にあるコンテキストウィンドウの表示にマウスポインターを合わせると、内訳が表示される[^v-sessions]。

## 3.3 マルチエージェント

マルチエージェントは、作業を別のコンテキストウィンドウに分け、結果だけを戻す仕組みである。作業を任されるエージェントを「サブエージェント」と呼ぶ。

<div class="fig fig-talk" markdown data-title="ソースコードの調査をサブエージェントに任せる">

1. **メイン** → **サブエージェント**：受信処理に関係するファイルの調査を依頼する
2. **サブエージェント** → **サブエージェント**：多数のファイルを読む
3. **サブエージェント** → **メイン**：原因と該当箇所だけを返す

</div>

読んだファイルの内容は、メインのコンテキストウィンドウには入らない。ただし、サブエージェントも LLM にトークンを送信するため、合計の消費量は増える。簡単な調べものや小さな修正は、そのまま依頼すればよい[^subagents]。

## 3.4 コンパクト

コンパクトは、会話の履歴を要約に置き換える機能である。`/compact` で実行し、残したい内容を続けて指定できる。

```text
/compact 受信バッファの調査結果を残す
```

要約なので、細部は失われることがある。実行した後は、元に戻せない[^c-context]。

<div class="fig fig-compare plain" markdown>

| 残る内容 | 失われることがある内容 |
| --- | --- |
| 会話の要点 | メッセージの正確な文言 |
| 利用者が出した指示 | コマンドの出力の全文 |
| 計画と ToDo リストの状態 | 会話の初期に決めた細かい内容 |

</div>

<div class="supplement" markdown>

コンパクトは自動でも実行される。Copilot CLI では、使用量が上限の約80%になると始まる。

</div>

## 3.5 セッションの切り替え

セッションは、ひと続きの会話である。新しいセッションには前の履歴が入らないため、コンテキストウィンドウが空く。Copilot CLI では `/new` か `/clear`、VS Code では `/clear` で切り替える[^c-commands]。

| 場面 | セッション |
| --- | --- |
| 不具合を調査し、続けて修正とテストを行う | 続ける |
| 試した修正の結果をもとに、別の修正を試す | 続ける |
| `uart-driver` の修正が終わり、別のドライバの作業を始める | **切り替える** |
| 調査の方向を間違えたので、やり直す | **切り替える** |
| コンパクトを繰り返し、重要な内容が失われている | **切り替える** |

前のセッションの内容が必要な場合は、新しいセッションの最初の依頼に書く。

<div class="key-message" markdown>

コンテキストウィンドウは、履歴の送信で消費される。同じ話題で空きが減ったら `/compact` を実行し、**話題が変わったらセッションを切り替える**。

</div>

[^window]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（コンテキストウィンドウ、英語）
[^c-context]: GitHub「[Managing context for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management)」（内訳、コンパクト、セッションを切り替える場面、英語）
[^v-sessions]: VS Code「[Manage agent sessions in VS Code](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)」（セッションの管理、英語）
[^subagents]: VS Code「[Use subagents in Visual Studio Code](https://code.visualstudio.com/docs/agents/run/subagents)」（サブエージェント、英語）
[^c-commands]: GitHub「[GitHub Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)」（コマンドの一覧、英語）
