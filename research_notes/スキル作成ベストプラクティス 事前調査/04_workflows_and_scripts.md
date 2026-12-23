# スキル内のワークフロー、検証ループ、スクリプトの設計（調査日 2026-12-23）

資料の書き方を変える可能性がある発見（詳細は各節）:

1. チェックリスト、検証ループ、plan-validate-execute を述べる公式の出典は、実質 Anthropic と agentskills.io の2系統だけ（agentskills.io は Anthropic 発の仕様なので独立ではない）。GitHub Docs、VS Code Docs、OpenAI の確認したページには、この3つの型の記述を見つけられなかった。
2. 3つの型の効果を単独で測定した研究は見つからなかった。言えるのは「検証できる手順や制約を持つスキルほど効果が出やすい」（SkillsBench）まで。
3. Anthropic のページには、確認を求める破壊的操作の扱い、権限（`allowed-tools`、`disable-model-invocation`）、フック、セキュリティ、非対話、`--help`、終了コード、構造化出力、出力量、冪等性、dry-run の記述がない。
4. Copilot では、`allowed-tools: shell` の事前承認に GitHub が警告を出している。Copilot CLI は、`allowed-tools` に書かなくても確認が出るとは限らない。
5. 組み込みの公開実例を確認できた: TI の Zephyr flash スキル（`--dry-run` を見せて承認を得てから書き込む）と、TI C2000-IDEA（ビルドエラーの修正は最大3回で打ち切る）。
6. Anthropic の「Solve, don't defer」の例（ファイルがなければ空のファイルを作る、権限がなければ既定値を返す）は、agentskills.io の「曖昧な入力は推測せずにエラーにする」と緊張関係にある。ファームウェアの資料でそのまま例にしない。

## 1. チェックリスト、検証ループ、plan-validate-execute と、その根拠

### Takeaway
3つの型は Anthropic と agentskills.io がほぼ同じ形で推奨する。効果を示す直接の測定は見つからない。

