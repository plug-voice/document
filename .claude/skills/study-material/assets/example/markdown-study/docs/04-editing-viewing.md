# 4. 編集・閲覧方法

Markdown は、記号のテキストのままではなく、レンダリングした表示で編集・閲覧できる。

| 目的 | 方法 |
| --- | --- |
| 編集：人が直接 | テキストとプレビューを並べて編集する<br>プレビューの表示のまま編集する |
| 編集：AI に指示 | 言葉で指示し、AI が Markdown を書き換える |
| 閲覧 | Markdown のプレビュー、または変換した HTML を読む |

| ファイルの置き場所 | ツール |
| --- | --- |
| 手元の PC | VS Code（4.1）、Obsidian（4.2） |
| GitHub | GitHub の画面（4.3） |
| SharePoint、OneDrive | SharePoint、OneDrive の画面（4.4） |

## 4.1 VS Code

VS Code には、Markdown のプレビュー機能が標準で付いている[^1]。

### テキストとプレビューを並べて編集

++ctrl+k++ を押してから ++v++ で、プレビューを横に並べて開く。左で編集し、右のプレビューで表示を確認する。プレビューは入力に合わせて更新される。

![VS Code の画面。左に Markdown のテキスト、右にレンダリングしたプレビューが並んでいる](img/vscode-preview.png)

- プレビューをダブルクリックすると、編集画面の該当箇所に移動する[^1]

### プレビューの表示のまま編集

試験的な機能として、レンダリングした表示のまま編集できる「Markdown Editor」がある。エディター右上の「…」から「Reopen Editor With」→「Markdown Editor」を選ぶ[^1]。

![VS Code の Markdown Editor の画面。見出しや表をレンダリングした表示のまま編集している。カーソルを置いた見出しには、Markdown の記号「#」が表示されている](img/vscode-markdown-editor.png)

### AI に指示して編集

GitHub Copilot のチャットに言葉で指示して、Markdown の文書を作成・編集する。

![VS Code の画面。左に Markdown の仕様書、右の GitHub Copilot のチャットに「通信条件の表に、ストップビット（1 bit）の行を追加して」と入力している](img/vscode-copilot-chat.png)

| 用途 | 依頼の例 |
| --- | --- |
| 下書きの作成 | 「この関数の処理を、Markdown の仕様書にまとめて」 |
| 図の作成 | 「この状態遷移を、Mermaid の状態遷移図にして」 |
| 校正 | 「この文書の表記ゆれを直して」 |

### 閲覧

ファイルを開き、++ctrl+shift+v++ でプレビューに切り替える[^1]。

![VS Code の画面。Markdown のファイルが、プレビューだけで表示されている](img/vscode-preview-only.png)

## 4.2 Obsidian

Obsidian は、Markdown のファイルを編集・閲覧するためのアプリである。業務でも無料で使える[^2]。インストーラーは、公式サイトの[ダウンロード](https://obsidian.md/ja/download)のページから入手する。

- ファイルは、手元の PC にテキストのまま保存される[^3]
- Markdown のファイルを1つだけ開いて編集することもできる[^4]

### プレビューの表示のまま編集

標準の編集モード「ライブプレビュー」では、レンダリングした表示のまま編集できる。カーソルを置いた箇所では、Markdown の記号が表示される[^5]。

### テキストとプレビューを並べて編集

++ctrl++ を押しながら右上の表示切り替えのアイコンをクリックすると、編集ビューと「リーディングビュー」を並べて開く[^5]。

### 閲覧

ファイルを開き、++ctrl+e++ でリーディングビューに切り替える[^5]。

## 4.3 GitHub

### 閲覧

- GitHub 上で Markdown のファイルを開くと、レンダリングして表示される。元のテキストの表示にも切り替えられる[^6]

![GitHub の画面。Markdown のファイルが、見出しや表をレンダリングした状態で表示されている](img/github-rendered.png)

### プルリクエストでの差分の確認

プルリクエストでは、Markdown の差分もレンダリングした表示で確認できる[^6]。「Files changed」で、ファイルの右上にあるアイコンを押して切り替える。変更前は赤、変更後は緑の線で示される。

![GitHub のプルリクエストの画面。通信条件の表にストップビットの行を追加した差分が、レンダリングした表で表示されている。変更前の表に赤、変更後の表に緑の線が付いている](img/github-pr-rich-diff.png)

## 4.4 SharePoint、OneDrive

- Microsoft 365 の SharePoint や OneDrive でも、Markdown のファイルをブラウザ上でレンダリングして表示できる[^7]
- 表、リンク、コードブロックにも対応している[^7]
- 閲覧画面のまま、編集もできる[^7]

[^1]: [Markdown and Visual Studio Code](https://code.visualstudio.com/docs/languages/markdown)
[^2]: [License overview（Obsidian）](https://obsidian.md/license)
[^3]: [How Obsidian stores data（Obsidian Help）](https://obsidian.md/help/data-storage)
[^4]: [Obsidian 1.14 Desktop（Obsidian Changelog、2026年10月5日）](https://obsidian.md/changelog/2026-10-05-desktop-v1.14.4/) ／ [Manage notes（Obsidian Help）](https://obsidian.md/help/manage-notes)
[^5]: [ビューと編集モード（Obsidian ヘルプ）](https://obsidian.md/ja/help/edit-and-read)
[^6]: [非コード ファイルの操作（GitHub Docs）](https://docs.github.com/ja/repositories/working-with-files/using-files/working-with-non-code-files)
[^7]: [Introducing Markdown support in SharePoint and OneDrive（Microsoft Tech Community）](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174)
