# 8. スキル

決まった手順で行う作業は、手順をファイルに書いておくと、その作業を依頼したときだけ読み込まれる。

## 8.1 スキル

作業の手順を書いた `SKILL.md` を入れたフォルダを、スキルと呼ぶ。カスタム指示は依頼のたびに読み込まれるが、スキルの本文は、そのスキルを使うときだけ読み込まれる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/instructions-skill-narrow.png 2x">
  <img src="img/instructions-skill.png" alt="カスタム指示とスキルが読み込まれるとき。関数の追加を依頼したときは、AGENTS.md と、スキルの名前と説明 が読み込まれ、SKILL.md の本文は読み込まれない。/test-cases を実行したときは、AGENTS.md、スキルの名前と説明 に加えて、SKILL.md の本文も読み込まれる">
</picture>

## 8.2 作成

1. コマンドパレットで「Chat: Open Customizations」を実行し、「Skills」を選ぶ
2. 「Workspace」の「+」を選び、保存先に `.github/skills` を選んで、スキルの名前に `test-cases` を入力する
3. 作成された `SKILL.md` を、次の内容に書き換えて保存する

    ```markdown
    ---
    name: test-cases
    description: 仕様から、関数のテストケースを洗い出して表にする。テストケースの洗い出しや作成を依頼されたときに使う。
    ---

    # テストケースの洗い出し

    1. `docs/spec.md` から、指定された関数の仕様を読む
    2. 正常系、境界値、異常系に分けて、テストケースを洗い出す
    3. テストケースを、分類、事前の状態、操作、期待する結果の列を持つ表で報告する
    4. ファイルは変更しない
    ```

![VS Code の Customizations の画面。Skills を選ぶと、Workspace に test-cases と、その SKILL.md のパス .github/skills/test-cases/SKILL.md が表示され、右に新しいスキルを作成する「+」がある](img/vscode-skills.png)

`description` には、スキルが何をするかと、いつ使うかを書く。GitHub Copilot は、`description` を読んで、依頼に合うスキルを選ぶ[^1]。

## 8.3 実行

1. 「New Chat」で新しいチャットを始め、`/test` まで入力して、候補から `/test-cases` を選ぶ

    ![Chat ビューの入力欄に「/test-c」と入力し、候補に /test-cases と、その description が表示されている](img/vscode-skill-slash.png){ width="455" }

2. 続けて対象の関数を書き、送信する

    ```text
    /test-cases rb_put()
    ```

3. 出力されたテストケースの表を、`docs/spec.md` の仕様と照らし合わせて確認する

`/test-cases` を付けずに「rb_get() のテストケースを洗い出して。」と依頼したときも、GitHub Copilot が `description` から判断して、このスキルを使うことがある[^1]。

<div class="key-message" markdown>

依頼のたびに守る決まりは**カスタム指示**に、特定の作業の手順は**スキル**に書いておくと、短い依頼で、同じ手順の作業を任せられる。

</div>

[^1]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
