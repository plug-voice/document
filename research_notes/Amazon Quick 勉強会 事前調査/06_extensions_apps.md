# Amazon Quick の拡張機能（ブラウザ、Office）、Quick Docs / Sheets / Slides、デスクトップアプリ（2026年12月14日時点）

調査日: 2026年12月14日。調査の上限（ツール呼び出し約15回）に達したため、未確認の項目は各節の Gaps に書いた。
全体の注意: 公式ユーザーガイドは製品名を「AWS Quick」と表記し、What's New とブログは「Amazon Quick」と表記している。2つの表記が混在している（ガイドの本文中の表記の例: 「The AWS Quick browser extension」）。ユーザーガイドの各ページは取得時点の最新版で、ページに公表日や最終更新日の表示は取得できなかった（公表日は「不明」）。

## 1. 公式の呼び名と、拡張機能の一覧、GA かプレビューか

### Takeaway
公式ユーザーガイドは「extensions（拡張機能）」と呼ぶ。「add-in」は、Microsoft 365 管理センター側の用語や、Office の権限の説明（「Word add-in」）に出てくる。一覧は、ブラウザ、Outlook、Excel、Word、PowerPoint、Slack、Teams の7つ。Microsoft 365 の4つ（Excel、PowerPoint、Word、Outlook）は2026年8月17日に GA になった。依頼者の主張「アドインには、Outlook、Excel、Word、PowerPoint、ブラウザがある」は、一覧と一致する（呼び名は extensions）。

