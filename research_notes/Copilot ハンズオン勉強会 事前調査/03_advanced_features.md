# GitHub Copilot の「入門の次」に当たる発展的な機能と最小の体験手順（2026年12月16日時点）

注記: 確認は WebFetch 経由（要約モデルを介した原文抽出）。引用は抽出結果の原文で、ページ全文の目視ではない。確認日はすべて 2026-12-16。調査は約14回の呼び出しで打ち切ったため、未確認事項は Gaps に記載。

## Plan（計画してから実装する機能）

### Takeaway
VS Code では組み込みの Plan エージェントを `/plan 目的・制約・検証方法` で呼び出す（Copilot ハーネス）。Copilot CLI は Shift+Tab のプランモードか `/plan` で、計画を `plan.md` に保存し承認を待つ。公式は「方針が不確かなとき、または複数箇所にまたがる変更」で使い、小さく明確な修正は直接依頼するよう勧める。

### Cited Findings
- VS Code の組み込み「Plan agent」は「researches your project, asks clarifying questions, and creates a plan for you to review before implementation」。Session Target を **Copilot** にして `/plan` に続けて目的・制約・成功の確認方法を入力する。ページ日付 12/15/2026 — [VS Code Docs: Planning](https://code.visualstudio.com/docs/copilot/agents/planning)
- Local ハーネス（エージェントのドロップダウンで Plan を選ぶ方法）は非推奨で、2027年2月に削除予定 — [同上](https://code.visualstudio.com/docs/copilot/agents/planning)
- 使う場面: 「a separate planning step when the approach is uncertain or a change spans multiple parts of your project」。小さく明確な編集は直接実装を依頼してよい — [同上](https://code.visualstudio.com/docs/copilot/agents/planning)
- Copilot CLI: Shift+Tab で通常モードとプランモードを切り替え。クラリファイの質問、チェックリスト形式の計画、セッションフォルダの `plan.md` への保存、承認待ち。Ctrl+Y で計画を Markdown エディタで編集。「Models achieve higher success rates when given a concrete plan to follow.」 — [GitHub Docs: Copilot CLI best practices](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices)
- `/plan` は通常モードからも使える（例: `/plan Add OAuth2 authentication with Google and GitHub providers`）。複数ファイルの変更、リファクタリング、新機能向きで、簡単なバグ修正や単一ファイルの編集には向かない — [同上](https://code.visualstudio.com/docs/copilot/best-practices) ではなく [GitHub Docs: CLI best practices](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices)
- VS Code ベストプラクティスの先頭項目が Plan first: 「For complex changes that span multiple files, separate planning from implementation.」「Review and refine the plan before executing.」ページ日付 12/15/2026 — [VS Code Docs: Best practices](https://code.visualstudio.com/docs/copilot/best-practices)

### Inferences
- Plan は設定不要で 5〜10 分で体験でき、ハンズオン向き。題材は「複数ファイルにまたがる小さな変更」にすると効果が見える（推測）。

### Gaps
- VS Code 側で Plan エージェントが書き出す計画の保存先・形式は確認していない。

## カスタム指示（AGENTS.md、copilot-instructions.md、*.instructions.md）

### Takeaway
Copilot ハーネスのプロジェクト指示ファイルは `.github/copilot-instructions.md` または `AGENTS.md`。VS Code Docs は「`AGENTS.md` is a cross-agent format」と書くが、どちらを推奨するかは明言していない（確認できず）。Copilot CLI の `/init` は存在するが、生成するファイルは確認できなかった。

### Cited Findings
- Copilot ハーネスの Project instructions file は `.github/copilot-instructions.md` or `AGENTS.md`。Claude ハーネスは `CLAUDE.md`、Codex は `AGENTS.md`。「`AGENTS.md` is a cross-agent format, not a Codex-only file.」既存ファイルがあれば「open it instead of creating a competing copy」 — [VS Code Docs: Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- パス指定: `.github/instructions/*.instructions.md`（`applyTo` frontmatter）。ネスト: サブフォルダの `tests/AGENTS.md` など — [同上](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- VS Code Docs のこのページに `/init` や自動生成の記述はない。作成は Agent Customizations エディタ（**Chat: Open Customizations** → Instructions → Workspace の `+`）か手書き — [同上](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- 初心者向けの例としてページが挙げる内容は Node.js API の例: 「Add HTTP handlers under `src/api/routes`.」、DB アクセスの置き場所、挙動変更時のテスト追加。「パスとテストコマンドを自分のリポジトリのものに置き換える」 — [同上](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- Copilot CLI が読む指示: `.github/copilot-instructions.md`、`AGENTS.md`、`$HOME/.copilot/copilot-instructions.md`、`.github/instructions/**/*.instructions.md`、`CLAUDE.md`、`GEMINI.md` 等。`/instructions` で検出されたファイルの確認と有効・無効の切り替え — [GitHub Docs: Add custom instructions (CLI)](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)
- CLI のベストプラクティス: リポジトリの指示にビルドコマンドやコードスタイルなどの規約を書き、短く保つ（「Lengthy instructions can dilute effectiveness.」） — [GitHub Docs: CLI best practices](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices)
- CLI コマンド参照: コマンドライン表に `copilot init`「Initialize Copilot custom instructions for this repository.」。対話の `/init` スラッシュコマンドの項は、取得できた範囲（全体の先頭10万字）には無かった — [GitHub Docs: CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- 検索要約（二次的）は、対話の `/init` を「リポジトリ向けのカスタム指示とエージェント機能を初期化する」と説明したが、原文では確認していない — [WebSearch 結果（docs.github.com の CLI 参照が根拠）](https://docs.github.com/en/copilot/reference/cli-command-reference)

### Inferences
- 「AGENTS.md を推奨」とは公式が言っていないので、資料では「どちらも使える。ツール間で共有するなら AGENTS.md」という書き方が安全（推測）。
- ハンズオンでは `/init` で下書きを作らせ、C 言語のビルド・テスト手順に直す流れが最短（`/init` の出力は未確認なので、実機で要検証）。

### Gaps
- `/init` の生成物（ファイル名・内容）を原文で確認できなかった。ページ全体の後半（約39万字）は未読。
- 公式が AGENTS.md と copilot-instructions.md のどちらを推奨するかの明示は確認できなかった。

## スキル（Agent Skills、SKILL.md）

### Takeaway
スキルは `SKILL.md` を含むフォルダ。VS Code は Customizations エディタの **New Skill**、または会話で生成。呼び出しは `/スキル名` か description による自動選択。公式は VS Code Docs で「prompt files は legacy。新規には agent skills」と明記。

### Cited Findings
- 作成手順（VS Code）: Command Palette で **Chat: Open Customizations** → **Skills** → Workspace または User の **New Skill** → 名前入力 → 生成された `SKILL.md` を編集。frontmatter は `name` と `description`（`name` はディレクトリ名と一致させる）。任意で `user-invocable`、`disable-model-invocation` — [VS Code Docs: Agent skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills)
- 会話で生成: 「describe the task, when the skill should apply, and where to store it」、または現在の会話の手順をスキル化するよう依頼できる — [同上](https://code.visualstudio.com/docs/copilot/customization/agent-skills)
- 呼び出し: 「Type `/` in the chat input field to see available skills and prompts.」例 `/test-changes for the authentication update`。確認は新しいチャットで `/` から実行し、ツールの動きを見る — [同上](https://code.visualstudio.com/docs/copilot/customization/agent-skills)
- Copilot CLI の置き場所: プロジェクト `.github/skills`、`.claude/skills`、`.agents/skills`。個人 `~/.copilot/skills`、`~/.agents/skills`。最小例は `.github/skills/changelog-writer/SKILL.md`（name と description とコミットから変更履歴を作る本文）。管理は `/skills list`、`/skills reload` など。呼び出しは「Use the /changelog-writer skill to draft notes for v2.1.」のようにスラッシュ付き名前、または自動選択 — [GitHub Docs: Add skills (CLI)](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- VS Code の最小例（取得結果中の例示。ページ原文の引用ではなく取得モデルによる例の可能性あり、要再確認）: `test-changes` スキルで関連テストを実行し結果を報告 — [VS Code Docs: Agent skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills)
- ベストプラクティスは「an agent skill for a repeatable task」を最初の作成物に挙げ、変更は1つずつ検証するよう勧める — [VS Code Docs: Best practices](https://code.visualstudio.com/docs/copilot/best-practices)

### Inferences
- 10分の体験なら、会話で「このリポジトリのビルド・テストの手順をスキルにして」と依頼し、`/` で呼び出す流れが現実的（推測）。

### Gaps
- agentskills.io の仕様ページは未確認。

## カスタムエージェント、サブエージェント

### Takeaway
カスタムエージェントは `.agent.md`（例 `.github/agents/reviewer.agent.md`）。サブエージェントは、メインエージェントが別コンテキストで委任する仕組み。どちらも体験できるが、ハンズオンの優先度は Plan・指示・スキルより低い（推測）。

### Cited Findings
- `.agent.md`、frontmatter は `name`、`description`、`tools` など。作成は Customizations エディタの **New Agent**、または **Chat: New Custom Agent**。「review generated instructions and tool choices」 — [VS Code Docs: Custom agents](https://code.visualstudio.com/docs/copilot/customization/custom-agents)
- handoffs は Agent Host で experimental（`chat.agentHost.handoffs.enabled` が必要）。VS Code 1.151 でも「Custom agent handoffs (Experimental)」 — [同上](https://code.visualstudio.com/docs/copilot/customization/custom-agents)、[VS Code Updates](https://code.visualstudio.com/updates)
- サブエージェント: 「performs a focused task in its own context and returns a result to the main agent」。使う場面は調査・方式比較・変更のレビュー。「For a quick lookup or small edit, a direct request is usually enough.」 — [VS Code Docs: Subagents](https://code.visualstudio.com/docs/copilot/agents/subagents)
- 起動方法: Copilot ハーネスで、目的・文脈・編集可否・期待する結果を示して主エージェントに委任を依頼。実際にサブエージェントが起動したかを確認する — [同上](https://code.visualstudio.com/docs/copilot/agents/subagents)

### Gaps
- Copilot CLI のカスタムエージェント作成手順（`/agent` は「Browse and select from available agents」とのみ確認）、CLI でのサブエージェントは未確認。

## MCP

### Takeaway
VS Code は Customizations エディタか **MCP: Add Server** で追加。公式の初心者例は認証不要の Microsoft Learn の HTTP サーバー。Copilot CLI は `/mcp add`、設定は `~/.copilot/mcp-config.json` の `mcpServers`。GitHub MCP サーバーは CLI に組み込み済み。

### Cited Findings
- VS Code: **Chat: Open Customizations** → **MCP Servers** → **Add Server**。初心者例は HTTP で `https://learn.microsoft.com/api/mcp`、ID `microsoftLearn`、「requires no authentication or local runtime」。検証は低リスクな質問をして、ツール呼び出しが展開できることを確認 — [VS Code Docs: MCP servers](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)
- 注意: 「Local MCP servers can run code on your machine」、認証情報をチャットや共有設定に貼らない — [同上](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)
- 共有用の設定はワークスペースルートの `.mcp.json`。キーと詳細は MCP configuration reference 参照（このページには無い） — [同上](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)
- CLI: `/mcp add` のフォーム（名前、STDIO か HTTP/SSE、コマンドか URL）、Ctrl+S で保存、再起動不要。保存先 `~/.copilot/mcp-config.json`、キー `mcpServers`。プロジェクトの `.mcp.json` や `.github/mcp.json` も可。「The GitHub MCP server is built into Copilot CLI」 — [GitHub Docs: Add MCP servers (CLI)](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers)

### Inferences
- 認証不要の Microsoft Learn サーバーなら10分で体験できる。ただしセキュリティ審査や社内のネットワーク制限で、部署によっては接続できない可能性がある（推測）。

### Gaps
- MCP configuration reference（キー `mcpServers` か `servers` か）は今回未取得。

## クラウドで動くエージェント

### Takeaway
GitHub Docs の現行の呼称は「Copilot cloud agent」（旧来の体験）と、新しい体験「Copilot in the cloud」。GitHub 上のリポジトリが前提で、PR を作る。CLI の `/delegate` で委任できる。ハンズオンには環境準備が重い。

### Cited Findings
- 「Copilot researches a repository, plans changes, and implements them in the background」、クラウドの開発環境でテストや linter を実行。1タスクは1ブランチ・1 PR — [GitHub Docs: About cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)
- 要件: GitHub 上にホストされたリポジトリ、プランと組織ポリシーによる。書き込み権限がなければ読み取り専用。ブランチ保護で PR 作成が阻まれる場合がある。automations は適格な private・internal リポジトリのみ — [同上](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)
- 起動は github.com/copilot、Copilot パネル、リポジトリの Agents タブなど — [同上](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)
- CLI の `/delegate`: cloud agent に処理をオフロードし PR を作る。付随的なタスク、ドキュメント更新、別モジュールのリファクタ向き。GitHub サインインが必要 — [GitHub Docs: CLI best practices](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices)
- VS Code ベストプラクティス: 「Cloud sessions is experimental and might change or be removed.」 — [VS Code Docs: Best practices](https://code.visualstudio.com/docs/copilot/best-practices)

### Gaps
- 利用できるプラン、社内の GitHub が github.com かどうかは未確認（依頼者への確認事項）。

## Copilot コードレビュー

### Takeaway
名称は「Copilot code review」。GitHub.com のプルリクエストでは Reviewers の Copilot の **Request**、VS Code では選択範囲の右クリック **Review** かソース管理の未コミット変更のボタン。体験が軽く、ハンズオン向き。

### Cited Findings
- GitHub.com: Reviewers の Copilot の横の **Request**、通常30秒未満 — [GitHub Docs: Using Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review)
- VS Code: コードを選択して右クリック **Review**（コメントパネルとエディタ内）、ソース管理の CHANGES にホバーして「Copilot Code Review - Uncommitted Changes」ボタン — [同上](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review)
- `gh pr create --reviewer @copilot`、`gh pr edit PR-NUMBER --add-reviewer @copilot`。ページに CLI の `/review` の記述はない — [同上](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review)
- GitHub.com では、管理者による有効化が必要な場合がある — [同上](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review)

### Inferences
- VS Code の未コミット変更のレビューは、PR やリポジトリ設定が不要で、ハンズオン向き（推測）。

## 旧機能・非推奨

### Takeaway
プロンプトファイル（`*.prompt.md`）は legacy。Local ハーネスは非推奨で2027年2月に削除。

### Cited Findings
- 「Prompt files are legacy and Local-only. Use agent skills for new work.」「The Local harness is deprecated.」 — [VS Code Docs: Customization overview](https://code.visualstudio.com/docs/copilot/customization/overview)
- Local ハーネスは2027年2月に削除予定 — [VS Code Updates 1.151（2026年12月15日）](https://code.visualstudio.com/updates)
- 以前のハンズオンで一般的な「Copilot Chat の Agent / Ask / Edit モード」の現状は今回未確認。

## 公式の学習の道筋

### Takeaway
VS Code Docs の Copilot 概要の「Next steps」は、ベストプラクティスの適用と利用量（AI クレジット）の最適化の2つだけ。ベストプラクティスの順序は、有界のタスク → Plan → 検証 → 指示・スキル → 並列・クラウド。

### Cited Findings
- Overview の Next steps: 「Apply agent best practices to your project」「Compare quality, reliability, and AI credit usage」。ページ日付 12/15/2026 — [VS Code Docs: Overview](https://code.visualstudio.com/docs/copilot/overview)
- Best practices: 「Start with a bounded task, provide relevant context, and verify the result.」カスタマイズと並列・クラウドは「Go further when you need to」の節。指示とスキルの作成は「Stop repeating project rules or team workflows」という動機で勧める — [VS Code Docs: Best practices](https://code.visualstudio.com/docs/copilot/best-practices)
- カスタマイズの始め方: 繰り返す作業や観察した問題から始める。既存のスキル・プラグインを先に確認。エージェントが既に要件を満たすなら、カスタマイズを足さない。単発の要件は現在の依頼に書く。新しいチャットで検証 — [VS Code Docs: Customization overview](https://code.visualstudio.com/docs/copilot/customization/overview)
- GitHub Docs の best practices は、プロンプトを具体的にする、複雑な作業を分解する、IDE では関連ファイルを開く、の程度で、カスタム指示や Plan への言及はない — [GitHub Docs: Best practices](https://docs.github.com/en/copilot/get-started/best-practices)

### Gaps
- 公式のチュートリアル群の順序、GitHub Docs の「Next steps」は未確認。

## 1時間のハンズオンに入れる難しさ（裏付けと反証）

### Takeaway
公式は「最小から始める」を勧めており、依頼者の方針（入門から少し発展まで）を支持する記述はあるが、「約1時間」を直接支持・反証する公式の記述は確認できなかった。クラウドエージェントは環境の面で重く、MCP は条件付き。

### Cited Findings
- 裏付け（方針の方向性）: 「Start with a bounded task, provide relevant context, and verify the result.」カスタマイズは必要になってから足す — [VS Code Docs: Best practices](https://code.visualstudio.com/docs/copilot/best-practices)
- 裏付け（軽い機能）: Plan は設定不要（上記）、コードレビューは30秒未満（上記）。
- 反証・重い機能: クラウドエージェントはリポジトリの書き込み権限、ブランチ保護、プラン・組織ポリシーに依存 — [GitHub Docs: About cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)。Cloud sessions は experimental — [VS Code Docs: Best practices](https://code.visualstudio.com/docs/copilot/best-practices)。ローカルの MCP サーバーはコードを実行でき、認証が要る場合がある — [VS Code Docs: MCP servers](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)。handoffs は experimental。
- 反証（逆向きの助言）: エージェントが要件を満たしているなら、カスタマイズを足さない — [VS Code Docs: Customization overview](https://code.visualstudio.com/docs/copilot/customization/overview)

### Inferences
- ハンズオン向きの候補（軽い順、推測）: コードレビュー（VS Code）、Plan、カスタム指示、スキル、MCP（認証不要のサーバー）。重い候補: クラウドエージェント、カスタムエージェント、handoffs、フック。
- 「約1時間で入門から発展まで」を支持または否定する公式の記述や調査は見つけていない。

## 直近3か月（2026年9〜12月）の変更

### Cited Findings
- VS Code 1.151（2026年12月15日）: GitHub environments が GA、Automations（Preview）、custom agent handoffs（Experimental）、programmatic tool calling（Preview）、cloud セッションの computer use（Preview）、画像生成が GA。Local ハーネス非推奨、2027年2月に削除 — [VS Code Updates](https://code.visualstudio.com/updates)
- 1.131〜1.150 のリリースノートは取得できず、9〜11月の変更は確認できなかった。
- Copilot CLI の新しい `/delegate` や、GitHub Docs の cloud agent ページが「Copilot in the cloud」という新体験に言及している（ページ日付は不明）— [GitHub Docs: About cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)
- GitHub changelog の2026年9月のページが存在する（月別一覧の URL のみ確認、内容は未読）— [GitHub Changelog 2026-09](https://github.blog/changelog/month/09-2026/)

### Gaps
- 2026年9〜11月の個別の変更（Plan、スキル、MCP、プロンプトファイル非推奨の時期）は確認できなかった。非推奨の開始時期も不明。

## 全体の未確認事項（まとめ）
- `/init` の生成物、AGENTS.md と copilot-instructions.md の公式の推奨の明示。
- agentskills.io、agents.md、MCP 設定リファレンスの原文。
- Copilot CLI のカスタムエージェント、サブエージェント、`/review` の有無。
- 日本語版ドキュメントでの名称（`docs.github.com/ja` の語）は未確認。
