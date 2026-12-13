# 5. Markdown と画像

画像は Markdown のファイルには埋め込まれない。別に置いた画像ファイルを、パスで参照する。

## 5.1 書き方

```markdown title="記述例"
![UART の送信波形](img/uart-frame.png)
```

<div class="preview" markdown>

表示結果

![UART の送信波形](img/uart-frame.png)

</div>

- `[ ]` の中には画像の説明を書く。画像が表示できないときは、この説明が代わりに表示される
- `( )` の中には画像ファイルのパスを書く

## 5.2 置き場所

- 画像は、Markdown のファイルと同じフォルダか、その下のフォルダ（`img/` など）に置く
- パスは相対パスで書く。フォルダごと移動してもリンクが切れない[^1]

```text
docs/
├── 05-images.md        # ここから img/uart-frame.png を参照する
└── img/
    └── uart-frame.png
```

## 5.3 VS Code での貼り方

- コピーした画像（スクリーンショットなど）を編集画面に貼り付けると、画像ファイルが保存され、`![](パス)` が挿入される[^2]

    ![VS Code の画面。画像を貼り付けた直後で、左のフォルダに image.png が保存され、編集画面に画像の記法が挿入され、右のプレビューに画像が表示されている](img/vscode-paste-image.png)

- エクスプローラーから画像ファイルをドラッグし、++shift++ を押しながら編集画面にドロップしても挿入できる
- 貼り付けた画像の保存先は、設定項目 `markdown.copyFiles.destination` で指定できる

[^1]: [基本的な書き込みと書式設定の構文（GitHub Docs）](https://docs.github.com/ja/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
[^2]: [Markdown and Visual Studio Code](https://code.visualstudio.com/docs/languages/markdown)
