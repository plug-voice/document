# 1. 準備

ハンズオンは、題材のフォルダを VS Code と Copilot CLI で開き、GitHub Copilot にサインインした状態から始める。

## 1.1 題材

題材は、リングバッファを C で実装した小さなプロジェクトである。題材と、5章と6章で使うサンプルのファイルを、[copilot-hands-on.zip](download/copilot-hands-on.zip) にまとめた。ダウンロードして展開する。

```text
copilot-hands-on/
├── ring-buffer/          VS Code と Copilot CLI で開くフォルダ
│   ├── ring_buffer.h     関数の宣言
│   ├── ring_buffer.c     rb_init()、rb_put()、rb_get() の実装
│   └── docs/
│       └── spec.md       仕様
└── samples/              5章と6章でコピーするファイル
    ├── AGENTS.md
    └── code-review/
        └── SKILL.md
```

ハンズオンでは、GitHub Copilot による変更を差分で確認するところまでを行い、ビルドは行わない。

## 1.2 VS Code

1. VS Code の「File」>「Open Folder」で、展開した `copilot-hands-on` の中の `ring-buffer` フォルダを開く。フォルダを信頼するかどうかを尋ねられたら、信頼する[^1]
2. タイトルバーの「Sign In」を選び、GitHub Copilot を使える GitHub アカウントでサインインする[^2]

    ![VS Code で ring-buffer フォルダを開いた画面。左の Explorer に docs/spec.md、ring_buffer.c、ring_buffer.h が表示され、タイトルバーの右に Sign In のボタン、画面の右に Chat ビューがある](img/vscode-window.png)

3. ++ctrl+alt+i++ で Chat ビューを開く。GitHub Copilot への質問や依頼は、Chat ビューの入力欄に入力する[^1]

    ![Chat ビューの入力欄。入力欄の中に Agent と Auto、入力欄の下に Copilot と Manual permissions が表示されている](img/vscode-chat-input.png){ width="460" }

## 1.3 Copilot CLI

Copilot CLI は、ターミナルから GitHub Copilot を使うツールである[^3]。

1. ターミナルで次のコマンドを実行し、Copilot CLI をインストールする。Node.js 22 以上が必要である。Windows では、`winget install GitHub.Copilot` でもインストールできる[^4]

    ```shell
    npm install -g @github/copilot
    ```

2. `ring-buffer` フォルダに移動し、Copilot CLI を起動する

    ```shell
    cd copilot-hands-on/ring-buffer
    copilot
    ```

3. フォルダのファイルを信頼するかどうかを尋ねられたら、「1. Yes」を選ぶ[^4]

    ![Copilot CLI の Confirm folder trust の画面。Do you trust the files in this folder? の下に、1. Yes、2. Yes, and remember this folder for future sessions、3. No (Esc) が表示されている](img/cli-trust.png)

4. `/login` を入力し、画面の指示に従って GitHub アカウントでサインインする。質問や依頼は、画面の下の `❯` の入力欄に入力する[^4]

    ![Copilot CLI を起動した画面。Please use /login to sign in to use Copilot と表示され、画面の下に入力欄と、Interactive、Manual Approval の表示がある](img/cli-start.png)

<div class="key-message" markdown>

**VS Code** と **Copilot CLI** のどちらでも、題材のフォルダを開き、GitHub Copilot にサインインする。

</div>

[^1]: [Quickstart: Complete your first task with an agent（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/quickstart)。入力欄の画像は、このページのもの（CC BY 3.0 US）
[^2]: [Set up GitHub Copilot in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/setup/copilot)
[^3]: [GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
[^4]: [GitHub Copilot CLI の使い方を始める（GitHub Docs）](https://docs.github.com/ja/copilot/get-started/cli-quickstart)
