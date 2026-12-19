# GitHub Spec Kit の概要と2026年12月時点の最新状態

調査日: 2026年12月19日。方法: github/spec-kit の `main`（最新コミット 2026-12-17、`ef49c03`、浅いクローン）と、タグ v1.5.1 までを手元で取得して原文を確認した。`api.github.com` は WebFetch・`gh` ともに 403 で、スター数などのライブの値は取得できなかった。ドキュメントのサイト（github.github.io/spec-kit）は WebFetch で確認した。リポジトリ内の `newsletters/` はメンテナーが書いた月次記録で、リポジトリの一部だが二次的な要約を含む（事実として使う前に原典を確認すること）。

## 1. Spec Kit は何か。公式の説明と、仕様駆動開発の定義

### Takeaway
README は Spec Kit を「AI コーディングエージェントに、構造化されたプロセス、再利用できるテンプレート、記録される成果物を与えるオープンソースのツールキット」と説明する。2025年9月の GitHub Blog は仕様駆動開発を「コードの前に仕様から始める」プロセスとして紹介した。2026年12月の README は、仕様駆動開発（SDD）に加え、バグ修正とアイデア評価を独立した入口として並べている。

### Cited Findings
- README の冒頭: "Spec Kit is an open source toolkit that gives AI coding agents structured processes, reusable templates, and documented outcomes. Start with a ready-made process, customize it, or bring your own." — [README](https://github.com/github/spec-kit/blob/main/README.md)（確認日 2026-12-19）
- README の副題: "Build with a spec, fix a bug, or assess an idea — with your coding agent."（同上）
- README の「Choose your process」の表は4つの入口を挙げる。(1) Build a feature or application → Spec-Driven Development、(2) Diagnose and repair broken behavior → Bug fixing、(3) Decide whether an idea deserves investment → Idea assessment、(4) Your own process。"These are independent entry points, not mandatory phases. SDD ships in core; bug fixing and assessment are bundled extensions you install when needed"（同上）
- README が示す SDD の定義: "Define what to build and why, then turn the specification into a plan, tasks, and working code."（同上）
- 公式ドキュメントのトップ: "Spec Kit gives your coding agent structured processes that keep intent and evidence ahead of implementation." 中核の流れは Specify → Plan → Tasks → Implement → Converge で、各段階が次の段階のための Markdown の成果物を作る。`specify` CLI はプロジェクトの初期化と、integrations、extensions、presets、workflows、workflow steps、bundles の管理を担い、`/speckit.specify` などのプロセスのコマンドはコーディングエージェントの中で実行する — [公式ドキュメント](https://github.github.io/spec-kit/)（WebFetch の要約。原文の語順は未確認）、[docs/index.md](https://github.com/github/spec-kit/blob/main/docs/index.md)
- 公式ドキュメント「How to understand Spec-Driven Development」: "Spec-Driven Development **flips the script** on traditional software development. For decades, code has been king — specifications were just scaffolding we built and discarded once the "real work" of coding began. Spec-Driven Development changes this: **specifications become executable**, directly generating working implementations rather than just guiding them." 続けて "Spec-Driven Development is a structured process that emphasizes:" として、Intent-driven development、Rich specification creation、Multi-step refinement rather than one-shot code generation、Heavy reliance on advanced AI model capabilities を挙げる — [docs/how-to/sdd.md](https://github.com/github/spec-kit/blob/main/docs/how-to/sdd.md)
- 方法論の文書 `spec-driven.md`: "Spec-Driven Development (SDD) inverts this power structure. Specifications don't serve code—code serves specifications." "The specification becomes the primary artifact. Code becomes its expression ... in a particular language and framework." "In this new world, maintaining software means evolving specifications." — [spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- 同文書の Core Principles: Specifications as the Lingua Franca、Executable Specifications、Continuous Refinement、Research-Driven Context、Bidirectional Feedback、Branching for Exploration（同上）
- GitHub Blog「Spec-driven development with AI: Get started with a new open source toolkit」（2025年9月2日、著者 Den Delimarsky）: "Spec Kit, our new open sourced toolkit for spec-driven development"。コーディングが先でドキュメントが後、という進め方に対し、仕様から始めるプロセス。4段階は Specify（何を、なぜ作るか。ユーザーの旅路と成功基準。"not about technical stacks or app design"）、Plan（技術の方針）、Tasks（"can implement and test in isolation" な小さな単位）、Implement。"Spec Kit works with coding agents like GitHub Copilot, Claude Code, and Gemini CLI." — [GitHub Blog（blog.github.com へ 301 転送）](https://blog.github.com/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/)（WebFetch の要約。引用符内の語句のみ原文）
- Microsoft Developer Blog「Diving Into Spec-Driven Development With GitHub Spec Kit」（2025年9月15日、Den Delimarsky）: "GitHub Spec Kit is our approach to bringing SDD practices to life." "GitHub Spec Kit is an experiment" "SDD is about making your technical decisions explicit, reviewable, and evolvable." "Think of it as version control for your thinking." — [Microsoft Developer Blog](https://developer.microsoft.com/blog/spec-driven-development-spec-kit/)（devblogs.microsoft.com でも提供）
- Microsoft Developer Blog「Spec-Driven Development: A Spec-First Approach to AI-Native Engineering」（2026年6月10日、Apoorv Gupta）: "Spec-Driven Development (SDD) addresses this by making structured specs the shared source of truth for both humans and AI." "Spec quality = output quality." Spec Kit のライフサイクルを Constitution、Specify、Clarify、Plan、Tasks、Implement、Validate の7段階で説明する — [Microsoft Developer Blog](https://developer.microsoft.com/blog/spec-driven-development-ai-native-engineering/)
- Microsoft Learn のモジュールが2つある。初級「Get started with spec-driven development and GitHub Spec Kit」（11ユニット、グリーンフィールド、`constitution.md`・`spec.md`・`plan.md`・`tasks.md` を作成。最終更新 2026-10-28）と、中級「Implement spec-driven development using the GitHub Spec Kit」（13ユニット、ブラウンフィールド、企業の開発者向け。VS Code と GitHub Copilot。最終更新 2026-10-28）— [初級](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-greenfield-intro/)、[中級](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/)
- 手順の例（README、GitHub Copilot を使う例）: `/speckit-constitution`（プロジェクトごとに1回）、`/speckit-specify`、`/speckit-plan`、`/speckit-tasks`、`/speckit-implement`、`/speckit-converge`。"Repeat implement and converge until convergence reports `Converged`." コマンドは端末ではなくエージェントのチャットで実行する — README
- `docs/reference/agentic-sdd.md` の説明: コマンドは順番に実行する設計だが、`/speckit.plan` の前に必須なのは `/speckit.specify` だけ。clarify、checklist、analyze は任意の品質ゲート。フルの流れは `/speckit.constitution -> specify -> clarify -> plan -> checklist -> tasks -> analyze -> implement -> converge`（同ファイルより）— [docs/reference/agentic-sdd.md](https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md)

### Inferences
- 公式の定義は複数あり、粒度が異なる（README＝1文の手順の定義、`how-to/sdd.md`＝考え方、`spec-driven.md`＝長い方法論）。勉強会資料で定義を1つ引くなら、README の1文が最短で、`how-to/sdd.md` の "specifications become executable" が最も思想を表す。
- 「仕様駆動開発の公式な定義」を GitHub が単一の文で与えた箇所は見つからなかった。上は各文書の記述を並べたもの。

### Gaps
- GitHub Blog と公式ドキュメントのトップは WebFetch の要約を通して確認した。引用に使うときは原文のページで語順を確認すること。
- GitHub Changelog に Spec Kit の投稿があるかは確認していない。

## 2. 最初の公開、メンテナー、位置づけ、ライセンス

### Takeaway
2025年8月21日に GitHub の組織のリポジトリとして始まり、GitHub 社員とコミュニティが保守するオープンソース（MIT）である。公式は「実験」という言葉も使うが、2026年12月時点では開発は非常に活発で、v1.5.1 まで出ている。

### Cited Findings
- 最初のコミット: 2025年8月21日（Den Delimarsky）。John Lam とともに考案した。2026年1月22日に Manfred Riem がリードメンテナーを引き継いだ。リポジトリの CODEOWNERS（全体）は `@mnriem` — [docs/overview/history.md](https://github.com/github/spec-kit/blob/main/docs/overview/history.md)、`.github/CODEOWNERS`
- GitHub Blog での公開は 2025年9月2日（上記）。リポジトリは `github/spec-kit`
- ライセンス: "Spec Kit is MIT licensed."（README）。`LICENSE` は "MIT License / Copyright GitHub, Inc."
- SUPPORT.md の Project Status: "**Spec Kit** is under active development and maintained by GitHub staff and the community." — [SUPPORT.md](https://github.com/github/spec-kit/blob/main/SUPPORT.md)
- 公式ドキュメント `how-to/sdd.md` に "Experimental Goals"（Technology Independence、Enterprise Constraints、User-Centric Development など）の節が残っている。README 本文からはこの節が消え、アンカーだけが残っている — [docs/how-to/sdd.md](https://github.com/github/spec-kit/blob/main/docs/how-to/sdd.md)、README
- v1.0.0（2026-08-21）についてのメンテナー側の記録（リポジトリ内の2026年8月のニュースレター）: 1.0.0 は機能のリリースでも安定性の約束でもなく、「5つの部品（integrations、extensions、presets、workflows、workflow steps）がまとまったこと」を示す — [newsletters/2026-August.md](https://github.com/github/spec-kit/blob/main/newsletters/2026-August.md)（二次的な要約）
- 公式の「プロジェクトの歴史」: 初期から3つの使い方を示した。0-to-1（グリーンフィールド）、Creative Exploration、Iterative Enhancement（ブラウンフィールド。既存システムへの機能追加とモダナイゼーション）— history.md
- 2026年6月10日の Microsoft Developer Blog は、Spec Kit を "an open-source toolkit created by Microsoft" と説明した（WebFetch の要約。原文の語は未確認）。GitHub Blog は "our new open sourced toolkit"（GitHub 側）。作成元の表記が両社で食い違う。リポジトリは GitHub の組織で、著作権表示は GitHub, Inc.

### Inferences
- 「GitHub の正式な製品」であることを示す記述（製品ページ、SLA、価格）は見つからなかった。GitHub が公開し社員が保守するオープンソースで、製品としての保証は SUPPORT.md の "as time permits" 程度。資料では「GitHub が公開するオープンソースのツールキット」と書くのが安全。
- 非推奨・停止の兆候はない。リリースは2026年9月〜12月に約3日に1回のペースで続いている。

### Gaps
- 「実験的」と公式が現在も述べているかは、README 本文では確認できなかった（`how-to/sdd.md` の "Experimental Goals" と、2025年9月のブログの "an experiment" のみ）。
- Microsoft の6月のブログの「created by Microsoft」の原文は未確認。

## 3. 最新バージョンと直近の主な変更

### Takeaway
2026年12月19日時点の最新リリースは v1.5.1（2026年12月15日）。9月以降に v1.0.x から v1.5 まで進み、使い方に影響する変更は、Copilot のスキル形式の既定化（8月）、`taskstoissues` の削除（11月）、PowerShell 5.1 の非推奨（12月）。

### Cited Findings
- 最新タグは v1.5.1、2026-12-15。`pyproject.toml` は `1.5.2.dev0`。`main` の最新コミットは 2026-12-17（Checkwright 拡張の更新）。v1.5.2 のタグはなかった — リポジトリのタグと [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md)
- 主なタグの日付（タグの作成日）: v1.5.1 12-15、v1.5.0 12-09、v1.4.0 11-10、v1.3.0 11-03、v1.2.0 10-13、v1.1.0 10-02、v1.0.0 2026-08-21、v0.16.5 08-19。9月は v1.0.2〜v1.0.13、10月は v1.1.0〜v1.2.5、11月は v1.2.6〜v1.4.5、12月は v1.4.6〜v1.5.1 — リポジトリのタグ
- v1.5.1（2026-12-15）: "PowerShell 5.1 support is deprecated. The next minor release will require PowerShell 7 or later."。そのほかは拡張・プリセットの更新と修正 — CHANGELOG.md
- v1.5.0（2026-12-09）: Windows PowerShell 5.1 の非推奨（#5788）、インストールガイドの修正など。README は現在 "The PowerShell scripts, the default on Windows, require PowerShell 7+" と書く — CHANGELOG.md、README
- v1.3.0（2026-11-03）: "feat!: remove taskstoissues from core (#5053)"。タスクを GitHub の Issue にする機能は、任意の GitHub 拡張に移った（`taskstoissues` は 2026年10月に非推奨 #4879）— CHANGELOG.md、[newsletters/2026-November.md](https://github.com/github/spec-kit/blob/main/newsletters/2026-November.md)
- v1.4.0（2026-11-10）: プロジェクトにインストールするワークフローの関数（パイプフィルター）、カタログの取得元に HTTPS を必須化、Copilot・Codex・Claude Code の推論の強さとコンテキストの大きさの対応付け（#5249）— CHANGELOG.md
- v1.4.2（2026-11-17）: 生成されるスキルにバージョン情報を付与（#5456、`SKILL.md` の frontmatter の `metadata.version`）— CHANGELOG.md、[docs/integrations/index.md](https://github.com/github/spec-kit/blob/main/docs/integrations/index.md)
- 8月（v0.16 から v1.0）: Copilot の integration が既定でスキル（`.github/skills/speckit-<command>/SKILL.md`）を入れるようになった（#3976）。以前は Markdown のコマンド形式。コマンド名は文書では `/speckit.*`、スキル形式では `/speckit-*` と書く — newsletters/2026-August.md、[docs/integrations/copilot.md](https://github.com/github/spec-kit/blob/main/docs/integrations/copilot.md)
- コアの流れ: 6月に `/speckit.converge` を追加（実装を仕様・計画・タスクと照合し、不足のタスクを追記）。バグ修正の `bug` 拡張は 6月5日（v0.9.5）、アイデア評価の `assess` 拡張は 7月17日（v0.13.0）に追加（どちらも任意でインストール）— history.md
- 初期化の現在の方法: `uv tool install specify-cli` → `specify init my-project --integration copilot`。既存のプロジェクトは `specify init --here --force --integration <key>`。かつての `--ai` フラグではなく `--integration` が現在の README の形（Microsoft Learn の2025年版の記述は `specify init --ai copilot`）— README、[docs/how-to/existing-projects.md](https://github.com/github/spec-kit/blob/main/docs/how-to/existing-projects.md)、Learn の検索結果の要約
- 構成要素（2026年）: integrations（エージェントとの接続）、extensions、presets（テンプレートや用語の差し替え）、workflows、workflow steps、bundles、catalogs。2026年2月に extensions、3月に presets、4月に workflows が入った — history.md、README の Capabilities の表

### Inferences
- 読む人（Copilot を VS Code と Copilot CLI で使う）に関係する変更は、(1) Copilot ではスキル形式が既定で、`/speckit-specify` のように呼ぶこと、(2) `--ai` ではなく `--integration copilot` で初期化すること、(3) Windows では PowerShell 7 以上が要ること。資料に書く前に、手元で `specify init` を試して確かめるのが望ましい。
- 2025年9月の資料（GitHub Blog、Microsoft の2025年9月の記事）のコマンド名や初期化の手順は、現行と異なる可能性が高い。

### Gaps
- GitHub の Releases ページ（リリースノートの本文）は API が使えず未確認。CHANGELOG.md とタグで代用した。リリースの公開日とタグの作成日が一致するかは未確認。
- ブログや資料にある `/speckit.*` と `/speckit-*` の使い分けの原文の根拠は `docs/integrations/index.md` と `copilot.md` に確認した（"The documentation commonly uses `/speckit.*` notation, but your agent may use hyphenated skills, `$` skills, or another native form."）。

## 4. 対応する AI コーディングエージェント

### Takeaway
公式ドキュメントに一覧がある。2026年12月時点で43件（41のコーディングエージェント、`generic`、`none`）。GitHub Copilot、Claude Code、Codex CLI、Gemini CLI、Cursor はすべて含まれる。

### Cited Findings
- 公式ドキュメントのトップ: "43 integration options — 41 coding-agent integrations, plus `generic` for other tools and `none` for agent-neutral scaffolding. Choose Copilot, Gemini, Codex, Kilo Code, Zed, Claude, Forge, Kiro, and more. Switch freely between agents with a single command. No lock-in." — [docs/index.md](https://github.com/github/spec-kit/blob/main/docs/index.md)
- 一覧（キー）: GitHub Copilot `copilot`、Claude Code `claude`、Codex CLI `codex`、Gemini CLI `gemini`、Cursor `cursor-agent`、Kiro CLI `kiro-cli`、Junie `junie`、Kilo Code `kilocode`、opencode `opencode`、Qwen Code `qwen`、Mistral Vibe `vibe`、Amp `amp`、Cline `cline`、Goose `goose` など — [docs/integrations/index.md](https://github.com/github/spec-kit/blob/main/docs/integrations/index.md)、公式サイト [Integrations](https://github.github.io/spec-kit/integrations/index.html)
- "CLI-based integrations require the agent's CLI to be installed; IDE-based integrations run through the agent's chat window in your IDE."（同上）
- Copilot: "Set up GitHub Copilot in your editor, or use Copilot CLI. The integration key is `copilot`; a CLI is not required for IDE setup." スキルは `.github/skills/speckit-<command>/SKILL.md` に入り、チャットで `/speckit-specify` のように呼ぶ。"These are agent skills, not terminal commands." — [docs/integrations/copilot.md](https://github.com/github/spec-kit/blob/main/docs/integrations/copilot.md)
- 複数のエージェントを使うチーム向けに `specify init my-project --integration none`（エージェントに依存しない足場だけ）がある（2026年10月に追加）— docs/integrations/index.md、newsletters/2026-October.md
- 2025年9月の GitHub Blog は "GitHub Copilot, Claude Code, and Gemini CLI" の3つを挙げていた。
- 件数の推移（メンテナーのニュースレター）: 8月末の 1.0.0 のドキュメントで38件、10月の組み込みカタログで43件（うち `none` は非エージェント）— newsletters/2026-August.md、2026-October.md。公式サイトの検索結果の要約には "30 integrations" の古い記述も見られる（2026年12月の docs/index.md は43）。

### Inferences
- 読む人の環境（VS Code と Copilot CLI）は、どちらも `copilot` の integration でカバーされると読める。CLI と IDE の違いで必要な操作が変わるかは `copilot.md` で確認が必要。

### Gaps
- 各エージェントの機能差（スキル対応の有無など）は、個別ページを確認していない。

## 5. 利用の広がり（スター、フォーク、コントリビューター）

### Takeaway
スターは2026年12月4日に約15万3800、フォークは約1万3800（リポジトリ内のニュースレターの記載）。コントリビューターは公式ドキュメントで「320+」。ライブの値は API が使えず、12月19日の値は確認できなかった。

### Cited Findings
- "On December 4, the public Spec Kit repository had about **153,800 stars** and **13,800 forks**." — [newsletters/2026-November.md](https://github.com/github/spec-kit/blob/main/newsletters/2026-November.md)（メンテナーが書いた月次記録。GitHub の値を引いたものと推測されるが、取得方法は記載なし）
- スターの推移（同ニュースレターの各月の記録）: 2026年2月末 約7.1万（フォーク 6,000超）、8月初 124,655、8月末 約13.2万、10月1日 139,708（フォーク 12,517）、10月29日 143,888（フォーク 12,881）— newsletters/2026-February.md、2026-August.md、2026-October.md
- 公式ドキュメントのトップの統計: "147K+ GitHub stars"、"320+ Contributors"、"43 Integration options"、"186 Community extensions"、"42 Community presets"（更新が遅れており、スターは12月4日の値より古い）— [docs/index.md](https://github.com/github/spec-kit/blob/main/docs/index.md)
- コミュニティのカタログ（11月のニュースレター）: 拡張 185→205、プリセット 42→44、ワークフロー 2→5、バンドル 3→5（v1.2.5 から v1.4.5）— newsletters/2026-November.md
- README の「In the news」に、2026年11月の第三者の記事が5件載っている（11月17〜30日。ブログ、個人の記事が中心）。GitHub 公式が示す利用者数やダウンロード数の数値は見つからなかった — README
- 第三者の評価（反証側）: 8月のニュースレターは、「重い（文書が多い）」「誰が仕様を検証するのか」という批判が増えたこと、Martin Fowler の「1つの仕様に8つ以上の Markdown ファイル」という指摘を記録している。11月の LogicStar の比較（1つのコードベース、1つの機能、AI を併用した採点）では、`converge` が実際の不具合を1件検出し、仕込んだ乖離を6回中6回検出した — newsletters/2026-August.md、2026-November.md（二次的な要約。原典は未確認）

### Inferences
- スター数は短期間で急増した（8月初 約12.5万 → 12月初 約15.4万）。ただしスターは関心の指標で、利用の実態は示さない。「広く使われている」と書くなら、スターと、拡張・コミュニティの規模（コントリビューター 320+、拡張 205）を分けて書くのがよい。

### Gaps
- 2026年12月19日のスター数、フォーク数、コントリビューター数（API が 403）。資料に書く前に、GitHub のページを人が開いて確認する必要がある。
- GitHub 公式の利用規模の数値（ダウンロード数、利用組織数）は見つからなかった。
- 第三者の批判の原典（Martin Fowler の記事、LogicStar のブログ）は、この調査では原文を確認していない。

## 6. 向いている場面

### Takeaway
公式は、グリーンフィールド（新規）、ブラウンフィールド（既存コードへの機能追加）、モダナイゼーション、探索的な試行の4つを示す。既存プロジェクト向けの採用ガイドもある。

### Cited Findings
- 公式ドキュメント `how-to/sdd.md` の表: **0-to-1 Development ("Greenfield")**: Generate from scratch。**Creative Exploration**: Parallel implementations。**Iterative Enhancement ("Brownfield")**: "Add features iteratively"、"Modernize legacy systems"、"Adapt processes" — [docs/how-to/sdd.md](https://github.com/github/spec-kit/blob/main/docs/how-to/sdd.md)
- GitHub Blog（2025年9月）: グリーンフィールド（zero-to-one）、ブラウンフィールド（"Feature work in existing systems (N-to-N+1)"）、レガシーのモダナイゼーション（仕様が、失われたビジネスロジックを捉える）（WebFetch の要約）
- 既存プロジェクトへの導入: "You do not need to recreate an existing system from specifications before using Spec Kit. Initialize the repository in place, capture the rules that matter, and use the workflow for the next bounded change." 手順は、(1) 差分を確認できるブランチで `specify init --here --force --integration <key>`、(2) 既にある原則で `/speckit-constitution`、(3) 範囲の限られた最初の変更を選ぶ。"It does not rewrite your application or infer specifications for existing behavior." — [docs/how-to/existing-projects.md](https://github.com/github/spec-kit/blob/main/docs/how-to/existing-projects.md)
- 入口は SDD に限らない。修理（バグ修正）はコアの流れを先に行わなくてよく、アイデア評価はソースコードがなくてもよい — README
- Microsoft Learn の中級のモジュールは、企業のブラウンフィールドを対象にしている（上記）。

### Inferences
- 組み込み機器の既存コードへの適用は、ブラウンフィールドの導入ガイドが近い。ただし、C のファームウェアや、ビルドやテストが実機に依存する場合の事例は、この調査では見つからなかった。

### Gaps
- 組み込み、C/C++、ハードウェア依存の開発での Spec Kit の事例は未調査（別の調査の担当範囲）。

## 7. ロードマップ・今後の予定

### Takeaway
公式のロードマップ（README やドキュメント）は見つからなかった。リポジトリ内の月次ニュースレターに「Roadmap」の節があるが、メンテナーの「提案と PR の例」で、約束ではないと明記されている。

### Cited Findings
- 公式ドキュメントのトップ、README には、ロードマップの記述がない（WebFetch で確認。README の全文検索でも `roadmap` に該当なし）。
- 2026年10月のニュースレターの「Roadmap」の冒頭: "A sampling of substantive work that was open or merged but not yet released at the October 31 boundary — public proposals and pull requests, not commitments" — [newsletters/2026-October.md](https://github.com/github/spec-kit/blob/main/newsletters/2026-October.md)
- 確定している予定: v1.5.1 の変更履歴の "PowerShell 5.1 support is deprecated. The next minor release will require PowerShell 7 or later."（次のマイナーリリースで PowerShell 7 以上が必須になる）— CHANGELOG.md
- 11月のニュースレターにも Roadmap の節がある。内容は未確認（`ls newsletters` で 2026-November.md の存在は確認済み）。

### Gaps
- 12月のニュースレターは未公開（11月までのみ）。11月の Roadmap の節を読んでいない。
- GitHub 公式の公開ロードマップ（GitHub Public Roadmap）に Spec Kit があるかは未確認。

## 8. 「有用で広く使われている」の裏付けと反証

### Takeaway
裏付けは多い（スター15万、43のエージェント、拡張205、コントリビューター320+、Microsoft Learn の教材、頻繁なリリース）。反証は、停止や非推奨ではなく、「重い」「仕様を誰が検証するか」という批判と、スターが利用の実態を示さないこと。

### Cited Findings
- 裏付け: 上記のスター・拡張・コントリビューターの数、Microsoft Developer Blog の2回の記事（2025年9月、2026年6月）、Microsoft Learn の2モジュール（2026年10月28日更新）、約3日に1回のリリース。
- 裏付け（Microsoft の事例）: 2026年6月の Microsoft Developer Blog は、ブラウンフィールドの案件で新しい資産の種類の追加が2〜3週間から数日になったと述べる（1件の記述。条件や測定方法は未確認）。
- 反証・留意: SUPPORT.md は "as time permits" と書き、保証をしない。サポート方針の Python は best-effort。公式ドキュメントに "Experimental Goals" が残る。拡張・プリセットのカタログは "Catalog listings are not audits or endorsements, so review community source code before installing or running it."（README）。ニュースレターは、批判（重い、誰が仕様を検証するか）を記録している（二次的）。
- 開発の停滞・非推奨を示す記述は、リポジトリ、ドキュメント、ブログのいずれにも見つからなかった。

### Gaps
- 第三者による批判（Martin Fowler の記事など）の原文の確認。独立した利用調査（Stack Overflow などでの Spec Kit の利用率）は、この調査では探していない。

## 補足: 資料を書くときの確認が必要な点
- 2026年12月19日のスター数・フォーク数・コントリビューター数は、GitHub のリポジトリのページで人が確認する（API が使えなかった）。
- WebFetch の要約から取った GitHub Blog と Microsoft Developer Blog の引用は、原文のページで再確認する。
- 2025年9月の記事のコマンド名・手順は古い可能性が高い。現行の手順は README と `docs/quickstart.md` を使う。
