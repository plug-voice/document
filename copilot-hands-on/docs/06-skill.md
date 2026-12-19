# 6. スキル

4章で依頼のたびに書いたレビューの手順は、スキルに書いておくと、`/` で呼び出すだけで、同じ手順のレビューを任せられる。

## 6.1 スキル

作業の手順を書いた `SKILL.md` を入れたフォルダを、スキルと呼ぶ。カスタム指示は依頼のたびに読み込まれるが、スキルの本文は、そのスキルを使うときだけ読み込まれる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/instructions-skill-narrow.png 2x">
  <img src="img/instructions-skill.png" alt="カスタム指示とスキルが読み込まれるとき。関数の追加を依頼したときは、AGENTS.md と、スキルの名前と説明 が読み込まれ、SKILL.md の本文は読み込まれない。/code-review を実行したときは、AGENTS.md、スキルの名前と説明 に加えて、SKILL.md の本文も読み込まれる">
</picture>

## 6.2 作成

4章のレビューの依頼に書いた観点と報告の形式を、スキル `code-review` に書く。プロジェクトの `.github/skills` に置いたスキルは、VS Code[^1] でも Copilot CLI[^2] でも使える。

1. `samples/code-review` フォルダを、`ring-buffer` フォルダの `.github/skills/` の下にコピーする。`SKILL.md` の内容は次のとおり

    ```markdown
    ---
    name: code-review
    description: C のコードを、仕様と照らし合わせてレビューし、指摘を表で報告する。コードのレビューを依頼されたときに使う。
    ---

    # コードのレビュー

    1. `docs/spec.md` から、対象の関数の仕様を読む
    2. 次の観点で、対象のコードを確認する
        - 仕様との一致
        - 境界値（空と満杯）
        - NULL のポインタ
    3. 指摘を、関数、観点、問題、修正案の列を持つ表で報告する
    4. ファイルは変更しない
    ```

2. VS Code では、コマンドパレットで「Chat: Open Customizations」を実行し、「Skills」の「Workspace」に `code-review` が表示されることを確認する

    ![VS Code の Customizations の画面。Skills を選ぶと、Workspace に code-review と、その SKILL.md のパス .github/skills/code-review/SKILL.md が表示されている](img/vscode-skills.png)

3. Copilot CLI を起動したままのときは、`/skills reload` で、スキルを読み込み直す[^2]

`description` には、スキルが何をするかと、いつ使うかを書く。GitHub Copilot は、`description` を読んで、依頼に合うスキルを選ぶ[^1]。

## 6.3 実行

1. 新しい会話を始め、`/code` まで入力して、候補から `/code-review` を選ぶ

    ![VS Code の入力欄に「/code-r」と入力し、候補に /code-review と、その description が表示されている](img/vscode-skill-slash.png){ width="455" }

    ![Copilot CLI の入力欄に /code-review と入力し、候補に /code-review と、その description が表示されている](img/cli-skill.png)

2. 続けて対象の関数を書き、送信する

    ```text
    /code-review rb_peek()
    ```

3. 指摘の表が、4章と同じ列で報告されることを確認する

`/code-review` を付けずに「rb_put() をレビューして。」と依頼したときも、GitHub Copilot が `description` から判断して、このスキルを使うことがある[^1]。

<div class="key-message" markdown>

依頼のたびに守る決まりは **`AGENTS.md`** に、特定の作業の手順は**スキル**に書いておくと、短い依頼で、同じ手順の作業を任せられる。

</div>

[^1]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^2]: [Adding agent skills for GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
