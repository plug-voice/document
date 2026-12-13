# 七ファイルの前提は条件付きでしか成り立たない

調査日は 2026-12-13。依頼者の前提「7ファイルは役割が異なる Copilot のカスタマイズファイルである」は、**半分だけ裏付けられる**。「いつ読み込まれるか」の軸では役割が分かれる。ただし、次の4点で一次情報と食い違う。(1) `*.prompt.md` は VS Code 公式が **"Prompt files are legacy and Local-only. Use agent skills for new work."** と書く旧機能で、読み込む Local ハーネスは **2027年2月に削除**される。(2) `AGENTS.md` と `REVIEW.md` は Copilot 専用ではなく、他ツールと共通のファイルである。`REVIEW.md` を読むのは確認できた範囲では **GitHub.com の Copilot code review だけ**である。(3) 読む面（サーフェス）はファイルごとに異なり、公式も「優先順位は全体で共通ではない」と書く。(4) 7ファイルでは網羅にならない。hooks、MCP 設定、プラグイン、`copilot-setup-steps.yml`、CLI 設定が公式の一覧に載る。章構成を決めるうえでは、「7ファイルを対等に並べる構成」を避け、読み込みの軸（常時、パターン一致、手動、必要時、役割の選択、レビュー専用）で整理し、`*.prompt.md` を「旧機能」として別扱いにする案が、一次情報と整合する。なお、各サーフェスの対応表と、AGENTS.md の有効性を示す研究には、原文で未確認の項目が残る（5章）。

## 7ファイルの現在地は、読み込みの軸でなら整理できる

各ファイルのパス、役割、読み込み、読むサーフェスを表にまとめる。出典の GitHub Docs には更新日の記載がない（「日付の記載なし」）。VS Code Docs は取得時に 12/9/2026 の表示があった。

| ファイル | パス | 役割と読み込み | 読むサーフェス（公式の対応表） |
| --- | --- | --- | --- |
| `copilot-instructions.md` | `.github/copilot-instructions.md`（個人用は CLI の `~/.copilot/copilot-instructions.md`） | リポジトリ全体の指示。リクエストに自動で付く。コードレビューは設定のトグルで止められる | GitHub.com の Chat・cloud agent・code review、VS Code の Chat・cloud agent・code review、CLI ほか。Eclipse の code review は非対応 |
| `*.instructions.md` | `.github/instructions/**/*.instructions.md`（CLI の個人用は `~/.copilot/instructions/**`） | パス固有の指示。`applyTo` に一致するファイルを扱うときだけ付く。GitHub Docs の frontmatter は `applyTo` と `excludeAgent`、VS Code Docs はさらに `name` と `description` | GitHub.com は cloud agent と code review のみ（Chat は対象外）。VS Code は Chat と cloud agent。VS Code の code review は表上 repository-wide のみ。CLI は対応 |
| `AGENTS.md` | リポジトリ内の任意の場所（入れ子可） | エージェント指示。常時付く。複数エージェント共通の形式 | cloud agent、GitHub.com の code review、CLI。VS Code の Chat は表上 `AGENTS.md` のみ。Visual Studio の行はなし |
| `*.prompt.md` | `.github/prompts/`、ユーザープロファイル | 定型プロンプト。`/名前` で手動実行する | VS Code の Local ハーネスのみ。GitHub の対応表で CLI と GitHub.com は ✗ |
| `*.agent.md` | `.github/agents/`、`~/.copilot/agents/`、組織は `.github` か `.github-private` の `agents/` | 役割とツール制限を持つ専門エージェント。手動で選ぶか、`description` を手がかりに委任される | VS Code、Visual Studio、GitHub.com、CLI は ✓。JetBrains・Eclipse・Xcode は preview |
| `SKILL.md` | `.github/skills/`、`.claude/skills/`、`.agents/skills/`、個人は `~/.copilot/skills/`、`~/.agents/skills/` | 特定の作業の手順と同梱ファイル。name と description を先に読み、本文は必要時に読む。`/名前` でも呼べる | VS Code、Visual Studio、GitHub.com、CLI は ✓。JetBrains は preview。Eclipse・Xcode は ✗ |
| `REVIEW.md` | 置き場所は Copilot 側に記述なし | レビュー専用の指示 | GitHub.com の Copilot code review のみ確認できた |

