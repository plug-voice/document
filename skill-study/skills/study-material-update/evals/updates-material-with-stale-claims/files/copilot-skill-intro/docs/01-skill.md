# 1. スキルとは

スキルは、特定の作業の手順をまとめた SKILL.md を置いたフォルダである[^1]。

## 1.1 SKILL.md

SKILL.md の先頭には、スキルの名前を表す name と、説明を表す description を書く[^2]。

```mermaid
flowchart LR
    A[依頼] --> B{description と合うか}
    B -->|合う| C[SKILL.md の本文を読み込む]
    B -->|合わない| D[読み込まない]
```

| 項目 | 制約 |
| --- | --- |
| name | 小文字の英数字とハイフン、64文字まで[^2] |
| description | 1,024文字まで[^2] |

SKILL.md の先頭に書ける項目は、name と description の2つだけである[^2]。

<div class="key-message" markdown>

スキルは、**name と description を書いた SKILL.md** から始める。

</div>

[^1]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/copilot/customization/agent-skills)
[^2]: [Specification（Agent Skills）](https://agentskills.io/specification)
