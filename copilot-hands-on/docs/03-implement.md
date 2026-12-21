# 3. コード実装

実装の依頼には、目的、対象、制約、確認の方法を書き、GitHub Copilot による変更は、承認、差分、取り消しで人が確認する。

この章からの演習は、VS Code と Copilot CLI のどちらで行ってもよい。演習ではビルドを行わないので、コマンドの実行の承認を求められたら、実行せずに進める。

=== "VS Code"

    「Skip」を選ぶ

=== "Copilot CLI"

    「No」を選ぶ

## 3.1 依頼の書き方

依頼に書かなかったことは GitHub Copilot が推測で決めるので、依頼には、何を変えるか、どこを変えるか、何を変えないか、結果をどう確認するかを書く[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/prompt-compare-narrow.png 2x">
  <img src="img/prompt-compare.png" alt="あいまいな依頼と具体的な依頼の比較。あいまいな依頼「エラー処理を追加して。」では、どの関数に、どのエラーを、どう処理するかを、Copilot が推測で決める。具体的な依頼では、目的（ポインタが NULL のときは false を返す）、対象（変更するのは ring_buffer.c と docs/spec.md）、制約（引数と戻り値の型は変えない）、確認の方法（変更した関数を表で報告する）を書くので、Copilot が推測する部分が減る">
</picture>

## 3.2 依頼

演習では、`ring-buffer` の `rb_put()` と `rb_get()` に、引数のポインタが NULL のときの処理を、図の具体的な依頼で追加する。

```text
rb_put() と rb_get() で、引数のポインタが NULL のときは、何もせずに false を返すようにして。
- 変更するのは ring_buffer.c と docs/spec.md だけにする
- 関数の引数と戻り値の型は変えない
- docs/spec.md の関数の表も更新する
完了したら、変更したファイル、関数、変更の内容の3列の表で報告して。
```

=== "VS Code"

    1. 「New Chat」（+）で新しい会話を始める。Agent mode が Interactive、Permissions が Manual permissions になっていることを確認する[^2]
    2. 上の依頼をコピーして入力欄に貼り付け、送信する

=== "Copilot CLI"

    1. `/new` で新しい会話を始める。画面の下の表示が Interactive と Manual Approval になっていることを確認する[^3]
    2. 上の依頼をコピーして入力欄に貼り付け、送信する
    3. ファイルの編集の承認を求められたら、3.3 の手順で差分を読んでから「Yes」を選ぶ

## 3.3 差分

GitHub Copilot による変更は、差分を読んでから、残すかどうかを決める。

=== "VS Code"

    ファイルは承認なしで編集されるので、編集の後に差分を読み、「Keep」で変更を残すか、「Undo」で変更前に戻す[^4]。

    <picture>
      <source media="(max-width: 600px)" srcset="img/keep-undo-narrow.png 2x">
      <img src="img/keep-undo.png" alt="VS Code での差分の確認。ring_buffer.c の rb_get() に追加された、ポインタが NULL のときに false を返す3行が、追加された行として表示されている。Keep を選ぶと変更が残り、Undo を選ぶと変更前に戻る">
    </picture>

    1. 変更された `ring_buffer.c` と `docs/spec.md` をエディタで開き、差分を読む
    2. 下の「確認すること」を満たしていれば、「Keep」を選ぶ

=== "Copilot CLI"

    1. 編集の承認を求める画面に表示される差分を読み、「Yes」を選ぶ[^5]
    2. 完了したら `/diff` を実行し、変更をまとめて読む[^6]

!!! success "確認すること"

    - 変更されたのは `ring_buffer.c` と `docs/spec.md` だけである
    - `rb_put()` と `rb_get()` の先頭に、ポインタが NULL のときに false を返す処理が追加された
    - 関数の引数と戻り値の型は変わっていない
    - `docs/spec.md` の関数の表に、NULL のときの戻り値が書かれた
    - 報告が、変更したファイル、関数、変更の内容を並べた3列の表になっている

## 3.4 取り消し

取り消すと、選んだ依頼の前の状態に、会話とファイルが戻る。

<picture>
  <source media="(max-width: 600px)" srcset="img/checkpoint-narrow.png 2x">
  <img src="img/checkpoint.png" alt="取り消しの前後。戻す前は、会話に依頼1と依頼2があり、ファイルに依頼1の変更と依頼2の変更がある。依頼2の前に戻すと、会話から依頼2が消え、ファイルから依頼2の変更が消える">
</picture>

演習では、3.1 の図のあいまいな依頼を Autopilot で送信し、GitHub Copilot が推測で決めた変更を見てから、取り消す。

```text
エラー処理を追加して。
```

=== "VS Code"

    1. ピッカーの Agent mode で Autopilot を選び、上の依頼を送信する
    2. 完了したら、変更されたファイルと関数を見る
    3. この依頼にカーソルを合わせて「Restore Checkpoint」を選ぶ[^4]
    4. Agent mode を Interactive に戻す

=== "Copilot CLI"

    1. 画面の下の表示が Autopilot になるまで ++shift+tab++ を押す。権限を尋ねられたら、「Use Allow All for this session」を選ぶ[^6]
    2. 上の依頼を送信する
    3. 完了したら `/diff` を実行し、変更されたファイルと関数を見る
    4. `/undo` でこの依頼を選び、「Conversation + files」を選ぶ[^7]
    5. 表示が Interactive になるまで ++shift+tab++ を押し、`/permissions default` で権限を Manual Approval に戻す[^3]

!!! success "確認すること"

    - GitHub Copilot は、途中で次の依頼を待たずに、完了まで作業を続ける
    - どの関数に、どのエラー処理を追加するかを、GitHub Copilot が推測で決めている
    - 取り消した後、この依頼の変更は消え、3.2 の変更は残っている

<div class="key-message" markdown>

依頼には**目的**、**対象**、**制約**、**確認の方法**を書き、変更は**承認**、**差分**、**取り消し**で人が確認する。

</div>

[^1]: [Best practices for using AI in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/best-practices)
[^2]: [Quickstart: Complete your first task with an agent（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/quickstart)
[^3]: [GitHub Copilot CLI command reference（GitHub Docs）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
[^4]: [Review and revert agent changes（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/review-code-edits)
[^5]: [Changelog（github/copilot-cli）](https://github.com/github/copilot-cli/blob/main/changelog.md)。「File diffs in permission prompts」の項
[^6]: [Using Autopilot mode in GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/use-autopilot-mode)
[^7]: [Canceling operations and rolling back changes in GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/roll-back-changes)
