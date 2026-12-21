# 4. コードレビュー

レビューの依頼には、対象、観点、制約、報告の形式を書き、指摘は、人がコードと照らし合わせて採否を決める。

## 4.1 レビューの依頼

コードレビューも、実装と同じように GitHub Copilot に依頼できる。依頼には、レビューする対象、確認する観点、ファイルを変更しないこと、指摘の報告の形式を書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-flow-narrow.png 2x">
  <img src="img/review-flow.png" alt="レビューの流れ。人が、対象、観点、制約、報告の形式を書いてレビューを依頼する。Copilot が、関数、観点、問題、修正案の表で指摘を報告する。人が、指摘をコードと照らし合わせて採否を決める。Copilot が、採用した指摘だけを修正する">
</picture>

演習では、3章で変更した `ring-buffer` の `ring_buffer.c` をレビューする。`ring_buffer.c` には、レビューで見つけてほしい誤りを1つ入れてある。

=== "VS Code"

    1. 「New Chat」（+）で新しい会話を始め、次の依頼を送信する

        ```text
        #ring_buffer.c をレビューして。
        - 観点は、docs/spec.md の仕様との一致、境界値（空と満杯）、NULL のポインタの3つ
        - ファイルは変更しない
        指摘は、関数、観点、問題、修正案の列を持つ表で報告して。
        ```

=== "Copilot CLI"

    1. `/new` で新しい会話を始め、次の依頼を送信する

        ```text
        @ring_buffer.c をレビューして。
        - 観点は、docs/spec.md の仕様との一致、境界値（空と満杯）、NULL のポインタの3つ
        - ファイルは変更しない
        指摘は、関数、観点、問題、修正案の列を持つ表で報告して。
        ```

!!! success "確認すること"

    - 指摘が、関数、観点、問題、修正案の4列の表で報告される
    - ファイルは変更されていない

## 4.2 指摘の確認

AI の回答には誤りが含まれることがあるので、指摘を採用するかどうかは人が決める[^2]。

1. 指摘を1つずつ、`ring_buffer.c` と `docs/spec.md` と照らし合わせ、採用するかどうかを決める
2. 入れてある誤りが指摘に含まれているかどうかを、下の「答え」で確認する

    ??? note "答え"

        `rb_put()` の満杯の判定が `rb->count > RB_SIZE` になっているので、満杯のときにも書き込み、最も古いデータを上書きしてしまう。正しくは `rb->count >= RB_SIZE` である。

        <picture>
          <source media="(max-width: 600px)" srcset="img/rb-full-narrow.png 2x">
          <img src="img/rb-full.png" alt="満杯のときの rb_put() の判定。16個のデータが入り、head と tail が同じ位置の、最も古いデータを指している。rb->count > RB_SIZE（誤り）では、16 > 16 は偽なので書き込み、最も古いデータを上書きする。rb->count >= RB_SIZE（正しい）では、16 >= 16 は真なので、書き込まずに false を返す">
        </picture>

3. 採用する指摘の修正を、同じ会話で依頼する。例：

    ```text
    rb_put() の満杯の判定の指摘を修正して。
    - 変更するのは ring_buffer.c だけにする
    ```

4. 3章と同じように、承認と差分で変更を確認する

!!! success "確認すること"

    - `rb_put()` の満杯の判定が `rb->count >= RB_SIZE` に変わった
    - 採用しなかった指摘の箇所は、変更されていない

<div class="key-message" markdown>

レビューは、**観点**と報告の形式を書いて依頼し、指摘の**採否**は人が決める。

</div>

[^1]: [Best practices for using AI in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/best-practices)
[^2]: VS Code の Chat ビューには「AI responses may be inaccurate」、Copilot CLI の起動画面には「Check for mistakes.」と表示される
