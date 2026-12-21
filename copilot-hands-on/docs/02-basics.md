# 2. 基本操作

GitHub Copilot に依頼する前に、どのモデルに、どの情報を渡し、どこまで任せるかを選ぶ。VS Code と Copilot CLI では、操作は違うが、同じものを選べる。

この章の演習は、VS Code と Copilot CLI の両方で行う。

## 2.1 モデル

モデルによって、回答の速さ、推論の深さ、料金が違う[^1]。一覧の Copilot Fusion や Auto を選ぶと、依頼に合わせてモデルが自動で選ばれる。

=== "VS Code"

    1. 入力欄のモデルのピッカーで、Auto を選ぶ[^2]

        ![VS Code のモデルのピッカー。一覧に Copilot Fusion、Claude Haiku 5.5、Claude Opus 5.5、GPT-6.1 Sol などのモデルが表示されている](img/vscode-model.png){ width="420" }

    2. 次の質問を送信する

        ```text
        このプロジェクトの構成と、リングバッファの動作を説明して。
        ```

    3. 「New Chat」（+）で新しい会話を始め、ピッカーで一覧から別のモデルを選んで、同じ質問を送信する

=== "Copilot CLI"

    1. `/model` を入力して ++enter++ を押し、一覧から Auto を選ぶ[^3]

        ![Copilot CLI の入力欄に「/model」と入力し、候補の先頭に /model と、その説明 Select the AI model for this session が表示されている](img/cli-model.png)

    2. 次の質問を送信する

        ```text
        このプロジェクトの構成と、リングバッファの動作を説明して。
        ```

    3. `/new` で新しい会話を始め、`/model` で一覧から別のモデルを選んで、同じ質問を送信する

!!! success "確認すること"

    - 回答が返るまでの時間と説明の詳しさが、モデルによって違う

## 2.2 コンテキストサイズ

コンテキストサイズは、1回の依頼でモデルが扱える情報の量の上限である。指示、会話の履歴、ファイルの内容、ツールの出力、依頼がこの量に含まれる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-size-narrow.png 2x">
  <img src="img/context-size.png" alt="通常のコンテキストサイズと長いコンテキストの比較。どちらも、指示、会話の履歴、ファイル、ツールの出力、依頼が入り、残りが空きになる。長いコンテキストは上限が大きく空きが多いが、料金が増えることがある">
</picture>

一部のモデルでは、通常より大きいコンテキストサイズを選べる。大きくすると一度に扱える情報は増えるが、料金が増えることがあるので、まず通常のサイズで依頼する[^4]。

=== "VS Code"

    1. 2.1 の会話のまま、入力欄の右にあるコンテキストウィンドウの表示にカーソルを合わせ、使った量を見る[^5]

        ![VS Code で、入力欄の右にあるコンテキストウィンドウの表示にカーソルを合わせた画面。Context Window に 81.8K / 1M tokens と、使った割合の 8% が表示されている](img/vscode-context.png){ width="480" }

    2. 同じ会話で次の質問を送信し、もう一度、使った量を見る

        ```text
        rb_get() の動作を説明して。
        ```

    3. モデルのピッカーで、モデルの名前の横にある「>」を選び、Context Size で選べるサイズを見る。サイズは変えない[^2]

        ![VS Code のモデルの設定。GPT-6.1 Sol の Effort Level に Low から Max、Context Size に 272K と 1M が表示されている](img/vscode-model-config.png){ width="380" }

=== "Copilot CLI"

    1. 2.1 の会話のまま `/context` を実行し、使った量を見る[^3]
    2. 同じ会話で次の質問を送信し、もう一度 `/context` を実行する

        ```text
        rb_get() の動作を説明して。
        ```

    3. `/model` の一覧でモデルを選んで ++tab++ を押し、Context の列が、通常と長いコンテキストで切り替わることを確認する。サイズは変えずに ++esc++ で閉じる[^3]