根拠となる原文は次のとおりである。GitHub Docs は repository custom instructions を3種類に分ける。**"Repository-wide custom instructions, which apply to all requests made in the context of a repository. These are specified in a copilot-instructions.md file in the .github directory of the repository."** **"Path-specific custom instructions, ... NAME.instructions.md files within or below the .github/instructions directory"** **"Agent instructions, which are similar to repository-wide custom instructions, but are currently not supported by all Copilot features. These are specified in files called AGENTS.md, CLAUDE.md, or GEMINI.md."** ([Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)、日付の記載なし)。対応表は ([Support for different types of custom instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support)、日付の記載なし) と ([Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)、日付の記載なし) による。

スキルの仕組みは、仕様側が **"Metadata (~100 tokens): The name and description fields are loaded at startup for all skills / Instructions (< 5000 tokens recommended): The full SKILL.md body is loaded when the skill is activated / Resources (as needed): ..."** と書く ([Specification](https://agentskills.io/specification)、日付の記載なし。HTTP の last-modified は 2026-12-12)。VS Code 側は **"This three-level loading system means you can install many skills without consuming context."** と書く ([Use Agent Skills in VS Code](https://code.visualstudio.com/docs/agent-customization/agent-skills)、12/9/2026 表示)。

カスタムエージェントは、独立したコンテキストとは限らない。GitHub Docs は **"Separate context is a benefit of running an agent as a subagent, not a requirement for using a custom agent."** と書く ([Comparing Copilot customization features](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations)、日付の記載なし)。一方、同じ GitHub Docs の cheat sheet は "Specialist persona with its own instructions, tool restrictions, and context" と書き、文書間で食い違う。「カスタムエージェントは別コンテキストで動く」と書くと言い過ぎになる。独立するのは、メインのエージェントから委任された場合である。

共通する注意点が3つある。第1に、対応表の細目は面ごとに異なる。たとえば、同じ code review でも、GitHub.com は `*.instructions.md` と `REVIEW.md` を含み、VS Code の行は repository-wide のみである。第2に、優先順位は共通でない。**"Precedence depends on the client and feature. Most surfaces and clients, including Copilot CLI, Visual Studio Code and Visual Studio, combine applicable instruction files without defining a general precedence order."** ([Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)) と公式が書く。優先順位が定義されているのは GitHub.com の Copilot Chat だけで、個人、パス固有、リポジトリ全体、エージェント指示、組織の順である。第3に、ネストした `AGENTS.md` について、GitHub Docs は **"the nearest AGENTS.md file in the directory tree will take precedence"** と書くが、VS Code（Copilot ハーネス）と CLI は適用可能なものを結合すると書く。両者は表現が食い違うので、資料では引用元を分けて書く必要がある。

## 前提を支持する証拠と反証は拮抗している

**支持する証拠。** 第一に、公式が役割を分けて説明している。GitHub Docs の code review ページには使い分けの表があり、**"Use .github/copilot-instructions.md for repository-wide rules specific to Copilot, use path-specific *.instructions.md files under .github/instructions/ for rules that apply only to certain files or directories, use AGENTS.md for standing rules you want to share across AI tools and agents, and use skills for task-specific workflows that Copilot runs on demand."** と書く ([About GitHub Copilot code review](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)、日付の記載なし。code review 向けの記述)。第二に、比較ページはカスタム指示を "tell Copilot how to behave in general"、スキルを "tell Copilot how to handle a specific kind of task"、カスタムエージェントを "define specialized roles" と分ける ([Comparing Copilot customization features](https://docs.github.com/en/copilot/concepts/customizations/comparing-customizations))。第三に、cheat sheet は6つのファイルのパス（`REVIEW.md` を除く）を挙げる。第四に、`REVIEW.md` は GitHub Changelog が **"Copilot code review now reads `REVIEW.md`, `GEMINI.md`, and `CLAUDE.md` files from your repository"** と明記している ([Copilot code review: Customization and configurability improvements](https://blog.github.com/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/)、2026-07-17)。GitHub Docs の2か所（Using GitHub Copilot code review、Support for different types of custom instructions）でも維持されている。

**反証。** 第一に、`*.prompt.md` は同列に並べられない。VS Code Docs は **"Prompt files run only in Local harness sessions in the Chat view. The Local harness is deprecated and will be removed by February 2027. Before then, convert existing prompt files to skills for use with the Copilot harness."** と書く ([Use prompt files in VS Code](https://code.visualstudio.com/docs/agent-customization/prompt-files)、12/9/2026 表示)。移行ページは **"Copilot harness sessions use agent skills for reusable workflows and do not load *.prompt.md files."** と書く ([Migrate customizations to the Copilot harness in VS Code](https://code.visualstudio.com/docs/agent-customization/migrate-customizations))。GitHub Docs の比較ページには "prompt file" の語が0件で、スキルを繰り返しのワークフローに推す。

第二に、`REVIEW.md` は Copilot 固有のファイルではない。出どころは Claude Code の Code Review で、Claude 側は **"`REVIEW.md`: instructions for reviews alone."** と定義する ([Customize Code Review](https://code.claude.com/docs/en/code-review-customize.md)、日付の記載なし)。Copilot の Docs は `REVIEW.md` を `CLAUDE.md`、`GEMINI.md` と同じ括りに入れ、レビュー専用ファイルとしての独自の説明を持たない。しかも、読み込み元ブランチが逆である。Copilot は head ブランチから読み、Claude は **"never from the pull request's own changes"** と書く（base または default ブランチ）。Claude の仕様（150,000 bytes の上限、サブディレクトリへの配置）を Copilot に当てはめてはならない。

第三に、`AGENTS.md` も Copilot 固有ではない。agents.md は **"A simple, open format for guiding coding agents"**、**"AGENTS.md is now stewarded by the Agentic AI Foundation under the Linux Foundation."** と書く ([agents.md](https://agents.md/)、日付の記載なし)。VS Code Docs も `AGENTS.md` を "a cross-agent instruction format" と書き、カスタムエージェントの定義ファイルではないと明記する。SKILL.md も同様にオープン形式である。agentskills.io は **"originally developed by Anthropic, released as an open standard"** と書く ([Agent Skills Overview](https://agentskills.io/home))。`copilot-instructions.md` などが Copilot 固有かどうかを、明示的に述べた公式の文は確認できなかった。

第四に、VS Code は「ハーネス」を軸に書き直されている。VS Code Docs は **"The selected agent harness, not the language model, determines instruction support."** と書く ([Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)、日付の記載なし)。ファイルの読まれ方は、資料の読者が選ぶハーネスで変わる。

第五に、公式文書の間に不一致がある。カスタムエージェントの起動方法は、cheat sheet が "Manual" と書くが、CLI と VS Code と cloud agent のページは `description` に基づく委任を書く。フロントマターも文書ごとに異なる。`infer` は GitHub が "Retired"、VS Code が "Deprecated" と書くが、CLI リファレンスの表は現役項目として載せる。VS Code 側は **"Editor schema support doesn't guarantee runtime support."** と注意する ([Custom agent file reference](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference)、ms.date 2026-12-09)。

判定として、前提は「読み込みの軸で役割が分かれる」としては支持され、「Copilot の7つのカスタマイズファイルが対等に並ぶ」としては支持されない。なお、公式は「選ぶべき1つ」を示さない。VS Code Docs は `copilot-instructions.md` と `AGENTS.md` を並べて **"`.github/copilot-instructions.md` or `AGENTS.md`"** と書き、どちらを選ぶかの推奨を書かない。複数ハーネスを使う場合は **"choose a shared supported format where possible and keep any separate copies consistent."** と述べるのみである ([Custom instructions reference](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference))。

## 7ファイルに足りない追加候補は実行系と配布系である

cheat sheet の「Filename and location」列は、依頼者の7ファイルより広い。`REVIEW.md` と `*.chatmode.md` は載っていないが、hooks、MCP、サブエージェントの行がある。追加を検討すべき候補は次のとおりである（取捨は依頼者の判断。公式が「チームが共有すべきファイル」を一覧で述べた記述は確認できなかった）。

| 候補 | パス | 役割と状態 | 出典 |
| --- | --- | --- | --- |
| hooks | `.github/hooks/*.json`（個人は `~/.copilot/hooks/*.json`） | エージェントの動作の決まった時点で実行する。CLI と cloud agent で ✓。VS Code は public preview。クラウドでは一部のイベントのみ動く | ([Hooks for GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/hooks)、日付の記載なし) |
| MCP 設定 | CLI は `~/.copilot/mcp-config.json`、`.mcp.json`、`.github/mcp.json`。cloud agent と code review は GitHub.com のリポジトリ設定 | 外部ツールの接続。全サーフェスで ✓ | ([Model Context Protocol (MCP)](https://docs.github.com/en/copilot/concepts/customizations/mcp)、日付の記載なし) |
| `copilot-setup-steps.yml`、`copilot-code-review.yml` | `.github/workflows/` | cloud agent の環境設定。code review は既定で前者を再利用し、後者で独立に設定できる。置き場所は後者について明示がない | ([Configure the development environment for agents on GitHub Actions](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/customize-the-agent-environment)、日付の記載なし) |
| プラグイン | `plugin.json`、`marketplace.json` | スキルなどをまとめて配布する。CLI は awesome-copilot マーケットプレースを既定で含む | ([Plugins for GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/plugins)、日付の記載なし) |
| CLI 設定 | `~/.copilot/settings.json`、`.github/copilot/settings.json` | CLI の設定。`~/.copilot/config.json` は内部状態用で、ユーザー設定は無視される | ([GitHub Copilot CLI configuration directory](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-config-dir-reference)、日付の記載なし) |
| `CLAUDE.md`、`GEMINI.md` | リポジトリのルートなど | cloud agent、code review、CLI が読む。VS Code の Copilot ハーネスの表には出ない（Claude ハーネスの行にはある） | ([Support for different types of custom instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support)) |

ファイルではない関連機能もある。個人の指示（GitHub.com の設定）と組織の指示（GitHub の画面で設定）はファイルでなく、組織の指示は Copilot Business または Enterprise が条件である。Copilot Memory は基本がクラウドサービスで、Experimental のローカル保存先として `.github/copilot-memories.jsonl` がある。コンテンツ除外もファイルでなく設定である。`.copilotignore` は公式ページに見つからなかったが、存在しないとは断定できない。旧形式として `*.chatmode.md` と `chat.modeFilesLocations` が deprecated、ツールセットは Copilot ハーネスで非対応、という記述がある。

組み込み部門の運用で、追加の優先度が高いと考えられるのは、hooks、MCP 設定、（cloud agent を使う場合の）`copilot-setup-steps.yml` である。ただし、これは調査者の解釈であり、公式の推奨ではない。VS Code 版の hooks は public preview なので、状態を明記する必要がある。

## 古くなる事実は、ハーネス移行と半年以内の変更に集中する

2026年後半の変更が、古い知識で書いた資料を誤らせる。以下を表にまとめる（出典の日付を併記）。

| 事実 | 内容 | 出典と日付 |
| --- | --- | --- |
| Local ハーネスの廃止 | **"As of this release, the Local harness is deprecated and will be removed in three months (February 2027)"** | ([VS Code 1.146 release notes](https://code.visualstudio.com/updates/v1_146)、2026-11-11)、([VS Code retires the Local harness in February 2027](https://github.blog/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027)、2026-11-16)。削除の正確な日は未公表 |
| Copilot ハーネスの既定化 | **"The Copilot harness is our latest agent harness and has been the default for new sessions since VS Code 1.143."** | ([VS Code 1.146](https://code.visualstudio.com/updates/v1_146)、2026-11-11)。1.140（2026-09-30）で追加 |
| プロンプトファイルの位置づけ | 1.129 で「すべてスキルへの移行を推奨」。現行ページでも維持 | ([VS Code 1.129 release notes](https://code.visualstudio.com/updates/v1_129)、2026-07-15)、([Customize agents for your workflow](https://code.visualstudio.com/docs/agent-customization/overview)、12/9/2026 表示) |
| 変換で失われるもの | プロンプトファイルのスキル変換は `agent`・`model`・`tools` の指定を保たず、`disable-model-invocation: true` を付ける | ([Migrate customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)) |
| code review の読み込み元 | 指示とスキルは head ブランチから読む。以前は base ブランチ | ([Changelog](https://blog.github.com/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/)、2026-07-17) |
| `REVIEW.md`、`GEMINI.md`、`CLAUDE.md` の読み込み | code review が対応 | 同上（2026-07-17） |
| 4,000 文字の上限 | **"Previously, Copilot code review would stop reading `copilot-instructions.md` and `*.instructions.md` files located under the `.github` directory once the file reached 4000 characters in size. That limit has now been removed"** | ([Copilot code review: New configurations and controls](https://blog.github.com/changelog/2026-06-12-copilot-code-review-new-configurations-and-controls/)、2026-06-12)。現行の目安は1ファイル約1,000行 |
| `excludeAgent` の値 | 現行ドキュメントは `"code-review"` と `"cloud-agent"`。2025-11-12 の Changelog は `"coding-agent"` | ([Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions))、([Copilot code review and coding agent now support agent-specific instructions](https://github.blog/changelog/2025-11-12-copilot-code-review-and-coding-agent-now-support-agent-specific-instructions/)、2025-11-12) |
| chat modes の改称 | VS Code 1.106 で custom agents に改称。`.chatmode.md` は現行リファレンスで「`.agent.md` に改名せよ」 | ([Visual Studio Code October 2025 (version 1.106)](https://code.visualstudio.com/updates/v1_106)、2025-11-12) |
| 組織の指示 | 2026-04-02 に GA。GitHub.com の Chat、code review、cloud agent で有効。ローカルのクライアントでは非対応 | ([Copilot organization custom instructions are generally available](https://github.blog/changelog/2026-04-02-copilot-organization-custom-instructions-are-generally-available/)、2026-04-02) |
| CLI の指示まわり | 1.0.100（2026-10-19）で `.github/instructions` のパス固有指示を自動適用。1.0.115（2026-11-23）で `.claude/CLAUDE.md` を読む。1.0.86（2026-09-17）でサブエージェントが `include-custom-instructions: true` で指示を読める | ([Copilot CLI changelog](https://github.com/github/copilot-cli/blob/main/changelog.md)) |
| 配布と管理 | プラグインの既定とエンタープライズ管理が GA（2026-10-28）。チームのカスタマイズが GA（2026-11-18） | ([Changelog](https://github.blog/changelog/2026-10-28-repository-plugin-defaults-and-enterprise-plugin-controls-generally-available/))、([Changelog](https://github.blog/changelog/2026-11-18-customize-github-copilot-for-your-team/)) |

3か月以内（2026-09-13 以降）で、指示ファイルの仕様（パスと frontmatter のキー）自体に新規キーが追加された記述は、GitHub Docs と VS Code 1.145〜1.149 のノートの検索範囲では見つからなかった。変化の中心は、ハーネスの移行と CLI の更新である。また、2026-06-12 の変更は調査日のちょうど半年前で、鮮度の境界に当たる。資料に書く際は、現行ドキュメントでの再確認が要る。

用語にも注意が要る。現行ドキュメントは "Copilot cloud agent"（略称 "Copilot in the cloud"）を使う。"coding agent" からの改称日と、改称を述べた一次情報は未確認である。VS Code Docs の URL も `/docs/copilot/customization/...` から `/docs/agent-customization/...` と `/docs/agents/...` へ移った（旧 URL も現在開ける）。

## 使い分けの公式指針は明確だが、実証は割れている

**公式の指針。** VS Code Docs は、機構ごとの使いどころを表にしている。**"Keep shared project conventions in instructions, task-specific steps in skills, and role-specific guidance in custom agents. Avoid repeating the same rules across them, which makes updates harder and can introduce contradictions."** ([Understand agent customization](https://code.visualstudio.com/docs/agents/concepts/customization)、12/9/2026 表示)。GitHub Docs は **"Start with the smallest customization that solves your problem."** と書き、カスタムエージェントは **"Use a custom agent when you need a reusable role with a particular approach and toolset. If you only need task-specific instructions and resources, a skill can be a simpler choice."** と書く ([Custom agents](https://docs.github.com/en/copilot/concepts/customizations/custom-agents)、日付の記載なし)。CLI のページは **"We recommend using custom instructions for simple instructions relevant to almost every task (for example information about your repository's coding standards), and skills for more detailed instructions that Copilot should only access when relevant."** と書く ([Adding agent skills for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills))。cheat sheet の Best for は、カスタム指示を「広く適用される基準」、プロンプトファイルを「毎回入力を変えて1回実行する単一のタスク」、スキルを「同梱ファイルを必要時に読む複数ステップのワークフロー」、カスタムエージェントを「専門の能力や厳密な引き継ぎが要る工程」とする。指示への注意として、VS Code は **"Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls."** と書き、GitHub も **"Copilot may not always follow your custom instructions in exactly the same way every time"** と書く。ツール制限も **"A 'do not edit' instruction alone is not a permission boundary."** である（[Custom agents in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-agents)）。

スキルとエージェントの判断基準は、「再利用可能な役割とツール制限があるか」程度の記述にとどまる。数値基準や判定フローは確認できず、公式が「選び方が明確」と言える状態にはない。「プロンプトファイルかスキルか」は VS Code 側に答え（新規はスキル）があるが、GitHub 側に同等の文はない。

**実証。** 研究結果は割れており、指示ファイルを「入れれば良い」という根拠にならない。

| 研究 | 結果 | 注意 |
| --- | --- | --- |
| Gloaguen ら、arXiv:2602.11988（v1 2026-02-12、v3 2026-09-29） | コンテキストファイルは成功率を概ね改善せず、推論コストを平均20%超増やす。LLM 生成ファイルの解決率は SWE-bench で 0.5%、CTXbench で 2% 低下（有意でない）。開発者作成ファイルは約2.4%上昇（有意でない）。非標準の規約の指定には有用 | abstract は要約取得で逐語を確認していない。v1 は「下げる傾向」、ICLR 版は「改善なし」と文言が異なるとの検索スニペットがあり、v3 の数値を使う。調査対象は `AGENTS.md` 等で、`copilot-instructions.md` の直接評価ではない |
| Lulla ら、arXiv:2601.20404（v2 2026-03-30） | `AGENTS.md` ありで実行時間の中央値が約28.64%、出力トークンが約16.58%減。完了の挙動は同程度 | 10リポジトリ・124件の PR。要約取得。統計的有意性は未確認 |
| Li ら SkillsBench、arXiv:2602.12670（v4 2026-06-14） | 平均合格率は33.9%から50.5%（+16.6 ポイント）。3モジュール以下の絞ったスキルは網羅的なものより高成績 | 要約取得。自己生成スキルの効果が乏しいという記述は検索スニペット（二次情報）のみで、v4 では未確認。指示ファイルの根拠ではない |

([arXiv:2602.11988](https://arxiv.org/abs/2602.11988))、([arXiv:2601.20404](https://arxiv.org/abs/2601.20404))、([arXiv:2602.12670](https://arxiv.org/abs/2602.12670))。2つの研究は指標と対象が異なり、直接の矛盾とは言えない。共通点は、具体的な指示（非標準の規約、コマンド）に価値があり、リポジトリ概要は役に立たないという読みである。これは調査者の解釈である。GitHub Blog は2,500超のリポジトリの `AGENTS.md` 分析で **"Most agent files fail because they’re too vague."** と書き、コマンド、例、境界の記述を勧める ([How to write a great agents.md](https://blog.github.com/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/)、公開 2025-11-19、更新 2025-11-25)。公表から1年を超えるので、鮮度の確認が要る。

## 原文で確認してから書くべき未確認事項が多い

調査メモが「確認できず」または検索要約・WebFetch の要約に基づくとした項目は、事実として書いてはならない。

| 区分 | 項目 |
| --- | --- |
| `REVIEW.md` | Copilot 側の置き場所、サブディレクトリ対応、サイズ上限、書式。VS Code の code review、CLI の `/review`、cloud agent、Claude coding agent が読むか（読むという記述は未発見で、読まないと明記した文も未発見）。Claude 側の導入時期 |
| `*.instructions.md` | `description` による適用が Copilot ハーネス・CLI・cloud agent でも同様か。`~/.copilot/instructions/` の frontmatter 仕様。Visual Studio・JetBrains での `name`・`description` の扱い |
| `AGENTS.md` | cloud agent と code review で複数ファイルの順序・競合時の挙動。nested の「最も近いものが優先」と「結合」の食い違いの解消。VS Code の GEMINI.md の扱い。`~/.claude/skills` を Copilot の個人スキルとして読むか |
| プロンプトファイル | GitHub Docs に「legacy」と書いたページ（未発見）。GitHub Docs の2ページ間で対応 IDE とプレビュー表記が食い違う（解説ページは Xcode を含み、customization library は含まない）。Visual Studio・JetBrains・Xcode での詳細仕様 |
| カスタムエージェント | 組織・エンタープライズ共有が GA になったかどうか（GitHub Docs は public preview の注記）。CLI が `~/.claude/agents` を読むか。VS Code の `.chatmode.md` を現在も読むか。Visual Studio・JetBrains での選択方法 |
| スキル | CLI が `user-invocable`・`disable-model-invocation` を解釈するか。cloud agent 用スキルページの frontmatter 詳細。組織・エンタープライズ単位の配布 |
| 組織の指示 | VS Code で実際に効くか。GitHub Docs は "not supported in local client sessions"、VS Code Docs は Local ハーネスに提供元の設定（`github.copilot.chat.organizationInstructions.enabled`）があると書き、整合しない。GitHub 側の引用の一部は WebFetch 要約 |
| code review | 2026-12-09 の重大度フィルターの本文（Changelog 未取得）。code review でのカスタムエージェント、hooks の可否。外部標準へのリンクが未対応という記述の原文（要約経由）。`/security/security-checklist.md` を参照する公式例との関係 |
| 日付と名称 | cloud agent への改称日。`.chatmode.md` 改称の VS Code Docs 上の確認。hooks、プラグインの導入日。Local ハーネス削除の正確な日。VS Code 1.143〜1.150 のノート本文の確認（調査範囲は限定的） |
| 検索要約のみ | 2025-07-23 の cloud agent の `.instructions.md` 対応と 2025-03-06 の個人指示 GA（題名のみ）、Linux Foundation の発表（本文未読）、VS Code 1.129 の一部（note 06 では検索要約、note 02 では原文引用。原文引用を持つ note 02 のほうが根拠は強い） |
| 研究 | 3論文とも abstract を逐語で取得できていない。引用前に原文確認が必要 |
| その他 | `.copilotignore`（公式の記述なし。存在しないとは断定できない）、コンテンツ除外の対応表の ○×（描画で記号が欠落）、Copilot Spaces の原文 |

調査者間で食い違った点は次のとおりである。`excludeAgent` について、note 05 は「現行ページの検索で出現せず」とし、note 01 と note 04 は現行ページから原文を引用している。原文引用のある後者が強い。chat modes の改称日は、note 05 が「確認できず」、note 03 が VS Code 1.106（2025-11-12）の原文を引用しており、後者が強い。Copilot ハーネスの既定化は、note 03 が 1.140（2026-09-30）の "might already be the default"、note 01 が 1.143 以降と書く。1.146 のノートが "default for new sessions since VS Code 1.143" と書くため、既定化は 1.143、導入は 1.140 と読むのが整合する。

## 結論

この調査で変わるのは、資料の「軸」である。7つのファイルは、ファイルの種類としてではなく、「いつ、誰が、どの面で読むか」の軸で並べたほうが、一次情報と整合する。読み込みの軸は、公式の VS Code Docs の表（常時、パターン一致、必要時、役割の選択、イベント）とも一致する。構成への示唆（調査者の解釈）は4つある。(1) `*.prompt.md` は旧機能として、スキルへの移行（変換で `agent`・`model`・`tools` の指定が失われる）とともに説明する。(2) `AGENTS.md` と `REVIEW.md` は他ツール共通のファイルとして書き、`REVIEW.md` は「GitHub.com の PR レビューで効く」と限定する。(3) VS Code と CLI の読者向けに、サーフェス別の対応表を入口に置く。(4) 追加候補（hooks、MCP、プラグインなど）を章に入れるか、依頼者の判断が要る。

もう1つの含意は、有効性の根拠が弱いことである。公式は使い分けを示すが、「このファイルを入れれば成果が上がる」とは、実証が割れているために書けない。書くなら、標準的でない規約やコマンドなど具体的な内容に絞る、という限定付きの助言にとどまる。一方で、読み込みの仕組みやハーネスの差は半年以内に動いており、資料は公開直前に一次情報で再確認する必要がある。
