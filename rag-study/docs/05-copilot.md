# 5. GitHub Copilot の検索

GitHub Copilot の AI エージェントは、grep とセマンティック検索を使い分けて、コードと文書を探す[^1]。セマンティック検索は、RAG の検索にあたる。

## 5.1 検索のツール

VS Code の AI エージェントは、次のツールから、作業に合うものを選んで使う[^1]。

| ツール | 探し方 | インデックス |
| --- | --- | --- |
| セマンティック検索 | 質問と意味の近い部分 | 必要 |
| テキスト検索 | 語の一致 | 不要 |
| grep | 語の一致、正規表現 | 不要 |
| ファイル検索 | ファイル名、パターン | 不要 |

Copilot CLI も、glob と grep でファイルを探し[^2]、GitHub のリポジトリではセマンティック検索も使う[^3]。

## 5.2 インデックス

VS Code でセマンティック検索を使えるかどうかは、リポジトリの置き場所で決まる[^1]。

<div class="marks" markdown>

| リポジトリの置き場所 | セマンティック検索 | grep など |
| --- | --- | --- |
| GitHub.com、GitHub Enterprise Cloud | ○ | ○ |
| GitHub Enterprise Server | × | ○ |
| SVN の作業コピー、ローカルのフォルダ | 組織の許可が必要 | ○ |

</div>

GitHub 以外のリポジトリやローカルのフォルダでは、ファイルを GitHub にアップロードしてインデックスを作成する[^4]。

## 5.3 文書の形式

PDF や画像などのバイナリファイルは、インデックスに含まれない[^1]。仕様書や試験仕様書は、Markdown や CSV などのテキストファイルにしてリポジトリに置くと、セマンティック検索でも grep でも探せる。

## 5.4 MCP

VS Code と Copilot CLI は、どちらも MCP サーバーを追加でき、個人の設定を共有する[^5]。ベンダーの文書検索の MCP サーバーを追加すると、リポジトリの外にあるデータシートを、AI エージェントが作業中に検索できる。

<div class="key-message" markdown>

Copilot のセマンティック検索の対象は、インデックスを作成したリポジトリの**テキストファイル**である。リポジトリの外の PDF は、MCP でつないだ検索で探す。

</div>

[^1]: [How Copilot understands your workspace（Visual Studio Code Docs、2026年12月9日）](https://code.visualstudio.com/docs/agents/reference/workspace-context)
[^2]: [GitHub Copilot CLI コマンド リファレンス（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-cli-reference/cli-command-reference)
[^3]: [Copilot CLI の変更履歴（github/copilot-cli）](https://github.com/github/copilot-cli/blob/main/changelog.md)（1.0.100、1.0.109 の項）。オンラインのセッションでは、セマンティックコード検索が既定で有効で、GitHub のコードのインデックスから、リポジトリの抜粋を返す
[^4]: [GitHub Copilot のリポジトリのインデックス作成（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/repository-indexing)。GitHub.com でだけ使え、既定では無効になっている
[^5]: [Add and use MCP servers in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/mcp-servers)
