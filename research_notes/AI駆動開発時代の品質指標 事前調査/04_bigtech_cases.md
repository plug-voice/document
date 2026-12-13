# 大手テック企業（Google、Microsoft、Meta、Amazon・AWS、GitHub）の AI 駆動開発と品質指標・判定の仕組みの変化

調査日: 2026年12月13日。ツール呼び出しの上限（約15回）のため、一次情報の原文を取得できたものと、検索結果の要約だけのもの（要確認）を分けて記す。
確認状況の凡例: 【原文確認】= ページを取得して原文を確認。【検索要約のみ】= 検索結果の要約でしか見ていない。報告書に使う前に原文で確かめること。
全体の所見（先に）:
- 「品質指標をどう変えたか」を各社が自社の言葉で明示した一次情報は、今回の範囲では Meta（DRS）だけだった。他社は「生産性・速度の指標」の話が多く、品質の判定の仕組みの変更として書ける具体性があるのは Meta と、部分的に Microsoft、AWS。
- ゾーン分析（レビュー密度、指摘率、試験密度、誤り検出率）を名指しで破綻と述べた資料は見つからなかった。

## Meta：変更のリスクを AI で予測し、出荷・コードフリーズの判定に使う

### Takeaway
Meta は、変更ごとの「事故を起こす確率」を LLM で予測する Diff Risk Score（DRS）を、コードフリーズの判定に使っている。「規模あたりの密度」ではなく「変更ごとのリスク」で出荷を判定する仕組みの、最も具体的な事例。ただし、AI が書いたコードのリスクに限った記述ではなく、人が書いた変更を含む全変更が対象。

