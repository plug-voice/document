# 3. コンテキストウィンドウ

コンテキストウィンドウには上限があり、会話の履歴で消費される。空きを確保する方法は、マルチエージェント、コンパクト、セッションの切り替えの3つである。

## 3.1 1回に参照できる量の上限

コンテキストウィンドウは、LLM が1回の処理で参照できる範囲である。送信した内容と、LLM の回答の両方が含まれる。

上限は、Anthropic と OpenAI の現行の4段階では、どのモデルも約100万トークンである。段階を上げても、上限は増えない。

<div class="supplement" markdown>

Copilot では、一部のモデルで、既定のサイズと、100万トークンに拡張したサイズを選択できる。[^supported] 使用中のサイズは、`/context` で確認できる（3.3）。

</div>

## 3.2 履歴による消費

Copilot は毎回、履歴全体を送信する（1.3）ため、会話が続くほど空きが減る。

<div class="fig fig-band" markdown data-title="コンテキストウィンドウの内訳の変化（割合は説明用の例）">

- **調査の開始時**
    - 指示とツール：12
    - **履歴**：8
    - 空き：80
- **修正の完了時**
    - 指示とツール：12
    - **履歴**：38
    - 空き：50
- **別の作業も続けた後**
    - 指示とツール：12
    - **履歴**：68
    - 空き：20

</div>

空きが残っていても、トークン数が増えると、回答の正確さは低下する。この現象は「context rot」と呼ばれている。[^window] 不要な履歴は、料金と回答の質の両方に影響する。

## 3.3 内訳の確認

Copilot CLI で `/context` を実行すると、使用中のモデル、使用量と上限、次の内訳が表示される。[^manage]

<div class="rows-focus" markdown>

| 表示 | 内容 |
| --- | --- |
| System Prompt | Copilot の基本の指示 |
| Custom Instructions | 読み込まれたカスタム指示 |
| System Tools、MCP Tools | LLM が使用できるツールの定義 |
| **Messages** | 会話の履歴 |
| Free Space | 空き |
| Buffer | LLM の回答などのために確保された領域 |

</div>

会話が続くと増えるのは、Messages である。VS Code では、チャットの入力欄にあるコンテキストウィンドウの表示にマウスポインターを合わせると、トークン数と内訳が表示される。

## 3.4 マルチエージェント

マルチエージェントは、作業を別のコンテキストウィンドウに分け、結果だけを戻す仕組みである。作業を任される側を「サブエージェント」と呼ぶ。

<div class="fig fig-talk" markdown>

1. **メイン** → **サブエージェント**：受信処理を呼び出している箇所の調査を任せる
2. **サブエージェント** → **サブエージェント**：多数のファイルを読み取る
3. **サブエージェント** → **メイン**：該当した箇所の一覧を戻す

</div>

読み取ったファイルの内容は、メインのコンテキストウィンドウを消費しない。一方、サブエージェントも LLM に送信するため、合計のトークン消費量は増える。短時間の調査や小さな修正は、サブエージェントに分けずに指示する。[^sub]

## 3.5 コンパクト

コンパクトは、会話の履歴を要約に置き換える機能である。Copilot CLI と VS Code のどちらでも、`/compact` で実行する。

<div class="fig fig-compare plain" markdown>

| 要約の後も残る内容 | 失われることがある内容 |
| --- | --- |
| 会話の要点 | メッセージの正確な文言 |
| 人が最初に出した指示 | コマンドの出力の全文 |
| 計画と ToDo の現在の状態 | 会話の初期に決めた細かな事項 |

</div>

- 実行した後は、元に戻せない
- `/compact 受信バッファの修正方針を残す` のように、残したい内容を指定できる
- Copilot CLI では使用量が約80%に達したとき、VS Code では上限に近づいたときに、自動でも実行される

## 3.6 セッションの切り替え

話題が変わったら、新しいセッションを開始する。新しいセッションには、前の会話の履歴が送信されない。Copilot CLI では `/new` または `/clear`、VS Code のチャットでは `/clear` で開始する。

<div class="rows-focus" markdown>

| 状況 | 対応 |
| --- | --- |
| 同じ不具合の修正とテストを続ける | 同じセッションを続ける |
| 同じ不具合の作業で、空きが少なくなった | `/compact` を実行する |
| **SPI ドライバなど、別の作業を始める** | セッションを切り替える |
| **修正の方針を誤り、最初からやり直す** | セッションを切り替える |
| **コンパクトを繰り返し、必要な内容が失われた** | セッションを切り替える |

</div>

<div class="key-message" markdown>

話題が変わったら、**セッションを切り替えて**、コンテキストウィンドウを空ける。

</div>

[^supported]: GitHub「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（英語）
[^window]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（英語）
[^manage]: 3.3、3.5、3.6 の出典：GitHub「[Managing context for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management)」、VS Code「[Manage agent sessions in VS Code](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)」（いずれも英語）
[^sub]: VS Code「[Use subagents in Visual Studio Code](https://code.visualstudio.com/docs/agents/run/subagents)」（英語）