!!! success "確認すること"

    - 同じ会話で質問を続けると、使った量が増える

## 2.3 ファイルの指定

依頼の対象のファイルは、名前を指定して依頼に加える[^6]。

=== "VS Code"

    1. 「New Chat」（+）で新しい会話を始める
    2. 入力欄に `#ring` まで入力し、候補から `ring_buffer.c` を選ぶ[^6]

        ![VS Code の入力欄に「#ring」と入力し、候補に ring_buffer.c と ring_buffer.h が表示されている](img/vscode-hash.png){ width="455" }

    3. 続けて質問を入力し、送信する

        ```text
        #ring_buffer.c の rb_put() で、head を RB_SIZE で割った余りにしているのはなぜ？
        ```

=== "Copilot CLI"

    1. `/new` で新しい会話を始める
    2. 入力欄に `@ring` まで入力し、候補から `ring_buffer.c` を選ぶ[^3]

        ![Copilot CLI の入力欄に「@ring」と入力し、候補に @ring_buffer.c と @ring_buffer.h が表示されている](img/cli-at.png){ width="450" }

    3. 続けて質問を入力し、送信する

        ```text
        @ring_buffer.c の rb_put() で、head を RB_SIZE で割った余りにしているのはなぜ？
        ```

!!! success "確認すること"

    - 回答が、`ring_buffer.c` の `rb_put()` のコードをもとに説明している

## 2.4 モード

GitHub Copilot には、質問、計画、自律の3つのモードがある。VS Code[^7] でも Copilot CLI[^3] でも、Interactive、Plan、Autopilot と表示される。

<picture>
  <source media="(max-width: 600px)" srcset="img/modes-narrow.png 2x">
  <img src="img/modes.png" alt="3つのモードの比較。質問（Interactive）は、人が依頼すると Copilot が回答や変更をし、次の依頼を待つ。計画（Plan）は、人が依頼すると Copilot が計画を作成し、人が承認すると実装する。承認まで、ファイルは変更されない。自律（Autopilot）は、人が依頼すると、Copilot が次の依頼を待たずに作業を続け、完了と判断するまで進める">
</picture>

ここまでの演習は Interactive で行った。ここでは Plan を試し、Autopilot は 3.4 で試す。

=== "VS Code"

    1. 入力欄のピッカーの Agent mode で、Plan を選ぶ[^7]

        ![VS Code のピッカーの Agent mode。Interactive、Plan、Autopilot と、それぞれの説明が表示されている](img/vscode-mode.png){ width="410" }

    2. 次の依頼を送信する。GitHub Copilot から質問されたら回答する

        ```text
        満杯のときに、最も古いデータを上書きして書き込むモードを追加する計画を作成して。
        変更するのは ring_buffer.h、ring_buffer.c、docs/spec.md の3つにする。
        ```

    3. 計画が表示されたら、実装はせずに、Agent mode を Interactive に戻す

=== "Copilot CLI"

    1. 画面の下の表示が Plan になるまで ++shift+tab++ を押す[^3]

        ![Copilot CLI で、画面の下の表示が Plan · Manual Approval に変わっている](img/cli-mode.png)

    2. 次の依頼を送信する。GitHub Copilot から質問されたら回答する

        ```text
        満杯のときに、最も古いデータを上書きして書き込むモードを追加する計画を作成して。
        変更するのは ring_buffer.h、ring_buffer.c、docs/spec.md の3つにする。
        ```

    3. 計画が表示されたら、実装はせずに、表示が Interactive になるまで ++shift+tab++ を押す

!!! success "確認すること"

    - 変更するファイルと手順を書いた計画が表示される
    - `ring_buffer.h`、`ring_buffer.c`、`docs/spec.md` の内容は変わっていない

## 2.5 権限

GitHub Copilot がファイルの編集やコマンドの実行の前に、人に承認を求めるかどうかは、権限で選ぶ。すべての操作を自動で承認する権限では、人が確認しないので、AI の誤りで意図しない変更が起こることがある[^8]。ハンズオンでは、GitHub Copilot の操作を1つずつ確認するために、人が承認する権限で進める。

=== "VS Code"

    | 権限 | 承認 |
    | --- | --- |
    | Manual permissions | 許可されていない操作は、人が承認する |
    | Assisted permissions | AI が安全と判断した操作は、自動で承認される |
    | Allow all | すべての操作が、自動で承認される |

    Manual permissions では、コマンドの実行の前に承認を求められる[^9]。

    <picture>
      <source media="(max-width: 600px)" srcset="img/approval-vscode-narrow.png 2x">
      <img src="img/approval-vscode.png" alt="VS Code で承認を求められる操作と選択肢。コマンドを実行する前に承認を求め、Allow Once を選ぶとこの1回だけ実行し、Skip を選ぶと実行しない">
    </picture>

    1. 入力欄のピッカーの Permissions が Manual permissions になっていることを確認する。違うときは、Manual permissions を選ぶ[^8]

        ![VS Code のピッカーの Permissions。Manual permissions、Assisted permissions、Allow all と、それぞれの説明が表示されている](img/vscode-permissions.png){ width="410" }

    2. 「New Chat」（+）で新しい会話を始め、次の依頼を送信する

        ```text
        mkdir コマンドで、tmp フォルダを作成して。
        ```

    3. コマンドの実行の承認を求められたら、「Skip」を選ぶ

=== "Copilot CLI"

    | 権限 | 承認 |
    | --- | --- |
    | Manual Approval | 許可されていない操作は、人が承認する |
    | Assisted Permissions | AI が安全と判断した操作は、自動で承認される |
    | Allow All | すべての操作が、自動で承認される |

    Manual Approval では、ファイルの編集とコマンドの実行の前に承認を求められる[^10]。

    <picture>
      <source media="(max-width: 600px)" srcset="img/approval-cli-narrow.png 2x">
      <img src="img/approval-cli.png" alt="Copilot CLI で承認を求められる操作と選択肢。ファイルを編集する前とコマンドを実行する前に承認を求め、Yes を選ぶとこの1回だけ許可し、No を選ぶと別の方法を伝える">
    </picture>

    1. 画面の下の表示が Manual Approval になっていることを確認する。違うときは、`/permissions` で Manual Approval を選ぶ[^11]

        ![Copilot CLI の Select Permission Mode の画面。1. Manual Approval、2. Assisted Permissions、3. Allow All と、それぞれの説明が表示されている](img/cli-permissions.png)

    2. `/new` で新しい会話を始め、次の依頼を送信する

        ```text
        mkdir コマンドで、tmp フォルダを作成して。
        ```

    3. コマンドの実行の承認を求められたら、「No」を選ぶ

!!! success "確認すること"

    - コマンドを実行する前に、承認を求められる
    - 「Skip」か「No」を選ぶと、`tmp` フォルダは作成されない

<div class="key-message" markdown>

依頼の前に、**モデル**とコンテキストサイズ、渡す**ファイル**、任せる範囲を決める**モード**と**権限**を選ぶ。

</div>

[^1]: [Language models（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/language-models)
[^2]: [Configure and use language models in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/language-models)。画像は、このページのもの（CC BY 3.0 US）
[^3]: [GitHub Copilot CLI command reference（GitHub Docs）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
[^4]: [Choose a model（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/guides/choose-a-model)
[^5]: [Manage agent sessions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)。画像は、このページのもの（CC BY 3.0 US）
[^6]: [Add context to chat（Visual Studio Code Docs）](https://code.visualstudio.com/docs/chat/copilot-chat-context)
[^7]: [Plan work with agents in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/planning)
[^8]: [Manage approvals and permissions（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/approvals)
[^9]: [Quickstart: Complete your first task with an agent（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/quickstart)
[^10]: [GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
[^11]: [Configuring GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli)
