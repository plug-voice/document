# 4. 編集の依頼

Agent に依頼すると、GitHub Copilot がファイルを編集し、人は、その変更を残すか戻すかを決める。

## 4.1 Agent

1. Chat ビューの「New Chat」（+）で、新しいチャットを始める
2. Agent のピッカーで「Agent」を選ぶ
3. 次の依頼を送信する

    ```text
    格納されているデータの数を返す関数 rb_count() を追加して。
    ```

## 4.2 承認

GitHub Copilot は、コマンドの実行などの前に、人に承認を求める。内容を読み、実行してよければ「Allow Once」を、実行しないなら「Skip」を選ぶ[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/approval-narrow.png 2x">
  <img src="img/approval.png" alt="承認の流れ。Copilot が、コマンドを実行する前に承認を求める。人がコマンドの内容を読み、Allow Once を選ぶとこの1回だけ実行され、Skip を選ぶと実行されない">
</picture>

ハンズオンではビルドを行わないので、ビルドやテストのコマンドの承認を求められたら、「Skip」を選ぶ。

## 4.3 差分

ファイルの編集は、承認を求められずに行われる[^2]。差分を読んでから、「Keep」で変更を残すか、「Undo」で変更前に戻す[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/keep-undo-narrow.png 2x">
  <img src="img/keep-undo.png" alt="差分の確認。ring_buffer.c に追加された rb_count() の4行が、追加された行として表示されている。Keep を選ぶと変更が残り、Undo を選ぶと変更前に戻る">
</picture>

1. Chat ビューに表示された、変更されたファイルの一覧から、`ring_buffer.c` を開く
2. 追加された `rb_count()` を読む。`ring_buffer.h` の宣言も、同じように確認する
3. 問題がなければ「Keep」を選ぶ

## 4.4 チェックポイント

VS Code は、依頼を処理する前のファイルの状態を、チェックポイントとして記録する。チャットの依頼にカーソルを合わせて「Restore Checkpoint」を選ぶと、その依頼以降の会話が消え、ファイルは、その依頼の前の状態に戻る[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/checkpoint-narrow.png 2x">
  <img src="img/checkpoint.png" alt="Restore Checkpoint の前後。戻す前は、チャットの会話に依頼1と依頼2があり、ファイルに依頼1の変更と依頼2の変更がある。依頼2で Restore Checkpoint を選ぶと、会話から依頼2が消え、ファイルから依頼2の変更が消える">
</picture>

<div class="key-message" markdown>

Agent による変更は、**承認**、**差分**の確認、**チェックポイント**で、人が確認し、取り消せる。

</div>

[^1]: [Manage approvals and permissions（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/approvals)
[^2]: [Quickstart: Complete your first task with an agent（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/quickstart)
[^3]: [Review and revert agent changes（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/review-code-edits)
