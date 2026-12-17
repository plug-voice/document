# 1. 準備

ハンズオンは、VS Code で題材のフォルダを開き、GitHub Copilot にサインインした状態から始める。

## 1.1 題材

題材は、リングバッファを C で実装した小さなプロジェクトである。[ring-buffer.zip](download/ring-buffer.zip) をダウンロードして展開する。

```text
ring-buffer/
├── ring_buffer.h    関数の宣言
├── ring_buffer.c    rb_init()、rb_put()、rb_get() の実装
└── docs/
    └── spec.md      仕様
```

ハンズオンでは、GitHub Copilot による変更を差分で確認するところまでを行い、ビルドは行わない。

## 1.2 サインイン

1. VS Code の「File」>「Open Folder」で、展開した `ring-buffer` フォルダを開く。フォルダを信頼するかどうかを尋ねられたら、信頼する[^1]
2. タイトルバーの「Sign In」を選び、GitHub Copilot を使える GitHub アカウントでサインインする[^2]

![VS Code で ring-buffer フォルダを開いた画面。左の Explorer に docs/spec.md、ring_buffer.c、ring_buffer.h が表示され、タイトルバーの右に Sign In のボタン、画面の右に Chat ビューがある](img/vscode-window.png)

## 1.3 Chat ビュー

GitHub Copilot への質問や依頼は、Chat ビューに入力する。++ctrl+alt+i++ で開き、入力欄の設定が、表の値になっていることを確認する[^1]。

![Chat ビューの入力欄。入力欄の中に Agent と Auto、入力欄の下に Copilot と Manual permissions が表示されている](img/vscode-chat-input.png){ width="460" }

<div class="fit-narrow" markdown>

| 設定 | 値 | 意味 |
| --- | --- | --- |
| Session Target | Copilot | 依頼を GitHub Copilot が処理する |
| Agent | Agent | ファイルの編集とコマンドの実行を行う |
| Language model | Auto | 作業に合わせて、モデルが自動で選ばれる |
| Permissions | Manual permissions | コマンドの実行などの前に、承認を求められる |

</div>

<div class="key-message" markdown>

準備は、題材のフォルダを開く、**サインイン**する、**Chat ビュー**の設定を確認する、の3つである。

</div>

[^1]: [Quickstart: Complete your first task with an agent（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/quickstart)。入力欄の画像は、このページのもの（CC BY 3.0 US）
[^2]: [Set up GitHub Copilot in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/setup/copilot)
