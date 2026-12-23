# 6. スキル

4章の依頼に書いたレビューの観点と報告の形式は、スキルに書いておくと、`/code-review` と入力するだけで、同じ手順のレビューを任せられる。

## 6.1 スキル

作業の手順を書いた `SKILL.md` を入れたフォルダを、スキルと呼ぶ。カスタム指示は依頼のたびに読み込まれるが、スキルの本文は、そのスキルを使うときだけ読み込まれる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/instructions-skill-narrow.png 2x">
  <img src="img/instructions-skill.png" alt="カスタム指示とスキルが読み込まれるとき。関数の追加を依頼したときは、AGENTS.md と、スキルの名前と説明が読み込まれ、SKILL.md の本文は読み込まれない。/code-review を実行したときは、AGENTS.md、スキルの名前と説明に加えて、SKILL.md の本文も読み込まれる">
</picture>

## 6.2 作成

教材の `samples` に、スキル `code-review` を用意した。4章の依頼に書いたレビューの観点と報告の形式に、確認した仕様、指摘の ID と重要度、件数を加えた手順を書いてある。プロジェクトの `.github/skills` に置いたスキルは、VS Code[^1] でも Copilot CLI[^2] でも使える。

1. 教材の `samples/code-review` フォルダを、`ring-buffer` フォルダの `.github/skills` の中にコピーする

    === "VS Code"

        Explorer の「New Folder」に `.github/skills` と入力してフォルダを作成し、そこに `samples/code-review` フォルダをドラッグする

    === "Copilot CLI"

        次のコマンドを実行する[^3]

        ```text
        /skills add --project ../samples/code-review/SKILL.md
        ```

    `SKILL.md` の内容は次のとおり

    ```markdown
    ---
    name: code-review
    description: C のコードを、docs/spec.md の仕様と照らし合わせてレビューし、指摘を表で報告する。コードのレビューを依頼されたときに使う。
    ---

    # コードのレビュー

    1. docs/spec.md から対象の関数の仕様を読み、回答の最初に「確認した仕様」として箇条書きで示す
    2. 次の観点で、対象のコードを確認する
        - R1：仕様との一致
        - R2：境界値（空と満杯）
        - R3：NULL のポインタ
    3. 指摘を、ID、関数、観点、重要度、問題、修正案の列を持つ表で報告する
        - ID は、R1-1 のように、観点の番号と通し番号で付ける
        - 重要度は、高、中、低のどれかにする
    4. 指摘のない観点は、表の後に「R2：指摘なし」のように書く
    5. 最後に、重要度ごとの指摘の件数を「高 1 件、中 0 件、低 2 件」の形で書く
    6. ファイルは変更しない
    ```

2. スキルが認識されたことを確認する

    === "VS Code"

        コマンドパレット（++ctrl+shift+p++）で「Chat: Open Customizations」を実行し、「Skills」の「Workspace」に `code-review` が表示されることを確認する[^1]

        ![VS Code の Customizations の画面。Skills を選ぶと、Workspace に code-review と、その SKILL.md のパス .github/skills/code-review/SKILL.md が表示されている](img/vscode-skills.png)

    === "Copilot CLI"

        `/skills list` に `code-review` が表示されることを確認する[^2]

## 6.3 実行

スキルを実行し、`SKILL.md` に書いた手順のとおりにレビューされたかどうかを、回答で確認する。

<picture>
  <source media="(max-width: 600px)" srcset="img/skill-output-narrow.png 2x">
  <img src="img/skill-output.png" alt="SKILL.md の手順と、回答で確認する箇所の対応。手順1は回答の最初の「確認した仕様」、手順3は ID、関数、観点、重要度、問題、修正案の表、手順4は「指摘なし」の行、手順5は重要度ごとの件数に対応する">
</picture>

=== "VS Code"

    1. 「New Chat」（+）で新しい会話を始め、`/code` まで入力して、候補から `/code-review` を選ぶ[^1]

        ![VS Code の入力欄に「/code-r」と入力し、候補に /code-review と、その description が表示されている](img/vscode-skill-slash.png){ width="455" }

    2. 続けて対象のファイル名を入力し、送信する

        ```text
        /code-review ring_buffer.c
        ```

=== "Copilot CLI"

    1. `/new` で新しい会話を始め、`/code` まで入力して、候補から `/code-review` を選ぶ[^2]

        ![Copilot CLI の入力欄に /code-review と入力し、候補に /code-review と、その description が表示されている](img/cli-skill.png)

    2. 続けて対象のファイル名を入力し、送信する

        ```text
        /code-review ring_buffer.c
        ```

!!! success "確認すること"

    - 回答の最初に「確認した仕様」がある
    - 指摘が、ID、関数、観点、重要度、問題、修正案の表で報告される
    - 指摘のない観点に「指摘なし」と書かれている
    - 回答の最後に、重要度ごとの指摘の件数が書かれている
    - ファイルは変更されていない

`/code-review` を付けずに依頼したときも、GitHub Copilot は `description` を読み、依頼に合うと判断すればスキルを使う[^1]。

1. 新しい会話を始め、次の依頼を送信する

    ```text
    ring_buffer.c をレビューして。
    ```

2. 回答が、上の「確認すること」と同じ形式になっているかどうかを確認する。同じ形式なら、GitHub Copilot が `description` からスキルを選んでいる

<div class="key-message" markdown>

依頼のたびに守る決まりは **`AGENTS.md`** に、特定の作業の手順は**スキル**に書いておくと、短い依頼で、同じ手順の作業を任せられる。

</div>

[^1]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^2]: [Adding agent skills for GitHub Copilot CLI（GitHub Docs）](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
[^3]: [GitHub Copilot CLI command reference（GitHub Docs）](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