### Cited Findings
- 【原文確認】DRS は「predicts the likelihood of a code change causing a production incident」で、「Built on a fine-tuned Llama LLM」。コードとメタデータからリスクスコアを出し、危険なコード断片を示す。公表日 2025年8月6日（6か月超前。後述の通り、2026年の新しい一次情報は見つからなかった）。 — [Meta Engineering, "The state of the research"（DRS の記事）](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/)
- 【原文確認】コードフリーズへの使い方: 繁忙期（Cyber 5 など）に全体を凍結する代わりに「letting developers land lower-risk changes during these periods」。同記事は DRS が「helped us eliminate major code freezes」と述べる。 — 同上
- 【原文確認】数値（Meta という組織の発表）: 2024年のパートナーイベントで「10,000+ code changes」が、フリーズ中に出荷できた（従来は出荷できなかった）。生産への影響は「minimal」。リスクツールのユースケースは「19 use cases」。精度・再現率などのモデル評価指標は、この記事には書かれていない。 — 同上
- 【原文確認】今後: 設定変更のリスクへ拡大（「we will expand beyond code change risk to configuration change risk」）、AI エージェントによるリスク低減の変更の自動生成、リスクスコアの自然言語での説明。 — 同上
- 【原文確認】この記事は AI が生成したコードのリスクを特に論じていない（人が書いた diff のリスク評価に AI を使う記述）。 — 同上
- 【検索要約のみ】Mockus と Abreu の論文（コード un-freeze）: 2023年冬のフリーズで、ゲートされた変更は 16% のみ、42% 多くの変更が入り、障害は前年比 52% 減。変更単位のモデルは Meta の本番で使用。 — [Leveraging Risk Models to Improve Productivity for Effective Code Un-Freeze at Scale（FSE 2026 journal-first）](https://conf.researchr.org/details/fse-2026/fse-2026-journal-first/7/Leveraging-Risk-Models-to-Improve-Productivity-for-Effective-Code-Un-Freeze-at-Scale) ／ [PDF](https://mockus.us/papers/UnfreezeMeta.pdf)（原文の引用は未確認。数値は要確認）
- 【検索要約のみ】Abreu の発表資料: リスクの高い上位 5% や 10% の diff だけをゲートする段階的な運用。再現率を優先（optimizing for recall, not precision）。 — [Rui Abreu 発表資料（DPE Summit 2024）](https://dpe.org/wp-content/uploads/2024/06/Rui-Abrei_-Moving-Faster-and-Reducing-Risk_-Using-LLMs-in-Release-Deployment.pdf)（要確認）
- 【検索要約のみ】ACH（Mutation-Guided LLM-based Test Generation at Meta、FSE 2025 Industry）: 7プラットフォームの Kotlin クラス 10,795 件に適用、変異体 9,095、プライバシー強化のテストケース 571 を生成。エンジニアのレビューでの受け入れ率 73%。同論文は TestGen-LLM（カバレッジ重視）との比較で、変異体の検出率が ACH 12〜15%、TestGen-LLM 2.0〜2.4% と報告（二次要約のため要確認）。 — [arXiv 2501.12862](https://arxiv.org/abs/2501.12862) ／ [Meta Engineering 2025年2月5日](https://engineering.fb.com/2025/02/05/security/revolutionizing-software-testing-llm-powered-bug-catchers-meta-ach/)
- Meta の AI が書くコードの割合、AI コードレビューの社内展開の数値は、今回の検索では見つからなかった。

### Inferences
- 読む人（ゾーン分析を使ってきた組み込み開発者）への意味: 「レビュー密度や試験密度の基準値で工程移行を判定する」代わりに、「変更ごとのリスクスコアで、ゲートする変更を絞る」。判定の単位が、規模あたりの密度から、変更ごとの予測リスクに変わる。
- DRS は「人が書いた変更」も含む全変更が対象で、AI 駆動開発での規模あたり指標の失効を直接示した資料ではない。依頼者の主張 (b)(d) の直接の裏付けにはならず、「別の判定方式がある」事例として使う。
- 判定の根拠が機械学習のスコアなので、読む人の環境（安全規格への対応など）で説明責任をどう果たすかは別の問題（資料に書く場合は要検討）。

### Gaps
- 2026年（直近3か月を含む）の Meta の新しい一次情報（DRS の更新、AI コードレビューの指標、AI が書くコードの割合）は、今回の検索では見つからなかった。DRS の記事は2025年8月で、6か月より古い。今も成り立つかの確認（最新の一次情報による）は未了。
- DRS の精度（適合率・再現率）の数値は原文で確認できていない。
- TestGen-LLM の原論文（2024）は未確認。

## Google：AI が書くコードの割合と効果の測り方

### Takeaway
Google は AI が書く新規コードの割合を CEO が公表しているが（75% との報道）、一次情報の原文は取得できなかった。DORA の AI Capabilities Model と 2025 年の報告は、AI 導入でスループットは上がるが配信の安定性は悪化する、という「品質側の反証」を示す。

### Cited Findings
- 【検索要約のみ】Fast Company の報道: Pichai がブログで「新規コードの 75% が AI 生成で、エンジニアが承認」と述べた（前年秋は 50%）。エージェントとエンジニアが行った移行が、1年前のエンジニアだけの場合より 6 分の 1 の時間で完了。取得は 403 で原文を確認できなかった。ブログ記事の URL、公表日、原文は未確認。 — [Fast Company](https://fastcompany.com/91531519/google-ceo-says-75-of-the-companys-code-is-ai-generated)（二次情報）
- 【検索要約のみ】過去の数値: 2024年10月（2024年第3四半期の決算）で「more than a quarter of all new code」、2025年に 30% 超。 — [Fortune 2024年10月30日](https://fortune.com/2024/10/30/googles-code-ai-sundar-pichai/)（二次情報。決算説明会の原文は未確認）
- 【検索要約のみ】DORA 2025（State of AI-assisted Software Development、2025年9月23日公開）: 約 5,000 人の調査。90% が仕事で AI を利用。AI の利用はソフトウェアの配信スループットと関連（前年の結果から逆転）が、配信の安定性（software delivery stability）とは負の関係が続く。AI Capabilities Model は7つのケイパビリティ（組織の AI への方針、健全なデータ、ユーザー中心、質の高い内部プラットフォームなど）。 — [DORA AI Capabilities Model](https://dora.dev/ai/capabilities-model) ／ [Google Cloud ブログ](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model) ／ [2025 DORA 報告](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)（原文の引用は未確認。公表は2025年9月で、6か月超前）
- Google 社内のコードレビューや品質判定の変化、社内の生産性研究（論文）の具体は、今回の検索では見つからなかった。

### Inferences
- DORA の「スループットは上がるが安定性は下がる」は、AI 導入で品質が下がる側の反証として使える。依頼者の主張 (e) の「世界中の企業で起きている」の裏付け候補。ただし調査は自己申告のアンケートで、組み込み開発に限らない。
- 「AI が書く割合」を CEO が指標として発表しているが、Google がそれを品質の指標として使っているわけではない。割合が品質を示さないことの問題に Google が触れた一次情報は、確認できていない。

### Gaps
- Pichai の発言の原文（一次情報）、公表日。
- Google の社内の品質判定（コードレビュー、ゲート）の変更。
- DORA 2025 報告書の原文引用（安定性が悪化する記述）。
- 直近3か月（2026年9〜12月）の Google・DORA の新しい情報（2026年版の DORA 報告の有無）。

## Microsoft：AI コードレビューの社内展開と、プルリクエスト数の指標

### Takeaway
Microsoft は、AI コードレビューを社内の 90% 超のプルリクエストに展開した（品質の指標は完了時間で、欠陥率ではない）。2026年の論文は、エージェント導入でマージ数は約 24% 増えたが、品質の指標は報告していないと明記している。

### Cited Findings
- 【原文確認】AI コードレビューは社内実験から拡大し「scaled to support over 90% of PRs across the company」、影響は「more than 600K pull requests per month」、「5000 repositories onboarded」。効果の指標は「10 – 20% median PR completion time improvements」（初期採用リポジトリ、「Per early experiments and data science studies」）。欠陥率や障害件数などの品質指標は書かれていない。基準の期間は不明。レビューは PR 作成後数分で行われ、「The author remains in control」。公表日 2025年7月14日（6か月超前）。 — [Microsoft Engineering Blog, Enhancing Code Quality at Scale with AI-Powered Code Reviews](https://devblogs.microsoft.com/engineering-at-microsoft/enhancing-code-quality-at-scale-with-ai-powered-code-reviews/)
- 【原文確認（要旨のみ）】2026年7月1日の arXiv 論文「Adoption and Impact of Command-Line AI Coding Agents: A Study of Microsoft's Early 2026 Rollout of Claude Code and GitHub Copilot CLI」（Murphy-Hill、Butler、Savelieva）。数万人のエンジニアを対象に、導入者は「roughly 24% more pull requests」をマージし、4か月続いた。著者は「a merged PR is not the same as the value it delivers」と認めている（取得結果の要約による。原文の語は要確認）。欠陥率やリバートなどの品質指標は要旨にない。 — [arXiv:2607.01418](https://arxiv.org/abs/2607.01418)
- 【検索要約のみ・二次情報】TechRepublic の報道は、人のレビューを1回以上受ける PR の割合が 89% から 68% に低下、自動 AI レビューの割合が約 19% から 84% に上昇、レビュアー1人あたりの負荷が約 2 倍、AI 作成の PR は最初の人のレビュー後のマージが約 20% 長い、と報じている。論文の要旨には出ておらず、原文（本文）で確認できていない。TechRepublic は 403 で取得できなかった。 — [TechRepublic](https://www.techrepublic.com/article/news-ai-coding-agents-microsoft-pull-requests/)（要確認。使うなら論文の本文で確かめる）
- 【検索要約のみ】2026年6月25日の Microsoft の記事は、レビューによる完了時間の短縮を「more than 10%」と、より保守的に書いている。 — [Microsoft Developer Blog](https://developer.microsoft.com/blog/learn-from-microsoft-transform-software-development-through-an-agentic-platform/)（要確認）
- 【検索要約のみ】Azure Repos 向けの Copilot コードレビュー（2026年8月26日公開プレビュー、9月30日更新）。 — [Microsoft DevOps Blog](https://devblogs.microsoft.com/devops/copilot-code-reviews-for-azure-repos-public-preview/)（内容は未確認）
- SPACE フレームワークの AI 時代への更新、社内でエージェントが作る PR の割合は、今回の検索では見つからなかった。

### Inferences
- 「人のレビューを受ける割合が下がり、AI レビューが上がる」（二次情報のとおりなら）は、レビュー密度（人が規模あたりに何件レビューしたか）という指標の意味が変わる例。ただし原文確認が前提。
- Microsoft の指標は PR 数・完了時間で、品質の指標ではない。「品質を測る新しい指標」の事例としては弱い。ゾーン分析の代替としては使えない。

### Gaps
- 論文の本文での、レビュー割合、品質指標の記述。
- Microsoft 内部で AI が書くコードの割合（Nadella は公の場で「20〜30%」と述べたとされるが、今回は確認していない）。
- SPACE の更新。

## Amazon・AWS：AI-DLC と Kiro の仕様駆動開発

### Takeaway
AWS は AI-DLC で、スプリントやエピックを bolt（時間〜日単位）と Unit of Work に置き換え、各段階で人が承認する開発プロセスを定義している。re:Invent 2026 では、品質の確認として、AI の出力を人の基準で評価する原則と、バグ検出ツール Project C2 を発表した。ただし、品質の指標を数値で再定義した資料は見つからなかった。

### Cited Findings
- 【検索要約のみ】AI-DLC の概要: AI が計画、コード、テストを作成し、チームは要件の明確化、出力のレビュー、重要な判断の承認を行う。sprint を bolt（時間〜日単位）に、epic を Units of Work に置き換える。インセプションは Mob Elaboration、構築は Mob Construction。各段階で人が確認・承認してから進む。 — [AWS DevOps Blog, AI-Driven Development Life Cycle](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle)（原文は取得できていない。公表は2025年とみられるが日付未確認）
- 【確認できた範囲】「Open-Sourcing Adaptive Workflows for AI-DLC」の記事は取得したが本文が取れず、題名だけを確認。 — [AWS DevOps Blog](https://aws.amazon.com/blogs/devops/open-sourcing-adaptive-workflows-for-ai-driven-development-life-cycle-ai-dlc)
- 【検索要約のみ・批判】Scrum.org の記事は、AI-DLC のイベントは内部で完結し、市場に対する検証が欠けると批判。 — [Scrum.org](https://www.scrum.org/node/109415)（二次情報。反証として扱う）
- 【原文確認】re:Invent 2026 の開発者キーノートの要約（公表 2026年12月1日）: Project C2 は「Neurosymbolic bug-finding tool combining AI models with automated reasoning and formal verification」（限定プレビュー）。「Uncovered ~800 reproducible bugs across 22 open-source databases/storage systems and internal AWS services」。Shared Kiro Crew は「share a single workspace with unified memory, skills, and schedules」。Frontier Engineering Principles の 7 番「Hold AI output to human standards」。Verify の段階で、エージェントの提案をコンパイルとテストで確認してから実行。この要約に AI-DLC と仕様駆動開発の言及はない。 — [AWS Builder Center, AWS re:Invent 2026 Developer Keynote Summary](https://builder.aws.com/content/3MsIQec1vwURs3IblKFzHfWgzIQ/aws-reinvent-2026-developer-keynote-summary)（AWS 公式サイトではなくコミュニティ向けの Builder Center の記事。AWS の公式発表の原文は未確認）
- 【検索要約のみ】Kiro と AI-DLC の1年の振り返り記事。 — [AWS Builder Center](https://builder.aws.com/content/3M3Jig3ZQGHwjbYJKuZSuB45B10/from-reinvent-2025-to-reinvent-2026-what-one-year-of-kiro-and-ai-dlc-reveals-about-the-current-state-and-next-step-of-agentic-engineering)（内容は未取得。再確認が必要）
- Amazon Q Developer の Java 移行の数値、Kiro の仕様駆動開発の公式ドキュメントは、今回確認していない。

### Inferences
- AI-DLC の「各段階で人が承認する」は、ウォーターフォールの工程移行の判定と対応づけられる。ただし、判定を何の指標で行うかは、確認できた資料に書かれていない。読む人にとっての「何を測る代わりに何を測るか」は、AWS では「密度の数値」ではなく「人の承認と、コンパイル・テストによる自動検証」と読める（推測）。
- Project C2 は「バグを見つけた件数」という成果の指標で、規模あたりの密度ではない。

### Gaps
- AI-DLC の公式ホワイトペーパー、承認の基準（ゲート）の具体、公表日。
- AWS 公式（aws.amazon.com）の re:Invent 2026 発表の原文。
- Amazon 社内の AI 活用の数値と、品質の確認方法。

## GitHub：Copilot メトリクスの限界と、効果測定の推奨

### Takeaway
GitHub は、Copilot のメトリクスに受け入れ率などを使い、そのデータの対象外（エージェント編集、CLI、コードレビューなど）を明記している。受け入れ率を品質の指標としては扱っておらず、開発者へのアンケートと組み合わせることを推奨している。

### Cited Findings
- 【原文確認】展開ガイドの推奨指標: 総アクティブユーザー、日次アクティブユーザー、エージェントの採用、受け入れ率（「Percentage of Copilot suggestions accepted」）、言語・モデルの利用。受け入れ率は、価値と信頼の肯定的な兆候として書かれ、限界の記述はない。「Combining usage metrics with developer feedback gives the most complete view of Copilot's impact.」。Copilot Chat（GitHub.com）、モバイル、Copilot コードレビュー、Copilot CLI の利用は「is not included in dashboard data」。アクティブユーザー数は「not how deeply」を示す。 — [GitHub Docs, Measure success](https://docs.github.com/en/copilot/tutorials/roll-out-at-scale/measure-success)
- 【検索要約のみ】Copilot usage metrics の仕様: エージェント・Edit モードの変更は suggested の指標に含まれない（提案から受け入れへの流れにならないため）。受け入れ率は code_acceptance_activity_count を code_generation_activity_count で割ったもの。解釈の文書では「単独の数値に注目せず、複数の信号のパターンを見る」。パブリックプレビュー。 — [GitHub Docs, Copilot usage metrics](https://docs.github.com/en/copilot/concepts/copilot-usage-metrics/copilot-metrics) ／ [Interpret Copilot metrics](https://docs.github.com/en/copilot/reference/copilot-usage-metrics/interpret-copilot-metrics)（原文の引用は未確認）
- 【原文確認】GitHub Universe 2026（2026年10月28日、Jay Parikh の記事）: 「Copilot code review Max, which posted the highest F1 score on ReviewBench for high-severity issues」。Lite、Balanced、Max の3段階。品質の目標は「make completed work secure by default and catch bugs before they ship」だが、具体的なマージの制御は書かれていない。エージェントが作る PR の割合の数値は、この記事にない。 — [GitHub Blog, GitHub Universe 2026: Evolving every layer of the stack](https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/)
- 【検索要約のみ・二次情報】TNW の見出しは「agents start 40% of pull requests」。根拠は確認できていない。GitHub は2025年の Octoverse で「17% → 40% 超」の数値を示していたとされる（CLAUDE.md の別資料の前提に記載。今回は再確認していない）。 — [TNW](https://thenextweb.com/news/github-universe-copilot-fusion-octoverse-agents)（要確認）
- 「engineering system success playbook」は、検索では見つからなかった。

### Inferences
- 受け入れ率は「提案を受け入れたか」を測るもので、エージェントが自律的に作業する場合（受け入れの操作がない）には成り立たない、と GitHub 自身が文書で示している（エージェント編集は対象外）。依頼者の主張 (b) の「AI 駆動開発で従来の指標が意味をなさなくなる」の、指標側の根拠として使える。
- Copilot コードレビューの評価に F1 スコア（ReviewBench）を使っているのは、「レビューの質を、指摘の適合率と再現率で測る」考え方で、レビュー指摘率（件数あたり）とは異なる。

### Gaps
- GitHub の「engineering system success」関連の一次情報（存在しない可能性を含めて未確認）。
- GitHub 公式の、AI が書いたコードの量を指標にすることへの警告。
- Octoverse 2026 の数値の原文。

## 各社が、コード量・AI 生成の割合を指標にすることの問題に触れているか

### Takeaway
今回確認できた一次情報では、Microsoft の論文（「a merged PR is not the same as the value it delivers」）と、GitHub のガイド（アクティブユーザー数は利用の深さを示さない）が、数量の指標の限界に触れている。Google の AI 生成の割合の発表には、限界への言及を確認できなかった。

### Cited Findings
- 【原文確認（要旨）】Microsoft の論文: 「a merged PR is not the same as the value it delivers」。 — [arXiv:2607.01418](https://arxiv.org/abs/2607.01418)
- 【原文確認】GitHub: アクティブユーザー数は「not how deeply」。 — [GitHub Docs, Measure success](https://docs.github.com/en/copilot/tutorials/roll-out-at-scale/measure-success)
- 【検索要約のみ】Microsoft Learn の研修教材は、Copilot がバグを含むコードを提案することがあるとし、受け入れを正しさの代わりにしないよう述べる。 — [Microsoft Learn](https://learn.microsoft.com/en-us/training/modules/developer-use-cases-for-ai-with-github-copilot/5-understand-limitations-measure-impact)（要確認）

### Inferences
- 各社とも、AI 生成の割合は「採用の度合い」の指標として使い、品質の指標とは別に扱っている。

### Gaps
- Google、AWS、Meta が、AI 生成の割合や規模あたりの指標の限界に触れた一次情報は、探した範囲では見つからなかった。

## 依頼者の主張 (b)〜(f) の裏付けと反証

### Takeaway
(b) 規模あたりの指標が意味をなさない、(c) 基準値の見直しが必要、(d) ゾーン分析の破綻、を直接述べた一次情報は、探した範囲で見つからなかった。(e) と (f) は、「配信の安定性の悪化」（DORA）と「リスクに基づく判定」（Meta）で間接的に裏付けられる。

### Cited Findings
- (e) の裏付け: DORA 2025 は、AI 利用は配信の安定性と負の関係が続くとする。 — [DORA](https://dora.dev/ai/capabilities-model)（【検索要約のみ】）
- (f) の裏付け: Meta は変更ごとのリスクで判定し、フリーズの 10,000 件超の変更を出荷（組織の発表）。 — [Meta Engineering](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/)（【原文確認】）
- (f) の裏付け: Microsoft は AI レビューを 90% 超の PR に展開し、AI レビューの割合が上がったとされる（二次情報）。 — 上記
- (b)(c)(d) の反証になりうる点: 今回の事例で、Meta は「規模あたりの密度」を新しい基準で置き換えたとは述べておらず、リスクスコアを追加している。従来の指標を維持している事例（品質が下がっていない、指標を維持）は、確認できなかった。
- 反証の探索範囲: 各社の公式ブログ、公式ドキュメント、arXiv の要旨。ゾーン分析、レビュー密度、試験密度などの語での直接検索はしていない（上限のため）。

### Inferences
- 依頼者の (b)(c)(d) は、大手テック企業の事例から直接の裏付けを引けない。日本の組み込み分野の資料（別の調査担当）か、本調査の追加検索が必要。大手テック企業は、そもそもウォーターフォールのゾーン分析を使っていないため、「ゾーン分析が破綻した」と述べる一次情報は出にくい。
- 章にするなら、「判定の単位を変えた」Meta を主、AWS（人の承認とコンパイル・テストの検証）と GitHub（受け入れ率の限界）を従にする構成が、確認できた事実と整合する。

### Gaps
- 直近3か月（2026年9〜12月）の一次情報は、AWS re:Invent 2026（Builder Center 経由）と GitHub Universe 2026 だけ確認できた。ほかの項目は未確認。
- 次の追加調査の候補: (1) Pichai のブログの原文、(2) arXiv:2607.01418 の本文（人のレビュー割合の原文）、(3) AI-DLC のホワイトペーパー、(4) DORA 2025 の原文引用、(5) DRS の FSE 2026 論文の原文、(6) Meta の2026年の新しい発表。
