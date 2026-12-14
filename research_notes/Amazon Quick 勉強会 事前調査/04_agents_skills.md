# Amazon Quick の AI エージェントとスキル（2026年12月14日時点）

調査日: 2026年12月14日。取得の手段は WebFetch（ページを要約モデルに通すため、引用は「ツールが返した原文」であり、一部は要約を含む可能性がある。勉強会の資料に書く前に、ブラウザで原文を再確認すること）。

## 前提の確認（名称、取得できたページ、取得できなかったページ）

### Takeaway
現行の英語版ユーザーガイドは製品名を「AWS Quick」と書き、URL は `/quick/` のまま。日本語版ユーザーガイドのカスタムエージェントのページは古い UI（「チャットエージェント」）のままで、現行の英語版と手順も項目名も違う。資料の仕様は英語版（最新）を正とする。

### Cited Findings
- 現行ユーザーガイドの本文は「Amazon Quick」ではなく「AWS Quick」と書いている。"Agents are configurable AIs in AWS Quick." — [Agents in AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/working-with-agents.md)（公表日・最終更新日: 不明）
- 同じ英語版の他のページにも「AWS Quick」が使われている（スキル、ルーティン、Mission Control）。 — [Teach agents with skills](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.md)
- 2026年11月の re:Invent 関連の発表ページでも「AWS Quick」と書かれている（"AWS announced several updates to AWS Quick"）。 — [AWS re:Invent 2026 news](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)。一方、2026年1月（3p agent）と6月（What's New の題名）は「Amazon Quick」。つまり 2026年6月以降のどこかで「AWS Quick」に変わった可能性があるが、改称の発表は確認できなかった。
- 日本語版のカスタムチャットエージェントのページは機械翻訳で、冒頭に「翻訳は機械翻訳により提供されています。提供された翻訳内容と英語版の間で齟齬、不一致または矛盾がある場合、英語版が優先します。」とある。内容は「チャットエージェント」「チャットエージェントの起動」「プレビューの更新」「エージェントパーソナ」など旧 UI の記述で、現行の英語版（Customize → Agents、Publish、Instructions / Capabilities タブ）と食い違う。 — [カスタムチャットエージェント（日本語版）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/custom-agents.html)
- 日本語版のスキルのページ（`ja_jp/.../working-with-skills.html`）は、取得すると英語版のみだった（日本語版なし）。UI 項目の日本語名は確認できなかった。 — [working-with-skills（ja_jp URL）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/working-with-skills.html)

### Inferences
- 利用者の画面が日本語 UI かどうか、現行 UI でどの表記かは、実機で確認が必要。日本語版ドキュメントは根拠にしない（CLAUDE.md の「機械翻訳は根拠にしない」と整合）。

### Gaps
- 「Amazon Quick」から「AWS Quick」への改称の公式発表は確認できなかった。
- 取得できなかったページ: `skills-desktop.md` と `agents-desktop.md`（`.md` 版は 404。検索結果には `.html` 版が出ているので、`.html` で再取得すれば読める可能性がある）。AWS 機械学習ブログ「How skills and agents work in AWS Quick」「Get back hours every day with Amazon Quick's new autonomous agents」「Top announcements of the AWS Summit in New York, 2026」は、本文が取得ツールで切り詰められ、本文を読めなかった。

---

## エージェントの種類と正式な名前

### Takeaway
現行ドキュメントの語は「Quick system agent（既定は Quick）」「自分で作成するエージェント」「共有されたエージェント」。旧称のカスタムチャットエージェントは、日本語版・旧ドキュメントに残る名前。自律型エージェントと always-on の公式な定義文は、取得できた範囲では「ルーティン（Routines）」と What's New の記述に分かれており、「autonomous agent」を独立した機能ページで定義した原文は確認できなかった。

