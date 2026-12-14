# Amazon Quick のフロー、Automate、Research（2026年12月14日時点）

調査日: 2026-12-14。取得は WebFetch（公式ユーザーガイドの .md 版）による。ページの公表日・最終更新日は、ガイドの各ページに記載がなく「不明」。変更履歴は https://docs.aws.amazon.com/quick/latest/userguide/doc-history.md（全体の約半分、先頭 100,000 文字のみ確認。残りは未確認）。

## 最重要の発見（依頼文の前提との食い違い）

- 製品名は、現行の公式ユーザーガイドでは「AWS Quick」（旧称 Amazon Quick Suite → Amazon Quick）と表記されている。ページの題名も "Flows - AWS Quick"。依頼文の「Amazon Quick」は、検索結果では 2026年4月の What's New（https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-quick-google-workspace-zoom/）の題名に残るが、2026年11月の記事の題名は "AWS Quick"。勉強会資料の表記は、依頼者に確認が必要。名称変更を告知した一次情報（日付）は確認できなかった（doc-history の2026年6〜12月の範囲に改名の項目なし）。
- フローの現行仕様は、依頼文が想定する「カード（step/card）を手動で足す」形ではない。現行ドキュメントは、チャットで処理を説明すると Quick がフローを作る形で、ステップの種類は「Agent steps」と「Deterministic steps」の2つ。ユーザー入力・Web 検索・コネクタ・ファイル出力などを「ステップの種類」として並べる記述は、現行ページにない。これらは、ステップが使う「capabilities」（能力）として書かれている。
- 依頼文の「UI エージェント」は、フローではなく Automate の用語（UI agent）。

## 1. フロー（Flows）とは何か

### Takeaway
現行の正式名は「Flows」（AWS Quick の機能）。公式の定義は「コードを書かずに繰り返しのタスクを自動化する複数ステップのワークフロー」。ブラウザ版で作成・実行でき、「Customize」の下の「Flows」タブで管理する。依頼者の主張「フローという機能があり、ブラウザ版で使える」は裏付けられた。

### Cited Findings
- 定義: "Flows are multi-step workflows in AWS Quick that automate repetitive tasks without writing code. You describe a process in chat the way you explain it to a new teammate, and Quick builds the flow. You run and refine the flow through conversation, and then you share it." — [Flows（公式ユーザーガイド）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)（取得は .md 版。公表日・更新日は不明）
- ブラウザ版で使える: "You build and run flows on the web and in the desktop app, and both run in the cloud. From the mobile app and browser extensions, you can start a flow and follow its progress. You manage your flows from the **Flows** tab under **Customize**." — 同上
- 向く用途（公式の use case）: "**Reporting** – Gather data from several sources, summarize it, and produce a report on a regular schedule." / "**Customer support** – Triage incoming requests, draft responses, and route each request to the right team." / "**Operations** – Run recurring tasks such as onboarding steps, data cleanup, or status checks." — 同上
- スキルとの違い: "With a skill, the agent decides the steps as it works. With a flow, you set the steps in advance." / "Use a flow when the steps are well-defined and you repeat them the same way each time." — 同上
- 現在の名称が AWS Quick になっている: ページ題名 "Flows - AWS Quick"。Quick Suite 時代の記事は題名が "Amazon Quick Suite"（例: https://docs.amazonaws.cn/quicksuite/latest/userguide/using-amazon-quick-flows.html。中国リージョン版の旧版）。
- 旧版のページ「Using Amazon Quick Flows」（https://docs.aws.amazon.com/quick/latest/userguide/using-amazon-quick-flows.html）は、.md では 404。検索結果の要約では、旧版は "build, customize, and share workflows for routine tasks"、作成方法に「自然言語、ビジュアルエディタ、複製、チャットエージェントの会話から」を挙げていた（検索結果の要約であり、原文は未確認）。現行ページ（working-with-flows）の記述と構成が違うので、旧版の記述を現行仕様として書かない。
- 日本語版: https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/working-with-flows.html は英語版のみで、日本語の訳は確認できなかった（WebFetch の結果による）。旧版ページの日本語版（"Amazon Quick Flows の使用"）は存在する（検索結果の題名のみ。https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/using-amazon-quick-flows.html）。日本語 UI での項目名は確認できなかった。

