# 1. 準備

ハンズオンは、当日までに事前準備を済ませ、教材のフォルダを VS Code と Copilot CLI で開いた状態から始める。

## 1.1 準備物

当日に準備を始めると演習の時間が足りなくなるので、次の4つは当日までに済ませておく。

| 準備物 | 当日までに済ませること |
| --- | --- |
| GitHub アカウント | GitHub Copilot Enterprise が割り当てられている |
| 教材 | copilot-hands-on.zip をダウンロードして展開する（1.2） |
| VS Code | 最新版にし、GitHub Copilot にサインインする（1.3） |
| Copilot CLI | インストールし、GitHub Copilot にサインインする（1.3） |

## 1.2 教材

演習では、教材のプロジェクト `ring-buffer` に GitHub Copilot で処理を追加してレビューし、`samples` のファイルを置いて結果の違いを確かめる。[copilot-hands-on.zip](download/copilot-hands-on.zip) をダウンロードし、展開する。

```text
copilot-hands-on/
├── ring-buffer/          演習で使うプロジェクト（2〜6章）
│   ├── ring_buffer.h     関数の宣言
│   ├── ring_buffer.c     rb_init()、rb_put()、rb_get() の実装
│   └── docs/
│       └── spec.md       仕様
└── samples/              ring-buffer にコピーして使うファイル
    ├── AGENTS.md         5章で使う
    └── code-review/
        └── SKILL.md      6章で使う
```

`ring-buffer` は、リングバッファを C で実装した小さなプロジェクトである。演習ではビルドを行わず、GitHub Copilot による変更は差分を読んで確認する。

## 1.3 インストールとサインイン

VS Code と Copilot CLI のタブの手順を両方とも行い、GitHub Copilot にサインインして、回答が返ることを確認する。

=== "VS Code"

    1. VS Code を最新版にする。インストールしていなければ、[ダウンロードのページ](https://code.visualstudio.com/download)からインストールする
    2. 「File」>「Open Folder」で、展開した `copilot-hands-on` の中の `ring-buffer` フォルダを開く。フォルダを信頼するかどうかを尋ねられたら、信頼する[^1]
    3. タイトルバーの「Sign In」を選び、GitHub Copilot Enterprise が割り当てられた GitHub アカウントでサインインする[^2]

        ![VS Code で ring-buffer フォルダを開いた画面。左の Explorer に docs/spec.md、ring_buffer.c、ring_buffer.h が表示され、タイトルバーの右に Sign In のボタン、画面の右に Chat ビューがある](img/vscode-window.png)

    4. ++ctrl+alt+i++ で Chat ビューを開き、入力欄の下の Session Target が「Copilot」になっていることを確認する[^1]

        ![Chat ビューの入力欄。入力欄の中に Agent と Auto、入力欄の下に Session Target の Copilot と Manual permissions が表示されている](img/vscode-chat-input.png){ width="460" }

    5. 入力欄に「こんにちは」と入力して送信し、回答が返ることを確認する

    Session Target の「Copilot」は、VS Code で GitHub Copilot にサインインすれば選べる。Copilot CLI などを別にインストールする必要はない[^3]。

=== "Copilot CLI"

    Copilot CLI は、ターミナルから GitHub Copilot を使うツールで、VS Code とは別にインストールする[^4]。

    | 方法 | コマンド |
    | --- | --- |
    | WinGet（Windows） | `winget install GitHub.Copilot` |
    | Homebrew（macOS、Linux） | `brew install --cask copilot-cli` |
    | npm（Node.js 22 以上） | `npm install -g @github/copilot` |

    1. 表のどれかのコマンドで、Copilot CLI をインストールする
    2. VS Code の手順2で `ring-buffer` を開いた VS Code で、「Terminal」>「New Terminal」を選んでターミナルを開き、`copilot` を実行する
    3. フォルダのファイルを信頼するかどうかを尋ねられたら、「1. Yes」を選ぶ[^5]

        ![Copilot CLI の Confirm folder trust の画面。Do you trust the files in this folder? の下に、1. Yes、2. Yes, and remember this folder for future sessions、3. No (Esc) が表示されている](img/cli-trust.png)

    4. `/login` を入力し、画面の指示に従って GitHub アカウントでサインインする。質問や依頼は、画面の下にある `❯` の入力欄に入力する[^5]

        ![Copilot CLI を起動した画面。Please use /login to sign in to use Copilot と表示され、画面の下に入力欄と、Interactive、Manual Approval の表示がある](img/cli-start.png)

    5. 「こんにちは」と送信し、回答が返ることを確認する

    サインインできても Copilot CLI が使えないときは、組織の設定で Copilot CLI が無効になっていないかを、管理者に確認する[^4]。

<div class="key-message" markdown>

当日までに、教材を展開し、**VS Code** と **Copilot CLI** で GitHub Copilot にサインインして、回答が返ることを確認しておく。

</div>

[^1]: [Quickstart: Complete your first task with an agent（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/quickstart)。入力欄の画像は、このページのもの（CC BY 3.0 US）
[^2]: [Set up GitHub Copilot in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/setup/copilot)
[^3]: [Choose an agent harness（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/agent-harnesses)。Copilot の要件として挙げているのは、Copilot の設定ガイドに従うことと、VS Code のチャットと同じ GitHub の認証を使うことである
[^4]: [Installing GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)
[^5]: [GitHub Copilot CLI の使い方を始める（GitHub Docs）](https://docs.github.com/ja/copilot/get-started/cli-quickstart)