### Cited Findings
公式の記述:
- チェックリスト: "For particularly complex workflows, provide a checklist that Claude can copy into its response and check off as it progresses." / "Clear steps prevent Claude from skipping critical validation." — [Anthropic, Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)（日付の記載なし）
- 検証ループ: "**Common pattern:** Run validator → fix errors → repeat" / "This pattern greatly improves output quality."（数値や出典はない）。スクリプトがなくても、参照文書を validator にできる: "The “validator” is `STYLE_GUIDE.md`, and Claude performs the check by reading and comparing." — 同上
- plan-validate-execute: "“plan-validate-execute” pattern catches errors early by having Claude first create a plan in a structured format, then validate that plan with a script before executing it." / "**When to use:** Batch operations, destructive changes, complex validation rules, high-stakes operations." / エラー文は "Field ‘signature_date’ not found. Available fields: ..." のように具体的にする — 同上
- 条件分岐: "Guide Claude through decision points"。手順が大きくなれば別ファイルに分け、作業に応じて読ませる — 同上
- 自由度: 壊れやすい操作は "Run exactly this script" / "Do not modify the command or add additional flags." — 同上
- agentskills.io: "An explicit checklist helps the agent track progress and avoid skipping steps, especially when steps have dependencies or validation gates." / "do the work, run a validator (a script, a reference checklist, or a self-check), fix any issues, and repeat until validation passes." / "For batch or destructive operations, have the agent create an intermediate plan in a structured format, validate it against a source of truth, and only then execute." — [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices)（日付の記載なし）
- 条件付きの読み込み: "\"Read `references/api-errors.md` if the API returns a non-200 status code\" is more useful than a generic \"see references/ for details.\"" — 同上
- Claude Code（スキルに限らない指示一般）: "Give Claude something it can run that comes back pass or fail." 検査の例は "A test file / A build's exit code / A linter / A script that diffs output against a fixture"。"ask Claude for *evidence*: the command it ran and its output" — [Claude Code, Best practices](https://code.claude.com/docs/en/best-practices)（日付の記載なし）
- 必ず守らせる規則は、指示ではなくフックにする: "move the rule into a hook ... Claude Code runs that hook when its event occurs ... whether or not Claude is following the skill." — [Claude Code, Skills](https://code.claude.com/docs/en/skills)

根拠（支持）:
- SkillsBench（87タスク、18のモデル・ハーネス構成）: 人が整備したスキルで合格率が 33.9% → 50.5%。"Skills are most helpful when success depends on concrete procedures and verifier-facing details (steps, constraints, sanity checks), rather than broad conceptual knowledge." / 効果の大きい10タスクに共通する型の1つは "ship an executable script with calibrated defaults rather than only describing the algorithm" — [arXiv 2602.12670v4](https://arxiv.org/abs/2602.12670v4)（v1 2026-02-13、v4 2026-06-14。約6か月前。上位10タスクの観察であり、統制した比較ではない）

根拠（反証、限界）:
- 同じ論文: 効果は "smaller or negative when models already have strong priors or the Skill adds overhead." — [同](https://arxiv.org/html/2602.12670v4)
- "If transcripts show wasted work (unnecessary validation, unneeded intermediate outputs), remove those instructions." — [agentskills.io, Evaluating skills](https://agentskills.io/skill-creation/evaluating-skills)（日付の記載なし）
- エージェント自身が作る検証は当てにならない、とする研究がある（スキルが対象ではなく、要約しか確認していないプレプリント） — [arXiv 2607.24300](https://arxiv.org/html/2607.24300v1)、[arXiv 2607.25152](https://arxiv.org/abs/2607.25152)

### Inferences
- 資料では「公式が推奨する型」として書き、「品質が上がることが実証されている」とは書かない。
- C ファームウェアでは、ビルドの終了コード、単体テスト、静的解析が validator になる（上の Claude Code の検査の例の当てはめ）。
- 検査の合否は、AI の自己確認より、終了コードを返すスクリプトで決めるほうがよい。

### Gaps
- 「チェックリストの有無」「検証ループの有無」を比較した測定は、検索した範囲では見つからなかった。

## 2. スクリプトを同梱する条件と、エージェント向けの設計規則

### Takeaway
同梱の目安は「決定論が必要」「毎回同じ処理を書き直している」「コマンドが複雑」。詳しい設計規則は agentskills.io の using-scripts にある。

### Cited Findings
いつ同梱するか:
- "Even if Claude could write a script, pre-made scripts offer advantages"（信頼性、トークン、時間、一貫性）。"**Prefer scripts for deterministic operations:** Write `validate_form.py` rather than asking Claude to generate validation code." / 実行するのか、参照として読むのかを明記する — [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- "certain operations are better suited for traditional code execution" / "because code is deterministic, this workflow is consistent and repeatable." — [Anthropic Engineering](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)（2025-10-16、2025-12-18 更新。現行の [overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) も "deterministic operations without loading their code into context" と述べる）
- "If you notice the agent independently reinventing the same logic each run ... that's a signal to write a tested script once and bundle it in `scripts/`." — [agentskills.io best practices](https://agentskills.io/skill-creation/best-practices)
- "When a command grows complex enough that it's hard to get right on the first try, a tested script in `scripts/` is more reliable." 1回限りのコマンドはバージョンを固定する。前提は SKILL.md か `compatibility` に書く — [agentskills.io, Using scripts](https://agentskills.io/skill-creation/using-scripts)
- 反対側の既定: "Prefer instructions over scripts unless you need deterministic behavior or external tooling." — [OpenAI, Build skills](https://learn.chatgpt.com/docs/build-skills.md)（developers.openai.com/codex/skills.md からの転送先。日付の記載なし）

設計規則（出典は特記がなければ [agentskills.io Using scripts](https://agentskills.io/skill-creation/using-scripts)）:
- 非対話（必須）: "This is a hard requirement of the agent execution environment. Agents operate in non-interactive shells — they cannot respond to TTY prompts"
- `--help`: "`--help` output is the primary way an agent learns your script's interface." / "Keep it concise"
- エラー文: "say what went wrong, what was expected, and what to try"
- 構造化出力: "Prefer structured formats — JSON, CSV, TSV"。データは stdout、診断は stderr
- 冪等性: "Agents may retry commands."
- 入力: "Reject ambiguous input with a clear error rather than guessing."
- dry-run: "For destructive or stateful operations, a `--dry-run` flag lets the agent preview what will happen."
- 終了コード: 失敗の種類ごとに分け、`--help` に書く
- 出力量: "Many agent harnesses automatically truncate tool output beyond a threshold (e.g., 10-30K characters)" → 既定は要約か上限、`--offset` や `--output` を用意する
- 参照: スキルのルートからの相対パス。使えるスクリプトを SKILL.md に列挙する
- 依存関係: PEP 723 などでスクリプト内に宣言し、`uv run` で実行
- Anthropic だけの指摘: "handle error conditions rather than deferring to Claude" / "justify and document configuration parameters to avoid “voodoo constants”" / "List required packages in your `SKILL.md`"。Claude API はネットワークと実行時のインストールができない — [Anthropic best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)

Anthropic のページにないもの（ローカルの全文を語で検索して確認）: interactive、`--help`、exit code、idempotent、dry-run、truncate、stdout、secure/security、`allowed-tools`、`disable-model-invocation` はいずれも0件。

### Inferences
- 読む人に最も効く追加は「非対話」「エラー文」「出力を絞る」「dry-run」の4つ。ビルドログ、シリアル出力は大量になりやすく、書き込みツールは対話プロンプトを持つことがある。
- 「Solve, don't defer」は「回復できる失敗は処理し、判断が要る失敗は黙って続けずに理由を返す」と書くのが安全（両出典を合わせた推論）。

### Gaps
- Copilot（VS Code、CLI）がツール出力を何文字で切るかは確認していない。agentskills.io の 10-30K は製品を特定していない。
- これらの設計規則の効果を測定した研究は見つからなかった。

## 3. 元に戻せない操作（人の確認、`disable-model-invocation`、`allowed-tools`、フック）

### Takeaway
手段は4層（指示で確認させる、自動起動を止める、事前承認しない、フックで拒否）。Anthropic のページは plan-validate-execute にしか触れない。

### Cited Findings
- `disable-model-invocation: true`: "Use this for workflows with side effects or that you want to control timing, like `/commit`, `/deploy`, or `/send-slack-message`." — [Claude Code Skills](https://code.claude.com/docs/en/skills)
- VS Code でも同じフィールドが使える（スラッシュコマンドは可、自動読み込みは不可。"Skills you only want to run on demand"） — [VS Code, Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)（2026-12-15）
- Copilot CLI: "Prevent the agent from automatically invoking this skill. Default: `false`." — [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)（日付の記載なし）
- Codex の対応物は `allow_implicit_invocation: false` — [OpenAI Build skills](https://learn.chatgpt.com/docs/build-skills.md)
- `allowed-tools`: "Only pre-approve the `shell` or `bash` tools if you have reviewed this skill and any referenced scripts, and you fully trust their source. Pre-approving `shell` or `bash` removes the confirmation step for running terminal commands and can allow attacker-controlled skills or prompt injections to execute arbitrary commands in your environment. When in doubt, omit `shell` and `bash` from `allowed-tools`." — [GitHub Docs, Adding agent skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- "In Copilot CLI, omitting a tool from `allowed-tools` does not guarantee a permission prompt. Existing permission settings or approvals can still allow the tool without a prompt." — [GitHub Docs, CLI add skills](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)
- フック: `preToolUse` は "can **approve or deny tool executions**. Use this hook to block dangerous commands" — [GitHub Docs, About hooks](https://docs.github.com/en/copilot/concepts/agents/hooks)
- フックの落とし穴: コマンドフックのエラーは拒否（fail-closed）だが、"Timeouts are fail-open for every event, including `preToolUse`"。"In Copilot CLI autopilot mode, no prompt is shown and `\"ask\"` is denied" — [GitHub Docs, Hooks reference](https://docs.github.com/en/copilot/reference/hooks-reference)
- VS Code: "Manual permissions doesn't prompt for every action." / "Allow all and global auto-approval skip ordinary confirmation prompts." — [VS Code, Agent security](https://code.visualstudio.com/docs/agents/security)（2026-12-15）
- スクリプト側: "Consider whether destructive operations should require explicit confirmation flags (`--confirm`, `--force`)" — [agentskills.io Using scripts](https://agentskills.io/skill-creation/using-scripts)

### Inferences
- 書き込み、消去、eFuse やオプションバイトの設定のような操作は、「自動で起動させない」「dry-run を見せて承認を得る」「shell を事前承認しない」を組み合わせる、と書ける。確認の指示だけでは保証にならず、Autopilot や Allow all では製品の確認も出ないことがある。
- フックはスキルの外（リポジトリやユーザーの設定）の仕組み。Claude Code はスキルの frontmatter に `hooks` を書けるが、Copilot CLI のスキルの frontmatter の表（上の command reference）に `hooks` はない。

### Gaps
- eFuse などを扱う公式のスキルや指針は確認していない。

## 4. 他者のスキルと同梱スクリプトのセキュリティ

### Takeaway
各社とも「入れる前に中身（特にスクリプトと通信）を読む」で一致する。

### Cited Findings
- "Skills are not verified by GitHub and may contain prompt injections, hidden instructions, or malicious scripts. Always inspect the content of a skill before installation using `gh skill preview`." `--pin` で版を固定できる。`gh skill` はパブリックプレビュー（GitHub CLI 2.90.0 以降） — [GitHub Docs, Adding agent skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- "Only reuse skills you trust. Skills can include scripts that run tools or interact with external systems." / "Review the skill's instructions, scripts, and other resources before adding it to your workspace." — [VS Code Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)（2026-12-15）
- "Use Skills only from trusted sources: those you created yourself or obtained from Anthropic." / "Skills that fetch data from external URLs pose particular risk" — [Anthropic, Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview)
- 組織向けの審査項目: 全ファイルを読む、サンドボックスでスクリプトを実行する、URL と通信を検索する、認証情報の直書きがないことを確認する、実行されるコマンドを洗い出す。"Skill authors should not be their own reviewers." 版の固定とチェックサム — [Anthropic, Skills for enterprise](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise)
- "A skill can grant itself broad tool access, so review the `allowed-tools` of skills checked into a repository before you run Claude Code there." 非対話の `-p` では、信頼していないフォルダでもプロジェクトのスキルの `allowed-tools` が適用される — [Claude Code Skills](https://code.claude.com/docs/en/skills)
- 測定: 2つのマーケットプレースの31,132件で "26.1% of skills contain at least one vulnerability"、"skills bundling executable scripts are 2.12x more likely to contain vulnerabilities than instruction-only skills"（静的解析と LLM による判定。適合率 86.7%） — [arXiv 2601.10338](https://arxiv.org/abs/2601.10338)（2026-01-15。約11か月前のプレプリントで、現在の割合は未確認）

### Inferences
- 資料の本筋は「SKILL.md、scripts、`allowed-tools`、通信先を読んでから入れる」の1点で足りる。

### Gaps
- OpenAI の確認したページ（Build skills）には、他者のスキルの審査の記述を見つけられなかった。

## 5. 組み込み、C、ファームウェア向けの公開実例

### Takeaway
原文を確認できて、検証や確認の手順を持つのは TI の2つ。Nordic、Zephyr プロジェクト、ST、Arm の公式の実例は確認できなかった。

### Cited Findings
- TI `ti-zephyr-flash`: "This skill writes to the board ... Show the command with `--dry-run` and get the user's go-ahead before the real run." 手順は dry run → 書き込み（`scripts/flash.sh`）→ `## Verify`（出力の文字列、起動バナー）→ `## Gotchas` — [SKILL.md](https://raw.githubusercontent.com/TexasInstruments/ti-agentic-skills/master/skills/ti-zephyr-sdk-skills/ti-zephyr-flash/SKILL.md)（日付の記載なし。[README](https://github.com/TexasInstruments/ti-agentic-skills) は Zephyr 分を Preview とし、実機確認が全ファミリーで終わっていないと述べる）
- TI C2000-IDEA（移行スキル）: 最後の段階でビルドを確認し、失敗時だけエラー修正に進む。"**Maximum iterations: 3.**" "**Do not continue past 3 iterations.** An unconverging triage loop is a signal that the errors require human judgement or upstream investigation." — [phase-4d-build-triage.md](https://raw.githubusercontent.com/TexasInstruments/C2000-IDEA/main/docs/skills/c2000-idea/references/device-migration/phase-4d-build-triage.md)。SKILL.md は "stop and ask the user; do not skip the step or guess the outcome." "Confirm with the user before applying bulk changes" — [SKILL.md](https://raw.githubusercontent.com/TexasInstruments/C2000-IDEA/main/docs/skills/c2000-idea/SKILL.md)（日付の記載なし）
- TI Tiny ML のスキル: "Each step has a gate, a point the agent must pass before it continues." "The gates stop the workflow when a check fails."（書き込み前のクリーンビルド、最後の人の承認を含む） — [TI ユーザーガイド 3.7](https://software-dl.ti.com/C2000/esd/mcu_ai/user_guide/getting_started/ti-ccstudio-tinyml-workflow.html)（v1.7.0、日付の記載なし。要約ツール経由の引用）
- Renesas `configure-renesas-debug`: VS Code のデバッグ設定を生成する。入口の SKILL.md はデバッガごとのファイルへ振り分ける（条件分岐の実例）。入口には検証ループの記述がない — [SKILL.md](https://raw.githubusercontent.com/renesas/renesas-skills/main/skills/configure-renesas-debug/SKILL.md)（日付の記載なし）
- Espressif `espressif/skills` の `skills/` は、調査日時点で `.gitkeep` だけ — [GitHub](https://github.com/espressif/skills/tree/main/skills)

### Inferences
- TI の2例は、そのまま「dry-run と承認」「ループの打ち切り条件」の実例に使える。打ち切り条件は Anthropic と agentskills.io の型にない視点（両者は "Only proceed when validation passes" まで）。

### Gaps
- Microsoft、GitHub（awesome-copilot）、Nordic、ST、Arm、Zephyr プロジェクトは網羅的に調べていない。「存在しない」とは言えない。
- TI の例は、実行して確かめていない。
