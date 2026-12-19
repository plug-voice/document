# 3. コード実装

実装の依頼には、目的、対象、制約、確認の方法を書き、GitHub Copilot による変更は、承認、差分、取り消しで確認する。

## 3.1 依頼の書き方

依頼に書かなかったことは GitHub Copilot が推測で決めるので、依頼には、何を変えるか、どこを変えるか、何を変えないか、結果をどう確認するかを書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/prompt-compare-narrow.png 2x">
  <img src="img/prompt-compare.png" alt="あいまいな依頼と具体的な依頼の比較。あいまいな依頼「エラー処理を追加して。」では、どの関数に、どのエラーを、どう処理するかを、Copilot が推測で決める。具体的な依頼では、目的（ポインタが NULL のときは false を返す）、対象（変更するのは ring_buffer.c と docs/spec.md）、制約（引数と戻り値の型は変えない）、確認の方法（変更した関数を表で報告する）を書くので、Copilot が推測する部分が減る">
</picture>

## 3.2 依頼

ここからの依頼は、VS Code と Copilot CLI のどちらで行ってもよい。

1. VS Code は「New Chat」（+）で[^2]、Copilot CLI は `/new` で[^3]、新しい会話を始める
2. 次の依頼をコピーして入力欄に貼り付け、送信する

    ```text
    rb_put() と rb_get() で、引数のポインタが NULL のときは、何もせずに false を返すようにして。
    - 変更するのは ring_buffer.c と docs/spec.md だけにする
    - 関数の引数と戻り値の型は変えない
    - docs/spec.md の関数の表も更新する
    - ビルドとテストは実行しない
    完了したら、変更した関数と、NULL のときの戻り値を表で報告して。
    ```

## 3.3 承認

GitHub Copilot は、許可されていない操作の前に承認を求め、人は内容を読んでから選ぶ。承認を求める操作は、VS Code ではコマンドの実行[^2]、Copilot CLI ではファイルの編集とコマンドの実行である[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/approval-narrow.png 2x">
  <img src="img/approval.png" alt="承認を求められる操作と選択肢。VS Code は、コマンドを実行する前に承認を求め、Allow Once を選ぶとこの1回だけ実行し、Skip を選ぶと実行しない。Copilot CLI は、ファイルを編集する前とコマンドを実行する前に承認を求め、Yes を選ぶとこの1回だけ許可し、No を選ぶと別の方法を伝える">
</picture>

ハンズオンではビルドを行わないので、ビルドやテストのコマンドの承認を求められたら、「Skip」か「No」を選ぶ。

## 3.4 差分

VS Code では、編集の後に差分を読み、「Keep」で変更を残すか、「Undo」で変更前に戻す[^5]。Copilot CLI では、編集の承認を求める画面に差分が表示されるので、差分を読んでから承認する[^6]。

<picture>
  <source media="(max-width: 600px)" srcset="img/keep-undo-narrow.png 2x">
  <img src="img/keep-undo.png" alt="VS Code での差分の確認。ring_buffer.c の rb_get() に追加された、ポインタが NULL のときに false を返す3行が、追加された行として表示されている。Keep を選ぶと変更が残り、Undo を選ぶと変更前に戻る">
</picture>

1. 変更された `ring_buffer.c` と `docs/spec.md` の差分を、依頼と照らし合わせて確認する
2. 報告の表を、差分と照らし合わせて確認する
3. VS Code では、問題がなければ「Keep」を選ぶ

## 3.5 取り消し

VS Code の「Restore Checkpoint」[^5]と Copilot CLI の `/undo`[^7] は、選んだ依頼の前の状態に、会話とファイルを戻す。

<picture>
  <source media="(max-width: 600px)" srcset="img/checkpoint-narrow.png 2x">
  <img src="img/checkpoint.png" alt="取り消しの前後。戻す前は、会話に依頼1と依頼2があり、ファイルに依頼1の変更と依頼2の変更がある。依頼2の前に戻すと、会話から依頼2が消え、ファイルから依頼2の変更が消える">
</picture>

VS Code では、会話の依頼にカーソルを合わせて「Restore Checkpoint」を選ぶ。Copilot CLI では、`/undo` で依頼を選び、「Conversation + files」を選ぶ。

<div class="key-message" markdown>

依頼には**目的**、**対象**、**制約**、**確認の方法**を書き、変更は**承認**、**差分**、**取り消し**で人が確認する。

</div>

[^1]: [Best practices for using AI in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/best-practices)
[^2]: [Quickstart: Complete your first task with an agent（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/quickstart)
[^3]: [GitHub Copilot CLI command reference（GitHub Docs）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
[^4]: [GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-cli)
[^5]: [Review and revert agent changes（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/review-code-edits)
[^6]: [Changelog（github/copilot-cli）](https://github.com/github/copilot-cli/blob/main/changelog.md)。「File diffs in permission prompts」の項
[^7]: [Canceling operations and rolling back changes in GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/roll-back-changes)
