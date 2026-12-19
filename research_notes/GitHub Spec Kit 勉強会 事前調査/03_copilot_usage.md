# GitHub Spec Kit を GitHub Copilot（VS Code と Copilot CLI）で使う方法

調査日: 2026-12-19。確認した版: specify-cli 1.5.1（PyPI。2026-12-15 リリース）。リポジトリは `main` の ef49c03（2026-12-17）を shallow clone して原文を確認した（pyproject の版は 1.5.2.dev0）。
注記: 「実機確認」は、この調査で `pip install specify-cli`（1.5.1）を実行して確認した結果。Copilot にサインインしていないので、Chat ビューや Copilot CLI での実行はしていない。

## 1. `specify init` で GitHub Copilot を指定する方法と、作成されるファイル

### Takeaway
最新版（1.5.1）の指定は `specify init <名前> --integration copilot`。`--ai` は削除済み（実機で `No such option: --ai`）。Copilot 向けの既定の出力は、`.github/skills/speckit-<コマンド>/SKILL.md`（スキル）。`.github/prompts/*.prompt.md` と `.github/agents/*.agent.md` は、`--integration-options="--commands"` を付けたときだけ作成される。

### Cited Findings
- README のインストール手順は `uv tool install specify-cli` → `specify init my-project --integration copilot`。「This example uses GitHub Copilot.」 — [README.md](https://github.com/github/spec-kit/blob/main/README.md)
- 公式ドキュメントの Copilot のページ: 「The integration key is `copilot`; a CLI is not required for IDE setup.」既存プロジェクトでは `specify integration install copilot`。 — [docs/integrations/copilot.md](https://github.com/github/spec-kit/blob/main/docs/integrations/copilot.md)（公開版: https://github.github.io/spec-kit/integrations/copilot.html）
- 実機確認（1.5.1、`specify init proj1 --integration copilot --non-interactive --ignore-agent-tools`）で作成されたファイル:
  - `.github/skills/speckit-{constitution,specify,clarify,plan,tasks,checklist,analyze,implement,converge}/SKILL.md`（9個）
  - `.specify/`（`memory/constitution.md`、`templates/{spec,plan,tasks,checklist,constitution}-template.md`、`scripts/bash/*.sh`、`workflows/speckit/workflow.yml`、`init-options.json`、`integration.json`、`integrations/*.manifest.json` など）
  - `.vscode/settings.json` と `.github/prompts/`、`.github/agents/` は作成されない。`.git` も作成されない。
  - `init-options.json` は `"ai": "copilot", "ai_skills": true, "script": "sh"`。
- SKILL.md の frontmatter（実機）: `name: "speckit-specify"`、`description`、`compatibility`、`metadata`（`source: templates/commands/specify.md`、`version: 1.5.1`）。
- 公式ドキュメント: 「Skills are installed as `.github/skills/speckit-<command>/SKILL.md`. Invoke them in the agent's chat as `/speckit-specify`... These are agent skills, not terminal commands. Generated skills are both user- and model-invocable by default.」 — docs/integrations/copilot.md
- コマンドのレイアウト（旧方式）: 「`specify init my-project --integration copilot --integration-options="--commands"` ... installs `.agent.md` files under `.github/agents/`, companion `.prompt.md` files under `.github/prompts/`, and merges `.vscode/settings.json`.」`--skills` と `--commands` は排他で、「a fresh installation defaults to skills」。既存のコマンド方式の導入は、明示しない限りアップグレードでもレイアウトを維持する。 — docs/integrations/copilot.md
- 実機確認（`--integration-options="--commands"`）: `.github/agents/speckit.<cmd>.agent.md`（9個）、`.github/prompts/speckit.<cmd>.prompt.md`（9個。中身は `agent: speckit.specify` の1行の frontmatter のみ）、`.vscode/settings.json`（`chat.promptFilesRecommendations` と `chat.tools.terminal.autoApprove` で `.specify/scripts/bash/` と `.specify/scripts/powershell/` を許可）。agent.md の frontmatter に `handoffs`（plan への「Build Technical Plan」など）。
- 対話なしの `init` は、`--integration` を指定しないと Copilot が既定になる。 — [docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md)「Non-interactive sessions, such as CI or piped runs, default to GitHub Copilot unless you pass `--integration`.」
- 公式ドキュメントのコマンド一覧（スキル方式）: `/speckit-specify`、`/speckit-plan`、`/speckit-tasks`、`/speckit-implement`、`/speckit-analyze`、`/speckit-clarify`、`/speckit-checklist`、`/speckit-constitution`、`/speckit-converge`（converge は「Assess codebase against artifacts and append remaining tasks」） — docs/installation.md
- 版ごとの変更（CHANGELOG.md の日付付き）:
  - 0.8.0（2026-04-23）: 「support `--integration-options="--skills"` for skills-based scaffolding (#2324)」
  - 0.12.3（2026-07-01）: 「warn before skills default rollout (#3256)」
  - 0.12.12（2026-07-13）: 「document copilot skills mode (--skills) and markdown deprecation (#3313)」
  - 0.16.0（2026-08-05）: 「feat(copilot): default integration to skills (#3976)」
  - 1.3.0（2026-11-03）: 「add --no-model-invocation integration option (#5118)」
  - 1.4.x（#5249）: 「map reasoning effort and context size for Copilot, Codex, and Claude Code」
  — [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
- 古い CLI の注意: 「with 0.1.6, for example, `specify init --integration ...` fails with `No such option: --integration`, and `specify init --ai ...` fails with `No matching release asset found`.」 — docs/installation.md
- コマンド名の綴り: 2026年8月より前は `/speckit.specify`（ドット）、現在のスキル方式は `/speckit-specify`（ハイフン）。ドキュメントは「Dotted slash-command notation used in the references」として、`/speckit.specify` を参照用の表記と説明している。 — [docs/integrations/cli.md](https://github.com/github/spec-kit/blob/main/docs/integrations/cli.md)（Command Invocation の節）

### Inferences
- 勉強会の資料は、`--integration copilot` とスキル方式（`.github/skills/`）で書くのが最新版に合う。`--ai copilot` と `.github/prompts/` を書いた記事（下記の Microsoft Learn）は、最新版と合わない。

### Gaps
- `--ai` が削除された版は、確認していない（0.1.6 と 1.5.1 の差しか確認できていない）。shallow clone なので `git log` で調べられなかった。
- 0.16.0 で「skills を既定にした」ことを説明する公式のリリースノートの全文は読んでいない（CHANGELOG の1行のみ）。

## 2. VS Code の Chat ビューでの呼び出し方、モード、版の条件

### Takeaway
Chat ビューでスキルを `/speckit-specify` のようにスラッシュで呼び出す（公式: 「Invoke them in the agent's chat」）。Spec Kit の公式ドキュメントに、モード（Agent など）と VS Code の版の条件の記述は見つからなかった。

### Cited Findings
- 上記の通り、スキル方式は「in the agent's chat」で `/speckit-specify` と呼び出す。「Invoke each `/speckit-*` skill separately in your agent's chat and review the result before moving to the next step.」 — [docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)
- VS Code Docs のスキル: 「`disable-model-invocation`: Controls whether the agent can automatically load the skill based on relevance... Set to `true` to require manual invocation through the `/` slash command only.」「`user-invocable`: Set to `false` to hide the skill from the `/` menu」。ワークスペースのスキルは `.github/skills/` で検出される。最低限の VS Code の版の記述はない。 — [Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference)（確認日 2026-12-19）
- `.vscode/settings.json` の修正は、コマンド方式（`--commands`）のときだけ。 — docs/integrations/copilot.md
- 「IDE を完全に再起動する（ウィンドウの再読み込みでは足りない）」がトラブルシュートに書かれている。 — [docs/upgrade.md](https://github.com/github/spec-kit/blob/main/docs/upgrade.md)（Troubleshooting の節）

### Inferences
- スキルは VS Code の `/` メニューに出るはず。ただし、Chat ビューで実際に出ることは、サインインしていないので画面で確認していない。

### Gaps
- Spec Kit 側の「Agent モードで使う」という指定は、見つからなかった。VS Code の最低版の条件も、見つからなかった。
- Chat ビューの実機での動作（サインインが必要で未実施）。

## 3. GitHub Copilot CLI での利用

### Takeaway
Copilot CLI は公式に対応している。スキル方式では、Copilot CLI も VS Code も同じ `.github/skills/` のスキルを読むので、ファイルを共有できる（GitHub Docs の Copilot CLI のスキルの置き場所に `.github/skills` がある）。呼び出しは `/speckit-specify`。

### Cited Findings
- Spec Kit の Copilot のページは冒頭で「Set up GitHub Copilot in your editor, or use Copilot CLI.」と述べる。 — docs/integrations/copilot.md
- 同ページ: 「Workflow steps require Copilot CLI separately from the IDE setup. In skills mode, command steps pass `/speckit-<command>` in the prompt. In commands mode, they select `--agent speckit.<command>`」。ワークフロー実行（`specify workflow`）の自動実行では「Headless dispatch adds `--yolo` by default, allowing tools, paths, and URLs without interactive approval. Set `SPECKIT_COPILOT_ALLOW_ALL_TOOLS=0` to stop Spec Kit from adding this flag.」 — docs/integrations/copilot.md
- コマンド方式の場合: 「In this layout, Copilot CLI can select an agent through `/agents` or address it directly in a prompt.」 — docs/integrations/copilot.md
- Copilot CLI のスキルの置き場所: プロジェクト `.github/skills`、`.claude/skills`、`.agents/skills`。個人 `~/.copilot/skills`。呼び出しは「Include the skill name in your prompt, preceded by a forward slash.」 — [GitHub Docs: Adding agent skills for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)（確認日 2026-12-19）
- 対応の確認の記録: 「in a manual check with Copilot CLI 1.0.70 the model called its `skill` tool for `speckit-specify` without the flag...an explicit `/speckit-specify` still ran.」 — docs/integrations/copilot.md
- Copilot CLI の `--reasoning-effort` と `--context` のフラグを、ワークフローの手順から渡せる（1.0.106 の値）。 — docs/integrations/copilot.md
- Spec Kit 1.0.13（2026-09-29）に「detect copilot.exe on Windows instead of assuming copilot.cmd (#4758)」。 — CHANGELOG.md

### Inferences
- 「VS Code と同じファイルを共有できる」は、`.github/skills/` が両方の置き場所に含まれることからの推測。Spec Kit の公式ドキュメントに「共有できる」と書いた箇所は、見つかっていない。

### Gaps
- Copilot CLI での手動の実行は、サインインしていないので未実施。
- Copilot CLI 1.0.70 の確認は、Spec Kit の著者の記録（docs/integrations/copilot.md）。独立の確認ではない。

## 4. プロンプトファイル（`*.prompt.md`）の旧機能化との関係

### Takeaway
影響している。VS Code が Copilot ハーネスで `*.prompt.md` を読み込まなくなったことに合わせ、Spec Kit は 2026年8月（0.16.0）に Copilot の既定をスキルへ移行した。Spec Kit のドキュメントは、コマンド方式を「the supported commands layout」として残している。

### Cited Findings
- VS Code Docs: 「The Local harness is deprecated and will be removed in February 2027.」「Copilot harness sessions use agent skills for reusable workflows and do not load `*.prompt.md` files.」「Convert workspace and user prompt files to skills to use those workflows with the Copilot harness.」 — [Migrate customizations to the Copilot harness in VS Code](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)（ページの日付表示 12/15/2026）
- Spec Kit の CHANGELOG: 0.12.12（2026-07-13）「document copilot skills mode (--skills) and markdown deprecation (#3313)」→ 0.16.0（2026-08-05）「default integration to skills (#3976)」。Spec Kit の「markdown deprecation」が VS Code の旧機能化を理由にしたかどうかは、CHANGELOG の1行からは読み取れない。
- Spec Kit の Copilot のページは、スキルを既定とし、コマンド方式を「opt into the supported commands layout」と説明する。 — docs/integrations/copilot.md
- リリースのページ（v1.4.2 ほか）に、プロンプトファイルの廃止を述べる項目はない。 — [Releases](https://github.com/github/spec-kit/releases)

### Inferences
- VS Code の新しい Copilot ハーネスで `.github/prompts/*.prompt.md` は読み込まれないので、`--commands` で作成した prompt.md は、新しいハーネスでは使えないと考えられる（agent.md の扱いは未確認）。

### Gaps
- PR #3313 / #3976 の議論の本文は読んでいない（shallow clone と gh API の制限）。移行の理由の一次情報は、確認できていない。
- Copilot ハーネスが `.agent.md` を読み込むかどうかは、この調査では確認していない。

## 5. クラウドのエージェントと Issue 連携

### Takeaway
Copilot の cloud agent を直接使う Spec Kit の公式機能は、見つからなかった。Issue 連携は、同梱のオプトインの拡張 `github` のコマンド `taskstoissues` がある。

### Cited Findings
- 「This bundled, opt-in extension ... provides one command, `speckit.github.taskstoissues`, which turns a feature's `tasks.md` into dependency-ordered GitHub issues.」`specify init` では導入されない。導入は `specify extension add github`。 — [extensions/github/README.md](https://github.com/github/spec-kit/blob/main/extensions/github/README.md)
- 「The extension requires Git and a configured GitHub MCP server. ... invoke `/speckit-github-taskstoissues` in GitHub Copilot chat」 — [docs/extensions/overview.md](https://github.com/github/spec-kit/blob/main/docs/extensions/overview.md)
- docs、README、extensions で「cloud agent」「coding agent への割り当て」を調べた（grep）が、Spec Kit の機能としての記述はなかった。

### Gaps
- `taskstoissues` の実行は、GitHub の MCP サーバーとサインインが必要で、未実施。
- 作成した Issue を Copilot cloud agent に割り当てる手順を述べた公式の説明は、見つからなかった。

## 6. Copilot で Spec Kit を使う公式の説明（GitHub Docs、VS Code Docs、Microsoft Learn、GitHub Blog）

### Takeaway
Microsoft Learn にトレーニングモジュールがある（2026-10-28 更新）が、記述の一部が最新版と合わない。GitHub Docs と VS Code Docs に Spec Kit の記述は見つからなかった。

### Cited Findings
- Microsoft Learn「Implement spec-driven development using the GitHub Spec Kit」: 13ユニット、中級、「GitHub Spec Kit and GitHub Copilot in Visual Studio Code」、「brownfield scenario」。ページの更新日 2026-10-28。 — [モジュール](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/)
- 同ユニット3「Examine GitHub Spec Kit workflows and optional commands」（更新日 2026-07-03）: 「After you run `specify init --ai copilot`, the toolkit configures your workspace to recognize `/speckit.*` commands. ... GitHub Copilot accesses predefined templates from the `.github/prompts/` directory.」ディレクトリの図に `.github/agents/` と `.github/prompts/`。 — [Examine GitHub Spec Kit](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/3-examine-github-spec-kit)
  - 1.5.1 の実機確認と食い違う点: `--ai` は削除済み。既定は `.github/skills/`。コマンド名は `/speckit-specify`。
  - 同ユニットは、Git なしでは `SPECIFY_FEATURE` を設定する、と説明する。最新のドキュメントは、機能のディレクトリを `.specify/feature.json` で記録すると説明している（上記 quickstart）。
- GitHub Blog「Spec-driven development with AI: Get started with a new open source toolkit」: 検索結果の題名のみ確認。URL は https://github.blog/ai-ml/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/ 。本文と公表日は、リダイレクトのため取得しなかった。
- Microsoft Developer Blog の記事（2025年9月15日。Spec Kit の紹介）が検索結果にある。本文は未確認。
- VS Code Docs「Planning」に、Spec Kit や仕様駆動開発の記述はない。 — [Planning](https://code.visualstudio.com/docs/agents/planning)
- VS Code Docs「Agent Skills reference」に、Spec Kit の記述はない。 — 上記のページ

### Gaps
- GitHub Docs に、Spec Kit の説明があるか: 検索で見つからなかった（網羅的に調べていない）。
- GitHub Blog の公表日と本文: 未確認。

## 7. 企業の環境での導入（Windows、プロキシ、オフライン、Git、ネットワーク）

### Takeaway
Windows、オフライン、Git なしでの利用に、公式の手順がある。PyPI から導入すれば Git は不要。プロキシの記述は見つからなかった。

### Cited Findings
- 前提: 「Python 3.11+」、uv（推奨）か pipx、「PowerShell 7+ when running the PowerShell (`ps`) scripts (the default script type on Windows)」。「Git on `PATH` when installing from a `git+https://` URL or using the optional Git extension. The PyPI install does not require Git.」 — docs/installation.md
- PowerShell 5.1 は非推奨: 「PowerShell 5.1 support is deprecated. The next minor release will require PowerShell 7 or later.」（1.5.1、2026-12-15）。PowerShell 7 を入れられない場合は `--script py` を選ぶ（スクリプトは Bash、PowerShell、Python の3種類）。 — CHANGELOG.md、docs/installation.md
- オフライン: 同じ OS と Python の版の機器で `python -m build --wheel` と `pip download -d dist/` を行い、`pip install --no-index --find-links=./dist specify-cli`。「No network access is required — bundled assets are used by default: `specify init my-project --integration copilot`」。組み込みの integration と同梱の部品は、ネットワークなしで使える。外部のカタログの拡張、プリセットは、カタログと成果物にアクセスできる必要がある。 — [docs/install/air-gapped.md](https://github.com/github/spec-kit/blob/main/docs/install/air-gapped.md)
- 社内の PyPI ミラーからの導入の節がある（「install from a custom or private package index」）。 — docs/installation.md が示す docs/install/pypi.md（本文は未読）
- Git なし: 「Git initialization and feature branches are optional and are managed by the **git** extension.」「Commands resolve the feature from that state, **not** from the checked-out Git branch — no Git required.」 — docs/how-to/existing-projects.md、docs/quickstart.md
- 実機確認: `specify init` は `.git` を作成せず、GitHub への接続なしで完了した（PyPI からの導入後。ネットワークは PyPI のみ使用）。
- 認証: 社内の認証が必要なエンドポイントの設定の資料（docs/reference/authentication.md）がある。未読。
- プロキシの設定を述べた公式の記述は、見つからなかった（ドキュメントのトップページの取得結果にも記述なし）。

### Gaps
- プロキシ環境でのインストールの公式の記述: 見つからなかった。
- 組み込み機器の開発環境（Windows、PowerShell 7 なし）での実機確認: 未実施。
- Python 3.11 以上と uv が社内の PC にあるかは、社内の確認が必要。

## 8. 既知の制約と問題、モデルとトークン

### Takeaway
Copilot 固有の公式の注意書きは、スキルの自動読み込みの制御とワークフローの `--yolo` が中心。モデルの選択とトークンの消費に関する公式の記述は、見つからなかった。

### Cited Findings
- スキルは既定でモデルも自動で読み込める。`--integration-options="--no-model-invocation"` で、コアのスキルを `/` での手動実行のみにできる。「With the flag the model could still read the skill's `SKILL.md` as an ordinary file, so it is not a hard block.」 — docs/integrations/copilot.md
- 「Neither source says whether a skill with this flag keeps its description out of the model's context.」 — docs/integrations/copilot.md
- Copilot CLI の GitHub Docs は `disable-model-invocation` フィールドを挙げていない（Spec Kit の記述）。今回取得した GitHub Docs のページの対応フィールドは `name`、`description`、`license`、`allowed-tools`。 — add-skills のページ
- プリセットが上書きしたスキルが、`specify integration use` などで既定に戻る場合がある。 — docs/integrations/copilot.md
- 同一ディレクトリを共有するほかの integration との同時インストールは、Copilot は「not declared multi-install safe」。 — docs/integrations/copilot.md
- リポジトリの open issue で Copilot の不具合を述べた項目は、一覧の1ページ目からは確認できなかった（#5790: agent-context の更新で利用者の内容が上書きされる可能性。Copilot に限らない。内容は未確認）。 — [Issues](https://github.com/github/spec-kit/issues)
- モデルの選択、トークンの消費、コストを述べた Spec Kit の公式の記述: docs と README の grep で見つからなかった。
- 作成されるスキルのサイズ（実機）: 1つの SKILL.md に、拡張のフックの確認などの長い手順が含まれる（specify だけで数十行。全文は未確認）。

### Gaps
- Copilot に関する open / closed の issue の網羅的な調査（gh API が使えず、Web の一覧の1ページ目のみ）。
- モデルとトークンの公式の記述: なし（確認できなかった）。

## 9. VS Code と Copilot の標準機能との重なり

### Takeaway
VS Code に Plan エージェント（`/plan`）がある。公式ドキュメントは Spec Kit との関係を述べていない。

### Cited Findings
- 「For a dedicated planning workflow, use the **Plan** agent (`/plan`).」「the agent researches your project and proposes a plan for your review before any code changes.」計画は開いて編集、インラインコメントができ、実装、承認のみ、Autopilot での実装、却下を選べる。 — [Planning](https://code.visualstudio.com/docs/agents/planning)（確認日 2026-12-19）
- 同ページに Spec Kit と仕様駆動開発の記述はない。
- Spec Kit 側の位置づけ: README は仕様駆動開発（SDD）のプロセスを提供し、constitution → specify → plan → tasks → implement と進める。`/speckit-plan` は、仕様から技術計画（`plan.md`）をファイルとして作成する。 — [docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)

### Inferences
- VS Code の `/plan` は「実装前に計画を見直す」機能で、Spec Kit は「仕様、計画、タスクをファイルに残し、リポジトリで管理する」プロセス。違いは、成果物がファイルとして残るか、プロセスの段階が定義されているかにあると考えられる。ただし、公式がこの比較を述べた記述は見つかっていない。

### Gaps
- GitHub Docs や VS Code Docs が Spec Kit と Plan エージェントの関係を述べた箇所: 見つからなかった。
- Plan エージェントが計画をファイルとして保存するか: 未確認。