### Inferences
- 勉強会資料は、現行の working-with-flows に合わせ、「チャットで作る → 確認・修正 → 公開 → 共有・実行」の流れで書くのが安全。旧来の「カードを並べる」説明は避ける。

### Gaps
- 製品名「AWS Quick」への改名の一次情報（日付）。
- 日本語 UI の項目名（Flows、Customize など）。

## 2. フローの作成方法とステップの種類

### Takeaway
作成は、チャットで処理を説明するのが基本。ステップは「Agent steps」「Deterministic steps」の2種類で、制御は Condition、Match、Loop、While、Parallel。ステップが使える能力（capabilities）は別に選ぶ。

### Cited Findings
- 作成の手順（Flows タブから）: "1. Choose **Customize**, and then choose **Flows**. 2. Choose **Create**. 3. Describe the process you want to automate in chat. 4. Review the flow that Quick builds, and refine it in chat. 5. Publish the flow when you are ready to run or share it." — [Flows](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)
- チャットからの作成: "1. In chat, describe the process you want to automate. 2. Review the flow that Quick builds, and refine it in chat. 3. Choose **Run** to test the flow. 4. Publish the flow when you are ready to run or share it." — 同上
- 注意: "A test run takes real actions, so review the steps before you run it." / "Flow runs do not use memory, so each run starts fresh." — 同上
- ステップの種類（原文）: "**Agent steps** – Use these steps for work that needs judgment. An agent reads the instructions you give it and decides how to complete the step." / "**Deterministic steps** – Use these steps for exact work that runs the same way every time. Quick writes the code for the step, and the step has no direct internet access." — 同上
- フローのロジック: Condition（条件が真のときだけ経路を実行）、Match（値に応じて複数の経路から1つ）、Loop（リストの項目ごとに繰り返し）、While（条件が真の間、繰り返し）、Parallel（複数の経路を同時に実行）— 同上
- ステップが使える能力: Agents、Skills、Connectors（cloud と local の MCP コネクタを含む）、System tools、Spaces and knowledge bases、利用者が与えるデータ、Other flows（別のフローを1ステップとして実行。最新の公開版が動く）— 同上
- ステップごとの能力の選択: **None** / **All**（with **Let agent choose**）/ **Specific items**。"Agent steps always include a set of core tools: code execution, file operations, date and time, transcription, image generation, and document-creation skills. Web search and browser automation are available only when you give them to the step." — 同上
- 検証（Validations）: Rules、Max retries（既定は1回）、Continue if validations fail。agent step の出力が条件を満たすまで再実行する — 同上
- 入出力の上限: "A flow can have up to 50 inputs and up to 50 outputs." 入力の型は text、number、true/false、list、group、file。必須/任意、既定値を設定できる。出力は名前、値、結果が表示される場所を持つ — 同上
- 数の上限: "You can own up to 100 flows, and your account can have up to 10,000 flows." — 同上
- ステップ数の上限、実行時間の上限: 現行ページに記載がなかった（確認できなかった）。
- 編集: チャットで変更し、フローチャート上で一部のステップ設定を変更できる。"Only the owner can edit a flow." 変更は下書きに保存される。チャットの各変更に **Undo** がある。下書きにはバージョン履歴がある — 同上
- 編集できる設定: Agent steps＝Instructions、capabilities、validations / Deterministic steps＝capabilities（コードは読み取り専用）/ Loop＝リストと並列数 / Condition、Match、While、Parallel＝制御する経路 — 同上
- デスクトップ限定: "Steps that use local files, browser automation, or local connectors run in the desktop app only, and only while the app is open and connected." ブラウザ版だけの利用者は、これらのステップを使えない — 同上
- Research を1ステップにできる: "AWS Quick Research can be integrated into Quick Flows ... Schedule automated research ... Trigger downstream actions based on research findings, such as updating records in Salesforce or creating tasks in Jira" — [Automating research with Quick Flows](https://docs.aws.amazon.com/quick/latest/userguide/automate-research-quick-flows.html)。一次情報の What's New は 2025年12月8日（検索結果の記載。原文は未取得）。社内では書き込み系の操作が制限されるので、Jira/Salesforce の例は当てはまらない。

### Inferences
- 依頼文の「ユーザー入力、Web 検索、アクション、ファイル出力などのステップ」は、現行では「入力と出力」「capabilities」に対応する。ステップの種類として書くと現行の公式と食い違う。
- 社内でコネクタが SharePoint、Outlook、Teams だけで、書き込み系が制限されるなら、「入力 → agent step で生成 → 出力」や、SharePoint の読み取り → 要約は成り立つ可能性が高い。ただし、社内の Quick で実際にこの画面が出るかは未確認。

### Gaps
- ステップ数と実行時間の上限、旧版のカード種類の現在の扱い（現行ページに記載なし）。
- 書き込み系の操作が制限された環境で、フローがどう動くか（承認、失敗）の公式記述は確認できなかった。関連: 実行中に承認が要る場合の記述は下記。

## 3. フローの実行・入出力・履歴

### Takeaway
ページから Run、チャットで名前を指定、ルーティン（スケジュール、受信メール、Quick のイベント）の3通りで実行できる。履歴は「Activity」タブと Mission Control で見る。

### Cited Findings
- 実行方法: "You can run a flow on demand or on a routine. A flow runs as the user who runs it, and it uses that user's access." ページから: 入力を与えて **Run**。"You can also run a flow by name in chat. Flow runs count toward your agent hours." — [Flows](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)
- 承認: "When a step needs your approval, the run shows **Needs input** and pauses until you respond. If Smart Approvals is turned on, Quick can approve some actions for you based on your past choices." — 同上
- 実行履歴・状態: **Activity** タブと Mission Control。状態は Running、Needs input、Completed、Failed、Canceled、Skipped（必要なリソース、例えばデスクトップアプリが使えず開始しなかった）— 同上
- 失敗時: "When a run fails, it starts from the first step when you run it again." — 同上
- スケジュール: "A schedule runs an agent or a published flow automatically at times you set" / "A schedule can run as often as every 15 minutes. You can schedule it for certain days of the week, but not a specific day of the month." / 結果は **Feed** か Slack、メールに送る。既定は Feed — [Routines](https://docs.aws.amazon.com/quick/latest/userguide/working-with-routines.html)
- ルーティンは3種類: 時間（schedule）、受信メール（inbound email。アドレスの形式 `alias@region.mail.quick.aws.com`）、Quick のイベント（スペースへのファイルのアップロード、フロー実行の完了）— 同上。"A schedule runs the published version of an agent or flow." "Quick event routine can run a published flow only."
- ルーティンはクラウドで動き、PC の電源が切れていても動く（ローカルツールが要る手順を除く）— 同上
- 拡張機能・モバイルからは、フローの開始と進行の確認ができる（上記 Flows ページ）。「拡張機能から実行」の詳細手順は確認できなかった。

### Gaps
- 入力フォームの画面の具体、実行結果の保存期間。
- 「チャットで name を指定して実行」の正確な書き方（例）の公式記述。

## 4. 共有、公開、ライブラリ、権限、複製

### Takeaway
フローは下書きと公開版を持ち、公開してから共有・ルーティン実行ができる。共有のロールは Viewer と Owner。

### Cited Findings
- "A flow has a draft version and a published (live) version. You must publish a flow before you can share it or run it on a routine. Only the owner can publish a flow, and every skill the flow uses must be published first." / "Publishing clears your draft and its version history. You can't restore an earlier published version, so test the flow before you publish it." — [Flows](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)
- 公開後の作業: **Copy to draft**（公開版から新しい下書き）、**Delete draft**。管理者が要求する場合は承認を依頼する — 同上
- 共有: "you give each person the **Viewer** or **Owner** role. Viewers can install and run the flow, and owners can also edit, publish, and share it." — 同上
- 承認: "Your administrator might require approval before you can share or publish a flow. You can have one pending request at a time. Approvers see requests in Mission Control." — 同上
- 他人のフローの探し方: **Customize** → **Discover** → 検索・フィルタ → **Install**。必要なコネクタがあれば選択または作成する — 同上
- 操作の一覧: Open、Run、Edit、Duplicate、Publish、Copy to draft、Delete draft、Manage routines、Add to favorites、Copy link、Share、Export、Uninstall、Delete — 同上
- 管理者の制御: カスタム権限の "Flows"（親）、"Share flows with individuals"、"Share flows with all"。管理者はユーザーに代わる共有、所有権の移管、非表示（unlist）ができる — 同上
- プラグインにまとめて配布できる — 同上

### Gaps
- 「ライブラリ」: 現行では Library は成果物（artifact）の置き場（doc-history 2026-09-05: "The artifact library was renamed from 'My stuff' to Library."）。フローの「ライブラリ」は Customize → Flows と Discover で、Library とは別。依頼文の「フローのライブラリ」に当たる公式の語は確認できなかった。

## 5. コネクタのアクションと、書き込みが使えない環境

### Takeaway
フローは、コネクタを capabilities として使える。実行は利用者自身の権限で行われ、承認が要る操作は一時停止する。書き込みを制限した環境向けの公式の例は見つからなかった。

### Cited Findings
- コネクタは能力として使える（cloud と local の MCP コネクタ）。"A flow runs as the user who runs it, and it uses that user's access." — [Flows](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)
- 「ステップは、与えた能力だけを使える」: "Each step has its own access to capabilities. A step can use only what you give it." — 同上
- 11月の更新の説明（二次情報。Unite.AI 2026-11-20）: "governance limits apply, including group permissions, connector restrictions, write approvals, and human review" — [Unite.AI](https://unite.ai/aws-quick-adds-chat-built-flows-and-multi-agent-orchestration)

### Inferences
- 「入力 → agent step で生成 → 出力」だけの構成は、コネクタのアクションを使わないので、制限があっても成り立つ。ただし公式の例ではない。

### Gaps
- 書き込み系の制限がフローの実行にどう現れるか（エラーの表示など）。社内の設定は公式から分からない。

## 6. Automate（Quick Automate）

### Takeaway
Automate は、フローとは別の機能。部門や企業全体の長時間・大量の業務プロセスを自動化する、技術チーム・パワーユーザー向け。AWS マネジメントコンソールで作ったアカウントでだけ使え、Free/Plus アカウントでは使えない。社内で使えるかは、社内のアカウントの作り方によるため、確認が必要。

### Cited Findings
- 定義: "AWS Quick Automate is an AI-powered application that creates sophisticated automations using natural language or documentation." — [Orchestrate end-to-end business processes using AWS Quick Automate](https://docs.aws.amazon.com/quick/latest/userguide/using-amazon-quick-automate.html)（公表日・更新日は不明）
- 利用条件: "AWS Quick Automate is available only for AWS Quick accounts provisioned through the AWS Management Console. It is not available for Free or Plus accounts created at aws.com/quick." — 同上
- フローとの違い（原文）: "**User and ownership model.** Choose Quick Flows for personal and team productivity tasks, run by individual users. Choose Quick Automate for centralized, enterprise-wide automations, especially those that need to run independently of an individual user." / "**Workflow scope and duration.** Use Quick Flows for shorter-running tasks such as generating reports, drafting content, or responding to tickets. Use Quick Automate for long-running and high-volume processes such as managing loan applications, processing invoices, and validating new vendor compliance." / "**Customization.** ... Quick Automate gives additional advanced options for power users such as control flow logic, case management, error handling, custom code, and more." — 同上
- 誰向けか: "designed for **technical teams and power users** who build, test, and maintain intelligent automations across enterprise systems" — [Getting started](https://docs.aws.amazon.com/quick/latest/userguide/getting-started-quick-automate.html)
- 概念: Automation groups、Project、Automation（Visual Designer で作る）、Actions、Agents（UI agent、Custom agent）。UI agent は "understands natural language instructions to perform complex browser actions" — 同上（using-amazon-quick-automate）
- 役割: Viewer、Contributor、Owner — getting-started-quick-automate
- 位置づけ（2026年12月）: 名称は変わらず "AWS Quick Automate"。フローやエージェントに統合された記述は見つからなかった。ユーザーガイドの目次に、building-automations、deploying-automations、testing-automations などの専用ページがある。2026年9〜12月の doc-history に Automate の項目はない。

### Gaps
- Automate のプラン・料金の詳細、社内アカウントでの可否（社内の Quick の作り方は不明）。
- 2026年9〜12月の Automate の変更点（doc-history 先頭 100,000 文字には記載なし。残り約 8 万文字は未確認）。

## 7. Research（Quick Research）

### Takeaway
Research は、複数のデータ源を分析し、引用付きの詳細なレポートを作る機能。数十分かかる。ナレッジ（knowledge base）が使えない環境では、Web 検索、アップロード、スペース、外部データを使う。

### Cited Findings
- 定義: "AWS Quick Research is a feature of AWS Quick that enables you to conduct comprehensive research by analyzing multiple data sources and generating detailed reports. ... including web search, uploaded files, connected data spaces, knowledge bases, actions, and third-party data providers." — [Using AWS Quick Research](https://docs.aws.amazon.com/quick/latest/userguide/using-amazon-quick-research.html)
- 用途: 市場調査と競合分析、文献調査、ビジネスインテリジェンス、製品調査と機能比較、規制調査、技術文書とベストプラクティスの調査 など — 同上
- 手順: 目的の入力 → 材料の選択 → 計画の確認 → 実行 — [Starting new research](https://docs.aws.amazon.com/quick/latest/userguide/starting-new-research.html)。計画は "Review plan" で確認でき、"Start researching" で即実行もできる — [Select research materials](https://docs.aws.amazon.com/quick/latest/userguide/select-research-materials.html)
- データ源: **Web search**（優先/除外サイトを各 3,500 文字まで）、**File upload**（最大20ファイル、.pdf .txt .doc .xls .csv、1ファイル 25MB まで）、**Quick assets**（Space 最大2、Dashboard 最大2、Topic 最大2、Knowledgebase、Integration）、**Third party data** — 同上
- 外部データ: FactSet、IDC、S&P Global Energy、S&P Global Market Intelligence（有償・ライセンス必要）、US Patents、PubMed（公開）— [Third party data](https://docs.aws.amazon.com/quick/latest/userguide/third-party-data.html)
- 所要時間: "Research typically takes 20-40 minutes to complete." — [View research report](https://docs.aws.amazon.com/quick/latest/userguide/view-research-report.html)
- 出力: レポートを PDF か Word でダウンロード、Summarize、Reading mode、Share。"numbered citations" をクリックすると出典の記事とリンクが出る。"Understand the statement" アイコンで、文の根拠の説明を表示 — 同上
- 修正: コメント（400文字まで）で改訂を依頼する。更新、バージョン管理のページがある（updating-research、research-versions）。
- チャットとの違い: 公式の対比の記述は確認できなかった。

### Inferences
- 社内でナレッジが使えない場合、「Quick assets」のうち使えるのは Space（SharePoint などのコネクタの Integration）の範囲。実際の画面は未確認。

### Gaps
- プランと回数の制限、Research の料金: 確認できなかった。
- チャットとの違いの公式の説明。
- 2026年9〜12月の Research の変更点（doc-history に項目なし。残りは未確認）。

## 8. 使い分けについての公式の記述

### Cited Findings
- フロー vs Automate: 上記の「Choosing between Quick Flows and Quick Automate」の3項目（個人・チーム向けの短い作業 / 全社の長時間・大量の処理 / カスタマイズの幅）— [using-amazon-quick-automate](https://docs.aws.amazon.com/quick/latest/userguide/using-amazon-quick-automate.html)
- フロー vs スキル: 上記のとおり（手順を決めるのは誰か）— [Flows](https://docs.aws.amazon.com/quick/latest/userguide/working-with-flows.html)
- Research をフローに組み込む: [Automating research with Quick Flows](https://docs.aws.amazon.com/quick/latest/userguide/automate-research-quick-flows.html)

### Gaps
- フロー、Automate、Research、カスタムエージェントを1か所で比べた公式のページは見つからなかった。カスタムエージェントとフローの違いの原文も確認できなかった。

## 9. 2026年9〜12月の変更点

### Cited Findings
- 2026-11-16: "AWS Quick now brings the same conversations, agents, and context across the web, desktop, and mobile, and adds desktop features to the web. On the web, you get a chat-first homepage, Library for your content, a proactive feed, always-on agents that run on routines, Mission Control to monitor and manage agents, skills, your knowledge graph, and brand assets." — [doc-history](https://docs.aws.amazon.com/quick/latest/userguide/doc-history.html)（一次。ブラウザ版でも、ルーティンと Mission Control、スキルが使える根拠）
- 2026-09-05: デスクトップとモバイルの刷新。Customize ハブにエージェント、スキル、コネクタ、ナレッジを再編。"My stuff" が "Library" に改名 — 同上
- 2026-10-26: Smart approvals for agent actions — 同上
- 2026-11-20（二次情報。Unite.AI。AWS の記事を取材したとされるが、AWS の原文は取得できなかった）: チャットでフローを作る、deterministic steps の追加、Web・デスクトップ・モバイルから開始、長時間・大量データのサポート、Web アプリでスキルの管理、日本語への対応 — [Unite.AI](https://unite.ai/aws-quick-adds-chat-built-flows-and-multi-agent-orchestration)。一次情報の候補: https://aws.amazon.com/blogs/machine-learning/new-in-aws-quick-more-capable-flows-an-updated-web-experience-and-agents-that-work-together/（本文が取得できず、未確認）
- re:Invent 2026（二次情報）: Quick Docs（プレビュー）、プロアクティブなアシスタント、Kiro への引き継ぎなどが中心。フロー、Automate、Research の re:Invent での発表は、公式の一次情報では確認できなかった — [builder.aws.com の記事](https://builder.aws.com/content/3MxAX79QsfJtvsEJlxYfyalbZaw/three-reinvent-2026-aws-quick-launches-to-try-first)（検索結果の要約のみ）
- doc-history の2026年6〜12月の範囲に、Flows、Automate、Research を名指しした項目はなかった（確認範囲は先頭 100,000 文字）。

### Gaps
- 公式の What's New（aws.amazon.com/about-aws/whats-new）の2026年9〜12月の個別記事は、フロー・Automate・Research について取得できなかった。
- doc-history の後半（約 8 万文字）。

## 鮮度の確認

- 半年より古い情報（2026年6月中旬より前）: 旧版のフロー記述（ビジュアルエディタ、カード）と Research の Flows 統合（2025年12月）は、現行の working-with-flows の記述と構成が違う。現行ページで確認できたものだけを現在の仕様とした。Research の記述（20〜40分、20ファイルなど）は、現行ページ（日付不明）で確認したが、公表日がないため、画面での確認を勧める。
- 古い名称（Quick Suite など）の記事の内容は、現在の仕様として書いていない。
