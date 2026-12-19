# 5. AGENTS.md

3章と4章の依頼のたびに書いた決まりは、`AGENTS.md` に書いておくと、依頼のたびに自動で読み込まれる。

## 5.1 AGENTS.md

プロジェクトの決まりを書いておき、依頼のたびに読み込ませるファイルを、カスタム指示と呼ぶ。プロジェクトのフォルダの直下に置いた `AGENTS.md` は、VS Code[^1] でも Copilot CLI[^2] でも、カスタム指示として読み込まれる。

<picture>
  <source media="(max-width: 600px)" srcset="img/agents-md-narrow.png 2x">
  <img src="img/agents-md.png" alt="決まりを依頼に毎回書く場合と、AGENTS.md に書く場合の比較。毎回書く場合は、「rb_peek() を追加して。」にも「NULL のときは false を返して。」にも、「ビルドとテストは実行しない」を書く。AGENTS.md に「ビルドとテストは実行しない」を書く場合は、依頼のたびに AGENTS.md が自動で読み込まれるので、依頼には書かない">
</picture>

## 5.2 作成

3章と4章で依頼のたびに書いた「ビルドとテストは実行しない」「docs/spec.md の関数の表も更新する」「表で報告して」を、`AGENTS.md` に書く。

1. `samples/AGENTS.md` を、`ring-buffer` フォルダの直下にコピーする。内容は次のとおり

    ```markdown
    # ring-buffer

    - ビルドとテストのコマンドは実行しない。このプロジェクトは、実機向けの環境でだけビルドする
    - 関数を追加または変更したら、`docs/spec.md` の関数の表も更新する
    - 完了したら、変更したファイルと関数を表で報告する
    ```

2. VS Code では、コマンドパレット（++ctrl+shift+p++）で「Chat: Open Customizations」を実行し、「Instructions」の「Workspace」に `AGENTS.md` が表示されることを確認する

    ![VS Code の Customizations の画面。Instructions を選ぶと、Workspace に AGENTS.md が表示されている](img/vscode-instructions.png)

3. Copilot CLI では、`/instructions` を実行し、`AGENTS.md` が表示されることを確認する[^2]

    ![Copilot CLI の Custom Instructions の画面。Repository の下に、有効になった AGENTS.md が表示されている](img/cli-instructions.png){ width="505" }

決まりは、コマンドやファイルの名前を挙げて、1つずつ短く書く[^1]。

## 5.3 確認

1. 新しい会話を始める
2. 決まりを書かずに、次の依頼を送信する

    ```text
    次に読み出すデータを、取り出さずに返す関数 rb_peek() を追加して。
    ```

3. 次の3つを確認する
    - ビルドやテストのコマンドの承認を求められない
    - `docs/spec.md` の関数の表に `rb_peek()` が追加される
    - 変更したファイルと関数が、表で報告される

<div class="supplement" markdown>

カスタム指示に書いた決まりが、必ず守られるとは限らない[^1]。変更は、これまでと同じように差分で確認する。

</div>

<div class="key-message" markdown>

決まりを **`AGENTS.md`** に書いておくと、依頼には、その作業のことだけを書けばよい。

</div>

[^1]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
[^2]: [GitHub Copilot CLI command reference（GitHub Docs）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
