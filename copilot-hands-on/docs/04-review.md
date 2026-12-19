# 4. コードレビュー

レビューの依頼には、対象、観点、制約、報告の形式を書き、指摘は、人がコードと照らし合わせて採否を決める。

## 4.1 レビューの依頼

コードレビューも、実装と同じように依頼で任せられる。依頼には、レビューする対象、確認する観点、ファイルを変更しないこと、指摘の報告の形式を書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-flow-narrow.png 2x">
  <img src="img/review-flow.png" alt="レビューの流れ。人が、対象、観点、制約、報告の形式を書いてレビューを依頼する。Copilot が、関数、観点、問題、修正案の表で指摘を報告する。人が、指摘をコードと照らし合わせて採否を決める。Copilot が、採用した指摘だけを修正する">
</picture>

1. 新しい会話を始め、次の依頼を送信する。Copilot CLI では、`#` を `@` に替える

    ```text
    #ring_buffer.c をレビューして。
    - 観点は、docs/spec.md の仕様との一致、境界値（空と満杯）、NULL のポインタの3つ
    - ファイルは変更しない
    - ビルドとテストは実行しない
    指摘は、関数、観点、問題、修正案の列を持つ表で報告して。
    ```

## 4.2 指摘の確認

AI の回答には誤りが含まれることがあるので、指摘は1つずつコードと照らし合わせ、採用するかどうかを決める[^2]。

1. 指摘を1つずつ、`ring_buffer.c` と `docs/spec.md` と照らし合わせる
2. 採用する指摘があれば、同じ会話で修正を依頼する。例：

    ```text
    rb_init() の指摘を修正して。
    - 変更するのは ring_buffer.c と docs/spec.md だけにする
    - docs/spec.md の関数の表も更新する
    - ビルドとテストは実行しない
    ```

3. 3章と同じように、承認と差分で変更を確認する

<div class="key-message" markdown>

レビューは、**観点**と報告の形式を書いて依頼し、指摘の**採否**は人が決める。

</div>

[^1]: [Best practices for using AI in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/best-practices)
[^2]: VS Code の Chat ビューには「AI responses may be inaccurate」、Copilot CLI の起動画面には「Check for mistakes.」と表示される