### Cited Findings
- 公式の呼び名は extensions。ページ題名は「Connect AWS Quick to your existing tools with extensions」。原文: "The following extension types are available: Browser extension / Microsoft Outlook extension / Microsoft Excel extension / Microsoft Word extension / Microsoft PowerPoint extension / Slack extension / Microsoft Teams extension" — [Connect AWS Quick to your existing tools with extensions（公表日: 不明）](https://docs.aws.amazon.com/quick/latest/userguide/working-with-extensions-detail.md)
- ブラウザ拡張の説明: "Analyze web pages, act on them in your connected apps, and reach your enterprise knowledge from any tab in Google Chrome, Firefox, and Microsoft Edge. No admin setup required." — 同上
- 拡張機能は Web、デスクトップ、モバイルと同じ Quick のランタイムの一部で、会話は Quick のアカウントに保存される。原文: "Extensions are part of the same Quick runtime as the web, desktop, and mobile experiences. Your conversations, agents, and context are kept in your AWS Quick account, so you can start work in an extension and continue it on the web, desktop, or mobile without losing context." — 同上
- Microsoft 365 の4つの拡張機能の GA。2026年8月17日。原文: "Amazon Quick announces the general availability of Microsoft 365 extensions for Excel, PowerPoint, Word, and Outlook."（WebFetch の要約から。1引用は125文字までの制限があり、全文は未取得）。リージョン: US East (N. Virginia)、US West (Oregon)、Asia Pacific (Sydney)、Europe (Ireland)、Asia Pacific (Tokyo)、Europe (Frankfurt) — [Amazon Quick Microsoft 365 extensions are now generally available（2026年8月17日）](https://aws.amazon.com/about-aws/whats-new/2026/08/amazon-quick-microsoft-365-extensions-generally-available)
- Excel と PowerPoint の拡張機能は2026年4月にプレビューで発表され、Word の拡張機能はそのとき更新された（題名: "Amazon Quick adds Microsoft Excel, PowerPoint extensions and updates the Word extension (Preview)"）。本文の引用は未取得。日本語版の題名は「Amazon Quick が Microsoft Excel および PowerPoint 拡張機能を追加し、Word 拡張機能を更新 (プレビュー)」 — [What's New（2026年4月。日付の日は不明）](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-quick-microsoft-excel) / [日本語版](https://aws.amazon.com/jp/about-aws/whats-new/2026/04/amazon-quick-microsoft-excel/)
- 公式ブログ "AWS Quick for Microsoft 365: Agentic AI where you work" が存在する。本文は取得できなかった（切り詰められた）— [AWS Machine Learning Blog（公表日: 不明）](https://aws.amazon.com/blogs/machine-learning/amazon-quick-for-microsoft-365-agentic-ai-where-you-work/)
- 反証の候補: 検索の要約によると、Excel のドキュメントがプレビュー表記のまま残っていると読める記述があった。私が取得した Excel の2ページ（excel-extension.md、excel-extension-guide.md）には、プレビューの表記はなかった。要約は二次的なので採用しない。

### Inferences
- 依頼者の「アドイン」は、公式では「extension」。資料では公式の呼び名「拡張機能」に合わせ、Office の文脈で「アドイン」と補うのがよい（Office 側の用語は add-in）。
- ブラウザ拡張の GA 日は、今回は確認できなかった。Microsoft 365 の4つは GA 済み。

### Gaps
- ブラウザ拡張、Slack、Teams の GA / プレビューの区分と発表日。
- Word の拡張機能が最初に発表された日（2026年4月より前のはず）。
- 日本語版ドキュメントでの名前（「拡張機能」と推測されるが、ja_jp のページは今回取得していない）。

## 2. ブラウザの拡張機能

### Takeaway
Chrome、Firefox、Edge に対応し、管理者の設定なしで利用者がストアから入れられる。開いているページや複数タブについて質問でき、スペース、エージェント、フロー、コネクタ（外部アプリへの操作）が使える。公式ドキュメントに、ブラウザ画面そのものを自動操作する（クリックや入力を代行する）機能の記述は見つからなかった。

### Cited Findings
- 対応ブラウザ: "Google Chrome / Mozilla Firefox / Microsoft Edge" — [AWS Quick browser extension（公表日: 不明）](https://docs.aws.amazon.com/quick/latest/userguide/browser-extension-user-guide.md)
- インストール: Firefox は Mozilla の Firefox Add-ons、Chromium 系（Edge を含む）は Chrome ウェブストア。ストアの URL は、https://addons.mozilla.org/en-GB/firefox/addon/amazon-quick/ と https://chromewebstore.google.com/detail/amazon-quick/innkphffipcmiflfibbeghfnkifiokgo — 同上。ストアの掲載ページ自体は未確認。
- 原文: "The AWS Quick browser extension extension doesn't need any admin setup to install and use." — 同上
- できること（原文の見出し）: "Understand any web page: Ask questions about the page you're viewing or about several open tabs at once. Right-click any selection to get an explanation or to chat about it with Quick. Pull out key details, compare sources, and draft content from what you're reading." — 同上
- "Reach your enterprise knowledge: Type @Quick in your address bar or open Quick from your browser toolbar to ask anything. Get answers from your spaces, knowledge bases, dashboards, and connected apps, or switch to a specialized agent for curated responses." — 同上
- "Curate your organization's knowledge: Ask Quick to add a web page to a space so that your team can use it in future work." — 同上
- "Connect your work across tools: Use your connectors to act on the page, such as updating a ticket's status or logging a prospect in your CRM. Run flows with the page as context, and turn your web research into a Word document or a PowerPoint deck." — 同上
- 操作の流れ: ページを開く → 拡張機能を開いてサインイン → チャットに "Summarize this page" などと入力。タブの追加は「+」→ "Add tabs"。ファイルの追加はクリップのアイコン → "Add to chat"。 — 同上
- フロー: "You can run any flow that you created or that was shared with you directly from the browser extension chat." 実行中は進捗の表示があり、"End" で止められる。 — 同上
- 制限: "The browser extension supports up to a total of 20 web pages and uploaded files at a time." — 同上
- 保存期間: 会話は365日、ピン留めまたはフォルダに移した会話は750日。 — 同上
- 組織への展開: 作成者（author）が拡張機能を有効にした後、Chrome Enterprise、Firefox Enterprise、Edge Enterprise のポリシーで配布できる。 — 同上
- ブラウザの自動操作: 拡張機能のページには「画面のクリックや入力を自動で行う」という記述がなかった（上の原文のとおり、できることは質問、コネクタによる操作、フローの実行）。一方、デスクトップアプリのページには "browser automation in your own browser" とある（4節）。

### Inferences
- 「ページの操作」は、ブラウザ拡張では「コネクタ経由で外部アプリを更新する」ことで、ブラウザの自動操作は、デスクトップアプリ側の機能と読める。確証はない。

### Gaps
- Chrome ウェブストアの掲載ページ（バージョン、更新日、権限）。
- ブラウザ拡張でのモデルの選択ができるか。記述なし。
- ブラウザ拡張でスキルが使えるか。記述なし。

## 3. Word、Excel、PowerPoint の拡張機能

### Takeaway
3つとも、右側のパネル（side panel）の Quick に自然言語で依頼し、文書やブックに直接書き込ませる。管理者の設定なしに、利用者がアプリストアから入れられる。Windows と macOS の Office で動く。Web 版 Office での対応は、取得した原文に記述がなかった。

### Cited Findings
**共通**
- 実行方式: "The AWS Quick Word extension uses generative AI to create and execute code within your Word application sandbox to help you perform tasks within Word. AI can make mistakes and perform inaccurate actions within your Word document."（Excel、PowerPoint も同じ構文）— [Deploying the Microsoft Word extension（公表日: 不明）](https://docs.aws.amazon.com/quick/latest/userguide/word-extension.md)
- ランタイム: "On Windows, it uses the Microsoft Edge WebView2 runtime. On macOS, it uses the WebKit2 runtime." — 同上
- データの扱い: "No document content is read when the side panel is closed, and no data is sent to AWS Quick unless you explicitly send a prompt." / "AWS Quick does not use your user data for service improvement or for training its underlying large language models (LLMs)." — [AWS Quick Microsoft Word extension（公表日: 不明）](https://docs.aws.amazon.com/quick/latest/userguide/word-extension-guide.md)
- 課金: "the time AWS Quick spends working on their requests is metered per second and counts toward agent hours." — 同上の管理者向けページ
- 権限: Office JavaScript API の `ReadWriteDocument`。"Can read and make changes to your document / Access your profile information such as your name, email address, company name, and preferred language / Can send data over the Internet" — 同上
- 会話は Office の拡張機能から Quick の会話履歴に残り、保存期間は365日（ピン留めは750日）。一方、"not indexing Microsoft Word conversations into your company's AWS Quick instance"（Word の会話は会社の Quick のインスタンスにインデックスしない）— word-extension-guide

**Word**
- 管理者向けページの要約: "Generate formatted documents using style guides and templates and Quick's enterprise data and apps. / Make small- or large-scale edits to your document while maintaining its writing style and structure. / Format or restructure your documents. / Redline your documents with track changes and/or comments enabled." — [word-extension.md](https://docs.aws.amazon.com/quick/latest/userguide/word-extension.md)
- 利用者向けのできること: "Draft documents from scratch"（見出し、表、スタイル付きで直接書く）、"Edit and refine"（書き換え、再構成、短縮、トーンの変更。変更は確認して残すものを選べる）、"Review and redline against your rules"（"Suggestions appear in Word's track changes and comments"）、"Connect your work across tools"（フローとコネクタ。文書をスペースに追加）、"Get personalized drafts" — word-extension-guide
- プロンプト例（原文）: "Review this contract against our standard terms in [reference document] and redline any deviations with track changes." / "Read the comments in this document and address each piece of feedback, making the requested changes directly." / "Shorten the background section by half and make the tone more formal." — 同上
- 公式ガイドの文書の要約や質問への回答は、できることの一覧に明記されていない（"Ask about the open email thread" のような記述が Outlook にはあるが、Word にはない）。

**Excel**
- 管理者向けページ: "Perform in-depth analysis of their workbooks and generate insights. / Import, clean up, and format data from Quick's enterprise knowledge and apps. / Generate tables and charts. / Automate spreadsheet operations such as formatting and applying filters and transformations. / Apply Excel functions and build and decode complex workbooks." — [excel-extension.md](https://docs.aws.amazon.com/quick/latest/userguide/excel-extension.md)
- 利用者向け: "Build models and workbooks from your data"、"Validate and debug"（"Ask Quick to explain the logic behind any cell, formula, or table. Find and fix formula errors"）、"Run deep analysis"（"Create pivot tables and charts with a single prompt"）、"Use enterprise knowledge: Choose an agent or a space to respond from"、"Connect your work across tools" — [excel-extension-guide.md](https://docs.aws.amazon.com/quick/latest/userguide/excel-extension-guide.md)
- プロンプト例: "Create a pivot table showing totals by category and region." / "Explain the formula in cell D5 and suggest a more efficient approach." / "Find and fix any formula errors or inconsistencies in this sheet." — 同上
- 「Excel のブックに、Quick のダッシュボードのデータを取り込む」ことが前提の説明が多い（Quick のデータがなくても使えるかは、記述なし）。

**PowerPoint**
- 原文: "Create visually appealing and formatted templates using their own templates and brand guidelines. / Create and edit slides and visuals within PowerPoint using natural language and their Quick enterprise data and apps. / Make decks presentation ready by streamlining operations such as restructuring presentations, applying transitions, and more." — [powerpoint-extension.md](https://docs.aws.amazon.com/quick/latest/userguide/powerpoint-extension.md)
- 拡張機能の一覧のページの説明: "Build on-brand, data-driven presentations from your organization's knowledge and dashboards, and edit slides using natural language." — working-with-extensions-detail
- PowerPoint の利用者向けガイド（powerpoint-extension-guide）は取得していない。スピーカーノートの作成など、ノートの記述は確認できなかった。

**インストール**
- 利用者は、各 Office アプリのストアで "AWS Quick" を検索して追加する。"All users can install the AWS Quick Word extension without administrative setup if they can access the Microsoft Word app store." Microsoft の掲載ページ: Word https://marketplace.microsoft.com/en-us/product/WA200010615 、Excel .../WA200010611 、PowerPoint .../WA200010606 、Outlook .../WA200010695（掲載ページ自体は開いていない）— 各ページ

### Inferences
- 3つとも「Quick のサイドパネル → 依頼 → 文書に直接反映（Word は変更履歴とコメント）」という操作で通せる。
- 「メーター課金（agent hours）」があるので、利用量の条件は、社内の契約を確認する必要がある。

### Gaps
- Web 版の Word、Excel、PowerPoint で動くか。ランタイムの記述は Windows と macOS のみで、Web 版の記述はなかった。
- 対応する Office のバージョン、Microsoft 365 のプランの要件（利用者側）。管理者の前提は "Microsoft 365 Business subscription" のみ確認。
- PowerPoint の利用者向けガイドの内容（ノートの作成、要約、書き換え）。
- Word の「要約」「質問」の可否、Excel の「セルへの書き込み」の個別の記述（ビルド、書式、フィルターの記述はある）。
- モデルの選択、スキル、フローが Office の拡張機能で使えるか。フローとコネクタは Word の記述にある。エージェントとスペースは Excel の記述にある（"Choose an agent or a space"）。モデルの選択とスキルは記述なし。

## 4. Outlook、Teams、Slack の拡張機能

### Takeaway
Outlook は受信箱の優先度付け、予定の管理、返信の下書き、決定事項の抽出ができる。Teams と Slack は、管理者が拡張機能のアクセスを設定してから、作成者が配備する方式。社内では Outlook の拡張機能は制限されていて使えない（依頼者の説明。資料では扱いを短くしてよい）。

### Cited Findings
- Outlook の原文: "Prioritize your inbox, manage your calendar, draft replies grounded in your organization's knowledge, and capture decisions and action items from email threads." — [working-with-extensions-detail](https://docs.aws.amazon.com/quick/latest/userguide/working-with-extensions-detail.md)
- Outlook の一部の機能は Microsoft Graph API の権限が必要で、管理者の許可が要る。原文: "Some features, such as inbox prioritization, calendar management, and email organization, require Microsoft Graph API permissions that must be granted by your administrator." — [outlook-extension-guide.md（公表日: 不明）](https://docs.aws.amazon.com/quick/latest/userguide/outlook-extension-guide.md)（依頼者の「Outlook は制限されていて使えない」と整合する可能性があるが、因果は確認できない）
- Teams: "Integrate Quick into your Teams workspace for real-time collaboration, thread analysis, and knowledge retrieval during meetings and conversations. Requires admin to configure extension access." — working-with-extensions-detail
- Slack: "Access Quick capabilities directly within Slack channels and direct messages, enabling seamless collaboration and knowledge sharing without leaving your team communication platform. Requires admin to configure extension access." — 同上

### Gaps
- Teams と Slack のユーザーガイドの本文（teams-extension-guide、slack-extension-guide）は取得していない。上の概要だけ。
- Outlook が組織で使えない原因の確認（Graph API の権限か、アドインのポリシーか）。

## 5. インストールと有効化の仕組み（管理者と利用者の分担）

### Takeaway
ブラウザと Office の5つ（Outlook を含む）は、管理者の設定なしで利用者がストアから入れられる。管理者が組織へ一括で配備する場合は、Microsoft 365 管理センターの「Integrated apps」で、全員か指定のユーザー・グループに割り当てる。Slack と Teams は、Quick の管理者が先に extension access を設定する。拡張機能ごとの有効・無効を管理者が決める仕組みは、Slack と Teams の extension access で確認できたが、ブラウザと Office では確認できなかった。

### Cited Findings
- 原文: "The AWS Quick browser extension, Microsoft Outlook extension, Microsoft Word extension, Microsoft Excel extension, and Microsoft PowerPoint extension don't require admin setup to install and use. For the Slack and Microsoft Teams extensions, your Quick admin must configure AWS Quick access before authors can deploy them." — working-with-extensions-detail
- 配備の手順（Word。Excel と PowerPoint も同じ）: M365 admin center にログイン → "Settings" > "Integrated apps" → "Get apps" → "AWS Quick" を検索 → 対象のアプリのタイルで "Get it now" → 追加を確認 → "Assign users" で "Entire organization" または "Specific users/groups" → 権限を確認して "Next" → "Finish Deployment"。前提: "Have a Microsoft 365 Business subscription and be a Global Admin or have administrative permissions (specifically `AppCatalog.ReadWrite.All`)" と "Have an AWS Quick instance." — [word-extension.md](https://docs.aws.amazon.com/quick/latest/userguide/word-extension.md)
- extension access の役割: "IAM Administrators: Can enable/remove extension access, create extensions, assign owners, and control extension availability for the organization. / Authors: Can create and install extensions using administrator-enabled access, and edit/delete extensions they own. / Readers: Can use all enabled extensions but cannot create or modify them." インストール済みの拡張機能は "Connections > Extensions" で管理する。 — [Configuring extensions in AWS Quick（公表日: 不明）](https://docs.aws.amazon.com/quick/latest/userguide/extension-access.md)
- 同ページ: "Only administrators with IAM credentials can configure extension access and deploy extensions"。拡張機能が使えるようになった後は "the extension is available to all users, regardless of their role or subscription." — 同上
- ブラウザ拡張の組織配備: Chrome Enterprise、Firefox Enterprise、Edge Enterprise のポリシー（Google 管理コンソールの組織部門ポリシーなど）で配布する。 — browser-extension-user-guide

### Inferences
- 社内でアドインが使える状態は、この「利用者が自分で入れられる」または「社内の IT 部門が M365 管理センターで配備した」のどちらか。社内の実際の配備方法は依頼者に確認が必要。
- Outlook が使えない社内の事情は、M365 側のアプリ制限による可能性がある（推測）。

### Gaps
- 拡張機能ごとに管理者が有効・無効を決められるか。IAM 管理者が "control extension availability" できるという記述はあるが、ブラウザと Office の5つで、Quick 側の設定が実際にあるかは確認できなかった。M365 管理センター側でアプリの割り当てを制御できることは確認した（Word の手順）。

## 6. 拡張機能の中で使えるチャットの機能（モデル、スペース、エージェント、フロー、スキル）

### Takeaway
スペース、エージェント、フロー、コネクタ、ナレッジベース、ダッシュボードは、記述がある。モデルの選択とスキルは、拡張機能の公式ページでは確認できなかった。

### Cited Findings
- スペース、ナレッジベース、ダッシュボード、エージェント: ブラウザ拡張に "Get answers from your spaces, knowledge bases, dashboards, and connected apps, or switch to a specialized agent for curated responses." — browser-extension-user-guide
- エージェントとスペースの選択: Excel に "Choose an agent or a space to respond from" — excel-extension-guide
- フロー: ブラウザ拡張に専用の節 "Run AWS Quick Flows in the browser extension"。Word、Excel、Outlook に "Run flows and use your connectors to act on ..." — 各ガイド
- 全拡張機能の共通: "All extensions integrate with your organization's Quick knowledge bases, custom agents, and configured data sources to provide relevant, accurate responses based on your permissions and access levels." — working-with-extensions-detail
- 記憶とパーソナライズ: 各拡張機能に "Quick learns your preferences and writing style over time." — 各ガイド

### Gaps
- モデルの選択（拡張機能の中で選べるか）。記述なし。
- スキル（Skills）の利用。拡張機能のページに記述なし（デスクトップアプリのページには "create skills that teach Quick new workflows" とある）。

## 7. Quick Docs / Quick Sheets / Quick Slides

### Takeaway
2026年11月30日の re:Invent で発表された、Quick の中の AI ネイティブな文書、表計算、スライドのアプリ。Quick Docs は2026年12月に顧客向けプレビュー、Sheets と Slides は2027年1月の予定。Office の拡張機能とは別の製品で、Office のファイルを取り込み・書き出しできると報じられている。ただし、取得できたのは二次情報だけで、AWS の一次情報は確認できていない。

### Cited Findings（すべて二次情報。AWS の一次情報は未取得）
- 検索結果の要約: 2026年11月30日に re:Invent で発表。Quick Docs は2026年12月にプレビュー、Quick Sheets と Quick Slides は2027年1月。GA の日付は未発表。管理者が組織をプレビューに登録する必要がある（承認が必要）。Word、Excel、PowerPoint のファイルの取り込みと、Microsoft の形式での書き出しができる。人と AI エージェントが同じファイルで作業する — [GeekWire「Amazon takes on Microsoft 365 and Google Docs with its own AI-native docs, spreadsheets and slides」（2026年11月30日）](https://www.geekwire.com/2026/11/30/amazon-takes-on-microsoft-365-and-google-docs-with-its-own-ai-native-docs-spreadsheets-and-slides/)（取得は403。検索結果の要約のみ）、[TechRepublic](https://www.techrepublic.com/article/news-aws-quick-docs-sheets-slides-preview/)（本文は未取得）
- 料金は「既存の料金に含まれる」という要約があったが、原文では確認できていない。

### Inferences
- 社内の利用者が今日使えるかは、管理者のプレビュー登録の有無による。勉強会では「発表された新しい機能」の紹介にとどめるのが安全。

### Gaps
- AWS の一次情報（aboutamazon.com の発表、AWS What's New、ユーザーガイド）。今回は取得できなかった。
- プレビューの利用条件、リージョン、料金。
- Office の拡張機能との関係（置き換えか併存か）。報道では「取り込み・書き出し」としか書かれていない。

## 8. デスクトップアプリ

### Takeaway
2026年4月28日にプレビューで発表され、2026年9月9日に macOS と Windows で GA になった。ブラウザ版にはなく、デスクトップアプリだけでできることは、ローカルのフォルダのファイルの読み書き・検索、自分のブラウザの自動操作、ローカルでのコード実行、ローカルの MCP サーバーとコーディングエージェントの接続。社内では使えない（依頼者の説明）。依頼者の主張「デスクトップ版とブラウザ版がある」は、確認できた（さらにモバイルがある）。

### Cited Findings
- GA: 2026年9月9日、"Amazon Quick desktop app is now generally available on macOS and Windows"。リージョンは7つ（US East (N. Virginia)、Asia Pacific (Sydney)、US West (Oregon)、Europe (Ireland)、Europe (London)、Asia Pacific (Tokyo)、Europe (Frankfurt)）（検索結果の要約）— [Amazon Quick desktop app is now generally available on macOS and Windows（2026年9月9日と報告）](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-desktop-app-generally-available-macos-windows/)。本文は未取得。
- プレビュー: "Amazon Quick now available as a desktop application for macOS and Windows (Preview)"（2026年4月28日と報告）— [What's New](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-quick-macos-windows-preview/)。本文は未取得。
- GA に関する公式ブログ: [Amazon Quick is now generally available on desktop](https://aws.amazon.com/blogs/machine-learning/amazon-quick-is-now-generally-available-on-desktop/)（本文は未取得）。二次報道: [SiliconANGLE（2026年9月10日）](https://siliconangle.com/2026/09/10/amazon-makes-its-agentic-ai-platform-quick-generally-available-for-desktop-on-windows-and-macos/)
- ユーザーガイドの定義: "AWS Quick on desktop is a native application that extends AWS Quick to your machine." / "You grant access to the folders you choose, and Quick reads, writes, searches, and indexes them directly." — [What is AWS Quick on desktop?（公表日: 不明）](https://docs.aws.amazon.com/quick/latest/userguide/what-is-desktop.md)
- デスクトップが加えるもの。原文: "What the desktop application adds is access to your machine: the files in the folders you grant, browser automation in your own browser, local code execution, and MCP servers and coding agents you configure locally." — 同上
- 拡張性。原文: "You connect MCP servers to add custom tools and integrations, delegate development tasks to coding agents, use browser automation to interact with web applications, and create skills that teach Quick new workflows." — 同上
- 会話、記憶、ナレッジグラフ、エージェントが作成したファイルは、Quick のアカウントに保存され、Web、モバイル、デスクトップで共有される — 同上
- エンタープライズのアカウントは、先に "Setting up AWS Quick on desktop for enterprise deployments" を読む。管理者向けページ "Administering AWS Quick on desktop" がある — [AWS Quick on desktop](https://docs.aws.amazon.com/quick/latest/userguide/amazon-quick-desktop.md)
- 反証・食い違いの候補: 検索の要約は、ユーザーガイドのデスクトップのページが「プレビューで Plus と Enterprise のアカウント向け」と述べていると言うが、私が取得した amazon-quick-desktop.md と what-is-desktop.md には、プレビューの記述はなかった。要約は採用しない。

### Gaps
- GA の発表の原文。
- デスクトップのスキルの仕様、MCP の設定方法の詳細。
- 「ブラウザ版にあるが、デスクトップにないもの」。

## 9. 2026年9月〜12月の変更点

### Takeaway
確認できた変更は、デスクトップアプリの GA（9月9日）、Microsoft 365 拡張機能の GA（8月17日。9月より前だが、直近4か月）、Quick Docs / Sheets / Slides の発表（11月30日）。拡張機能そのものの9月以降の変更履歴は、確認できなかった。

### Cited Findings
- 上の1、7、8節の日付を参照。
- 検索結果に、"Amazon Quick now supports document and visual creation in chat"（2026年4月）がある。拡張機能ではなくチャットの機能。本文は未取得 — [What's New](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-quick/)

### Gaps
- 拡張機能（ブラウザ、Office）の2026年9月〜12月の更新。What's New の一覧と、ユーザーガイドの文書履歴を取得できなかった。

## 10. 依頼者の主張の検証まとめ

- 「アドインには、Outlook、Excel、Word、PowerPoint、ブラウザがある」: 裏付けあり。公式の一覧は、この5つに Slack と Teams を加えた7つ。呼び名は extensions。 — [working-with-extensions-detail](https://docs.aws.amazon.com/quick/latest/userguide/working-with-extensions-detail.md)
- 「デスクトップ版とブラウザ版がある」: 裏付けあり。デスクトップは macOS と Windows で2026年9月9日に GA。ほかにモバイルもある（"web, desktop, and mobile experiences"）。 — 同上、what-is-desktop
- 反証: 見つからなかった。ただし、Slack、Teams もあるため、「5つだけ」ではない。

## 11. 出典の公表日の一覧（鮮度の確認）

| 出典 | 公表日 | 区分 |
| --- | --- | --- |
| What's New: Microsoft 365 extensions GA | 2026年8月17日 | 直近4か月より少し前だが半年以内 |
| What's New: デスクトップ GA | 2026年9月9日（報告） | 直近3か月 |
| What's New: Excel、PowerPoint 拡張機能（プレビュー） | 2026年4月 | 半年より古い。8月の GA で置き換わっている |
| What's New: デスクトップ（プレビュー） | 2026年4月28日（報告） | 半年より古い。9月の GA で置き換わっている |
| ユーザーガイド各ページ | 不明（取得時点の最新版） | 公式ドキュメントの最新ページとして確認 |
| GeekWire | 2026年11月30日 | 二次情報 |
