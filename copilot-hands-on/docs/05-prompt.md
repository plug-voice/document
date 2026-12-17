# 5. 依頼の書き方

依頼に、目的、対象、制約、確認の方法を書くと、期待した結果が得られやすくなる。

## 5.1 あいまいな依頼

依頼に書かなかったことは、GitHub Copilot が推測で決める[^1]。

1. 4章と同じチャットで、次の依頼を送信する

    ```text
    エラー処理を追加して。
    ```

2. 差分を開き、どの関数に、どのような処理が追加されたかを確認する
3. チャットのこの依頼にカーソルを合わせ、「Restore Checkpoint」で依頼の前の状態に戻す

## 5.2 具体的な依頼

依頼には、何を変えるか、どこを変えるか、何を変えないか、結果をどう確認するかを書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/prompt-compare-narrow.png 2x">
  <img src="img/prompt-compare.png" alt="あいまいな依頼と具体的な依頼の比較。あいまいな依頼「エラー処理を追加して。」では、どの関数に、どのエラーを、どう処理するかを、Copilot が推測で決める。具体的な依頼では、目的（ポインタが NULL のときは false を返す）、対象（変更するのは ring_buffer.c だけ）、制約（引数と戻り値の型は変えない）、確認の方法（変更した関数を表で報告する）を書くので、Copilot が推測する部分が減る">
</picture>

1. 次の依頼を送信する。入力欄では、++shift+enter++ で改行する

    ```text
    rb_put() と rb_get() で、引数のポインタが NULL のときは、何もせずに false を返すようにして。
    - 変更するのは ring_buffer.c だけにする
    - 関数の引数と戻り値の型は変えない
    - ビルドとテストは実行しない
    完了したら、変更した関数と、NULL のときの戻り値を表で報告して。
    ```

2. 差分と報告の表を、依頼と照らし合わせて確認し、「Keep」を選ぶ

## 5.3 追加の依頼

結果が期待と違うときは、依頼を最初から書き直さず、同じチャットで、修正や制約を追加する。関係のない作業に移るときは、前の作業の会話が回答の質を下げるので、「New Chat」で新しいチャットを始める[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/chat-switch-narrow.png 2x">
  <img src="img/chat-switch.png" alt="同じチャットと新しいチャットの使い分け。同じ作業の修正や追加は、同じチャットで追加の依頼として送る。関係のない作業は、新しいチャットで依頼する。新しいチャットには、前の作業の会話は引き継がれない">
</picture>

1. 同じチャットで、次の依頼を送信する

    ```text
    rb_init() も、rb が NULL のときは何もしないようにして。
    ```

2. 差分を確認し、「Keep」を選ぶ

<div class="key-message" markdown>

依頼には、**目的**、**対象**、**制約**、**確認の方法**を書く。結果が期待と違うときは、同じチャットで依頼を追加する。

</div>

[^1]: [Best practices for using AI in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/best-practices)