### Cited Findings
- 定義: "Agents are configurable AIs in AWS Quick. You give each agent its own instructions, knowledge sources, and tools so it can answer questions and get work done for you. You can use agents on the web and in the desktop app. Your agents, conversations, and routines are available across both." — [Agents in AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/working-with-agents.md)
- システムエージェント: "Quick is the system agent provided with AWS Quick. You can also create your own agents, or install agents that others share with you. Each agent maintains memory of its own work." — 同上
- システムエージェントの内容: "It doesn't include preconfigured knowledge sources. Instead, it works with the content and actions you can access. Quick includes the following: A default professional persona. File upload. General knowledge from the underlying AI model. Guardrails set by your administrator. Web search, when your administrator allows it. Access to spaces, dashboards, topics, knowledge bases, and actions, based on your permissions." — 同上
- 既定のエージェント: "The default agent is the agent used for new chats. Quick is the default agent unless a different agent is selected. Your organization can choose a different agent as the default for its users. You can also choose your own default agent." — 同上
- 権限: "Agents can access only the content and actions that you have access to. Two people who use the same agent can get different answers if they have access to different content." — 同上
- 旧称（旧ドキュメント）: 「カスタムチャットエージェントを使用すると、Amazon Quick ユーザーは特定のビジネスニーズに合わせてカスタマイズされた会話型インターフェイスを作成できます。デフォルトではチャット権限を持つすべてのユーザーが利用できるシステムチャットエージェントとは異なり、…」 — [カスタムチャットエージェント（日本語版）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/custom-agents.html)（機械翻訳。旧 UI の記述）
- 旧ドキュメントには別機能として「custom agent（ワークフロー自動化）」のページ（`automate-custom-agents.html`）があり、検索結果の説明では「custom agent processes natural language inputs to automate complex steps」でアクションを S3、Textract、Custom REST API、Custom MCP connector、Salesforce などから選ぶ。"Custom agent"（自動化）と "custom chat agent" は別機能・別ページという注記つき（検索結果の要約。本文は未取得）。 — [automate-custom-agents](https://docs.aws.amazon.com/quick/latest/userguide/automate-custom-agents.html)
- 自律型エージェント（2026年6月17日発表）: What's New の題名は "Amazon Quick announces autonomous agents, multi-dataset analytics, and redesigned activity feed"。本文: "Agents operate continuously to automate workflows." 利用者は日常の言葉でタスクを与え、自律の度合い（"from approving each step to letting it pursue a broader goal"）を選ぶ（要約）。ブラウザかデスクトップかの記述は、ページにない。 — [What's New 2026/06](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-quick/)（2026-06-17。ページ取得ツールの要約で、日付は "Posted June 17, 2026"）
- 常時稼働（always-on）（2026年9月9日）: "Scheduled tasks and monitoring agents run in the cloud and deliver results to your feed even when your laptop is closed." クラウドのジョブは接続を切っても動き続け、出力は活動フィードに返る（要約）。同じ発表で、エージェント時間（agent hours）が増えた: Professional は月 4 → 8 時間、Enterprise は 8 → 18 時間（"every Quick subscriber now gets more agent hours each month"）。管理者は、モバイル端末の管理、個別ユーザーの権限設定、Microsoft Purview の DLP 連携ができる。 — [What's New 2026/09](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/)（2026-09-09）
- サードパーティのエージェント（2026年1月8日）: "Quick is expanding its third-party integrations by adding AI agents"。Box、Canva、PagerDuty のエージェントを呼び出せる。"Quick enables users to work with third-party agents and enterprise tools from a single interface." Quick を提供する全リージョンで利用可能。独自のコネクタは、カスタム MCP を引き続き使える。 — [What's New 2026/01](https://aws.amazon.com/about-aws/whats-new/2026/01/3p-agent-in-quick)（2026-01-08。半年より古い。現在も成り立つかは、最新ドキュメントでは確認できなかった）
- 現行のユーザーガイドでの「自律的な実行」の実体は、ルーティン（Routines）: "Routines run your agents and assets automatically, so work happens without you starting it by hand." 種類は3つ（schedule、inbound email、Quick event）。 — [Routines](https://docs.aws.amazon.com/quick/latest/userguide/working-with-routines.md)

### Inferences
- 現行ドキュメントの語でいうと、「自律型エージェント」「always-on」は、エージェントをルーティン（スケジュール、メール、Quick のイベント）で起動してクラウドで動かし、結果をフィードに返す仕組み、と対応すると見られる。ただし、この対応を明言した公式の文は確認できなかった。資料に「autonomous agent ＝ ルーティンで動くエージェント」と書く前に、公式の定義の原文を確認すること。
- サードパーティのエージェントは、勉強会の社内条件（コネクタは SharePoint、Outlook、Teams のみ）では、使えない可能性が高い。ただし、管理者の設定を確認していない。

### Gaps
- 「autonomous agents」「always-on agents」を定義した、ユーザーガイドの独立ページの原文（取得できた範囲には見当たらない）。AWS 機械学習ブログの本文は取得できなかった。
- 「Quick system agent」の正式な日本語名。日本語版では「システムチャットエージェント」（旧称）が確認できただけ。

---

## カスタムエージェントの作成手順（ブラウザ版）、設定項目、公開と共有

### Takeaway
現行 UI では、Customize → Agents タブ → Create → From chat（またはチャットで Quick に頼む）か From file（エージェント定義ファイル）で作成する。エディタは Instructions と Capabilities の2タブ。公開（Publish）するまで自分だけが使え、共有は Owner と Viewer の2つのロール。

### Cited Findings
- 作成の方法: "You can create an agent by describing it in chat, or by importing an agent definition file. You need permission to create agents. If you don't see the option to create an agent, contact your administrator. A new agent is private. Only you can use it until you publish and share it." — [Create and configure agents](https://docs.aws.amazon.com/quick/latest/userguide/custom-agents.md)
- From chat の手順: (1) Customize → Agents タブ (2) Create → From chat（"You can also start a chat and ask Quick to create an agent."） (3) "Describe what you want the agent to do. Include its goal, who uses it, and what it produces." (4) "Review the draft configuration. Quick suggests a name, description, and instructions." (5) 会話か直接編集で調整 (6) テストして公開 — 同上
- From file の手順: Customize → Agents → Create → From file → "Select the agent definition file." → 確認して公開。エクスポートは JSON ファイル（"Share, duplicate, or export the agent as a JSON file."） — 同上、[Share and manage agents](https://docs.aws.amazon.com/quick/latest/userguide/share-manage-agents.md)
- エディタ: "The agent editor organizes configuration into two tabs, Instructions and Capabilities."
  - Instructions タブ: **Name**（"The name people use to find and mention the agent."）、**Description**（"A short summary of what the agent does."）、**Instructions**（"The agent's goals, behavior, workflow, and boundaries."）、**Welcome message and starter prompts**（"What people see when they start a chat with the agent."）
  - Instructions の上限: "You can enter up to 50,000 characters." 書式は見出し、リスト、強調、コード、引用に対応。"enter @ to reference a space, connector, skill, or another agent."
  - Capabilities タブ: **Web search**、**Skills**（"By default, an agent can use all skills. If you add specific skills, the agent is limited to those skills. Remove them to allow all skills again."）、**Spaces**（"The spaces the agent uses as its primary knowledge sources."）、**Connectors**（"The connectors and actions the agent can use."）、**Reference documents**（"You can add up to 10 reference documents, up to 50 MB in total, and up to 100,000 characters of extracted text. The supported file types are .pdf, .txt, .html, .md, .csv, .doc, and .docx."）
  — [Create and configure agents](https://docs.aws.amazon.com/quick/latest/userguide/custom-agents.md)
- リソースの使われ方: "The spaces and connectors you add to an agent are its primary sources, and the agent uses them first. When a request needs it, the agent can also use other spaces and connectors you have access to. Adding spaces or connectors focuses the agent. It doesn't prevent the agent from using other resources you can access. An agent never goes beyond your access." スキルだけは「追加したスキルに限定される」。 — 同上
- テストと公開: "Agents are versioned. Changes are saved as a draft. Other people use the published version, and routines run the published version." 手順: ドラフトを開く → チャットでテストして調整 → **Publish** → （任意）リリースノート。"Publishing replaces the version that others use. To remove unpublished changes, discard the draft. To switch between the published and draft versions, use Manage versions." — 同上
- 共有: "You must publish an agent before you can share it." Customize → Agents → エージェントのメニュー → Share → 人またはグループを追加しロールを選ぶ。ロールは **Owner**（"Can use, edit, share, and delete the agent."）と **Viewer**（"Can view and use the agent."）。"Sharing an agent doesn't share its spaces or connectors. To give people access to the same content, share the underlying spaces." 共有されたエージェントは、使う前に Customize → Agents → Browse all → Install が必要。 — [Share and manage agents](https://docs.aws.amazon.com/quick/latest/userguide/share-manage-agents.md)、[Use agents](https://docs.aws.amazon.com/quick/latest/userguide/use-agents.md)
- エージェントの使い方: エージェントの切り替え（チャット内のエージェント名）、`@` でエージェント名をメンション、詳細ペインの Chat。回答には引用があり、"Sources" で見られる。チャットの "+" から Spaces か Upload files を添付すると、その会話だけのメインのコンテキストになる。お気に入りと既定（Make default）も設定できる。 — [Use agents](https://docs.aws.amazon.com/quick/latest/userguide/use-agents.md)
- マルチエージェント: "Multi-agent orchestration lets an agent delegate tasks to other agents and bring their results back into the same conversation." Instructions で `@` を入力して委任先を選ぶ。上限は20エージェント。制限: 委任された側はさらに委任できない。ルーティンで動くエージェントは委任できない。 — [Use agents](https://docs.aws.amazon.com/quick/latest/userguide/use-agents.md)
- モデルの選択: 現行の英語版 Create and configure agents には、モデルを選ぶ項目の記述がない。ルーティンの実行設定には "Mode – Choose Fast, Balanced, or Smart."、"Thinking effort"、"Memory"、"Sub-tasks" がある。 — [Routines](https://docs.aws.amazon.com/quick/latest/userguide/working-with-routines.md)
- 旧 UI（日本語版の機械翻訳、旧ドキュメント）: 左ナビの「チャットエージェント」→「チャットエージェントの作成」→ 自然言語で説明して「生成」、またはビルダーモード。項目: 名前、説明、アイコン、エージェントパーソナ（エージェント ID、ペルソナの手順）、コミュニケーションスタイル（プリセット: エグゼクティブ、技術的、クリエイティブ。トーン、レスポンス形式、長さ）、リファレンスドキュメント、ナレッジソース（スペースは最大1つ）、アクション、ウェルカムメッセージ、推奨されるプロンプト。「プレビューの更新」と「チャットエージェントの起動」で公開。 — [カスタムチャットエージェント（日本語版）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/custom-agents.html)（現行 UI と食い違う。現行ではない可能性が高い）
- ブラウザ版: 現行ドキュメントは、エージェントの作成と利用を "web and in the desktop app" の両方で使えると書く（上記の定義文）。ブラウザ版でのエージェント作成を禁じる記述は見つからなかった。

### Inferences
- 「Customize → Agents」の手順は、ブラウザ版（web）の操作と考えられる。ただし、ページに「web」と明記された手順ではなく、実機で確認が必要。
- 旧 UI の「会話の開始例」は、現行 UI では "starter prompts" に当たると見られる。

### Gaps
- Name と Description の文字数の上限（確認できなかった）。
- 現行 UI でのモデルの選択項目（確認できなかった）。
- 現行 UI の日本語名（確認できなかった）。
- プレビューの手順は、現行では「ドラフトをチャットでテスト」と書かれているだけで、画面の詳細は未確認。

---

## エージェントの指示の書き方（公式のベストプラクティス）

### Takeaway
公式は「指示は役割と目標、参照ドキュメントは変えたくない内容、スペースは変わる知識」と使い分けるよう勧める。指示の書き方の独立したガイド（良い例・悪い例）は確認できなかった。

### Cited Findings
- 3種類のコンテキスト: "Instructions: Goals, behavior, and when to use each source. Instructions apply to every conversation." / "Reference documents: Exact wording, templates, procedures, and rules. The agent uses them as written, and they are always available." / "Spaces: Business content that changes, such as documents, dashboards, and datasets. The agent searches spaces when needed, and respects each user's permissions." — [Create and configure agents](https://docs.aws.amazon.com/quick/latest/userguide/custom-agents.md)
- 推奨: "Use instructions to set the agent's role and goals. Use reference documents for content that must not change. Use spaces for knowledge that changes over time. Add only the capabilities the agent needs." — 同上
- 作成時の入力の指針: "Include its goal, who uses it, and what it produces." — 同上
- Instructions の説明: "The agent's goals, behavior, workflow, and boundaries." — 同上
- 複数エージェントの委任では、"Describe when to use each agent." — [Use agents](https://docs.aws.amazon.com/quick/latest/userguide/use-agents.md)

### Inferences
- Copilot のカスタム指示/エージェントの読者には、「指示は常に読み込まれる、参照ドキュメントは常に使える、スペースは必要なときに検索」という3区分が対応づけやすい。

### Gaps
- 指示の文例、禁止事項、長さの推奨など、書き方を詳しく述べたページは確認できなかった。

---

## 自律型エージェント／always-on エージェント

### Takeaway
スケジュール、受信メール、Quick のイベントの3種類のルーティンで、エージェントをクラウドで実行できる。ローカルのツール（自分の PC のファイル、ブラウザ操作、ローカルのコード実行）が要る手順だけは、デスクトップアプリが必要。ブラウザ版だけでルーティンを作る手順は公式に書かれている（チャットで頼む）。

### Cited Findings
- 種類と起動の条件: "There are three types of routine, each defined by what starts a run. A schedule runs at recurring times. An inbound email routine runs when an email arrives at a designated address. A Quick event routine runs when a specific event occurs in Quick, such as a file upload." — [Routines](https://docs.aws.amazon.com/quick/latest/userguide/working-with-routines.md)
- 実行環境: "Routines run in the cloud, so they run at their configured time even when your computer is off. The exception is a run that needs a local tool, such as reading a file on your machine, browser automation, or local code execution. For those steps, your computer must be on with the desktop app running and connected. Otherwise, Quick skips the run…" — 同上
- 人の承認: "When a run reaches an action that requires your approval, the run waits until you approve or deny the action." "Set limits on the actions a routine can take." — 同上
- 作成の場所: スケジュールは Chat で説明して作成（"In Quick, open Chat." → 説明 → 確認）。メールは Routines → Create。Quick event は Chat で説明。ルーティンが使える機能は、その **Uses** フィールドに載ったものだけ。管理者、コネクタ所有者、自分のアクセス制御が引き続き適用される。 — 同上
- スケジュールの制約: "A schedule can run as often as every 15 minutes. You can schedule it for certain days of the week, but not a specific day of the month." スケジュールは公開済み（published）のエージェントかフローを実行する。結果は Feed か Slack、メールなどに送れる（既定は Feed）。 — 同上
- メールの起動: アドレスの形式は `alias@region.mail.quick.aws.com`。既定の送信者は自分だけ。 — 同上
- Quick event の種類: 「File uploaded to a space」「Flow execution completed」。 — 同上
- 実行設定: "Mode – Choose Fast, Balanced, or Smart." / "Thinking effort" / "Memory" / "Sub-tasks – Let the agent break work into parallel sub-tasks." — 同上
- 監視: Mission Control は "a centralized command center in AWS Quick that gives you full visibility and management over all your agents and flows in one place." 実行中の run の一時停止、キャンセル、サードパーティ認可の承認・拒否ができる。KPI に "Agent hours – Total agent hours consumed." がある。ルーティンは Mission Control から独立したページになった。 — [Mission Control](https://docs.aws.amazon.com/quick/latest/userguide/mission-control.md)
- 自律の度合い: 2026年6月の発表で、利用者は承認の度合い（各ステップの承認〜広い目標の実行）を選べる、とある（上記 What's New の要約）。 — [What's New 2026/06](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-quick/)
- 利用できるプラン: What's New 2026/09 に、Professional は月 4 → 8 エージェント時間、Enterprise は 8 → 18 時間とある。"New users can create an account for free." — [What's New 2026/09](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/)

### Inferences
- 社内の利用条件では、書き込み系のアクションが制限されているため、承認が要る操作の多くは使えない可能性がある。
- 「ブラウザ版だけで使えるか」: クラウドのルーティンはデスクトップを要しないが、ローカルのファイル、ブラウザ操作が要る手順は要る。SharePoint、Outlook、Teams のコネクタ経由の作業は、クラウドで完結すると見られる（推測）。

### Gaps
- 「autonomous agent」を独立して定義したユーザーガイドのページ。AWS 機械学習ブログの本文（取得できなかった）。
- 無料アカウントの Plan 名と、Professional / Enterprise 以外の区分、社内のアカウントのプラン。
- 2026年9月発表の always-on が、ブラウザ版だけで使えるかの明記。What's New は "across desktop and mobile" と書き、ブラウザには触れない。

---

## スキル（Skills）

### Takeaway
スキルは、`SKILL.md` をルートに置いたフォルダで、エージェントが説明を手がかりに探し、一致するときか名前で呼ばれたときに本文を読み込む。公式ドキュメントの構造は GitHub Copilot のスキルとほぼ同じ。作成は Skills ページの Create から、From chat / From file / From folder の3つ。

### Cited Findings
- 定義: "Skills are reusable sets of instructions that teach your agents how to do a specific task. Each skill packages the steps and know-how for that task." — [Teach agents with skills](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.md)（公表日・最終更新日: 不明）
- 構造: "A skill is a folder with a SKILL.md file at its root. That file holds a description … and instructions … A skill can also reference tools and bundle reference files." 参照ファイルは "supporting files the instructions draw on, such as scripts, templates, or examples." 参照するツールは "defined separately, as connectors or built-in capabilities." — 同上
- 読み込みの仕組み: "Agents load skills in two stages. 1. Discovery: agents search skills by name and description to know when a skill is relevant. 2. Activation: when your request matches a skill's description, or you name the skill, the agent reads its full instructions into the conversation and then follows them, including the referenced tools and files." — 同上
- 使い方: 名前で言及（"use the Web Browser skill to check this page"）、自動の起動、詳細パネルの **Try it**（公開前のテスト用）。 — 同上
- 作成: Skills ページ → **Create** → **From chat**（"Quick drafts the instructions, selects the tools to reference, and creates the SKILL.md file."）、**From file**（`.md` か `.zip`）、**From folder**（ルートに `SKILL.md` があるフォルダ）。"When you finish a multi-step task in chat, Quick might offer to save those steps as a reusable skill." — 同上
- 下書きと公開: オーナーのスキルは Draft と Published の2つの版。Publish で live を置き換え、共有した全員が更新に移る。 — 同上
- 共有: "Publishing and sharing are separate steps." Share で人、グループ、または **Share with all**（アカウント全体）。受け取った人は Add to Quick の **Shared with me** から追加し、"stays in sync with your published version"。ロールは Owner と Viewer。Viewer は複製（Duplicate）して自分のスキルにできる。 — 同上
- 探す: Skills ページの **Browse all** → **Add to Quick**（**Official**＝AWS Quick が提供する第一者のスキル、**Shared with me**）。公式スキルは、日常の生産性、Sales / Marketing / Legal などの役割別、Finance / Healthcare and Life Sciences / Energy and Utilities などの業界別。 — 同上
- システムスキル: "Quick includes system skills, pre-installed skills for capabilities such as document creation, presentations, spreadsheets, web browsing, code execution, knowledge graph management, and transcription. They carry a System badge. You can try one and turn it on or off, but you cannot edit, duplicate, export, publish, share, or delete it." — 同上
- 管理者の制御（custom permissions）: Skills、Share skills with individuals、Share skills with all、Require approval to share skills。 — 同上
- エージェントへの割り当て: エージェントの Capabilities → Skills で選ぶ。未設定だと全スキルを使える。指示内で `@` でスキルを参照できる。 — [Create and configure agents](https://docs.aws.amazon.com/quick/latest/userguide/custom-agents.md)
- Anthropic の Agent Skills との関係: 公式ユーザーガイドの定義は「SKILL.md をルートに置いたフォルダ」。AWS 機械学習ブログ「How skills and agents work in AWS Quick」について、検索ツールの要約は「Quick のスキルは、Anthropic が開発しオープンスタンダードとして公開した Agent Skills の仕様に従う」「progressive disclosure で読み込む」と述べた。ただし、ブログ本文は取得できず、この点は原文で確認できていない（検索結果の要約のみ）。 — [How skills and agents work in AWS Quick](https://aws.amazon.com/blogs/machine-learning/how-skills-and-agents-work-in-aws-quick/)（公表日: 不明）
- デスクトップのスキル: 検索結果の要約に、デスクトップのスキルは「preview」で、スキルを指示・ツール・参照ファイルで作成する、組み込みスキルの一覧は変わりうる、とある（`skills-desktop` ページ。本文は取得できず）。 — [skills-desktop](https://docs.aws.amazon.com/quick/latest/userguide/skills-desktop.md)（検索結果の要約）
- ブラウザ版: 現行の Teach agents with skills は「Skills page in AWS Quick」から管理すると書き、デスクトップだけの機能とは書いていない。Agents の定義文は web と desktop の両方で使えるとする。

### Inferences
- 構造（SKILL.md、説明で選ぶ、名前で指定、参照ファイル）は Copilot のスキルとほぼ同じ。違いは、Quick のスキルはブラウザの画面で作成・公開・共有でき、共有の相手と管理者の承認が Quick の機能であること。
- `.zip` / フォルダのアップロードを使えば、Copilot 用に書いた SKILL.md を持ち込める可能性がある。ただし、frontmatter の項目（name、description）の必須・任意、スクリプトの実行可否は、確認できなかった。

### Gaps
- スキルの発表日（いつ GA か）。確認できなかった。
- SKILL.md の frontmatter の仕様（name、description の上限、必須項目）。確認できなかった。
- スクリプトを含むスキルが、ブラウザ版で実行できるか（"code execution" のシステムスキルはある。実行環境は未確認）。
- Anthropic の Agent Skills との互換の原文（ブログ本文を取得できなかった）。
- スキルを使える最低のプラン。確認できなかった。

---

## エージェント、スキル、フロー、スペースの使い分け

### Takeaway
公式ドキュメントの記述は、役割の定義にとどまる。「いつどれを使うか」を比較して述べたページは確認できなかった。

### Cited Findings
- スキル: 作業の手順とノウハウをまとめ、エージェントが必要なときに適用する。 — [Teach agents with skills](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.md)
- スペース: 変わる業務の内容（ドキュメント、ダッシュボード、データセット）をエージェントが必要なときに検索する知識。 — [Create and configure agents](https://docs.aws.amazon.com/quick/latest/userguide/custom-agents.md)
- フロー: エージェントはフローの自動化（Quick Flows）でも使える。"You can also use your agents while automating your routine tasks with Quick Flows." ルーティンは、公開済みのフローも実行できる。 — [Use agents](https://docs.aws.amazon.com/quick/latest/userguide/use-agents.md)、[Routines](https://docs.aws.amazon.com/quick/latest/userguide/working-with-routines.md)
- ブログ「How skills and agents work in AWS Quick」が、この比較を扱うと見られるが、本文を取得できなかった。

### Inferences
- 資料では、Copilot の用語に対応づけるなら、スキル＝手順、スペース＝知識、エージェント＝役割と使えるものの組、フロー＝決まった手順の自動化、ルーティン＝起動の条件、と整理できる。ただし、これは調査者の整理で、公式の比較ではない。

### Gaps
- 公式の使い分けの表、またはガイドライン（確認できなかった）。

---

## 利用できるプランと、管理者が制限できる項目

### Takeaway
エージェントの作成、チャット、スキルの共有は、管理者の custom permissions で制限できる。プランごとの機能差は、取得できた範囲では「エージェント時間」だけ。

### Cited Findings
- エージェントの権限: "If you restrict Agents, you turn off agents, including chat and creation. If you restrict Create agents, users can chat with agents but can't create them. When you restrict spaces, knowledge bases, or actions, agents follow the same restrictions. Users without access to agents don't see agents in the navigation pane." — [Share and manage agents](https://docs.aws.amazon.com/quick/latest/userguide/share-manage-agents.md)
- そのほかの管理者の制御: "Installed by default"（既定でインストール）、Quick system agent の所有者の指定（Manage assets）、ブロックする語（"Blocked words and guardrails"）。 — 同上
- スキルの制御: 前節を参照。 — [Teach agents with skills](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.md)
- 管理者は、組織の既定のエージェントを選べる。 — [Agents in AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/working-with-agents.md)
- プラン: 2026年9月の発表で、Professional は月 8 時間、Enterprise は月 18 時間のエージェント時間。 — [What's New 2026/09](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/)
- 旧ドキュメント: チャットエージェントを作成できるロールは「Amazon Quick の料金」ページで確認、と書かれている。 — [カスタムチャットエージェント（日本語版）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/custom-agents.html)

### Gaps
- プランごとのエージェント、スキルの利用可否の表（確認できなかった。料金ページは未取得）。

---

## 2026年9月〜12月の変更点

### Takeaway
エージェントとスキルに関する確認できた変更は、9月の always-on とエージェント時間の増加、11月の re:Invent 関連の発表（AWS Quick Assist などの周辺）。スキルの変更履歴は確認できなかった。

### Cited Findings
- 2026-09-09: always-on（クラウドで動くスケジュールタスクと監視エージェント）、エージェント時間の増加、管理者の制御（モバイル端末の管理、個別ユーザーの権限、Microsoft Purview の DLP）。"Quick spaces and Quick apps now run natively on the desktop." — [What's New 2026/09](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/)
- 2026年11月（URL からの推定）: re:Invent 2026 の発表一覧に、AWS Quick Assist（プロアクティブな機能）、Quick Docs（プレビュー）、業界別ソリューション（プレビュー）、Kiro との連携と共通ライセンス、法務チーム向け Quick、Salesforce / Tableau / Informatica のプラグインがある。エージェントやスキルそのものの新機能として明記された項目は、この一覧にはなかった。 — [AWS re:Invent 2026 news](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)
- 検索結果の要約（二次情報）: re:Invent で AWS Context が GA になり、Quick が使えるようになった、音声モード、プロアクティブなアシスタントが追加された、との記述。Quick Docs（2026年12月プレビュー）、Quick Sheets / Slides（2027年1月プレビュー）はドイツの報道。 — [Computerwoche](https://www.computerwoche.de/article/4257219/aws-reinvent-2026-die-neuheiten-im-uberblick.html)（二次情報、原文未確認）
- 現行ドキュメントの変更らしき点: ルーティンが Mission Control から独立し、専用ページになった。Mission Control の指標とダッシュボードのウィジェットは、ホームの "My stuff" から Mission Control に移った。 — [Mission Control](https://docs.aws.amazon.com/quick/latest/userguide/mission-control.md)（変更の時期は不明）

### Gaps
- スキルの発表日、スキル機能の変更履歴。
- 各ページの最終更新日（ドキュメントのページに日付の表示がなく、不明）。

---

## 依頼者の主張の検証

### Takeaway
「AI エージェント、エージェントの作成、スキルという機能がある」は、現行の英語版ユーザーガイドで裏付けられた。「これらはブラウザ版で使える」は、ほぼ裏付けられるが、明示の一文はない。

### Cited Findings
- 裏付け（機能の存在）: エージェントの作成（Customize → Agents → Create）、スキルの作成（Skills → Create）が、現行ユーザーガイドにある。 — [Create and configure agents](https://docs.aws.amazon.com/quick/latest/userguide/custom-agents.md)、[Teach agents with skills](https://docs.aws.amazon.com/quick/latest/userguide/working-with-skills.md)
- 裏付け（ブラウザ版）: "You can use agents on the web and in the desktop app. Your agents, conversations, and routines are available across both." — [Agents in AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/working-with-agents.md)
- 食い違い・限定: (1) ローカルのツールが要る処理（自分の PC のファイル、ブラウザ操作、ローカルのコード実行）はデスクトップアプリが必要。 — [Routines](https://docs.aws.amazon.com/quick/latest/userguide/working-with-routines.md)。(2) 検索結果の要約では、デスクトップのスキルとエージェントは preview と書かれている（本文未取得）。(3) 日本語版ドキュメントは旧 UI のままで、手順が現行と違う。(4) 管理者が Agents、Create agents、Skills を制限できるため、利用者によっては使えない。
- 製品名: 現行ドキュメントは「AWS Quick」。依頼者の「Amazon Quick」は、URL、2026年1〜6月の発表の名称と一致する。

### Gaps
- 社内で実際に、どの機能が使えるか（管理者の設定による）。実機で確認が必要。
