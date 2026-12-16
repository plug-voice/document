# GitHub Copilot CLI の基本機能と操作（2026年12月16日時点）

確認日: 2026年12月16日。出典のうち docs.github.com の記述は、github/docs リポジトリの main ブランチの Markdown 原文（`https://raw.githubusercontent.com/github/docs/main/content/copilot/...`）と、公開ページの取得結果で確認した。原文はローカルに取得して grep で行を確認した。引用は原文のまま（英語）。

主な出典の URL:
- インストール: https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli （原文: https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli.md）。ページに公表日の記載なし。確認日 2026-12-16
- クイックスタート: https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-getting-started 。公表日の記載なし
- コマンドリファレンス: https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference （原文: https://raw.githubusercontent.com/github/docs/main/content/copilot/reference/copilot-cli-reference/cli-command-reference.md ）。公表日の記載なし
- CLI の設定: https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli
- CLI の概要: https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-copilot-cli
- 巻き戻し: https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/roll-back-changes
- VS Code との接続: https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/connecting-vs-code
- changelog（github/copilot-cli）: https://github.com/github/copilot-cli/blob/main/changelog.md （最新は 1.0.128、2026-12-16）
- リリース: https://github.com/github/copilot-cli/releases （v1.0.126〜1.0.129-0、2026-12-14〜16）
- 入門コース: https://github.com/github/copilot-cli-for-beginners

## インストール方法と要件、起動とサインインの手順、Business / Enterprise のポリシー

### Takeaway
Windows では `winget install GitHub.Copilot` で入れられ、Node.js は npm でインストールするときだけ必要（22 以上）。PowerShell が必要で、WSL は要件に書かれていない。起動は `copilot`、サインインは `/login`。組織の管理者が CLI を無効にしていると使えない。

