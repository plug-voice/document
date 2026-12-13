# カスタマイズ機構の使い分け指針・読み込みの仕組み・有効性の根拠（調査日 2026-12-13）

注意（取得方法）: WebFetch は小型モデルによる要約付きの取得で、原文の完全な転記ではない。引用符内の文言は取得結果に引用として現れたもののみ。論文の abstract は全文の逐語取得ができなかったため、数値は本文取得結果から記録し、abstract 全文は「確認できず（逐語）」とする。下の「Gaps」を参照。

## 1. 公式の使い分け指針（VS Code Docs と GitHub Docs の比較表）

### Takeaway
VS Code Docs と GitHub Docs の双方に、機構ごとの「いつ使うか」の表がある。ただし軸が異なる（VS Code は「やりたいこと」起点、GitHub Docs は「どう起動するか／Best for」起点）。プロンプトファイルは VS Code Docs で legacy と明記され、新規は skills を使うとされている。

### Cited Findings
- VS Code Docs「Choose how to customize」の表（取得結果の逐語。日付は页面下部に「12/9/2026」の表示があるが、最終更新日と明記されてはいない）— [VS Code Docs: Customization overview](https://code.visualstudio.com/docs/copilot/customization/overview)
  - "Stop repeating project commands and conventions" → Create or refine project instructions → "Loaded automatically for matching files or every request."
  - "Reuse a multi-step process specific to your team" → Create or adapt an agent skill → "Loaded when relevant or invoked explicitly as a slash command."
  - "Give a recurring role focused guidance and tools" → Create a custom agent → "Selected as the active agent or delegated to as a subagent."
  - "Connect an external service" → Use a Copilot connector or add an MCP server → "Exposes external tools that the agent calls when needed."
  - "Run an action at specific events of the agent's workflow" → Configure a hook → "Runs deterministically at configured lifecycle events."
  - "Adopt an existing workflow or packaged setup" → Browse customization marketplaces → "Bundles skills, agents, hooks, or MCP servers for reuse."
  - "Migrate Local harness files or legacy prompt files" → Migrate existing customizations → "Prompt files are legacy and Local-only. Use agent skills for new work."
- 同ページの読み込み方式の整理（要約取得）: Always on（プロジェクト指示は全リクエストで読み込み）、File pattern（一致するファイルのみ）、On demand（skills は関連するとき、または明示的に呼び出したとき）、Agent-selected（カスタムエージェントは有効なエージェントまたはサブエージェント）、Tool-based（MCP・コネクタ）、Event-driven（フック）— 同上。検証の節に "Invoke an on-demand customization explicitly when supported." とある。
- GitHub Docs「Customization cheat sheet」（日付の記載なし）の Usage comparison 表（Invoked / Best for、逐語）— [GitHub Docs: Customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)（最終 URL は取得時の指定 URL。リダイレクトの有無は未確認）
  - Custom instructions: Invoked "Automatic" / Best for "Standards, guidelines, or expectations that apply broadly across a context"
  - Prompt files: "Manual: reference directly in chat or use the prompt file picker" / "Focused single tasks you run once with different inputs each time"
  - Custom agents: "Manual: select from the agent dropdown in your IDE, on GitHub, or in Copilot CLI" / "Projects or processes with distinct stages that need specialized capabilities or strict handoffs"
  - Subagents: "Automatic, or reference a subagent directly in your prompt" / "Complex subtasks that should run in isolation from the main agent"
  - Agent skills: "Automatic: chosen by Copilot when relevant to your prompt" / "Multi-step workflows with bundled assets that should be loaded as needed"
  - Hooks: "Automatic: at configured lifecycle events" / "Tasks that need to run at a specific point in the agent lifecycle, with guaranteed execution"
  - MCP: "Automatic, or ask for a specific tool by name" / "Tasks that require access to external tools or real-time data"
  - Copilot connectors: "Automatic when relevant, or ask for a connected service" / "Tasks that combine repository context with external project information"
- 同 cheat sheet のファイル場所（逐語）: `.github/copilot-instructions.md`（リポジトリ全体）、`.github/instructions/*.instructions.md`（パス指定）、`AGENTS.md`（"third-party agents"）、`.github/prompts/*.prompt.md`、`.github/agents/AGENT-NAME.md`、skills は `.github/skills/<skill-name>/SKILL.md`・`.claude/skills/<skill-name>/SKILL.md`・`.agents/skills/<skill-name>/SKILL.md`、個人用 `~/.copilot/skills/<skill-name>/SKILL.md`・`~/.agents/skills/...`、フックは `.github/hooks/*.json`、MCP は `mcp.json`。
- GitHub Docs「response customization」概念ページ（日付の記載なし、要約取得）: "Prompt files provide another way to give Copilot task-specific instructions and context." "Unlike custom instructions, you choose when to use them in a chat." 指示は "should be broadly applicable to most requests"（全チャットメッセージに送られるため）で、狭い用途にはパス指定指示を使い "overloading your repository-wide instructions" を避ける、とある。このページはフック・MCP には言及しない — [GitHub Docs: Response customization](https://docs.github.com/en/copilot/concepts/prompting/response-customization)

### Inferences（私見）
- 両ドキュメントの差: VS Code は「プロンプトファイルは legacy」と明記するが、GitHub Docs の cheat sheet では prompt files が通常の機構として表に残っている（取得時点）。Copilot CLI・クラウド側でのプロンプトファイルの扱いは確認できず。
- 使い分けの軸は「いつ読み込まれるか（常時／パターン／関連時／手動／イベント）」で整理でき、資料の説明軸として公式表と整合する。

### Gaps
- GitHub Blog に、指示・プロンプトファイル・エージェント・skills・フック・MCP を横断比較した記事は今回確認できず（検索・取得していない）。
- 両ページの正確な最終更新日は確認できず。

## 2. 読み込みの仕組み（常時／パターン／オンデマンド／手動／別コンテキスト）

### Takeaway
指示は常時またはパターン一致で読み込まれ、skills は name と description だけを先に読み、本文は必要時に読む（段階的開示）。常時読み込みの指示は全リクエストに付くため、公式も「簡潔に」「広く適用できるものだけ」と述べる。トークン数やコンテキスト上限の具体数値は公式ページに記載なし。

### Cited Findings
- VS Code Docs（カスタム指示）: "The harness determines which instruction files it reads." "The harness includes guidance from its project instruction files." Copilot と Local は `.github/copilot-instructions.md` または `AGENTS.md`、Codex は `AGENTS.md`。"An `.instructions.md` file uses `applyTo`, or a Claude rules file uses `paths`, to match files the agent works with." — [VS Code Docs: Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)（日付の記載なし）
- 同ページ: "Keep rules concise." / 簡潔な1文ずつ、非自明な制約のみ説明、"unnecessary context" を避け専門的な指針はプロジェクト全体ファイルから外す。"Start with one convention the agent repeatedly misses." "Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls." トークン数・コンテキスト上限への言及はなし。
- VS Code Docs（Agent Skills）: "Skills load content progressively to keep your context efficient." まず name と description を読み、必要時に全文。"While both Agent Skills and custom instructions help customize Copilot's behavior, they serve different purposes."（skills はタスク固有でオンデマンド、指示は通常常時またはグロブで適用）。`/` で skills を手動呼び出し可、説明が一致すれば自動ロードもされる — [VS Code Docs: Agent Skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills)（日付の記載なし。引用は取得結果の要約を含む）
- agentskills.io（日付の記載なし）: "Agents load skills through **progressive disclosure**, in three stages:" 1. "Discovery: At startup, agents load only the name and description of each available skill" 2. "Activation: When a task matches a skill's description, the agent reads the full `SKILL.md` instructions into context." 3. "Execution: The agent follows the instructions, optionally executing bundled code or loading referenced files as needed." "Full instructions load only when a task calls for them, so agents can keep many skills on hand with only a small context footprint." — [Agent Skills Overview](https://agentskills.io/home)
- cheat sheet: Subagents は "Complex subtasks that should run in isolation from the main agent"（別コンテキストの実行）— 前節の cheat sheet URL
- Copilot CLI（GitHub Docs）: パス指定指示は "included only when their `applyTo` value matches a file that Copilot CLI is working with." 複数の該当ファイルは結合され、同一内容は重複排除、優先順位は定義されないので衝突する指示は避ける。読む対象は `.github/copilot-instructions.md`、`.github/instructions/**/*.instructions.md`、`AGENTS.md`、`CLAUDE.md`（`.claude/CLAUDE.md` も）、`GEMINI.md`、`$HOME/.copilot/copilot-instructions.md` ほか。"Changes you make to custom instructions files are not immediately available for use in active CLI sessions." — [GitHub Docs: Add custom instructions (Copilot CLI)](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)（日付の記載なし）

### Inferences（私見）
- 「常時」の指示が全リクエストのコンテキストを使う、というコスト構造は、GitHub Docs の "sent with every chat message" と、後述 Gloaguen らの「推論コスト20%超増」から間接的に裏付けられる。ただし公式が常時指示のトークン量を数値で示した記述は確認できなかった。

### Gaps
- 常時読み込み指示のトークンコスト・推奨文字数を述べる公式記述（VS Code Docs 側）は確認できず。GitHub Docs の別ページ（ベストプラクティス）に長さの推奨があるかは未確認。
- Copilot CLI における skills・カスタムエージェント・フックの読み込み方式の公式記述は未確認。

## 3. 内容とサイズのベストプラクティス（AGENTS.md の分析ほか）

### Takeaway
GitHub は 2,500 超のリポジトリの AGENTS.md の分析から、具体的なコマンド・例・境界を書くことを勧める。重複回避の明示的な助言は確認できなかったが、CLI は同一内容の指示を重複排除すると述べる。

### Cited Findings
- GitHub Blog "How to write a great agents.md: Lessons from over 2,500 repositories"、公開 2025-11-19、更新 2025-11-25（6か月より古い）— [GitHub Blog](https://blog.github.com/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/)（github.blog から 301 でリダイレクト）
  - "Most agent files fail because they’re too vague." / "The successful agents aren't just vague helpers; they are specialists."
  - 推奨: "Put relevant executable commands in an early section." 例を長い説明より優先。"Tell AI what it should never touch"。"“Never commit secrets” was the most common helpful constraint."
  - 六つの領域: "Commands, testing, project structure, code style, git workflow, and boundaries."
- agents.md: 大規模モノレポでは各サブプロジェクトに AGENTS.md を置き、エージェントは最も近いファイルを読む。生きたドキュメントとして更新する — [AGENTS.md](https://agents.md)（日付の記載なし。要約取得）
- VS Code Docs: "Keep shared requirements consistent across personal, repository, and organization guidance." 重複そのものへの記述はなし — 前節の VS Code Docs カスタム指示ページ

### Inferences（私見）
- 2025-11 の記事は6か月より古い。新しい後続分析（2026年）は今回確認できず。内容は後述の Gloaguen らの「概要は役に立たない」と部分的に矛盾する可能性がある（GitHub 記事は概要でなくコマンド・境界を推奨しているので、矛盾とは断定できない）。

### Gaps
- GitHub Blog の AGENTS.md 分析の後続記事、copilot-instructions.md と AGENTS.md の重複を避ける公式助言、推奨文字数は確認できず。
- 「指示 vs skills vs エージェント」に何を書くかの公式の分担記述は、前述の cheat sheet「Best for」以外には確認できず。

## 4. 有効性の実証（根拠と反証）

### Takeaway
2026年の研究は割れている。Gloaguen らは、コンテキストファイルは成功率を概ね改善せずコストを20%超増やすとする。Lulla らは AGENTS.md ありで実行時間と出力トークンが減ったとする。SkillsBench は、人が作成した skills は成功率を上げ、自己生成 skills は効果が乏しいとする。

### Cited Findings
- Gloaguen, Mündler-Sasahara, Müller, Raychev, Vechev, "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?", arXiv:2602.11988（v1 2026-02-12、v2 2026-06-23、v3 2026-09-29。ICLR 2026 にも掲載）— [arXiv abs](https://arxiv.org/abs/2602.11988)、本文 [arXiv HTML v3](https://arxiv.org/html/2602.11988v3)
  - abstract（要約取得）: コンテキストファイルは "does not generally improve task success rates, while _increasing inference cost_ by over 20% on average"、"context files are useful for specifying non-standard coding practices"。指示はよく守られるが、リポジトリ概要は役に立たない。
  - 設定: SWE-bench Lite（300 タスク）と CTXbench（12 リポジトリの 138 インスタンス）。Claude Code（Sonnet-4.5）、Codex（GPT-5.2、GPT-5.1 mini）、Qwen Code（Qwen3-30b-coder）。
  - LLM 生成ファイル: 解決率は SWE-bench で 0.5%、CTXbench で 2% 低下（いずれも有意でない、p=87%、37%）。コストは約 20%（SWE-bench）、23%（CTXbench）増、ステップは 2.45、3.92 増。
  - 開発者作成ファイル: 解決率は平均約 2.4% 上昇（p=21%、有意でない）。ステップ約 3.34 増、コストは最大 19% 増。
  - ドキュメントをすべて除去すると、LLM 生成ファイルは平均 2.7% 改善し、開発者作成より優れる。
  - 版の注意: 検索スニペットでは v1 の abstract は「成功率を下げる傾向」、ICLR 版は「改善なし」と文言が異なるとされた。v3 の数値を使うこと。
- Lulla, Mohsenimofidi, Galster, Zhang, Baltes, Treude, "On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents", arXiv:2601.20404（v1 2026-01-28、v2 2026-03-30）— [arXiv abs](https://arxiv.org/abs/2601.20404)
  - 要約取得: Codex と Claude Code で 10 リポジトリの 124 件の PR を、AGENTS.md あり・なしで実行。実行時間の中央値は約 28.64% 減、出力トークンは約 16.58% 減、タスク完了の挙動は同程度。
- Li ら, "SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks", arXiv:2602.12670（v1 2026-02-13、v4 2026-06-14）— [arXiv abs](https://arxiv.org/abs/2602.12670)
  - 要約取得（v4）: 87 タスク・8 ドメイン、18 のモデル・ハーネス構成。平均合格率は 33.9% から 50.5%（+16.6 ポイント）。構成別の改善は +4.1 〜 +25.7 ポイント。3 モジュール以下の絞った skills は網羅的なものより高成績。小型モデル＋skills が大型モデル単体に並ぶ場合がある。
  - 検索スニペット（二次情報、v1/v2 時点とみられる）には、自己生成 skills は「効果がごくわずか、または負」とあるが、v4 の abstract では未確認。
  - NeurIPS 2026 の掲載ページが検索結果に出た（タスク数の記載が arXiv と異なる）。採択区分は未確認。

### Inferences（私見）
- 証拠は「何を書くか」に依存する。標準的でない規約・コマンドなど具体的な指示は有効、リポジトリ概要は無益というのが両面の共通項に見える。Lulla らと Gloaguen らは指標（時間・トークン対成功率・コスト）と対象が異なるため、直接の矛盾とは言えない。
- SkillsBench は skills の効果の根拠だが、指示ファイル（AGENTS.md）の根拠ではない。混同しないこと。

### Gaps
- 3 論文とも abstract の逐語引用は取得できなかった（要約のみ）。資料に引用する前に原文で確認が必要。
- Lulla らの詳細（リポジトリ数以外の設定、統計的有意性）は未確認。
- copilot-instructions.md を直接評価した 2026 年の研究は確認できず。
- SkillsBench の自己生成 skills の数値は v4 本文で未確認。

## 5. クロスツール標準

### Takeaway
AGENTS.md と Agent Skills はいずれも複数ツールが読むオープンな形式として公式に説明される。`copilot-instructions.md`、`*.instructions.md`、`*.prompt.md`、`*.agent.md` が Copilot 固有かどうかは、明示的な公式記述を確認できなかった。

### Cited Findings
- AGENTS.md: "a simple, open format for guiding coding agents"、"is now stewarded by the Agentic AI Foundation under the Linux Foundation." 対応ツールの一覧に Codex、Jules、Aider、goose、opencode、Zed、Warp、VS Code、Devin、Junie、Amp、Cursor、RooCode、Gemini CLI、Kilo Code、Semgrep、GitHub Copilot、Windsurf、Augment Code など（取得時の一覧）— [AGENTS.md](https://agents.md)（日付の記載なし）
- VS Code Docs: "`AGENTS.md` is a cross-agent format, not a Codex-only file." 共有する前に各ハーネスの対応形式を確認するよう助言。Claude は `CLAUDE.md`、Codex は `AGENTS.md` — [VS Code Docs: Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)
- Copilot CLI は `CLAUDE.md`、`GEMINI.md` も読む — 前節の Copilot CLI ページ。
- Agent Skills: "The Agent Skills format was originally developed by Anthropic, released as an open standard, and has been adopted by a growing number of agent products." 対応クライアントは Client Showcase（https://agentskills.io/clients.md）に一覧。ガバナンスはコミュニティ GitHub（agentskills/agentskills）で議論、と記載。Linux Foundation 管理の記述はなし — [Agent Skills Overview](https://agentskills.io/home)
- VS Code Docs: Agent Skills は "an open standard" で "works across multiple AI agents"。cheat sheet の skills の配置先に `.claude/skills/` と `.agents/skills/` が含まれる（クロスツールの互換配置）。

### Inferences（私見）
- cheat sheet で `AGENTS.md` が "(third-party agents)" と書かれ、`copilot-instructions.md` と並んで列挙されていることは、後者が Copilot 側の形式であることを示唆するが、「Copilot 固有」と明言した文は確認できていない。

### Gaps
- agentskills.io の対応ツール一覧（clients.md）の中身は未取得。GitHub Copilot / VS Code が一覧にあるかは agentskills.io 上では確認できず（VS Code Docs 側では open standard と述べている）。
- Agent Skills の正式なガバナンス体制の公式記述は確認できず。

## 6. 統合・廃止の動き（直近3か月 = 2026-09-13 以降）

### Takeaway
プロンプトファイルは VS Code で legacy と明記され、Local ハーネスごと 2027年2月に削除予定。skills への移行が公式の推奨。一方、指示・エージェント・skills・フック・MCP は別機構として残り、統合の兆候は確認できなかった。

### Cited Findings
- VS Code Docs（プロンプトファイル）: "The Local harness is deprecated and will be removed in February 2027." プロンプトファイルは Local セッションのみなので同様に終了。"Before then, convert existing prompt files to skills for use with the Copilot harness." 新規の再利用ワークフローには agent skill を推奨。プロンプトファイルは "you invoke prompt files manually in chat" — [VS Code Docs: Prompt files](https://code.visualstudio.com/docs/copilot/customization/prompt-files)（日付の記載なし、要約取得）
- VS Code 最新リリースは 1.150（2026-12-09）。"Upcoming deprecations" に "The Local harness is deprecated" と "will be removed in February 2027." — [VS Code Updates](https://code.visualstudio.com/updates)（要約取得。プロンプトファイル移行の記載は 1.150 のノートには見つからなかったとの報告）
- 検索結果の要約（二次情報、原文未確認）: VS Code 1.129 のノートに、プロンプトファイルは Local ハーネスのみ、すべてを skills に移行することを推奨、AI Customizations 概要から既存プロンプトファイルを skills 化できる、との記述。2026-07-30 付 GitHub Changelog にも同様の項目。— [VS Code 1.129](https://code.visualstudio.com/updates/v1_129)、[GitHub Changelog 2026-07-30](https://github.blog/changelog/2026-07-30-github-copilot-in-visual-studio-code-july-2026-releases/)（いずれも原文で未確認）
- 指示と AGENTS.md の統合・廃止、skills とカスタムエージェントの統合を示す公式記述は確認できなかった。cheat sheet・overview は両者を別機構として並べている（前述）。

### Inferences（私見）
- 「プロンプトファイル → skills」への集約は公式に進行中（直近3か月内に Local ハーネス廃止の告知が最新リリースにも残っている）。それ以外の機構の統合は確認できない。
- 資料に書く場合、プロンプトファイルは「既存資産の説明＋新規は skills」という位置づけが公式の記述と整合する。

### Gaps
- Local ハーネスの廃止告知がいつ最初に出たか、直近3か月内の新規発表かは確認できず（1.129 は 2026-07 付で3か月より前）。
- 1.129 のノートと GitHub Changelog の原文確認ができていない。
- 2026-09-13 以降の VS Code リリースノート（1.14x 〜 1.150）の個別確認は未実施。

## 7. 公式例での役割分担（awesome-copilot）

### Takeaway
github/awesome-copilot は、エージェント・指示・skills・フック・プラグインを別の種類として分類する。プロンプトのカテゴリは README に見当たらない。

### Cited Findings
- README の表（逐語）: Agents "Specialized Copilot agents that integrate with MCP servers"、Instructions "Coding standards applied automatically by file pattern"、Skills "Self-contained folders with instructions and bundled assets"、Plugins "Curated bundles of agents and skills for specific workflows"。冒頭は "A community-created collection of custom agents, instructions, skills, hooks, workflows, and plugins" — [github/awesome-copilot](https://github.com/github/awesome-copilot)（日付の記載なし。コミュニティ作成のコレクションで GitHub 公式の推奨ではない点に注意）
- README に prompts カテゴリ・prompts フォルダはなし、廃止に関する記載もなし（要約取得）。

### Inferences（私見）
- 指示は「パターンで自動適用される規約」、skills は「資産を同梱した手順」、エージェントは「MCP と組み合わせた役割」という分担が、cheat sheet の Best for と一致している。

### Gaps
- GitHub 自身のリポジトリ（github/github など）が各ファイルに何を置いているかは未調査。awesome-copilot の個別ファイルの中身も未確認。
