# 7. 使い分け

書くファイルは、書きたい内容で決まる。

| 書きたい内容 | 書くファイル | 例 |
| --- | --- | --- |
| 作業を問わず守る決まり | `copilot-instructions.md` または `AGENTS.md` | ビルドとテストの方法 |
| 特定のファイルだけの決まり | `*.instructions.md` | テストコードの決まり |
| 特定の作業の手順 | `SKILL.md` | リリースノートの作成 |
| 使えるツールを決めた役割 | `*.agent.md` | 不具合の調査 |
| レビューだけの観点 | `REVIEW.md` | タイムアウトの有無の確認 |
| 必ず実行したい処理 | `.github/hooks/*.json` | フォーマッタの実行 |
| 外部のツールとの接続 | `.mcp.json` | チケット管理システムへの接続 |

## 7.1 始め方

カスタマイズファイルは、繰り返し発生する作業や、実際に起きた問題に対して作成する[^1]。Copilot が期待どおりに動作しているなら、ファイルを足さない。1回だけの条件は、プロンプトに書く[^1]。

<div class="key-message" markdown>

問題を解決できる**最小のカスタマイズ**から始める[^2]。内容が増えたら、使われるタイミングに合うファイルに分ける。

</div>

[^1]: [Customize agents for your workflow（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/overview)
[^2]: [Copilotカスタマイズ機能の比較（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/comparing-customizations)
