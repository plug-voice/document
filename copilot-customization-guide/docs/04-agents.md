# 4. カスタムエージェント

カスタムエージェントは、特定の役割のための指示と、使えるツールをまとめた設定である[^1]。

## 4.1 \*.agent.md

役割ごとに、`*.agent.md` を作成する。

```markdown title=".github/agents/investigator.agent.md"
---
name: investigator
description: 不具合の原因を調査して報告する。ファイルは編集しない。
tools: ['read', 'search']
---

報告された不具合の原因を、ソースコードとテストを読んで調査する。

- 原因と考えた箇所を、ファイル名と行番号で示す
- 確認できたことと、推測を分けて書く
```

| 項目 | 書く内容 |
| --- | --- |
| name | エージェントの名前。省略すると、ファイル名が使われる[^2] |
| description | 役割の説明。必須[^3] |
| tools | 使えるツール。省略すると、すべてのツールを使える[^3] |
| model | 使うモデル。省略すると、選択中のモデルが使われる[^2] |
| 本文 | 役割の指示 |

この例の investigator は、ファイルを編集できない。

<picture>
  <source media="(max-width: 600px)" srcset="img/agent-tools-narrow.png 2x">
  <img src="img/agent-tools.png" alt="investigator.agent.md の tools と、使えるツールの関係。tools に read と search を指定すると、使えるツールは、ファイルの読み取りの read と、ファイルや文字列の検索の search だけになる。ファイルの編集の edit、コマンドの実行の execute、そのほかのツールは使えない">
</picture>

本文に「編集しない」と書くだけでは、編集を防げない[^4]。

## 4.2 使い方

カスタムエージェントは、VS Code ではエージェントの一覧から、Copilot CLI では `/agent` で選ぶ[^4][^5]。選んだエージェントの指示は、カスタム指示に加えて読み込まれる[^4]。

Copilot が、description をもとに、作業の一部をカスタムエージェントに任せることもある[^5]。作業を任されたエージェントを、サブエージェントと呼ぶ。サブエージェントは別のコンテキストウィンドウで作業し、元の会話には結果だけを返す[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/subagent-context-narrow.png 2x">
  <img src="img/subagent-context.png" alt="元の会話とサブエージェントのコンテキストウィンドウ。元の会話のコンテキストウィンドウには、プロンプト「モーターが停止する不具合の原因を調べて」がある。作業を任されたサブエージェント investigator のコンテキストウィンドウには、investigator.agent.md の役割の指示、読んだファイル motor.c と pwm.c の内容、調査の結果が入る。元の会話に返るのは、調査の結果だけである">
</picture>

## 4.3 スキルとの違い

<div class="key-message" markdown>

手順と、作業に使うファイルだけで足りるときは、スキルに書く。**使えるツールを決めた役割**が必要なときに、カスタムエージェントを作成する[^1]。

</div>

[^1]: [カスタム エージェント（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/custom-agents)
[^2]: [Custom agent file reference（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)
[^3]: [カスタム エージェントの構成（GitHub Docs）](https://docs.github.com/ja/copilot/reference/custom-agents-configuration)
[^4]: [Custom agents in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-agents)
[^5]: [GitHub Copilot CLI のカスタムエージェントの作成と使用（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli)
