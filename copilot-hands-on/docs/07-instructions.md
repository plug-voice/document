# 7. カスタム指示

依頼のたびに書いている決まりは、ファイルに書いておくと、依頼のたびに自動で読み込まれる。

## 7.1 AGENTS.md

プロジェクトの決まりを書いておき、依頼のたびに読み込ませるファイルを、カスタム指示と呼ぶ。プロジェクトのフォルダの直下に置いた `AGENTS.md` は、カスタム指示として読み込まれる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/agents-md-narrow.png 2x">
  <img src="img/agents-md.png" alt="決まりを依頼に毎回書く場合と、AGENTS.md に書く場合の比較。毎回書く場合は、「rb_peek() を追加して。」にも「rb_put() のコメントを直して。」にも、「ビルドとテストは実行しない」を書く。AGENTS.md に「ビルドとテストは実行しない」を書く場合は、依頼のたびに AGENTS.md が自動で読み込まれるので、依頼には書かない">
</picture>

## 7.2 作成

5章と6章で依頼のたびに書いた「ビルドとテストは実行しない」を、`AGENTS.md` に書く。

1. Explorer で、`ring-buffer` フォルダの直下に `AGENTS.md` を作成し、次の内容を書いて保存する

    ```markdown
    # ring-buffer

    - ビルドとテストのコマンドは実行しない。このプロジェクトは、実機向けの環境でだけビルドする
    - 関数を追加または変更したら、`docs/spec.md` の関数の表も更新する
    ```

2. コマンドパレット（++ctrl+shift+p++）で「Chat: Open Customizations」を実行し、「Instructions」の「Workspace」に `AGENTS.md` が表示されることを確認する

![VS Code の Customizations の画面。Instructions を選ぶと、Workspace に AGENTS.md が表示されている](img/vscode-instructions.png)

決まりは、コマンドやファイルの名前を挙げて、1つずつ短く書く[^1]。

## 7.3 確認

1. 「New Chat」で新しいチャットを始める
2. 決まりを書かずに、次の依頼を送信する

    ```text
    次に読み出すデータを、取り出さずに返す関数 rb_peek() を追加して。
    ```

3. ビルドやテストのコマンドの承認を求められないことと、`docs/spec.md` の関数の表に `rb_peek()` が追加されたことを確認する

<div class="supplement" markdown>

カスタム指示に書いた決まりが、必ず守られるとは限らない[^1]。変更は、これまでと同じように差分で確認する。

</div>

<div class="key-message" markdown>

決まりを **`AGENTS.md`** に書いておくと、依頼には、その作業のことだけを書けばよい。

</div>

[^1]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)