### Cited Findings
- npm（全プラットフォーム）: `npm install -g @github/copilot`。「Node.js 22 or later」が必要（npm の方法のみ） — [Installing GitHub Copilot CLI（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli.md)
- WinGet（Windows）: `winget install GitHub.Copilot`。Homebrew（macOS・Linux）: `brew install --cask copilot-cli`。インストールスクリプト（macOS・Linux）: `curl -fsSL https://gh.io/copilot-install | bash`。リリースページからの直接ダウンロードも可（リリースの各版に Windows の MSI と ZIP が付く） — 同上、および [Releases](https://github.com/github/copilot-cli/releases)
- 原文: "You can install GitHub Copilot CLI using WinGet (Windows), Homebrew (macOS and Linux), npm (all platforms), or an install script (macOS and Linux)." — 同上
- Windows の要件: "(On Windows) **PowerShell**. Copilot CLI can also use Windows PowerShell 5.1." — 同上
- macOS は 14 以降。Linux は OpenSSL ランタイムライブラリが必要 — 同上
- 要件: Copilot のサブスクリプション。例外は、自分のモデルプロバイダーを使う場合と、対象の Microsoft Entra アカウントでサインインする場合 — 同上。Entra でのサインインは Windows と macOS のみ
- 起動とサインイン: ディレクトリに移動して `copilot` を実行する。フォルダを信頼する。必要なら `/login` を入力して画面の指示に従う。続けて質問する — [Getting started with GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-getting-started)。原文: "On first launch, if you're not logged in ... you're prompted to use `/login`"（インストールのページ）
- 個人用アクセストークン（fine-grained、権限 Copilot Requests）を環境変数 `COPILOT_GITHUB_TOKEN`、`GH_TOKEN`、`GITHUB_TOKEN`（この優先順）で渡す方法もある。Copilot Requests は、ユーザー所有の fine-grained トークンにだけ付けられる — インストールのページ
- 組織のポリシー: "you cannot use Copilot CLI if your organization owner or enterprise administrator has disabled it in the organization or enterprise settings." — インストールのページ
- Business / Enterprise では、コンテンツの除外設定（enterprise、organization、リポジトリ）が CLI にも適用される。組織レベルの MCP サーバーのポリシーの一部（MCP サーバーを使えるかどうかを制御するもの）は CLI が「can't currently support」 — [About GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-copilot-cli)
- 公式の入門コースは、インストールに 2〜5 分、認証に 1〜2 分と見積もっている（"Installation takes 2-5 minutes. Authentication adds another 1-2 minutes."） — [00-quick-start](https://github.com/github/copilot-cli-for-beginners/tree/main/00-quick-start)
- CLI は Linux、macOS、Windows（PowerShell または WSL）で動くと書かれている — About GitHub Copilot CLI
- `copilot update` コマンド、`copilot login` コマンド（`copilot login --help`）が存在する — [changelog 1.0.125 付近](https://github.com/github/copilot-cli/blob/main/changelog.md)（`copilot --help`、`copilot login --help`、`copilot update --help` の記述）

### Inferences
- 組み込み部門の Windows PC では、WinGet か npm のどちらかで入れられる。WinGet なら Node.js は不要で、手順が短い。会社の PC で winget が使えるかは、社内の環境で確認が必要（推測）
- ハンズオンの前に、管理者が Copilot CLI を有効にしているか（組織のポリシー）を、全員分確認する必要がある

### Gaps
- Business / Enterprise で、管理者が有効にする具体的なポリシーの名前（設定画面の項目名）は、今回読んだページに記載がなかった。「無効にされていると使えない」という記述のみ確認した
- WSL が必須かどうかは、要件の節に WSL の記載がなかった。「PowerShell が要件」とだけ書かれている
- 社内プロキシ越しの動作は確認できなかった

## 対話モードの基本操作とスラッシュコマンド

### Takeaway
`@ ファイル名` でファイルを指定し、`! コマンド` でシェルのコマンドを実行できる。画像は Alt+V で貼り付ける。入門に使うスラッシュコマンドは `/model`、`/context`、`/compact`、`/clear`、`/new`、`/resume`、`/plan`、`/init`、`/skills`、`/mcp`、`/agent`、`/diff`、`/review`、`/undo`（`/rewind`）で、いずれも実在する。

### Cited Findings
以下はすべて [Command reference（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/reference/copilot-cli-reference/cli-command-reference.md) による。
- `@ FILENAME`: "Include file contents in the context."
- `! COMMAND`: "Execute a command in your local shell, bypassing Copilot." `!` だけを入力するとシェルモードになる
- `?`: 空のプロンプトでクイックヘルプを開く
- `Shift+Tab`: "Cycle between standard, plan, and autopilot mode."
- `Esc`: 現在の操作をキャンセル。`Ctrl+C`: "Cancel operation / clear input. Press twice to exit."
- `Ctrl+V`: "Paste from clipboard as an attachment." / `Alt+V`: "Paste image from clipboard as an attachment."（画像の貼り付け）
- `Shift+Enter`: 入力欄に改行を挿入。`/terminal-setup`: "Configure the terminal for multiline input support"
- `Ctrl+G`: 外部エディタ（`$EDITOR`）でプロンプトを編集。`Ctrl+R`: 履歴の逆方向検索
- `--attachment PATH`: 初回のプロンプトにファイルを添付。画像は、選択したモデルと組織のポリシーが画像入力を許可している場合に送れる
- `/model [--session|--global|--repo|--local] [MODEL|auto TIER]`: "Select the AI model you want to use, or choose **Auto**." 既定では現在のセッションだけを変更する。`--global` で将来のセッションの既定にする。`/model auto TIER` の TIER は `efficiency`、`balance`、`intelligence`
- `/context`: "Show the context window token usage and visualization."
- `/compact [FOCUS-INSTRUCTIONS]`: "Summarize the conversation history to reduce context window usage."
- `/clear [PROMPT]`、`/new [PROMPT]`、`/reset [PROMPT]`: "Start a new conversation." `/new worktree` は新しい Git worktree でセッションを始める
- `/resume [SESSION-ID]`、`/continue [SESSION-ID]`: "Switch to a different session by choosing from a list (optionally specify a session ID)."
- `/plan [PROMPT]`: "Create an implementation plan before coding."
- `/init [suppress|INSTRUCTIONS]`: "Initialize Copilot custom instructions and agentic features for this repository." 
- `/skills`: "Open the plugins dashboard on the Skills tab."。`/skills list`、`/skills info NAME`、`/skills add`、`/skills remove`、`/skills reload` がある
- `/mcp [config|list|show|add|edit|delete|disable|enable|auth|reload|search] [SERVER-NAME]`: MCP サーバーの設定を管理する
- `/agent`: "Browse and select from available agents (if any)."
- `/diff`: "Review changes in the current directory; auto-switches to branch diff when the working tree is clean (experimental)." — 実験的機能と明記されている
- `/review [PROMPT]`: "Run the code review agent to analyze changes."
- `/undo`、`/rewind`: ロールバックのピッカーを開く（詳細は変更の取り消しの節）
- `/login`: "Log in to Copilot." `/user [show|list|switch]`: サインイン済みのアカウントを管理
- `/usage`: セッションの使用量の統計。`/help`: 対話コマンドのヘルプ。`/exit`、`/quit`: セッションを閉じる。`/cwd`、`/cd [PATH]`: 作業ディレクトリの変更。`/add-dir PATH`: ディレクトリへのファイルアクセスを許可
- `/permissions [default|assisted|allow-all|show]`、`/allow-all`、`/yolo`: 許可モードの切り替え（次の節）
- `/ask [QUESTION]`、`/btw [QUESTION]`: "Ask a quick side question without adding to the conversation history."
- `/delegate [PROMPT]`: "Delegate changes to a remote repository with an AI-generated pull request."
- `/ide`: IDE のワークスペースに接続する。`/share`: セッションの共有。`/changelog`: CLI の変更履歴の表示
- クイックスタートのサンプル: "Give me an overview of this project." 非対話の実行は `copilot -p "..."` — [Getting started](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-getting-started)

### Inferences
- 組み込み開発の題材（C 言語のソース、ヘッダ）なら、`@src/uart.c` のようにファイルを指定する手順がそのまま使える（推測）
- 入門のハンズオンで使うなら、`/model`、`/context`、`/clear`、`/resume`、`/plan`、`/undo`（`/rewind`）、`/init` で足りる（推測）。`/diff` は実験的なので、必須にしない方が安全
- Windows のターミナルでは、改行の入力（Shift+Enter）が使えない場合に `/terminal-setup` が必要になる可能性がある（推測。動作は未確認）

### Gaps
- `/clear` と `/new` は同じ行にまとまっている（同義）。`/new` と `/clear` の違いは原文にない
- 画像の貼り付けが Windows のターミナルで動くかは、実機で確認していない
- コマンドリファレンスの slash command 表の `/help` の詳細な表示内容は未確認

## ツール実行の承認、モード（plan、autopilot）

### Takeaway
起動時にフォルダを信頼するかを聞かれる（今回のセッションのみ、または今後も）。既定の手動承認では、許可されていないツールの実行のたびに承認を求められる。モードは Shift+Tab で標準、plan、autopilot を切り替える。

### Cited Findings
- フォルダの信頼: "When you start an interactive Copilot CLI session in a directory that isn't already trusted, you'll be asked to confirm that you trust the files in, and below, that directory." 選択肢は「現在のセッションのみ」と「今後のセッションも」の2つ — [Configuring GitHub Copilot CLI（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/set-up-copilot-cli/configure-copilot-cli.md)
- フォルダの信頼は、プロジェクトの MCP サーバー設定などの読み込みを許可するもの。パスの許可とサンドボックスとは別 — 同上。ホームディレクトリから CLI を起動しないよう、助言がある — [About](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-copilot-cli)
- 手動承認: "In manual approval mode, Copilot asks for your approval when a tool request isn't already allowed." — About
- 承認の選択肢（原文の箇条書き）: `Yes` / `Yes, and don't ask again ...`（現在のリポジトリまたはディレクトリで、今後のセッションでも許可。リクエストによっては「セッションの残りの間」の選択肢になる） / `No, and tell Copilot what to do differently (Esc)` — Configuring（原文）
- 原文の警告: `rm ./this-file.txt` に対して `rm` をリポジトリで承認すると、`rm -rf ./*` も承認なしで実行できる、という趣旨の記述がある — Configuring（原文）
- `--allow-all-tools`: "Allows Copilot to use any tool without asking for your approval." 自動承認のときは "Copilot has the same access as you do to files on your computer." — About
- `/permissions [default|assisted|allow-all|show]`: "Switch between permission modes (`default`, `assisted`, `allow-all`), or show the current mode (`show`). This is the canonical command for permission mode changes; `/allow-all` and `/yolo` remain supported as aliases." — Command reference（原文）
- `/permissions reset`: セッション中のメモリ上のツールとパスの承認をリセットする — 同上
- Assisted permissions（`/permissions assisted`）: 言語モデルが、対象の許可リクエストを評価して、安全と判断したものを自動承認する。既存の許可と enterprise のルールは引き続き適用される — Configuring（原文）、About。直近の変更では Assisted Permissions の改善が非常に多い（下記の変更履歴）
- モード: "The interactive interface has three modes." 標準（ask/execute）、plan（コーディングの前に計画を作る）、Autopilot（自律的な作業）。Shift+Tab で切り替える — About
- `/autopilot [OBJECTIVE]`、`/goal [OBJECTIVE]`: "Start or refocus autopilot mode, optionally with an explicit objective (for example, `/goal Refactor the auth module`)." — Command reference（原文）。`--autopilot`: "the agent keeps working until `task_complete` is called, then returns to interactive mode."
- `--mode=MODE`（interactive、plan、autopilot）。`--plan --mode autopilot` で、計画ができたら自動で autopilot に進む — Command reference（原文）
- 公式の入門コースは、モードを Interactive、Plan、Programmatic の3つで説明し、Autopilot は「完全な許可が必要で、プレミアムリクエストを自律的に使う」ので、コースの対象外としている（原文: "It's powerful but requires granting full permissions and uses premium requests autonomously."）。"Start with Interactive mode." — [01-setup-and-first-steps](https://github.com/github/copilot-cli-for-beginners/tree/main/01-setup-and-first-steps)
- 画面に表示される信頼の確認文: "confirm that you trust that the files in the current directory are suitable for use with an AI tool." — Getting started

### Inferences
- 入門のハンズオンは、手動承認のまま、`Yes` と `Yes, and don't ask again` の違いを体験させるのがよい（推測）。`rm` の例は、「承認の範囲が広い」ことを示す題材になる
- autopilot は、入門では扱わず、発展として軽く触れる程度にするのが公式コースの方針と合う

### Gaps
- 起動時の信頼の画面の、日本語の表記（日本語版 CLI があるか）は確認できなかった。CLI の表示は英語と推定されるが、確認していない
- 承認の選択肢の画面上の正確な文言は、実機で未確認（原文の箇条書きの引用のみ）

## 変更の確認と取り消し

### Takeaway
`/diff` で変更を確認できる（実験的）。巻き戻しは、Esc を2回押すか `/undo`（`/rewind`）で行い、会話のみ、または会話とファイルを元に戻せる。Git は不要。

### Cited Findings
- `/undo`、`/rewind`: "Open the rewind picker to roll the session back to an earlier user turn. Choose between: **Conversation only** (roll back the conversation, leaving files as they are) or **Conversation + files** (also restore the files Copilot changed in that turn ... skipping any you have since edited yourself). File changes are tracked per turn across editing tools, shell commands, and sub-agents, so Git is not required. A rewind cannot be undone: later turns are removed from the session. Use `/fork` first to keep a copy." — Command reference（原文）
- 手順: 入力欄が空で作業中でないことを確認し、Esc を素早く2回押して、巻き戻し先を選んで Enter — [Rolling back changes](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/roll-back-changes)
- 前提: "A rewind point must exist. You can't roll back before your first prompt in a session." / "Rewind isn't available for remote-backed sessions, or while the session still has work in progress." / "Rewind works in any directory, including folders that aren't Git repositories." — 同上
- 注意: 検索結果の要約では、中国語版のページが「Git リポジトリで1回以上のコミット」を前提とすると書かれていた。英語版の原文では Git 不要。英語版を正とする（中国語版は未確認） — 検索結果の要約のみ
- `/diff`: 実験的。作業ツリーがクリーンのときはブランチの差分に切り替わる — Command reference（原文）
- VS Code に接続すると、提案されたファイル編集が VS Code の差分（side-by-side diff）として表示され、1つずつ受け入れまたは拒否できる — [Connecting Copilot CLI to VS Code（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/use-copilot-cli/connecting-vs-code.md)

### Inferences
- 通常の Git の `git diff` や `git restore` でも確認・取り消しはできる。Git を使っている部門なら、コミットしてから作業すると、巻き戻しの手段が二重になる（推測）
- 巻き戻しは取り消せないので、ハンズオンでは `/fork` の話までは不要で、「巻き戻す前に確認する」だけでよい（推測）

### Gaps
- `/diff` の画面の操作方法（`/diff` の diff mode のキー操作）は、今回は読み切れなかった
- 巻き戻しが導入された版と日付は確認できなかった（changelog では 2026-12 の版の修正記述が複数あるので、機能自体はそれ以前から存在）

## VS Code の Copilot との共通点と違い

### Takeaway
CLI は VS Code と接続でき、エディタの選択範囲を依頼の文脈にし、差分を VS Code で確認できる。AGENTS.md とスキルは共有できる。MCP の設定ファイルは、VS Code の `.vscode/mcp.json` を CLI が読まないので共有できない。

### Cited Findings
- 接続の機能: エディタの選択範囲をコンテキストにする、提案された変更を差分で確認する、診断（エラーと警告）を参照する、CLI のセッションのトランスクリプトを VS Code で見て統合ターミナルで再開する — [Connecting Copilot CLI to VS Code（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/use-copilot-cli/connecting-vs-code.md)
- 起動した作業ディレクトリが、信頼モードで開いている VS Code のワークスペースと一致すると自動で接続する。表示は "Visual Studio Code connected"。後から `/ide` で接続、切断、設定の切り替えができる — 同上
- カスタム指示の置き場所: `$HOME/.copilot/copilot-instructions.md`、`.github/copilot-instructions.md`、`AGENTS.md`、`*.instructions.md` など。複数あれば結合される。ファイル内で `@` と相対パスで別のファイルを取り込める — [Adding custom instructions（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions.md)
- スキルの管理: `/skills list`、`/skills reload`。`/add-dir` の説明は、スキルを `.github/`、`.agents/`、`.claude/` から読み込むと書く — Command reference（原文）、[Adding agent skills（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/customize-copilot/add-skills.md)
- MCP の設定: プロジェクトのルートの `.mcp.json`（共有の設定は `.github/mcp.json`）。原文: "The `.vscode/mcp.json` file for VS Code is not read by Copilot CLI. It uses the unsupported top-level key `servers`." — [Adding MCP servers（原文）](https://raw.githubusercontent.com/github/docs/main/content/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers.md)
- 「Copilot ハーネス」: 別の調査（このディレクトリの外）で、VS Code、Visual Studio、Copilot CLI が同じ Copilot ハーネスで動くという記述が、依頼者の LLM 勉強会の前提に書かれている。今回のページでは、同じ記述を原文で確認できなかった

### Inferences
- カスタム指示は AGENTS.md に書けば、VS Code と CLI の両方で読まれる（コマンドリファレンスとカスタム指示の記述からの推測。VS Code 側の読み込みは今回確認していない）
- MCP は、CLI 用に `.mcp.json` を別に書く必要がある（VS Code の `.vscode/mcp.json` を CLI は読まない）。この点は、ハンズオンの「注意点」になる

### Gaps
- VS Code のターミナル内で Copilot CLI を使う公式の手順は、今回のページに「統合ターミナルで再開」の記述以外に見つからなかった
- VS Code 側のドキュメントで、CLI との共通点（同じハーネスか）を確認していない。VS Code Docs の確認が必要（別の調査の担当）
- スキルの置き場所（`.github/skills/` など）の正確な一覧は、add-skills の原文の共通の定義文（reusable）に含まれており、今回は確認できなかった

## 公式の入門チュートリアルの構成

### Takeaway
公式の入門コース「GitHub Copilot CLI for Beginners」は、8章（00〜07）で、1つの Python のアプリを題材にし、章ごとに 実例、課題、次の章の順に進む。第1章は45分、第0章は約10分と見積もっている。

### Cited Findings
- 章: 00 Quick Start（インストールと確認）、01 First Steps（デモと3つの対話モード）、02 Context and Conversations（複数ファイルの分析）、03 Development Workflows（コードレビュー、デバッグ、テストの生成）、04 Create Specialized AI Assistants（カスタムエージェント）、05 Automate Repetitive Tasks（スキル）、06 Connect to GitHub, Databases & APIs（MCP）、07 Putting It All Together — [README](https://github.com/github/copilot-cli-for-beginners)
- 題材: "You'll work with a single Python book collection app throughout all chapters." — README
- 前提: GitHub アカウント、Copilot の利用権（Free を含む）、"Comfortable with `cd`, `ls`, running commands." — README
- 章の構成: 現実の例え、基本概念、実習、課題、次の章の予告 — README（"How This Course Works"）
- 時間: 第0章 "~10 minutes (5 min reading + 5 min hands-on)"、第1章 "~45 minutes (15 min reading + 30 min hands-on)" — 各章の README の冒頭
- 第1章の方針: "Start with Interactive mode." Plan モード（`/plan`）は、コードを書く前に詳しく計画したいときに使う — 01-setup-and-first-steps
- GitHub Blog 「GitHub for Beginners: Getting started with GitHub Copilot CLI」（2026年4月10日、Christopher Harrison）: npm でインストール、`copilot` で起動、`/login` でサインイン、プロジェクトのフォルダへのアクセスを許可（今回のセッションのみ、または今後も）の順 — [GitHub Blog](https://github.blog/ai-and-ml/github-copilot/github-copilot-cli-for-beginners-getting-started-with-github-copilot-cli/)（blog.github.com に転送される）
- 公式のクイックスタート（docs）は、インストール → ディレクトリへ移動 → `copilot` → フォルダを信頼 → `/login` → 質問、の順 — [Getting started](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-getting-started)

### Inferences
- 公式コースは、全体で数時間規模の構成（第0章と第1章だけで約55分）なので、1時間のハンズオンでは、第0章と第1章に相当する範囲（インストール、起動、対話、plan）に絞るのが現実的（第0・1章の見積もりの合計からの推測）
- コースの題材は Python のアプリ。組み込み部門の勉強会では、C 言語の題材に置き換える必要がある（推測）

### Gaps
- 第2〜7章の時間の見積もりは、今回は確認していない
- 日本語版のコースがあるかは確認できなかった

## 直近3か月（2026年9月〜12月）の変更で、基本操作に関わるもの

### Takeaway
基本操作では、巻き戻し（`/rewind`、`/undo`）の整備、Assisted Permissions（`/permissions assisted`）の頻繁な改善、`/permissions` への許可モードの集約、`/model` ピッカーの変更、Windows 対応の修正が目立つ。changelog は 2026-09-04 の 1.0.83 から 2026-12-16 の 1.0.128 までで、約40リリース。

### Cited Findings
以下は [changelog.md](https://github.com/github/copilot-cli/blob/main/changelog.md)（原文を取得して grep）による。
- 1.0.128（2026-12-16）、1.0.127（12-15）、1.0.126（12-14）: Assisted Permissions の承認の頻度を減らす改善が続く。`/model` ピッカーは、モデルを読み込み中の表示と再試行に対応
- 1.0.126（2026-12-14）: "Directories added with /add-dir stay allowed across /clear, /new, /resume, and /restart" — [Releases](https://github.com/github/copilot-cli/releases)
- 1.0.123（2026-12-08）付近: CLI のフッターが `/rewind` または `/undo` の直後に、使用中のコンテキストの量を表示する。`/rewind` の過去のターンの経過時間表示の修正、圧縮（compaction）後の再開セッションで `/rewind` が初期のターンを巻き戻せるようにする修正
- 1.0.122（2026-12-07）付近: `/resume` で、セッション ID が短くても、最初のプロンプトを送る前でも再開できる
- 1.0.121 以降: Autopilot は Assisted Permissions と組み合わせたときの動作の改善（拒否が続いても続行、拒否が多すぎると停止）、Autopilot に入ったときの警告
- 1.0.125（2026-12-11）付近: `/terminal-setup` が VS Code、Cursor、Windsurf の既存のキーバインドを維持
- Windows 関連: PowerShell のコマンドの起動が速くなった、Windows PowerShell 5.1 のコマンドをサンドボックスで復元、`copilot login` で保存したアカウントを HOME と USERPROFILE が異なっても使用、Windows のビットマップ画像の貼り付けの改善（1.0.128）
- `/permissions` が許可モードの正式なコマンドで、`/allow-all` と `/yolo` はエイリアスとして残る — Command reference（原文）
- `/model` に `auto TIER`（efficiency、balance、intelligence）と、Auto のルーティングが入った。ピッカーは Shift+Tab でグループ化を切り替える — Command reference（原文）
- AI クレジット: `/usage` が AI クレジットの消費を表示する。`/autopilot` は `--max-ai-credits N` で上限を設定できる — Command reference（原文）
- 注: CLI のバージョンは 1.0.x。この期間のリリースは、ほぼ毎日〜数日おきに出ている

### Inferences
- 版の更新が速いので、勉強会の当日に、`copilot update`（または npm、winget での更新）で最新版にそろえるよう、事前の案内が必要（推測）
- 画面の表記（選択肢の名前、ピッカーの見た目）は、資料の作成から勉強会までの間にも変わりうる

### Gaps
- 1.0.84 の期間（2026-09-04〜09-16）の変更は、今回は grep の範囲で絞って確認した。Plan モードの追加や `/rewind` の導入時期は、changelog の該当版を特定できなかった
- 6月以前に導入された機能（`/plan`、`/init`、`/resume` など）は、コマンドリファレンスの現在の記述で存在を確認した。導入時期の詳細は確認していない
- GitHub Changelog（github.blog/changelog）の記事は、今回は未確認

## 初心者が CLI から始めることについての見解（裏付けと反証）

### Takeaway
公式の入門コースは、ターミナルの基本操作ができる人を対象にして、CLI から始める道筋を用意している。一方で、検索で見つかった実務者の記事は、初心者には VS Code のほうが入りやすいとも読める。ただし、今回確認した範囲では、「約1時間の入門から発展までのハンズオンが最適」という主張を直接裏付ける、または否定する一次情報は見つからなかった。

### Cited Findings
- 裏付け: 公式コースは「No AI experience required. If you can use a terminal, you can learn this.」と書き、前提を「cd、ls、コマンドの実行に慣れていること」とする — [README](https://github.com/github/copilot-cli-for-beginners)
- 裏付け: 公式コースは、コマンドの例がコピーして実行できる（"Every copilot text block in this course can be copied and run in your terminal."）、各章に課題を置く、という「手を動かす」構成 — README
- 裏付け: CLI は VS Code と接続でき（`/ide`）、両方を併用できる — [Connecting to VS Code](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/connecting-vs-code)
- 反証または留保: 公式コースの対象は、"Software Developers who want to use AI from the command line"、"Terminal users who prefer keyboard-driven workflows over IDE integrations" — README。ターミナルに不慣れな人の入口としては書かれていない
- 反証または留保: 公式コースの第1章だけで約45分と見積もられており、全8章を1時間で終えるものではない — 01-setup-and-first-steps（`~45 minutes`）
- 留保: 公式コースは Autopilot を対象外とし、「完全な許可が必要で、プレミアムリクエストを自律的に使う」と述べる — 01-setup-and-first-steps
- 留保（二次情報、1件）: 検索結果の要約によると、第三者の比較記事「GitHub Copilot CLI vs VS Code: 2026 Workflow Comparison」（simeononsecurity.com）と、DEV Community の記事が存在する。内容は原文を読んでいないので、見解としては使わない
- GitHub Blog の入門記事は、IDE との比較をしていない（取得した範囲）— [GitHub Blog](https://blog.github.com/ai-and-ml/github-copilot/github-copilot-cli-for-beginners-getting-started-with-github-copilot-cli/)

### Inferences
- 依頼者の部門は、すでに VS Code で Copilot を使える。CLI を勉強会の中心にするなら、「ターミナルの基本操作に慣れている」ことが前提になる。Windows の PC が多い部門では、PowerShell に不慣れな人がいるかもしれないので、事前に確認するのがよい（推測）
- 公式コースの構成（実習、課題、段階的に難しくなる）は、「入門から少し発展まで」の流れの手本にできる

### Gaps
- 初心者が VS Code ではなく CLI から始めることを、GitHub が公式に推奨または否定している記述は、確認できなかった
- 「約1時間のハンズオンがよい」ことを示す、公式または実務者の一次情報は確認できなかった（コースの見積もりは、第0章と第1章で約55分という数値のみ）
- 日本の実務者（Qiita、Zenn、技術ブログなど）の見解は、今回は調べていない
