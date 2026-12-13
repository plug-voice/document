# 4. 作成と確認

作成したスキルは、VS Code と Copilot CLI で実際に依頼して動作を確認し、Copilot が手順どおりに作業しないときは SKILL.md を修正する。

## 4.1 作成

1.2 の置き場所のどちらかに `code-review` フォルダを作成し、3章の SKILL.md を置く[^1]。VS Code では、コマンドパレットの「Chat: Open Customizations」で「Skills」を開く。プロジェクトで共有するなら「Workspace」の、すべてのプロジェクトで使うなら「User」の「+」を押すと、フォルダと SKILL.md のひな形が作成される[^2]。

![VS Code の Customizations の画面。Skills を選ぶと、Workspace に code-review と、その SKILL.md のパスが表示され、右に新しいスキルを作成する「+」がある](img/vscode-skills.png){ width="878" }

## 4.2 VS Code での確認

新しいチャットで `/` を入力すると、使えるスキルが候補に表示される[^2]。

![VS Code のチャットの入力欄に「/code」と入力し、候補に /code-review と、その description が表示されている](img/vscode-slash.png){ width="461" }

`/code-review` を選び、小さな変更のレビューを依頼する。差分を確認したか、指摘を表で出力したかを見て、手順どおりに作業したかを確認する[^2]。スキルが自動で選ばれるかどうかは、`/` を付けずに「uart.c の変更をレビューして」のように依頼して確認する[^2]。

## 4.3 Copilot CLI での確認

`copilot` で対話を始め、`/skills list` を入力すると、使えるスキルが表示される。対話の途中で追加したスキルは、`/skills reload` で読み込む[^1]。

![Copilot CLI の画面。/skills list の結果に、project として code-review と、その description が表示されている](img/cli-skills.png){ width="635" }

依頼に `/code-review` を書くと、スキルを指定できる[^1]。

![Copilot CLI の入力欄に「/code」と入力し、候補に /code-review と、その description が表示されている](img/cli-slash.png){ width="635" }

## 4.4 修正

修正するのは、SKILL.md の description と本文である。

| 確認の結果 | 修正 |
| --- | --- |
| `/` を付けない依頼で、スキルが選ばれない | description に、依頼で使われる語を入れる[^3] |
| 手順が飛ばされる、または出力の形式が違う | 本文の手順と出力の例を、具体的に書く[^3] |

[^1]: [GitHub Copilot CLI のスキルを追加する（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
[^2]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^3]: [Specification（Agent Skills）](https://agentskills.io/specification)
