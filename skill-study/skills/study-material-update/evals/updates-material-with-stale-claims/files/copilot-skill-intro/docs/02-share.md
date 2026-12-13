# 2. 共有と使い分け

スキルは、プロジェクトのフォルダに置くと、そのプロジェクトの全員が使える[^1]。

## 2.1 共有

スキルをほかのプロジェクトでも使うには、スキルのフォルダを、それぞれのプロジェクトの `.github/skills/` にコピーする。複数のプロジェクトにまとめて配布する仕組みは、GitHub Copilot にはない[^1]。

```mermaid
flowchart LR
    A[スキルのフォルダ] -->|コピー| B[プロジェクト A]
    A -->|コピー| C[プロジェクト B]
```

## 2.2 プロンプトファイルとの使い分け

繰り返し使う依頼は、プロンプトファイル `*.prompt.md` に書くことを推奨する。プロンプトファイルは、VS Code と Copilot CLI のどちらでも、`/` に続けて名前を入力すると使える[^2]。

| 書く内容 | 書くファイル |
| --- | --- |
| 繰り返し使う依頼 | `*.prompt.md` |
| ファイルを伴う作業の手順 | SKILL.md |

<div class="key-message" markdown>

スキルは、**プロジェクトごとにコピーして共有する。**

</div>

[^1]: [エージェントのスキル（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/agent-skills)
[^2]: [Use prompt files in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/copilot/customization/prompt-files)
