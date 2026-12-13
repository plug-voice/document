# AWS・Microsoft・GitHub の深掘り調査：AI 駆動開発での工程の区切りと品質の判定・測り方

調査日: 2026年12月13日。前回ノート 04_bigtech_cases.md の【検索要約のみ】項目を原文で確かめた。
凡例: 【原文確認】= ページ本文を取得して確認。【検索要約のみ】= 検索結果の要約だけ。【原文確認（要旨）】= arXiv の HTML 版の取得結果（要約モデル経由）で確認し、PDF 本文は読めていない。
全体の所見（先に）:
- 前回ノートの「Microsoft 論文に人のレビュー 89%→68%、AI レビュー 19%→84% がある」は、論文 arXiv:2607.01418 の本文に見つからなかった。Microsoft の数値ではない可能性が高い（下記）。資料に使わない。
- AWS の AI-DLC は「規模あたりの密度」を測る代わりに、各段階で人が検証して承認する流れを定義している。品質の指標を数値で定義した記述は、取得できた原文にない。ゾーン分析の破綻を述べた一次情報は、今回も見つからなかった（探した範囲: AWS・Microsoft・GitHub の公式ブログ、公式ドキュメント、arXiv）。

## 1. AWS AI-DLC：フェーズ、bolt、人の承認、品質の確認、ウォーターフォールとの違い

### Takeaway
AI-DLC は Inception、Construction、Operations の3フェーズを、「AI が計画を作り、確認事項を人に聞き、人が検証してから実装する」流れで回す。sprint は bolt（時間〜日単位）に、epic は Unit of Work に置き換わる。品質の指標を数値で決めた記述は、原文にない。

