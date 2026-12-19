# 2. 基本操作

GitHub Copilot に依頼する前に、どのモデルに、どの情報を渡し、どこまで任せるかを選ぶ。VS Code と Copilot CLI は、操作は違うが、同じものを選べる。

## 2.1 モデル

依頼を処理するモデルは、VS Code では入力欄のモデルのピッカーで[^1]、Copilot CLI では `/model` で選ぶ[^2]。一覧の Copilot Fusion や Auto を選ぶと、依頼に合わせてモデルが自動で選ばれる。

![VS Code のモデルのピッカー。一覧に Copilot Fusion、Claude Haiku 5.5、Claude Opus 5.5、GPT-6.1 Sol などのモデルが表示されている](img/vscode-model.png){ width="420" }

![Copilot CLI の入力欄に「/model」と入力し、候補の先頭に /model と、その説明 Select the AI model for this session が表示されている](img/cli-model.png)

1. VS Code で、入力欄のモデルの名前を選び、選べるモデルを確認する
2. Copilot CLI で、`/model` を入力して ++enter++ を押し、選べるモデルを確認する。++esc++ で閉じる

## 2.2 コンテキストサイズ

コンテキストサイズは、1回の依頼でモデルが扱える情報の量の上限であり、指示、会話の履歴、ファイルの内容、ツールの出力、依頼が、この中に入る[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-size-narrow.png 2x">
  <img src="img/context-size.png" alt="通常のコンテキストサイズと長いコンテキストの比較。どちらも、指示、会話の履歴、ファイル、ツールの出力、依頼が入り、残りが空きになる。長いコンテキストは上限が大きく空きが多いが、料金が増えることがある">
</picture>

一部のモデルは、通常より大きいコンテキストサイズを選べる。大きくすると一度に扱える情報は増えるが、料金が増えることがあるので、まず通常のサイズで依頼する[^4]。

VS Code では、モデルのピッカーでモデルの名前の横の「>」を選び、Context Size で選ぶ[^1]。Copilot CLI では、`/model` の一覧でモデルを選んで ++tab++ を押すと、Context の列が、通常と長いコンテキストで切り替わる[^2]。

![VS Code のモデルの設定。GPT-6.1 Sol の Effort Level に Low から Max、Context Size に 272K と 1M が表示されている](img/vscode-model-config.png){ width="380" }

## 2.3 ファイルの指定

依頼の対象のファイルは、VS Code では `#`[^5]、Copilot CLI では `@`[^2] に続けてファイル名を入力して指定する。

![VS Code の入力欄に「#ring」と入力し、候補に ring_buffer.c と ring_buffer.h が表示されている](img/vscode-hash.png){ width="455" }

![Copilot CLI の入力欄に「@ring」と入力し、候補に @ring_buffer.c と @ring_buffer.h が表示されている](img/cli-at.png){ width="450" }

1. VS Code で `#ring` まで入力し、候補から `ring_buffer.c` を選んで、次の質問を送信する

    ```text
    #ring_buffer.c の rb_put() で、head を RB_SIZE で割った余りにしているのはなぜ？
    ```

2. Copilot CLI で `@ring` まで入力し、候補から `ring_buffer.c` を選んで、同じ質問を送信する
3. 回答を、`ring_buffer.c` のコードと照らし合わせて確認する

## 2.4 モード

GitHub Copilot には、質問、計画、自律の3つのモードがあり、VS Code[^7] と Copilot CLI[^2] は、同じ名前の Interactive、Plan、Autopilot で表示する。

<picture>
  <source media="(max-width: 600px)" srcset="img/modes-narrow.png 2x">
  <img src="img/modes.png" alt="3つのモードの比較。質問（Interactive）は、人が依頼すると Copilot が回答や変更をし、次の依頼を待つ。計画（Plan）は、人が依頼すると Copilot が計画を作成し、人が承認すると実装する。承認まで、ファイルは変更されない。自律（Autopilot）は、人が依頼すると、Copilot が次の依頼を待たずに作業を続け、完了と判断するまで進める">
</picture>

VS Code では入力欄のピッカーの Agent mode で、Copilot CLI では ++shift+tab++ で切り替える。

![VS Code のピッカーの Agent mode。Interactive、Plan、Autopilot と、それぞれの説明が表示されている](img/vscode-mode.png){ width="410" }

![Copilot CLI の画面の下の表示が、Plan · Manual Approval に変わっている](img/cli-mode.png)

1. VS Code で、ピッカーを開き、Agent mode の3つのモードを確認する
2. Copilot CLI で ++shift+tab++ を押し、画面の下の表示が Plan、Autopilot と変わることを確認する
3. どちらも、Interactive に戻す。ハンズオンは、Interactive で進める

## 2.5 権限

GitHub Copilot がファイルの編集やコマンドの実行の前に、人に承認を求めるかどうかは、権限で選ぶ。

<div class="fit-narrow" markdown>

| VS Code | Copilot CLI | 承認 |
| --- | --- | --- |
| Manual permissions | Manual Approval | 許可されていない操作は、人が承認する |
| Assisted permissions | Assisted Permissions | AI が安全と判断した操作は、自動で承認される |
| Allow all | Allow All | すべての操作が、自動で承認される |

</div>

VS Code では入力欄のピッカーの Permissions で[^6]、Copilot CLI では `/permissions` で選ぶ[^8]。

![VS Code のピッカーの Permissions。Manual permissions、Assisted permissions、Allow all と、それぞれの説明が表示されている](img/vscode-permissions.png){ width="410" }

![Copilot CLI の Select Permission Mode の画面。1. Manual Approval、2. Assisted Permissions、3. Allow All と、それぞれの説明が表示されている](img/cli-permissions.png)

Allow all は承認を省くので、AI の誤りで、意図しない変更が起こることがある[^6]。ハンズオンでは、GitHub Copilot の操作を1つずつ確認するために、Manual permissions と Manual Approval で進める。

<div class="key-message" markdown>

依頼の前に、**モデル**とコンテキストサイズ、渡す**ファイル**、任せる範囲を決める**モード**と**権限**を選ぶ。

</div>

[^1]: [Configure and use language models in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/language-models)。画像は、このページのもの（CC BY 3.0 US）
[^2]: [GitHub Copilot CLI command reference（GitHub Docs）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
[^3]: [Language models（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/language-models)
[^4]: [Choose a model（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/guides/choose-a-model)
[^5]: [Add context to chat（Visual Studio Code Docs）](https://code.visualstudio.com/docs/chat/copilot-chat-context)
[^6]: [Manage approvals and permissions（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/approvals)
[^7]: [Plan work with agents in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/planning)
[^8]: [Configuring GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli)
