# 2. コード補完

エディタでコードを入力すると、GitHub Copilot が続きの候補を表示する。

## 2.1 候補

入力中のコードの続きは、薄い文字の候補として表示され、++tab++ で受け入れ、++esc++ で却下する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ghost-text-narrow.png 2x">
  <img src="img/ghost-text.png" alt="エディタの ring_buffer.c。コメント「バッファが空のとき true を返す」と関数の宣言 bool rb_is_empty(const ring_buffer_t *rb) までが入力したコードで、その続きの return rb->count == 0u; が、候補として薄い文字で表示されている。Tab で受け入れ、Esc で却下する">
</picture>

コメントに書いた意図は、候補に反映される[^1]。

## 2.2 関数の追加

1. `ring_buffer.c` を開き、ファイルの末尾に、次のコメントと関数の宣言を入力する

    ```c
    /* バッファが空のとき true を返す */
    bool rb_is_empty(const ring_buffer_t *rb)
    {
    ```

2. `{` の後で改行し、候補が表示されるのを待つ
3. 候補を読み、コメントのとおりの処理であれば、++tab++ で受け入れる
4. `ring_buffer.h` の `rb_get()` の宣言の下に同じコメントを入力し、宣言の候補を受け入れる

候補は、同じ入力でも毎回同じとは限らず、正しいとも限らないので、読んでから受け入れる[^1]。

<div class="supplement" markdown>

候補が表示されないときは、コマンドパレット（++ctrl+shift+p++）で「Trigger Inline Suggestion」を実行する[^1]。

</div>

<div class="key-message" markdown>

コメントと関数の宣言を入力すると、続きのコードが**候補**として表示される。候補は、**読んでから**受け入れる。

</div>

[^1]: [Inline suggestions from GitHub Copilot in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/editing/ai-powered-suggestions)