### Cited Findings
- 【原文確認】公表日 2025年7月31日、著者 Raja SP（AWS の Principal Solutions Architect）。「AI creates a plan, asks clarifying questions to seek context, and implements solutions only after receiving human validation, repeats rapidly for every SDLC activity」。 — [AWS DevOps Blog, AI-Driven Development Life Cycle: Reimagining Software Engineering](https://aws.amazon.com/blogs/devops/ai-driven-development-life-cycle/)
- 【原文確認】3フェーズ: Inception は「AI transforms business intent into detailed requirements, stories and units through “Mob Elaboration” – where the entire team actively validates AI’s questions and proposals」。Construction は「AI proposes a logical architecture, domain models, code solution and tests through “Mob Construction” – where the team provides clarification on technical decisions and architectural choices in real time」。Operations は「AI applies the accumulated context from previous phases to manage infrastructure as code and deployments, with team oversight」。「Each phase provides richer context for the next」。 — 同上
- 【原文確認】用語: 「Traditional ‘sprints’ are replaced by ‘bolts’ – shorter, more intense work cycles measured in hours or days rather than weeks; Epics are replaced by Units of Work」。 — 同上
- 【原文確認】人の役割: 「AI systematically creates detailed work plans, actively seeks clarification and guidance, and defers critical decisions to humans」。計画・要件・設計の成果物はプロジェクトのリポジトリに保存し、セッションをまたいで文脈を引き継ぐ。 — 同上
- 【原文確認】品質について書かれた内容は定性的: 「AI enhances quality by consistently applying organization-specific standards – your coding practices, design patterns, and security requirements – while generating comprehensive test suites. This end-to-end AI integration improves coherence and traceability from requirements to deployment.」。欠陥率、レビュー密度などの数値指標、合格基準の記述はない。 — 同上
- 【原文確認】既存の2つの使い方への評価: AI-assisted と AI-autonomous の「Both these approaches have produced suboptimal results in terms of velocity and software quality that AI-DLC aims to address」。 — 同上
- 【原文確認】ウォーターフォールとの比較の記述は、この記事にない。比べているのは Agile 用語（sprint、epic）。 — 同上
- 【原文確認（READMEの要旨）】aidlc-workflows リポジトリ（MIT-0、バージョン 2.12.0）: 「5 phases and 33 stages from initialization through operation」、「Human approval gates and source-bound review evidence」、AI は「stops at approval gates before moving forward」。14 エージェント（領域の専門 11、レビュー 2、構成 1）、監査証跡「145-event audit trail」。取得結果の要約のため、フェーズ名と承認ゲートの具体は未確認。 — [awslabs/aidlc-workflows](https://github.com/awslabs/aidlc-workflows)（最終更新日は取得できず）
- 【検索要約のみ】builder.aws.com の記事が、Gate A（Inception: 意図・範囲・成功基準）、Gate B（Construction: アーキテクチャの方向、完了の定義、テスト戦略）、Gate C（Operations: デプロイ準備のチェックリスト）の3つのゲートを提案している。AWS の正式な仕様ではなく、記事の筆者の提案。 — [AWS Builder Center, SDLC Who? Meet AI-DLC](https://builder.aws.com/content/376vNVPtBqlCvqIjHPub8iPBSxa/sdlc-who-meet-ai-dlc-the-new-build-loop)
- 【検索要約のみ・批判】Scrum.org の記事は、AI-DLC のイベントは内部で完結し、市場に対する検証が欠けると批判。 — [Scrum.org](https://www.scrum.org/node/109415)
- 【原文確認】Astemo（車載部品のメガサプライヤー）の事例。公表日 2026年7月28日、著者 山崎 徹。2026年6月10〜12日に開催した3日間の「AI-DLC UnicornGym」に、SDV ソリューション開発本部と技術開発本部の44名、7チームが参加。テーマに「組込みソフトウェアのモデル解析」「テスト仕様書の自動生成」を含む。
  - 「人間の役割は「コードを書く」から「レビューと意思決定」に変わり、AI の成果物を次々にジャッジしていきます。AI の実装スピードが速いため、むしろ人間同士の認識合わせや意思決定がボトルネックになる場面もありました。」
  - 数値（AWS Japan の記事による報告）:「3 日間で 9 マイクロサービス / 4,500 行超 / 174 コミット / 76 PR」、「開発スピード 約200 %向上」（算出方法は記事になし）。アンケートの推奨度 4.88/5.0。あるチームがワークショップの翌週に本番リリース。
  - 学び: 「設計判断は人間が握る」「インセプションの質が全てを決める」。「③ 自動車業界の品質基準との共存は次の論点 — 自動車固有のプロセスゲートに対して、AI-DLC の学びを活かすために、パイロットプロジェクトを通じて段階的に評価を進めたい」。
  - 読む人に近い事例だが、品質の指標やゲートの変更は、まだ決まっていない（「次の論点」）。 — [AWS Japan ブログ, Astemo の AI-DLC UnicornGym](https://aws.amazon.com/jp/blogs/news/astemo-ai-dlc/)
- 【検索要約のみ】日本企業の導入事例（AWS Japan 公式ブログ。いずれも体験会・ワークショップの報告で、本番導入後の品質の数値ではない）: 2026年1月の合同 AI-DLC Unicorn Gym（日立産業制御ソリューションズ、三菱電機ビルソリューションズ、DNP、TOPPAN など11社・87名。日立産業制御の参加者が「従来3人月規模の開発を2日間で動くものに」と報告）、東京海上日動システムズ、富士通（2026年3月）、ブラザー工業（2026年2〜3月）、日立グループ（2026年5月）、タイミー。 — [合同 AI-DLC Unicorn Gym 202601](https://aws.amazon.com/jp/blogs/news/joint-ai-dlc-unicorn-gym-202601)、[Brother](https://aws.amazon.com/jp/blogs/news/brother-ai-dlc-interview/)、[Fujitsu](https://aws.amazon.com/jp/blogs/news/fujitsu-aidlc/)

### Inferences
- 工程の区切りの変え方: 「要件→設計→実装→試験」の工程ごとの判定を、「Inception → Construction → Operations のフェーズごとに、AI の提案を人が検証して承認する」に置き換える。区切りは人の承認で、規模あたりの密度の基準値ではない（原文に基準値の記述がないことからの推測）。
- 「何を測る代わりに何を測るか」は、AWS の原文からは「密度を測る代わりに、各段階の成果物を人が検証して承認する」としか言えない。新しい指標の名前や数値は出てこない。
- Astemo の事例は、組み込み・車載の読者が「自分たちの工程ゲートとどう両立するか」を AWS 自身が未解決としている点で、資料にしやすい。ただし、それは「ゾーン分析の代わりが見つかった」ではなく「まだ決まっていない」という事実。
- AI-DLC の記事の公表は2025年7月で6か月より古い。2026年6〜7月の Astemo 記事と aidlc-workflows の v2.12.0 が、仕組みが今も使われている確認になる。ただし、Astemo 記事の本文に3フェーズの構成（Inception、Construction）が今も使われていることが書かれている。

### Gaps
- AI-DLC ホワイトペーパー（PDF）は未取得。各フェーズの承認基準の原文は未確認。
- aidlc-workflows の5フェーズ・33ステージの名前、承認ゲートの中身。
- 導入後の本番での品質の数値（欠陥率など）を出した日本企業の事例は、探した範囲で見つからなかった。

## 2. AWS re:Invent 2026：AI 生成コードの品質の判定・検証

### Takeaway
re:Invent 2026 の開発者キーノートは、品質の原則として「Hold AI output to human standards」を挙げ、エージェントによるコードレビュー、ファジング、エミュレーター、数学的証明で、速い出荷でも品質を保つとする。Project C2 は AI と形式検証を組み合わせたバグ検出ツール（限定プレビュー）。いずれも数値の品質基準ではなく、検証の手段の発表。

### Cited Findings
- 【原文確認】公表日 2026年12月1日。AWS Builder Center の記事で、フッターに「AWS の意見を反映しない場合がある」と書かれたコミュニティ向けの要約（AWS 公式サイトの発表原文ではない）。 — [AWS re:Invent 2026 Developer Keynote Summary](https://builder.aws.com/content/3MsIQec1vwURs3IblKFzHfWgzIQ/aws-reinvent-2026-developer-keynote-summary)
- 【原文確認】訂正: 前回ノートは「Frontier Engineering Principles の7番」と書いた。実際は全10原則のうちの7番。10原則: 1 Architect, not typist、2 Maximize agent time、3 Build for agents、4 Fast feedback loop、5 Direction over execution（「Execution is cheap, direction is everything」）、6 Code is disposable、7 Hold AI output to human standards、8 Trust boundaries, not agents、9 Agents for everything、10 Tune continuously。 — 同上
- 【原文確認】7番の内容: agentic code reviews、fuzz testing、emulators、mathematical proofs を使い「to maintain quality at high shipping speeds」。欠陥率などの数値、比較データはない。 — 同上
- 【原文確認】1番: 「You define intent, requirements, and acceptance criteria, and you own the final outcome」（要約モデルによる言い換えを含む。原文の語は要確認）。4番: 「Give agents a fast feedback loop」（linters、tests、local stacks で、エージェントが自分で修正する）。 — 同上
- 【原文確認】Project C2（限定プレビュー）: 「neurosymbolic bug-finding tool combining AI models with automated reasoning and formal verification」。Lean と bounded model checking を使う。「uncovered ~800 reproducible bugs across 22 open-source databases/storage systems」と、内部の AWS サービス（Aurora、DynamoDB、EC2）。 — 同上
- 【原文確認】Agent Security Framework の Verify: 「Validate agent proposals before execution」（コンパイル、テスト実行などで確認）。 — 同上
- 【原文確認】Kiro Crew / Shared Kiro Crew は、PR・Issue のトリアージなど長期稼働する専用エージェントの共有ワークスペース。Amazon 社内での AI エージェントの使い方の具体的な記述は、ほぼない。 — 同上
- 【検索要約のみ】「From re:Invent 2025 to re:Invent 2026: what one year of Kiro and AI-DLC reveals」の記事は、今回も未取得。 — [AWS Builder Center](https://builder.aws.com/content/3M3Jig3ZQGHwjbYJKuZSuB45B10/from-reinvent-2025-to-reinvent-2026-what-one-year-of-kiro-and-ai-dlc-reveals-about-the-current-state-and-next-step-of-agentic-engineering)

### Inferences
- 判定の考え方は「出荷の速さに合わせ、人の基準と同じ水準の検証を自動で行う」。測る対象は、規模あたりの密度ではなく、検証手段（レビュー、ファジング、形式検証）を通ったかどうか。
- Project C2 の「約800件のバグ」は、AWS 自身の成果の数値で、AI が生成したコードの品質の指標ではない（対象は既存のデータベースやストレージのバグ）。

### Gaps
- AWS 公式サイト（aws.amazon.com）の re:Invent 2026 発表原文。10原則の原文の言い回し。
- Amazon 社内で AI が書いたコードをどう判定しているか。

## 3. Kiro の仕様駆動開発：要件・設計・タスクと検証のつなぎ方

### Takeaway
Kiro は、EARS 形式の要件から検証可能な「プロパティ」を設計段階で取り出し、タスクの実行でプロパティベーステストを動かす。要件、プロパティ、テストが追跡でき、失敗時は反例を示す。ただし「証明ではなく証拠」と公式が書く。

### Cited Findings
- 【原文確認】Kiro Docs「Correctness」（更新日 2026年8月4日）: 要件は EARS 形式。Kiro は「extracts properties from your EARS-formatted requirements」し、「determines which can be logically tested」。プロパティは全称的な規則（例: 「For any authenticated user and any active listing, the user can view that listing.」）。要件、プロパティ、リンクしたタスクの対応は、プロパティにカーソルを合わせて確認できる。「maintains a clear, traceable link between your requirements and the tests that validate them」。 — [Kiro Docs, Correctness](https://kiro.dev/docs/specs/correctness/)
- 【原文確認】テストが失敗した場合、Kiro は「identifies the specific failure scenario and surfaces it for review」。失敗した入力を最小の再現ケースに縮小（shrinking）し、実装、テスト、要件のどれを直すかを人が決める。 — 同上
- 【原文確認】限界: 「provides evidence of correctness, not a proof」。形式検証ではない。弱い、または誤ったプロパティは通ってしまう。外部サービスや非決定的な動作に依存する要件は、モックや例ベースのテストが必要。 — 同上
- 【原文確認】提供範囲: IDE のみ。CLI、Web、モバイルでは使えない。タスク実行中のプロパティベーステストは、既定で任意。 — 同上
- 【検索要約のみ】3ファイルの構成は requirements.md（何を作るか）、design.md（どう作るか。正しさのプロパティを含む）、tasks.md（実装手順）。出典は個人の記事のため、公式ドキュメントで確認が必要。 — [DEV Community](https://dev.to/olaoluwa_marvellous_18fa1/building-codecrypt-how-kiros-spec-driven-development-changed-my-approach-to-complex-software-2h22)
- 【検索要約のみ】Kiro 公式ブログ「Does your code match your spec?」は Hypothesis を使うと説明。 — [Kiro Blog](https://kiro.dev/blog/property-based-testing/)（本文は未取得）

### Inferences
- 読む人（ウォーターフォールの開発者）には、「要件 → 設計 → 試験」のトレーサビリティを、ツールが保つ仕組みとして説明できる。要件ごとにプロパティができ、プロパティごとにテストがある。試験の「量」（試験密度）ではなく、要件との対応と反例で判定する考え方。
- 「証拠であり証明ではない」と公式が述べている点は、品質を数値で保証できないことの裏付け。

### Gaps
- 公式ドキュメントでの、tasks.md とプロパティベーステストの関係の原文（Spec の概念ページ）。
- AWS 公式ドキュメントでの、プロパティの網羅度を測る指標の有無（今回は見つからなかった）。

## 4. Microsoft：AI コードレビューの続報、論文 arXiv:2607.01418、エージェントの PR の品質の測り方

### Takeaway
Microsoft の公式な数値は、AI コードレビューが社内の PR の 90% をカバーし、完了時間が10%超短くなる、まで。論文はマージ数 +24% を測り、品質は「次の問い」と明記している。エージェントの PR の品質を測った Microsoft の一次情報は、dotnet/runtime の Stephen Toub の記事（人の PR と比べた成功率、リバート率、コメント数）が最も具体的。前回ノートの「人のレビュー 89%→68%」は、この論文には見つからなかった。

### Cited Findings
- 【原文確認】Microsoft Developer Blog（2026年6月25日）: 「our AI code review covers 90% of Microsoft pull requests」、「speeds completion time by more than 10%」。この記事に、品質の測り方の説明、エージェントの PR の件数・結果はない。 — [Microsoft Developer Blog, June 25th, 2026](https://developer.microsoft.com/blog/learn-from-microsoft-transform-software-development-through-an-agentic-platform/)
- 【原文確認】2025年7月14日の記事（前回ノートで原文確認済み）は「scaled to support over 90% of PRs」、「10 – 20% median PR completion time improvements」。2026年6月の記事で、90% のカバーが今も続くこと、短縮の幅が「more than 10%」と控えめな表現になったことを確認した。 — [同上](https://developer.microsoft.com/blog/learn-from-microsoft-transform-software-development-through-an-agentic-platform/)、[Engineering at Microsoft, 2025年7月](https://devblogs.microsoft.com/engineering-at-microsoft/enhancing-code-quality-at-scale-with-ai-powered-code-reviews/)
- 【原文確認（要旨）】arXiv:2607.01418（2026年7月1日提出、Murphy-Hill、Butler、Savelieva）: Section 5.1「CausalImpact estimates a +24.0% lift in PRs/engineer/day over the post-period」（95% CI +14.5%〜+33.7%）。2月は +29.4%、3月1日〜4月29日は +20.0%（区間は重なり、低下は標本誤差の範囲内と論文は述べる）。使う頻度で増え方が変わり、週3日で +15.0%、週5日以上で +50.1%（論文は「an association, not a cause」とする）。ツール別は Claude Code +11.4%、Copilot CLI +24.9%。 — [arXiv:2607.01418 (HTML)](https://arxiv.org/html/2607.01418v1)
- 【原文確認（要旨）】品質について: Section 6 に「we may also miss quality costs such as added complexity」、マージ数は小さく頻繁な PR に有利（「reward small, frequent PRs」）。Section 8 に「The pressing open question is now about quality, whether this added throughput yields better software.」。要旨に「a merged PR is not the same as the value it delivers」。 — 同上
- 【原文確認（要旨）】この論文には、人のレビューを受ける PR の割合、自動 AI レビューの割合、レビュアーの負荷、リバート・バグ・CI 失敗の率の記述が見つからなかった。HTML 版の取得結果は要約モデルを通したもので、PDF 本文（圧縮されて読めなかった）の全文検索はしていない。 — 同上
- 【矛盾】前回ノートの TechRepublic 経由の数値（人のレビュー 89%→68%、自動 AI レビュー約19%→84%、レビュアーの負荷が約2倍）は、今回の検索では、論文と別の「中規模企業の研究」の数値として紹介されていた。論文名・著者・URL は特定できず、Microsoft の数値とは確認できない。TechRepublic は 403 で取得できなかった。 — [検索結果で TechRepublic の記事を確認](https://www.techrepublic.com/article/news-ai-coding-agents-microsoft-pull-requests/)。資料に使わない。
- 【原文確認】エージェント（Copilot coding agent）の PR の品質を測った Microsoft 社員の一次情報: 「Ten Months with Copilot Coding Agent in dotnet/runtime」（2026年3月23日、Stephen Toub、Distinguished Engineer。個人名の記事で、dotnet/runtime というリポジトリ1つの数値）。期間 2025年5月19日〜2026年3月22日。
  - エージェントの PR 878件、マージ535件。成功率（マージ ÷ 決着）67.9%。Microsoft の人の PR は 87.1%（対象の仕事が違う点は記事が注記）。
  - リバート: エージェントの PR は 3/535（0.6%）、エージェント以外は 33/4,251（0.8%）。記事は「統計的に意味のある差ではない」とする。
  - レビューの負担: マージされた PR のコメント数の中央値が 10（人の PR は 7）。21件以上のコメントが付いた割合が 24.5%（人の PR は 15.5%）。
  - 「Standards have not and will not change」、エージェントはツールで、成果物の責任は人が持つ。レビューが律速で、1人が PR を作る速さにレビューが追いつかない。
  - 「Performance claims need evidence」: 性能改善の PR は、ベンチマーク結果がなければマージしない。テストが誤った挙動を固定して偽の安心感を生むことがある。
  - 指示ファイルの整備後、成功率が 38.1% から 69% に上がった。
  — [.NET Blog, Ten Months with Copilot Coding Agent in dotnet/runtime](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)（本文の最後の約16,800字は未読）

### Inferences
- Microsoft の「何を測るか」: 全社では、マージされた PR 数と PR の完了時間（速度の指標）。品質は、論文自身が「未解決」とする。dotnet/runtime の記事は、エージェントの PR を人の PR と同じ尺度（成功率、リバート率、コメント数）で並べて測っており、「規模あたりの密度」とは別の、PR 単位の結果の指標。
- 工程の区切りの変え方としては、Microsoft に「ゲートを変えた」という記述は見つからなかった。人が責任を持つ、基準は変えない、という立場。
- 「AI 生成の割合や PR 数では価値がわからない」と、論文自身が述べている。依頼者の主張（量の指標が意味を失う）の部分的な裏付け。ただし「ゾーン分析の破綻」への言及ではない。

### Gaps
- arXiv:2607.01418 の PDF 本文の全文確認（要旨と HTML 要約まで）。
- 「89%→68%」の出どころ。
- Microsoft が2026年に公表した、エージェントが作る PR の品質の測り方の全社的な公式文書。dotnet/runtime の記事以外は見つからなかった。
- Azure Repos 向け Copilot コードレビュー（2026年8月26日の公開プレビュー）の本文。

## 5. GitHub：Copilot のメトリクスとエージェントの測定、Universe 2026・Octoverse 2026

### Takeaway
GitHub の公式ドキュメントは、メトリクスを単独の目標にしないこと、傾向として読むこと、PR のライフサイクルの指標やアンケートと組み合わせることを求めている。Octoverse 2026 は、エージェントが始めた PR の割合と、2週間以内のマージ率を示すが、どちらも速度と量の指標で、コードの品質ではない。

### Cited Findings
- 【原文確認】GitHub Docs「Interpreting usage and adoption metrics for GitHub Copilot」（日付なし）: 「Do not treat any single value as a target.」、「avoid treating the multiplier as a standalone measure of productivity」、「Industry comparisons show associations, not causation.」、「Use this comparison alongside pull request lifecycle metrics to evaluate overall delivery impact.」、「Consider combining dashboard trends with feedback from surveys or retrospectives」、「Use these reports to understand trends, not to calculate exact adoption rates.」。受け入れ率は「Percentage of suggestions accepted」。このページには、エージェント編集が受け入れ率の対象外であることの記述はなかった（前回ノートの【検索要約のみ】項目は、別ページ copilot-metrics の記述で、未再確認）。 — [GitHub Docs, Interpreting usage and adoption metrics](https://docs.github.com/en/copilot/reference/copilot-usage-metrics/interpret-copilot-metrics)
- 【検索要約のみ】Octoverse 2026（2026年10月28日）: エージェントが始めた PR が9月に40%超（3月は17%）、約1億1千万件。エージェントが関わった PR の2週間以内のマージ率は2月の83%から9月の90%、エージェントが検出されない PR は約86%。検索結果の要約は「速度の指標で、コードの品質ではない」と指摘（報道側の評価）。検出できたエージェントの活動だけの数値。2026年版は公開リポジトリと非公開リポジトリを含み、前年との比較に注意が必要。 — [Visual Studio Magazine, 2026年10月29日](https://visualstudiomagazine.com/articles/2026/10/29/github-octoverse-agents-started-more-than-40-percent-of-september-pull-requests.aspx)（二次情報。403 で本文は取得できず。GitHub の原文は未確認）
- 【原文確認】GitHub Universe 2026（2026年10月28日、前回ノート）: Copilot code review Max が「the highest F1 score on ReviewBench for high-severity issues」。品質の目標は「make completed work secure by default and catch bugs before they ship」。 — [GitHub Blog](https://github.blog/news-insights/company-news/github-universe-2026-evolving-every-layer-of-the-stack/)
- 【原文確認（要旨）】arXiv:2604.00917（2026年4月1日、TU Delft、UC Davis、GitHub の研究者。「Investigating Autonomous Agent Contributions in the Wild: Activity Patterns and Code Change over Time」）は、エージェントの貢献と時間経過のコード変更を調べている。内容の数値は未取得。検索要約は「エージェントのコードは時間とともにチャーンが多い」と述べるが、これは未確認。 — [arXiv:2604.00917](https://arxiv.org/html/2604.00917v1)

### Inferences
- GitHub は、量の指標（受け入れ率、PR 数、マージ率）を、品質の指標として使うことを勧めていない。依頼者の主張のうち「量の指標が品質を表さない」は裏付けられる。
- 代わりに測るもの: 公式ドキュメントが挙げるのは、PR のライフサイクルの指標、アンケート・振り返り。コードレビューの質は F1（指摘の適合率と再現率）で測る。「レビュー指摘率（件数あたり）」とは違う尺度。

### Gaps
- Octoverse 2026 の GitHub 側の原文。
- エージェント編集と受け入れ率の関係を述べる、最新の公式ドキュメント（copilot-metrics ページ）の原文。
- ReviewBench の定義。

## 6. 各社が、コード量・AI 生成の割合・受け入れ率を指標にすることの問題に触れた原文

### Takeaway
Microsoft の論文、Microsoft の dotnet/runtime の記事、GitHub の公式ドキュメント、Octoverse の報道が、量・速度の指標の限界に触れている。AWS は、原文では触れていない。

### Cited Findings
- 【原文確認（要旨）】Microsoft の論文: 「a merged PR is not the same as the value it delivers」。「we may also miss quality costs such as added complexity」。 — [arXiv:2607.01418](https://arxiv.org/html/2607.01418v1)
- 【原文確認】GitHub Docs: 「Do not treat any single value as a target.」 — [GitHub Docs](https://docs.github.com/en/copilot/reference/copilot-usage-metrics/interpret-copilot-metrics)
- 【原文確認】Microsoft（Toub）: マージ数だけでなく、成功率（人の PR の 87.1% との比較）とリバート率で測る。レビューが律速。 — [.NET Blog](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)
- 【原文確認】AWS の記事（AI-DLC、re:Invent 2026 の要約）には、コード量・AI 生成の割合・受け入れ率の限界への言及は見つからなかった。AWS の Astemo 記事の「開発スピード約200%向上」は、算出方法の説明がなく、速度の指標を成果として使っている。 — [Astemo](https://aws.amazon.com/jp/blogs/news/astemo-ai-dlc/)

### Inferences
- 各社は「量・速度は測れる。品質は未解決」という立場で、新しい品質の数値基準を定めたとは述べていない。

### Gaps
- Amazon（AWS）が量の指標の限界に触れた一次情報は、探した範囲で見つからなかった。

## 7. 依頼者の主張の裏付けと反証（章にするかの判断材料）

### Takeaway
「規模あたりのレビュー・試験の品質指標とゾーン分析が破綻し、各社がシフトしている」を直接述べた一次情報は、AWS・Microsoft・GitHub のいずれにも見つからなかった。裏付けられるのは、「量・速度の指標は品質を表さない」（Microsoft の論文、GitHub Docs）と、「人の検証・承認、自動検証を中心に、工程を組み替えた」（AWS の AI-DLC、re:Invent 2026）まで。

### Cited Findings
- 裏付け（部分的）: 上記の 4、5、6 節の引用。
- 反証・留保: (1) Microsoft Toub は「基準は変わらない」と述べ、人のレビューを維持する。(2) Astemo は、車載の工程ゲートとの両立を「次の論点」としており、置き換えは確定していない。(3) AWS の AI-DLC は、2025年7月の記事から、品質の数値基準を定義していない。(4) 大手テック企業はゾーン分析のような規模あたりの密度の基準を、そもそも公表していない。破綻を述べる一次情報が出ないのは、この前提の違いによる可能性がある（推測）。
- 探した範囲: AWS、Microsoft、GitHub、Kiro の公式ブログ・ドキュメント・GitHub リポジトリ、arXiv。「zone analysis」「レビュー密度」の語での直接検索はしていない。

### Inferences
- AWS を1章にする場合: AI-DLC の3フェーズと、「AI が計画し、人が検証して承認する」の繰り返しを図にできる（原文確認済み）。Kiro の「要件→プロパティ→テスト」も図にできる。「測る代わりに何を測るか」は「人の承認と自動検証」で、数値指標は出てこないと明記する必要がある。日本の事例（Astemo）で、読む人に近い論点（工程ゲートとの両立）を示せる。
- Microsoft を1章にする場合: 材料は「PR 数と完了時間で測り、品質は未解決と論文が述べる」と、dotnet/runtime の「PR 単位の成功率、リバート率、コメント数」。工程の区切りの変更は述べられていないので、「区切りを変えた」事例としては弱い。
- 資料に使う前に必要な確認: arXiv:2607.01418 の PDF 本文、Octoverse 2026 の GitHub 原文、AI-DLC ホワイトペーパー。

### Gaps
- 上の「資料に使う前に必要な確認」の3つ。
- 2026年9〜12月の AWS・Microsoft の新しい一次情報として確認できたのは、re:Invent 2026（12月1日、Builder Center の要約）と Octoverse 2026（10月28日、二次情報）のみ。Microsoft の同期間の新しい一次情報は見つからなかった。
