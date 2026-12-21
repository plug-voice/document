# 5. AGENTS.md

3章の依頼に書いた決まりは、`AGENTS.md` に書いておくと、依頼のたびに自動で読み込まれ、依頼に書かなくても守られる。

## 5.1 AGENTS.md

プロジェクトの決まりを書いておくと、依頼のたびに読み込まれるファイルを、カスタム指示と呼ぶ。プロジェクトのフォルダの直下に置いた `AGENTS.md` は、VS Code[^1] でも Copilot CLI[^2] でも、カスタム指示として読み込まれる。

演習では、`AGENTS.md` を置く前と後で同じ依頼を送信し、結果を比べる。

<picture>
  <source media="(max-width: 600px)" srcset="img/agents-md-narrow.png 2x">
  <img src="img/agents-md.png" alt="AGENTS.md を置く前と後で、同じ依頼「rb_peek() を追加して。」の結果を比べる。置く前は、関数のコメントの形式、docs/spec.md を更新するかどうか、報告の形式を、Copilot が決める。置いた後は、AGENTS.md が自動で読み込まれ、コメントは Doxygen 形式、docs/spec.md の関数の表に rb_peek() を追加、報告は3列の表になる">
</picture>

## 5.2 置く前

`AGENTS.md` がない状態で、決まりを書かずに次の依頼を送信し、結果を見ておく。

```text
次に読み出すデータを、取り出さずに返す関数 rb_peek() を追加して。
```

=== "VS Code"

    1. 「New Chat」（+）で新しい会話を始め、上の依頼を送信する
    2. 下の「見ておくこと」を確認する
    3. この依頼にカーソルを合わせて「Restore Checkpoint」を選び、変更を取り消す

=== "Copilot CLI"

    1. `/new` で新しい会話を始め、上の依頼を送信する。ファイルの編集の承認を求められたら、「Yes」を選ぶ
    2. 下の「見ておくこと」を確認する
    3. `/undo` でこの依頼を選び、「Conversation + files」を選んで、変更を取り消す

!!! note "見ておくこと"

    - `ring_buffer.h` で、`rb_peek()` の宣言の前に書かれたコメントの形式
    - `docs/spec.md` の関数の表に、`rb_peek()` が追加されたかどうか
    - 報告の形式

## 5.3 作成

3章の依頼に書いた2つの決まりと、関数のコメントの決まりを書いた `AGENTS.md` を、教材の `samples` に用意した。決まりは、1つずつ短く書く[^1]。

1. `samples/AGENTS.md` を、`ring-buffer` フォルダの直下にコピーする。内容は次のとおり

    ```markdown
    # ring-buffer

    - 関数を追加したら、ring_buffer.h の宣言の前に、Doxygen 形式のコメント（@brief、@param、@return）を書く
    - 関数を追加または変更したら、docs/spec.md の関数の表も更新する
    - 完了したら、変更したファイル、関数、変更の内容の3列の表で報告する
    ```

2. `AGENTS.md` が認識されたことを確認する

    === "VS Code"

        コマンドパレット（++ctrl+shift+p++）で「Chat: Open Customizations」を実行し、「Instructions」の「Workspace」に `AGENTS.md` が表示されることを確認する[^1]

        ![VS Code の Customizations の画面。Instructions を選ぶと、Workspace に AGENTS.md が表示されている](img/vscode-instructions.png)

    === "Copilot CLI"

        `/instructions` を実行し、`AGENTS.md` が表示されることを確認する[^2]

        ![Copilot CLI の Custom Instructions の画面。Repository の下に、有効になった AGENTS.md が表示されている](img/cli-instructions.png){ width="505" }

## 5.4 置いた後

5.2 と同じ依頼を、決まりを書かずに送信し、5.2 の結果と比べる。

=== "VS Code"

    1. 「New Chat」（+）で新しい会話を始め、5.2 と同じ依頼を送信する
    2. 回答の References に `AGENTS.md` が表示されることを確認する[^1]

=== "Copilot CLI"

    1. `/new` で新しい会話を始め、5.2 と同じ依頼を送信する。ファイルの編集の承認を求められたら、差分を読んでから「Yes」を選ぶ

!!! success "確認すること"

    - `ring_buffer.h` で、`rb_peek()` の宣言の前に、`@brief`、`@param`、`@return` のコメントがある
    - `docs/spec.md` の関数の表に、`rb_peek()` が追加された
    - 報告が、変更したファイル、関数、変更の内容を並べた3列の表になっている

<div class="supplement" markdown>

カスタム指示に書いた決まりが、必ず守られるとは限らない[^1]。結果は依頼のたびに少しずつ違うので、5.2 との違いを見て、決まりの効果を確認する。

</div>

<div class="key-message" markdown>

決まりを **`AGENTS.md`** に書いておくと、依頼には、その作業のことだけを書けばよい。

</div>

[^1]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
[^2]: [GitHub Copilot CLI command reference（GitHub Docs）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
