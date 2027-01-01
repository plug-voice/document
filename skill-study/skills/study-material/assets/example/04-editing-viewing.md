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

VS Code には、Markdown のプレビュー機能が標準で付いている。

### テキストとプレビューを並べて編集

++ctrl+k++ を押してから ++v++ で、プレビューを横に並べて開く。左で編集し、右のプレビューで表示を確認する。プレビューは入力に合わせて更新される。

［図：img/vscode-preview.png］

- プレビューをダブルクリックすると、編集画面の該当箇所に移動する

### プレビューの表示のまま編集

試験的な機能として、レンダリングした表示のまま編集できる「Markdown Editor」がある。エディター右上の「…」から「Reopen Editor With」→「Markdown Editor」を選ぶ。

［図：img/vscode-markdown-editor.png］

### AI に指示して編集

GitHub Copilot のチャットに言葉で指示して、Markdown の文書を作成・編集する。

［図：img/vscode-copilot-chat.png］

| 用途 | 依頼の例 |
| --- | --- |
| 下書きの作成 | 「この関数の処理を、Markdown の仕様書にまとめて」 |
| 図の作成 | 「この状態遷移を、Mermaid の状態遷移図にして」 |
| 校正 | 「この文書の表記ゆれを直して」 |

### 閲覧

ファイルを開き、++ctrl+shift+v++ でプレビューに切り替える。

［図：img/vscode-preview-only.png］

## 4.2 Obsidian

Obsidian は、Markdown のファイルを編集・閲覧するためのアプリである。業務でも無料で使える。インストーラーは、公式サイトの[ダウンロード](https://obsidian.md/ja/download)のページから入手する。

- ファイルは、手元の PC にテキストのまま保存される
- Markdown のファイルを1つだけ開いて編集することもできる

### プレビューの表示のまま編集

標準の編集モード「ライブプレビュー」では、レンダリングした表示のまま編集できる。カーソルを置いた箇所では、Markdown の記号が表示される。

### テキストとプレビューを並べて編集

++ctrl++ を押しながら右上の表示切り替えのアイコンをクリックすると、編集ビューと「リーディングビュー」を並べて開く。

### 閲覧

ファイルを開き、++ctrl+e++ でリーディングビューに切り替える。

## 4.3 GitHub

### 閲覧

- GitHub 上で Markdown のファイルを開くと、レンダリングして表示される。元のテキストの表示にも切り替えられる

［図：img/github-rendered.png］

### プルリクエストでの差分の確認

プルリクエストでは、Markdown の差分もレンダリングした表示で確認できる。「Files changed」で、ファイルの右上にあるアイコンを押して切り替える。変更前は赤、変更後は緑の線で示される。

［図：img/github-pr-rich-diff.png］

## 4.4 SharePoint、OneDrive

- Microsoft 365 の SharePoint や OneDrive でも、Markdown のファイルをブラウザ上でレンダリングして表示できる
- 表、リンク、コードブロックにも対応している
- 閲覧画面のまま、編集もできる

