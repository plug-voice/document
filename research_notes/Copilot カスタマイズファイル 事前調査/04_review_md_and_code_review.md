# REVIEW.md と GitHub Copilot コードレビューのカスタマイズ（調査日 2026-12-13）

調査方法の注記: WebFetch と curl で原文を取得した。要約ツールの出力は信用せず、GitHub Docs と Changelog は curl で取得した HTML から本文を抽出して原文を確認した。引用は原文（英語）のまま。「確認できず」は、確認したページを併記している。

## Q1. GitHub Copilot のいずれかの面が `REVIEW.md` を公式に読むか

### Takeaway
読む。GitHub Docs と GitHub Changelog（2026-07-17）の両方に、Copilot code review（GitHub.com の PR レビュー）が `REVIEW.md` を読むと明記されている。依頼者の前提「REVIEW.md は Copilot のカスタマイズファイルの1つ」は、GitHub.com 上のコードレビューに限り、一次情報で裏付けられる。ただし VS Code・JetBrains・Visual Studio 上のコードレビュー、Copilot CLI の `/review`、cloud agent では、`REVIEW.md` を読むという記述は見つからなかった。

### Cited Findings
- Changelog（2026-07-17、「Copilot code review: Customization and configurability improvements」、Improvement、公表日 July 17, 2026）の見出し「Expanded custom instructions file support」の本文: "Copilot code review now reads `REVIEW.md`, `GEMINI.md`, and `CLAUDE.md` files from your repository, so your customizations are understood regardless of where they live. If your team already maintains review guidelines or model-specific instructions in these files, Copilot code review will automatically pick them up and incorporate them into its review process." — [GitHub Changelog](https://blog.github.com/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/)（github.blog から 301 で blog.github.com へ転送。最終 URL は左記）
- Docs「Using GitHub Copilot code review」（日付の記載なし）の節「Customizing Copilot's reviews with custom instructions」: "Copilot code review also reads custom instructions from `CLAUDE.md`, `GEMINI.md`, and `REVIEW.md` files in your repository, if they exist." — [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)（取得した最終 URL。検索結果には `.../request-a-code-review/use-code-review` も出る）
- Docs「Support for different types of custom instructions」（日付の記載なし）の GitHub.com の表、Copilot code review の行: "Agent instructions (using `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` or `REVIEW.md` files)." 同じ表の Copilot cloud agent の行は "Agent instructions (using `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` files)." で、`REVIEW.md` を含まない。 — [Support for different types of custom instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- 同じ表の IDE の行（原文は箇条書きの抜粋）: Visual Studio Code の Copilot code review の範囲は取得テキストで確認しきれていない（下記 Gaps）。Visual Studio は Copilot code review の行に "Repository-wide instructions (using the `.github/copilot-instructions.md` file)." のみ。JetBrains 付近の Copilot code review も `.github/copilot-instructions.md` のみ。Xcode は "Copilot code review — Custom instructions are currently not supported." — 同上
- 「Customizing Copilot's reviews」の例（`.github/copilot-instructions.md` に書く3つの指示）は、REVIEW.md の中身の形式・書き方の例を示していない。`REVIEW.md` の置き場所・形式・サイズ上限・サブディレクトリ対応についての GitHub 側の記述は、確認した範囲で見つからなかった（Gaps 参照）。
- 反証側の探索結果: 次のページでは `REVIEW.md` が 0 件だった。「Custom instructions for GitHub Copilot」(https://docs.github.com/en/copilot/concepts/prompting/response-customization) の取得内容、チュートリアル「Customize code review」(https://docs.github.com/en/copilot/tutorials/customize-code-review) の本文、「Third-party coding agents」(https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)、「Anthropic Claude」(https://docs.github.com/en/copilot/concepts/agents/anthropic-claude)、「Requesting a code review with GitHub Copilot CLI」(https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/agentic-code-review)、VS Code Docs「Use custom instructions in VS Code」(https://code.visualstudio.com/docs/copilot/customization/custom-instructions、ページ日付 12/9/2026)。いずれも `REVIEW.md` に言及しない。
- Copilot CLI の `/review`: 原文は "You can use the `/review` slash command to have Copilot analyze code changes without leaving the CLI. This lets you get quick feedback on your changes prior to committing." `REVIEW.md` やカスタム指示の読み込みへの言及はない。 — [Requesting a code review with GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/agentic-code-review)

### Inferences
- Support matrix の記載から、`REVIEW.md` を読むのは「GitHub.com 上の Copilot code review」と読める。cloud agent の列には載っていないため、cloud agent は `REVIEW.md` を読まないと読める（明示的に「読まない」と書いた文は見つかっていない）。
- 公表から約5か月（2026-07-17 → 2026-12-13）経過し、Docs の2か所でも維持されているので、情報は現在も有効と判断できる（Docs は日付の記載なしのため、取得日 2026-12-13 時点の内容として扱う）。

### Gaps
- VS Code 上の Copilot code review（`github.copilot.chat.reviewSelection.instructions` など）が `REVIEW.md` を読むかは確認できず。Support matrix の VS Code の節は、取得テキストで Copilot code review の行の中身を最後まで確認できていない。VS Code Docs の custom instructions ページには code review の記述自体がなかった。
- Copilot CLI `/review` が `REVIEW.md` を読むかは確認できず（上記ページに記述なし。Copilot CLI の releases は未確認）。
- `REVIEW.md` の置き場所（ルートのみか）、サブディレクトリ対応、サイズ上限、書式は確認できず。

## Q2. `REVIEW.md` の出どころ（Claude Code）と、他ツールの類似ファイル

### Takeaway
`REVIEW.md` は Claude Code の Code Review 機能で公式に定義されているレビュー専用の指示ファイルである。Copilot code review は、2026-07-17 から Claude 向け・Gemini 向けのファイルと並べて、これを読み取り対象に加えた。Codex は `AGENTS.md`、Cursor Bugbot は `BUGBOT.md` を使う。

### Cited Findings
- Claude Code Docs「Customize Code Review」（ページ日付の記載なし。ページ冒頭の説明: "Tune what Code Review flags on your pull requests with REVIEW.md and CLAUDE.md"）: "`REVIEW.md`: instructions for reviews alone. Use it to say what your team wants flagged, at what severity, and what to skip." — [Customize Code Review](https://code.claude.com/docs/en/code-review-customize.md)
- 同ページ: "`CLAUDE.md`: project instructions that Claude Code reads for every task, reviews included. Code Review reads them as project context and flags changes that violate them." — 同上
- 同ページ: "`REVIEW.md` is a file at your repository root that tailors Code Review to your repository." 保護ブランチではサブディレクトリにも置ける（"On a protected branch, you can also add a `REVIEW.md` in most subdirectories"）。 — 同上
- 同ページ: "Keep `REVIEW.md` to instructions that change review behavior, and leave general project context in `CLAUDE.md`." — 同上
- 同ページ（読み込み元ブランチ）: "Code Review reads `REVIEW.md` from the pull request's base branch or from the default branch, never from the pull request's own changes." — 同上。Copilot の「head ブランチから読む」と逆である（Q4 参照）。
- 同ページ（サイズ）: 他ファイルの取り込みは "include at most eight different files, and keep `REVIEW.md` and the files it includes under 150,000 bytes combined." — 同上。`@ファイル名` で他ファイルを取り込める。
- 同ページ（ローカル）: "The local `/code-review` command also follows your root `REVIEW.md`, in Claude Code v2.1.333 or later." — 同上
- Claude Code Docs「Code Review」（日付の記載なし）: "Tune what gets flagged with `REVIEW.md` and `CLAUDE.md` files in your repository"。対象は Team / Enterprise プラン、GitHub リポジトリ。 — [Code Review](https://code.claude.com/docs/en/code-review)
- 導入時期: Claude Code Docs 側に導入日の記載は見つからなかった（Gaps）。
- OpenAI Codex: "Codex Code Review can now use custom repository rules in `AGENTS.md` to catch those issues and point authors to the guidance behind a finding. If you already use `AGENTS.md` to guide coding tasks, the same file can help guide reviews, too." — [Custom Code Review rules for Codex](https://developers.openai.com/blog/custom-code-review-rules-for-codex.md)（記事内に "Jul 20, 2026" の表記があるが、公表日かは未確定）
- Cursor Bugbot: 取得できた一次ページは、docs.cursor.com から docs.grok.com/build/agents-window/bugbot へ転送された（転送先の運営主体は未確認）。そのページに "It doesn't read the PR description, labels, or BUGBOT.md" とあり、`BUGBOT.md` という名前のファイルがあることは確認できた。`.cursor/BUGBOT.md` というパスは検索結果の要約のみで、一次情報で未確認。 — [Bugbot（取得した最終 URL）](https://docs.grok.com/build/agents-window/bugbot)
- Gemini: `GEMINI.md` は Copilot の Docs でエージェント指示ファイルとして列挙されている（Q1 参照）。Gemini 自身のレビュー用ファイルは未調査。
- CodeRabbit: `REVIEW.md` を使うという記述は検索で見つからなかった（一次情報の調査は未実施）。

### Inferences
- 資料で「`REVIEW.md` は Claude Code の Code Review 由来のファイル名で、Copilot も読む」と書くのは正確。「GitHub Copilot 専用のファイル」とは書けない。
- Claude 側の定義は「レビュー専用の指示」。Copilot 側の Docs は `REVIEW.md` を `CLAUDE.md`・`GEMINI.md` と同じ「他ツール向けのエージェント指示ファイル」の括りに入れている。Copilot にはレビュー専用ファイルとしての独自の説明がない。

### Gaps
- Claude Code の `REVIEW.md` の導入時期は確認できず（Docs に日付なし。Claude Code の changelog / Anthropic の発表は未確認）。
- Codex の記事の公表日、Bugbot の公式ページの正規 URL とパスは未確認。CodeRabbit は未調査。

## Q3. Claude は GitHub 上のエージェント（Agent HQ / Copilot のサードパーティエージェント）として動くか。その場合 `REVIEW.md` は効くか

### Takeaway
動く（パブリックプレビュー）。ただし `REVIEW.md` がそのエージェントに適用されるという記述は確認できず。

### Cited Findings
- Docs「Third-party coding agents」: "Note: Third-party coding agents are currently in public preview." "You can use third-party coding agents alongside Copilot to work asynchronously on your development tasks." "The Anthropic Claude coding agent uses the Claude Agent SDK and can be powered by your existing Copilot subscription." 対応モデルに Claude Sonnet 4.6、Claude Sonnet 5、Claude Opus 4.8、Claude Fable 5.1、Claude Fable 5.2 などが載る。 — [Third-party coding agents](https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents)
- 同ページ: PR 上では "Mention `@AGENT_NAME` in a comment on an existing pull request to ask it to make changes." — 同上
- 導入: GitHub Changelog「Claude and Codex are now available in public preview on GitHub」（URL に 2026-02-04）、GitHub Blog「Pick your agent: Use Claude and Codex on Agent HQ」（URL に 2026-02-04）。内容は未取得で、検索結果の存在のみ。 — [Changelog](https://github.blog/changelog/2026-02-04-claude-and-codex-are-now-available-in-public-preview-on-github/)、[Blog](https://github.blog/2026-02-04-pick-your-agent-use-claude-and-codex-on-agent-hq/)
- 反証側: 上記 Third-party coding agents と Anthropic Claude のページの取得内容には `REVIEW.md` の記述がない。

### Inferences
- Claude エージェント（Claude Agent SDK ベース）の指示ファイルとして Docs が示すのは `CLAUDE.md` 系である（VS Code Docs の表: "`CLAUDE.md` for Anthropic Claude"）。`REVIEW.md` が効くのは、Copilot code review 側が読む場合に限られる。コーディングエージェントとしての Claude に `REVIEW.md` が効くとは書けない。

### Gaps
- Claude coding agent が `REVIEW.md` を読むか、公式文言は「確認できず」。
- 2026-02-04 の Changelog/Blog 本文は未取得。

## Q4. Copilot code review の現在のカスタマイズ手段（パス・形式・制限）

### Takeaway
読み取り対象は、`.github/copilot-instructions.md`、`.github/instructions/**/*.instructions.md`（`applyTo` と `excludeAgent`）、`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`REVIEW.md`、エージェントスキル（`.github/skills`）、MCP、組織の指示。指示ファイルは PR の head ブランチから読む。4,000 文字の上限は 2026-06-12 に撤廃された。

### Cited Findings
- `.github/copilot-instructions.md`: "Use `.github/copilot-instructions.md` for repository-wide review guidance that should apply across the entire codebase." — [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)
- パス指定: "Use `.github/instructions/**/*.instructions.md` files for path-specific instructions that only apply when reviewing matching files." — 同上
- `AGENTS.md`: "Use an `AGENTS.md` file in the root of your repository to provide additional repository context that helps Copilot better understand how your project works." — 同上。Support matrix でも Copilot code review の行に `AGENTS.md` あり（Q1 参照）。
- `excludeAgent`: "Optionally, to prevent the file from being used by either Copilot cloud agent or Copilot code review, add the `excludeAgent` keyword to the frontmatter block. Use either `"code-review"` or `"cloud-agent"`." 例: `applyTo: "**"` と `excludeAgent: "code-review"`（cloud agent だけが読む）。省略時は "both Copilot code review and Copilot cloud agent will use your instructions." — [Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)（取得時の最終 URL）。`"coding-agent"` という値は、このページには出てこない。
- 有効・無効の切り替え: "Custom instructions are enabled for Copilot code review by default but you can disable, or re-enable, them in the repository settings on GitHub.com." 設定名 "Use custom instructions when reviewing pull requests"（Settings → Copilot → Code review）。 — 同上
- 読み込み元ブランチ: "When reviewing a pull request, Copilot reads repository custom instructions, agent instructions, and agent skills from the head branch (the branch with your changes), not the base branch. For example, when merging `my-feature-branch` into `main`, Copilot uses the instructions and skills in `my-feature-branch`, so you can test changes to them in the same pull request without merging them first." — [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)。Changelog 2026-07-17: "Custom instructions are now read from the head branch of the pull request instead of the base branch. This includes `copilot-instructions.md`, `*.instructions.md`, agent skills, and `AGENTS.md`." — [Changelog](https://blog.github.com/changelog/2026-07-17-copilot-code-review-customization-and-configurability-improvements/)。つまり 2026-07-17 より前は base ブランチだった。
- 文字数上限（旧）: Changelog 2026-06-12（公表日 June 12, 2026）「Copilot code review: New configurations and controls」: "Previously, Copilot code review would stop reading `copilot-instructions.md` and `*.instructions.md` files located under the `.github` directory once the file reached 4000 characters in size. That limit has now been removed, allowing additional customization and flexibility in your custom instructions." — [Changelog](https://blog.github.com/changelog/2026-06-12-copilot-code-review-new-configurations-and-controls/)。日本語・他言語版のチュートリアルに旧記述が残るという検索要約があったが、ja ページを取得して "4,000" を検索したところ見つからなかった（現在は残っていない可能性が高い）。
- 長さの目安（現行）: "Limit any single instruction file to a maximum of about 1,000 lines." "Beyond this, the quality of responses may deteriorate." — [Customize code review](https://docs.github.com/en/copilot/tutorials/customize-code-review)
- スキルと MCP: "Copilot code review can use agent skills and MCP servers configured in the repository, when they are relevant to the code being reviewed." スキルは `.github/skills`、"If you want a skill to target review tasks, use a review-focused skill directory name such as `code-review`." MCP は "The GitHub MCP server and Playwright MCP server are enabled by default." 無効化は "Allow Copilot to use MCP tools when reviewing pull requests"。 — [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)
- 組織の指示: Support matrix の GitHub.com の Copilot code review の行に "Organization instructions." — [Support for different types of custom instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- 実行環境: `.github/workflows/copilot-code-review.yml`（なければ `copilot-setup-steps.yml` にフォールバック）、ファイアウォールが既定で有効。 — Changelog 2026-07-17（同上）
- コンテンツ除外: "Copilot code review now respects repository, organization, and enterprise-level Copilot content exclusion settings" — Changelog 2026-06-12（同上）
- 旧「coding guidelines」機能: 確認した範囲では記述が見つからなかった。

### Inferences
- `excludeAgent` の許容値は、確認できた Docs では `"code-review"` と `"cloud-agent"` の2つ。
- 4,000 文字上限の撤廃（2026-06-12）は半年以内の変更。資料に「先頭 4,000 文字」と書くと現在は誤り。

### Gaps
- カスタムエージェント、フック（hooks）が code review で使えるかは確認できず（確認したページ: use-code-review、concepts の code-review ページ、customize-code-review、support matrix。いずれも記述なし）。
- 旧「coding guidelines」の現在の状態は確認できず。
- `REVIEW.md` 自体の細部（Q1 Gaps）。
- VS Code の `github.copilot.chat.reviewSelection.instructions` は未確認。

## Q5. 公式が推奨する書き方と、効かない指示

### Takeaway
短く、見出しと箇条書きで、命令形の具体的な指示にする。レビューの形式や PR 概要の変更、外部リンクの参照は効かない。

### Cited Findings
- 構造: "Copilot benefits from well-structured instructions with: Distinct headings that separate different topics. Bullet points for easy scanning and reference. Short, imperative directives rather than long paragraphs." "Shorter instruction files are more likely to be fully processed by Copilot. Start with a minimal set of instructions and add more iteratively based on what works." — [Customize code review](https://docs.github.com/en/copilot/tutorials/customize-code-review)
- 長さ: 上記（約 1,000 行）。トラブルシュート: "Instruction file is too long (over 1,000 lines)." "Instructions are vague or ambiguous." "Instructions conflict with each other." — 同上
- 効かない指示: "Copilot code review currently does not support instructions that attempt to: Change the user experience or formatting: Use bold text for critical issues / Change the format of review comments / Add emoji to comments; Modify the pull request overview comment: Include a summary of security issues in the PR overview …" — 同上
- 取得した別の抜粋: 外部標準へのリンクは未対応で、必要な内容は指示ファイルに写す、PR のマージのブロックは不可、"Be more accurate" のような曖昧な指示は "add noise without improving Copilot's effectiveness"（WebFetch の要約経由。原文の完全な引用は未確認）。 — 同上
- 公式の短い例: "When performing a code review, respond in Spanish." / "When performing a code review, apply the checks in the `/security/security-checklist.md` file." / "When performing a code review, focus on readability and avoid nested ternary operators." — [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)
- 注意: 上記の例には `/security/security-checklist.md` のファイル参照が含まれる。「外部リンクは未対応」の記述との関係は未整理。
- Claude 側の `REVIEW.md` の推奨（参考、Copilot の `REVIEW.md` には Docs 上の推奨なし）: 重要度の再定義、nit の上限、レビュー対象外の指定、毎回確認する項目。例は "Report at most five Nits per review." など。 — [Customize Code Review](https://code.claude.com/docs/en/code-review-customize.md)

### Inferences
- Copilot の公式推奨は `REVIEW.md` ではなく指示ファイル一般への推奨である。`REVIEW.md` に同じ書き方が適用されるかは、公式に明記されていない。

### Gaps
- 外部標準へのリンクの原文引用は、curl で原文確認していない。

## Q6. 直近3か月（2026-09-13 以降）の Copilot code review の変更

### Takeaway
カスタマイズ用の新ファイルの追加は、この期間には見つからなかった（`REVIEW.md` などの追加は 2026-07-17 で、期間外）。直近の変更は、レビュー強度（effort）、API、Adaptive、シークレット検出、重大度フィルター。

### Cited Findings
- 2026-09-18: 概要コメントの刷新（Open / Resolved since last review / Previously missed）、コメントタイトル、自動解決の改善、一括適用時のコミットメッセージ生成。 — [Changelog](https://blog.github.com/changelog/2026-09-18-copilot-code-review-an-improved-review-experience/)
- 2026-09-23: 個人設定ページとエンタープライズ既定の effort 設定（GA）。 — [Changelog](https://blog.github.com/changelog/2026-09-23-copilot-code-review-more-ways-to-request-and-configure-reviews/)
- 2026-10-02: REST / GraphQL API でレビュー要求と effort 指定、Balanced が既定（検索結果の見出しのみ。本文未取得）。 — [Changelog](https://github.blog/changelog/2026-10-02-copilot-code-review-api-support-and-new-default-effort-level)
- 2026-11-06: 設定を API で管理。"See which skills, MCP servers, and custom instructions Copilot reported as sources for a comment." — [Changelog](https://blog.github.com/changelog/2026-11-06-copilot-code-review-api-management-and-review-overview-updates/)
- 2026-11-17: Adaptive（公開プレビュー）、クロスリポジトリコンテキスト（公開プレビュー、公開リポジトリ向け）、シークレット検出（公開プレビュー）。"It can also find relevant context from documentation stored in other repositories, custom instructions and skills, and more." — [Changelog](https://blog.github.com/changelog/2026-11-17-copilot-code-review-adaptive-effort-secret-detection-and-more/)
- 2026-12-09: 重大度フィルター。Changelog 本文は取得できなかった（推測した URL は 404）。Changelog の関連投稿欄に "DEC.9 Improvement Severity filters for GitHub Copilot code review" の見出しがある事実のみ確認。内容（表示する重大度の選択肢など）は第三者サイトの要約のみで、一次情報では未確認。
- 承認（Copilot approvals）: Docs「Using GitHub Copilot code review」の節 "Pull request approvals from Copilot": "By default, Copilot leaves a "Comment" review, not an "Approve" review or a "Request changes" review." "When approvals are enabled, Copilot can submit an approving review that satisfies your repository's required-approval rule the same way a teammate's approval would." "Approvals are off by default and can be configured at the enterprise, organization, and repository levels." — [Using GitHub Copilot code review](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-code-review)（日付の記載なし。承認機能の導入日は未確認）
- エージェント機能（agentic）: "Copilot code review uses GitHub Actions to run agentic capabilities." — 同上
- 期間外だが関連: 2026-07-17（head ブランチ、`REVIEW.md` 等、`copilot-code-review.yml`、ファイアウォール）、2026-06-12（4,000 文字上限の撤廃、コンテンツ除外）。いずれも半年以内。2026-06-13 より前の 2026-06-12 のものは、現行 Docs と矛盾しないことを確認した（Docs に 4,000 の記述なし）。

### Inferences
- 直近3か月の変更は運用・設定（effort、API、承認、フィルター）が中心。`REVIEW.md` のような指示ファイルの追加は、この期間にはない。

### Gaps
- 「review by custom agents」「tool calling」に当たる変更は、直近3か月の Changelog で確認できず（確認した投稿: 09-18、09-23、11-06、11-17。10-02 と 12-09 は本文未取得）。
- Copilot CLI の releases、VS Code のリリースノートは未確認。

## Q7. 結論

### Takeaway
「`REVIEW.md` を Copilot のカスタマイズファイルに挙げる」は、条件付きで裏付けられる。Copilot code review（GitHub.com の PR レビュー）は `REVIEW.md` を読むと、GitHub Docs と Changelog が明記している。出どころは Claude Code の Code Review で、Copilot は他ツール用のファイルとして取り込んだ。VS Code・Copilot CLI・cloud agent で読むという記述は見つからなかった。

### Cited Findings
- 裏付け: Q1 の Changelog（2026-07-17）、Docs 2か所（Using GitHub Copilot code review、Support for different types of custom instructions）。
- 反証・限定: cloud agent の列には `REVIEW.md` がない（Support matrix）。VS Code Docs、Copilot CLI `/review` のページに記述なし。
- 出どころ: [Customize Code Review](https://code.claude.com/docs/en/code-review-customize.md)（Claude Code Docs）。

### Inferences
- 資料の表現の案: 「Copilot code review は、`.github/copilot-instructions.md` と `.github/instructions/*.instructions.md` に加えて、`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`REVIEW.md` も読む。`REVIEW.md` はもともと Claude Code の Code Review 用のファイルで、Copilot は 2026-07-17 から対応した」。
- VS Code と Copilot CLI を使う読者向けには、「`REVIEW.md` が効くのは GitHub.com の PR レビュー。ローカルのレビューで効くかは確認できず」と限定する。
- 「Copilot 専用のカスタマイズファイル」「Copilot の7つのカスタマイズファイルの1つ」という書き方は、Copilot が他ツール用のファイルを読む、という実態より強い。`REVIEW.md` の読み込み元（head ブランチ）や置き場所の細部は Copilot の公式記述がなく、Claude の仕様（base / default ブランチ）を Copilot に当てはめてはいけない。

### Gaps
- 上記の「確認できず」の各項目。
