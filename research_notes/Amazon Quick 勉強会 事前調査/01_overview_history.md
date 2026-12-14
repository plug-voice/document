# Amazon Quick の概要、歴史、構成要素、プラン、提供形態

調査日: 2026年12月14日。注意: WebFetch は小型モデルによる要約を返すので、引用は「要約経由」である。公開前に、書く事実は原文ページで再確認すること。

## 現在の正式名称

### Takeaway
2026年12月時点の公式の名称は「AWS Quick」（2026年11月9日に Amazon Quick から改名）。ただし東京リージョンの Web 画面などは、2026年11月11日時点でまだ「Amazon Quick」表示だった。依頼者の「AWS クイック」は現在の名称と一致する。

### Cited Findings
- 製品ページの見出しは "AWS Quick, the AI workspace built only for work."（ページは「Amazon Quick Suite」という語を使っていない。サインアップのリンクだけ内部名 "AmazonQuickSuite"）— [AWS Quick 製品ページ](https://aws.amazon.com/quick/)（公表日: 不明）
- 公式ユーザーガイドの題名は "What is AWS Quick?"。原文: "AWS Quick evolved from Amazon QuickSight. QuickSight continues as AWS Quick Sight, a feature within Quick. All existing QuickSight APIs, SDKs, and integrations continue to work without changes." — [What is AWS Quick?](https://docs.aws.amazon.com/quick/latest/userguide/what-is.md)（最終更新: 不明）
- 改名の日付: 2026年11月9日（日本時間11月10日）に Amazon Quick → AWS Quick、Amazon Quick Sight → AWS Quick Sight。記事の原文: "Amazon Quick was renamed AWS Quick." "There are no changes to data, settings, or pricing."（AWS What's New の要約）。ARN、IAM ポリシー、CLI のサービス識別子は `quicksight` のまま。2026年11月11日時点の表示: Web の US East (N. Virginia) は AWS Quick、Web の Asia Pacific (Tokyo) はまだ Amazon Quick、デスクトップ版 1.2.4308 は AWS Quick。東京の切り替え日は未公表 — [Classmethod（二次情報）2026-11-11](https://dev.classmethod.jp/en/articles/20261109-amazon-quick-aws-quick/)。AWS 公式の What's New 原文は、今回の検索では取得できなかった。
- 改名の経緯の注意: 公式ブログのタイトルが「AWS Quick Sight evolves to AWS Quick」と新名称に書き換わっている（2025年10月の記事の題名が、現在は新名称で表示される） — [AWS BI Blog](https://aws.amazon.com/blogs/business-intelligence/reimagine-business-intelligence-amazon-quicksight-evolves-to-amazon-quick-suite)（URL は旧名称のまま）

### Inferences
- 勉強会では「AWS Quick」を現在の名称とし、「Amazon Quick」表示が東京リージョンの画面などに残る可能性を一言触れるのが安全。社内の画面表記は、実際の画面で確認が必要。
- 日本語の記事や社内の呼称は、「Amazon Quick」「Quick Suite」が混在しうる。

### Gaps
- AWS 公式の What's New の改名発表（2026年11月9日）の原文は未取得。
- 社内で使う画面が「AWS Quick」「Amazon Quick」のどちらを表示するかは、未確認。

## 歴史（改名の経緯）

### Takeaway
QuickSight（BI）→ Amazon Quick Suite（2025年10月9日 GA、AI エージェントのワークスペース）→ Amazon Quick（2026年初め、告知なし）→ AWS Quick（2026年11月9日）。

### Cited Findings
- 2025年10月9日: "Today, we're announcing the general availability of Amazon Quick Suite—a new set of agentic teammates"、"helps you get the answers you need using all of your business data and move instantly from insights to action." 題名: "Introducing Amazon Quick Suite: your agentic AI-powered workspace" — [AWS What's New 2025-10-09](https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-quick-suite-agentic-ai-powered-workspace)
- 同日、QuickSight の全顧客が新しい UI と名称になった（報道）。Constellation Research は、Amazon Q Business の機能と Quick Sight に、自動化と調査の新機能を組み合わせたものと説明 — [Constellation Research（二次情報）](https://www.constellationr.com/index.php/insights/news/aws-launches-amazon-quick-suite-aims-automate-business-workflows)、[Bloomberg（二次情報）](https://www.bloomberg.com/news/articles/2025-10-09/amazon-reboots-ai-agent-for-workers-taking-on-chatgpt-copilot)
- Quick Suite → Amazon Quick: 2026年2月12日付の記事は「Suite」が製品ページ、ドキュメントから消えたことを観察しただけで、公式の告知は見つからないと書く。ドキュメントのホームは2月25日ごろに変わった — [サーバーワークス（二次情報）](https://blog.serverworks.co.jp/amazon-quick-suite-renamed-to-amazon-quick)。AWS の告知は未確認。
- Amazon Q Business との関係: 新規顧客の受付は2026年7月31日に終了（サインアップは7月30日まで）。既存顧客にはバグ修正とセキュリティ更新を続け、新機能の要望は検討しない。終了日は未公表。原文: "We recommend that customers migrate their Q Business applications and implement any new generative or agentic AI solutions on Amazon Quick." 移行は Bring Your Own Index から始まる — [Q Business ユーザーガイド](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qbusiness-availability-change.html)（検索結果の要約。7月30日と31日の表記が資料で異なる。[AWS Service Availability Updates 2026-06](https://aws.amazon.com/about-aws/whats-new/2026/06/aws-service-availability/) は7月30日）
- QuickSight の2015年発表、2016年 GA は、今回の調査で一次情報を確認していない。

### Inferences
- Quick は Q Business の後継（AWS が移行先として推奨）であり、QuickSight は Quick の中の機能（AWS Quick Sight）として続く。

### Gaps
- QuickSight の発表・GA の日付（2015年、2016年）、Amazon Q in QuickSight の時期の一次情報。
- Quick Suite → Amazon Quick の公式の告知日。
- Q Business の機能のうち、移行できないもの（Q Apps は Quick Flows へ手動移行、Guardrails と Actions は再設定、との二次情報あり）の公式原文。

## 製品の説明、用途

### Takeaway
AWS は、自然言語のチャットと AI エージェントで、作業の自動化、データ分析、Web アプリ作成、調査を行う「仕事専用の AI ワークスペース」と説明している。

### Cited Findings
- 原文: "AWS Quick is an AI-powered service for automating tasks, analyzing data, building web applications, and conducting research. You interact with Quick through natural language chat, and Quick uses AI agents to process your requests against connected data sources and applications." — [What is AWS Quick?](https://docs.aws.amazon.com/quick/latest/userguide/what-is.md)
- 製品ページ（要約）: 文書、アプリの作成、トピックの調査、使っているツールをまたぐ定型作業の自動化。"Chat to deliverable"（チャットから文書、スプレッドシート、プレゼンテーション、画像、ダッシュボードへ）、Research、Custom apps（コード不要）、Activity feed、Integrations（Slack、Salesforce、Jira、Box、Notion など）、Flows — [製品ページ](https://aws.amazon.com/quick/)
- ユーザーガイド: "Quick runs on AWS with the same identity, network, and compliance controls your security team already approved. Your data stays in your control." MCP と OpenAPI で接続できる — [What is AWS Quick?](https://docs.aws.amazon.com/quick/latest/userguide/what-is.md)
- 日本語の製品ページの説明: 「業務専用の AI アシスタント」（検索結果の要約） — [AWS Japan ブログ](https://aws.amazon.com/jp/blogs/news/reimagine-business-intelligence-amazon-quicksight-evolves-to-amazon-quick-suite)

### Gaps
- 想定する利用者の公式の use case ページは未取得。

## 構成要素

### Takeaway
公式の機能は、Quick Sight、Quick Flows、Quick Automate、Quick Index、Quick Research、Apps in Quick の6つ。ほかに Library、proactive feed、always-on agents がある。

### Cited Findings
- 原文（What is AWS Quick?）: "AWS Quick Sight – Interactive data visualization and business intelligence"、"AWS Quick Flows – Empowers any business user to automate repetitive, routine tasks"、"AWS Quick Automate – Enables power users to orchestrate end-to-end business processes at enterprise scale"、"AWS Quick Index – Connect your organization's documents and data sources so AI responses are grounded in your information"、"AWS Quick Research – ... delivered as a cited report"、"Apps in AWS Quick – Build interactive web applications by describing what you need in natural language." "A Library gives you one place to find your recently viewed, shared, and favorite items; a proactive feed surfaces what needs your attention; and always-on agents keep working in the background" — [What is AWS Quick?](https://docs.aws.amazon.com/quick/latest/userguide/what-is.md)
- 2026年11月16日: "AWS Quick now brings the same conversations, agents, and context across the web, desktop, and mobile, and adds desktop features to the web. On the web, you get a chat-first homepage, Library for your content, a proactive feed, always-on agents that run on routines, Mission Control to monitor and manage agents, skills, your knowledge graph, and brand assets." — [Document history](https://docs.aws.amazon.com/quick/latest/userguide/doc-history.md)
- 拡張機能: ブラウザ拡張と Microsoft 365 の拡張（Plus 以上）— [製品ページ](https://aws.amazon.com/quick/)。Microsoft 365 の拡張は2026年4月28日にプレビューと記載 — Document history
- Spaces、チャットエージェント（custom permissions に記載、2026年3月24日）、Knowledge base（SharePoint、OneDrive、Google Drive、Confluence 等）、スキル、MCP 統合、Quick Flows と Quick Automate の比較ページ（2026年2月27日）がドキュメントにある — Document history
- Quick Docs（制限付きプレビュー、2026年12月から）、Quick Sheets と Quick Slides（プレビューは2027年1月予定）、Quick for legal teams（プレビュー）、2026年11月29日に発表。"AI-native documents, spreadsheets, and presentations built for people and agents to work together" — [Channy Yun, My favorite launches of AWS re:Invent 2026（2026-12-02）](https://builder.aws.com/content/3MoX4km30yIhiTVcOq8uGzH5Qbf/my-favorite-launches-of-aws-reinvent-2026)

### Inferences
- Quick Docs / Sheets / Slides は GA ではない。勉強会で使える機能として扱わない。

### Gaps
- 各機能の GA かプレビューかの一覧（公式）。ユーザーガイドの Spaces、Chat Agents、Extensions、Skills の個別ページは未取得。

## 2026年9月〜12月の主な発表

### Cited Findings（Document history）— [原文](https://docs.aws.amazon.com/quick/latest/userguide/doc-history.md)
- 2026-09-05: デスクトップとモバイルの更新。ナビゲーションは Chat、Feed、Library、Customize、Apps、Spaces、More。"The artifact library was renamed from "My stuff" to Library."
- 2026-10-26: Smart approvals。2026-11-15: AI guardrails。2026-11-24: Quick for industries (Preview)。2026-11-30: Kiro uses your AWS Quick sign-in。2026-12-01: Amazon Redshift Serverless 接続
- 2026-11-01: デスクトップは Web と同じサインイン方法を使う。2026-11-16: Web とデスクトップの統合体験（上の引用）
- re:Invent 2026（2026年11月30日〜12月4日）: Quick Docs / Sheets / Slides、legal、HP AI PC 上のハイブリッド AI、Kiro 連携（aboutamazon の一覧、二次情報）— [Amazon News](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)

### Gaps
- 各項目の What's New の原文は未取得。

## プランと料金

### Takeaway
個人・チーム向け（Free、Plus、Max）と、組織向け（Essentials、Professional、Enterprise）の2系統。社内で使う契約がどちらかは未確認。

### Cited Findings（製品ページ、要約。公表日不明）— [製品ページ](https://aws.amazon.com/quick/)
- Free: $0。デスクトップアプリ、チャット、Research、成果物、Flows、アプリ作成
- Plus: 最大300人のチーム向け。$20/ユーザー/月（年払い）、$25（月払い）。共有 Spaces、ブラウザと Microsoft 365 の拡張、ユーザー管理
- Max: $100（年払い）、$125（月払い）。使用量と索引容量が5倍
- 組織向け（アカウントごとに $250 のインフラ料金）: Essentials $3/ユーザー/月（エージェント時間1時間、2027年1月31日まで3時間、1 GB）、Professional $20（最大8時間、25 GB）、Enterprise $40（最大18時間、50 GB。カスタムダッシュボード、ワークフロー、資産認証）
- Professional と Enterprise は AWS コンソールから — [FAQ](https://aws.amazon.com/quick/faqs/)。サインアップは Free と Plus で AWS アカウント不要 — What is AWS Quick?
- 食い違い: 製品ページは Free にデスクトップアプリを含むと書くが、FAQ は「デスクトップは Plus、Professional、Enterprise に含まれ、新規は30日の Plus 試用」と書く。

### Gaps
- 組織向けプランの機能差の詳細、社内の契約プラン。

## 提供形態（ブラウザ版、デスクトップ版、モバイル）

### Takeaway
Web、デスクトップ（macOS、Windows）、モバイルがあり、同じ会話、エージェント、コンテキストが共通。2026年11月16日に、デスクトップの機能が Web に追加された。依頼者の「デスクトップ版とブラウザ版がある」は裏付けられた。

### Cited Findings
- デスクトップ: "Added documentation for the AWS Quick desktop application for macOS and Windows, including local file access, activity feed, scheduled agents, system tools, MCP servers, knowledge graph, and settings."（2026-04-28）— Document history。FAQ: "runs persistently on your machine"
- Web: Chrome、Slack、Microsoft Teams、Microsoft 365 内でも使える — What is AWS Quick?
- Web の追加機能（2026-11-16 の引用）: チャット中心のホーム、Library、proactive feed、always-on agents、Mission Control、スキル、knowledge graph、ブランド資産
- デスクトップ版だけの機能: ローカルファイルへのアクセス、システムツールは、デスクトップの記述にある。Web にあるかは未確認。

### Inferences
- ブラウザ版だけを使う読者には、ローカルファイル操作は使えない可能性が高い。要確認。

### Gaps
- デスクトップ版だけの機能の公式の一覧は見つからなかった。

## リージョン、日本語

### Cited Findings
- 東京（ap-northeast-1）は Agentic Features が Yes。ほかに us-east-1、us-west-2、ap-south-1、ap-southeast-1/2、eu-central-1、eu-west-1/2/3、eu-south-2、sa-east-1、us-gov-west-1。us-east-2 などは No — [Regions](https://docs.aws.amazon.com/quick/latest/userguide/regions.md)
- 東京の推論は、東京と大阪の間のクロスリージョン推論。"Your data is stored only in your primary Region. But when you use cross-Region inference, your prompts and results might move to another Region."（同上）
- 2026-03-24: "full AWS Quick support in Tokyo (ap-northeast-1)"。2026-05-29: Web 検索は東京で処理 — Document history。AWS Japan ブログ「Amazon Quick が AWS アジアパシフィック (東京) リージョンで利用可能になりました」あり（公表日は不明）— [AWS Japan ブログ](https://aws.amazon.com/jp/blogs/news/amazon-quick-now-available-in-the-aws-asia-pacific-tokyo-region)

### Gaps
- 日本語対応（チャットの入出力、UI）の公式の記述は見つからなかった（supported-languages ページは404）。ユーザーガイドの日本語版が存在することだけ確認（ja_jp）。

## データの扱い

### Cited Findings
- 原文: "No. AWS does not use your data to train models in any AWS Quick plan—free or paid." "Your data stays private." — [FAQ](https://aws.amazon.com/quick/faqs/)（要約経由。公表日不明）
- チャットの保持期間は30日から90日に変更（2026-03-05）— Document history

### Gaps
- 社内契約（組織向けプラン）での取り扱いの原文は未確認。

## 依頼者の主張の検証

- 「最近改名したりいろいろ変わっている」: 裏付けあり。2025-10-09、2026年初め（告知なし）、2026-11-09。ナビゲーションの名称変更（My stuff → Library、2026-09-05）もある。
- 「デスクトップ版とブラウザ版がある」: 裏付けあり。ただし2026-11-16 以降、Web にデスクトップの機能が追加され、差は縮まっている。
- 反証: 見つからなかった。

## 鮮度の確認（出典の公表日）

- 直近3か月: Document history（2026年9〜12月）、builder.aws.com（2026-12-02）、Classmethod（2026-11-11）
- 半年より古い: What's New 2025-10-09（歴史の事実。現在の仕様ではない）、サーバーワークス 2026-02-12（歴史のみ）。現在の仕様の根拠にしていない。
