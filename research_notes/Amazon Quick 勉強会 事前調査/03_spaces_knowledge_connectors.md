# Amazon Quick のスペース・ナレッジ・コネクタ（2026年12月14日時点）

調査日: 2026年12月14日。ドキュメントの本文は英語版 Markdown（`.md`）を取得した。日本語版は機械翻訳（ページ冒頭に「翻訳は機械翻訳により提供されています。…英語版が優先します」とある）なので、UI 名の日本語は参考扱い。公式ユーザーガイドのページには最終更新日の記載がなく、公表日は「不明」。製品名は現在のドキュメントでは「AWS Quick」「Amazon Quick」「Quick」が混在している（検索結果の題名は Amazon Quick、本文は AWS Quick）。

## スペース（Spaces）とは何か。入れられるもの、形式、上限、作成手順、共有、使い方

### Takeaway
スペースは、特定のチームやドメイン向けのデータと Quick のリソースの集まりで、チャットやエージェントの回答をそのスペースの内容に絞る（グラウンディングする）ために使う。ファイルを直接アップロードできるので、ナレッジ（ナレッジベース）が使えなくてもスペースは使える。

### Cited Findings
- 定義（原文）: "A space in AWS Quick is a collection of data and Quick resources scoped for a particular team or domain. You can use spaces to aggregate and organize files, dashboards, topics, knowledge bases, and application actions into a unified and customizable knowledge center for your team. Spaces integrate seamlessly with Quick agents for contextual conversations and are designed to scale across personal, team, and cross-team use cases." 日本語版: 「Amazon Quick のスペースは、特定のチームまたはドメインを対象とするデータとクイックリソースのコレクションです。」題名は "Organize, collaborate, and share resources with spaces in AWS Quick"（日本語版「Amazon Quick のスペースでリソースを整理、コラボレーション、共有する」）。公表日: 不明 — [Organize, collaborate, and share resources with spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)、日本語版 [ja_jp](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/working-with-spaces.html)
- 目的（原文）: "Spaces allow your team to get the most relevant results from conversational agents and other AI tools inside Quick by grounding the results with only data relevant for your task or domain." — 同上
- 入れられるもの: 原文で "files, dashboards, topics, knowledge bases, and application actions"。管理手順では "Dashboards, Topics, Knowledge bases, Actions, and File uploads" を選べる。ほかに "Add topics, dashboards, datasets, knowledge bases, and application actions to spaces" の記述もある（datasets は権限の表にだけ出る）。 — [working-with-spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)、[Managing a space](https://docs.aws.amazon.com/quick/latest/userguide/managing-spaces.html)
- ほかのスペースは入れられない: "A space can't contain other spaces." — [working-with-spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)
- 上限（原文）: "File uploads are limited to 500 MB for PDF, Word, and PowerPoint files, and 50 MB for all other supported file types."、"Spaces support up to 10,000 files (compared to 20 files in regular chat conversations), as long as the total space storage is less than 10 GB."、"You can add at most 20 resources of a specific resource type (dashboard, topic, knowledge base, or action) to a space." — 同上
- 対応するファイル形式（原文のまま）: `.html`, `.xhtml`, `.txt`, `.pdf`, `.csv`, `.tsv`, `.xml`, `.json`, `.md`, `.rtf`, `.xslt`, `.eml`, `.vtt`, `.docx`, `.dotx`, `.docm`, `.dotm`, `.ppt`, `.pptx`, `.pptm`, `.ppsm`, `.ppsx`, `.xlsx`, `.xls`, `.xlam`, `.xlsm`, `.xltx`, `.xltm`, `.c`, `.h`, `.cpp`, `.hpp`, `.cs`, `.java`, `.py`, `.go`, `.rb`, `.scala`, `.m`, `.sql`, `.clj`, `.mp3`, `.wav`, `.m4a`, `.flac`, `.ogg`, `.mp4`, `.mov`, `.m4v`。組み込み開発の読者に関係する `.c`、`.h`、`.cpp`、`.hpp`、`.md`、`.pdf`、`.xlsx` を含む。 — 同上
- アップロードの状態: Uploading / Processing / "Text ready"（"The text content of the document is ready to be queried. However, the document's images and tables are still processing."）/ Ready / Deleting。 — 同上
- 容量: "Files uploaded to spaces will be rejected if your index data storage capacity is full."、"Adding documents to a space consumes index capacity." — [working-with-spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)、[Creating a space](https://docs.aws.amazon.com/quick/latest/userguide/creating-spaces.html)
- 作成手順（原文）: "From the left navigation menu, select **Spaces**, and then select **Create space**." 名前と説明は任意（"(Optional)"）。**Add knowledge** から **Dashboards / Topics / Knowledge bases / Actions / File uploads** を選ぶ。作成者は既定で所有者になる（"When you create a space, you are assigned as its owner by default."）。作成後は左上の sparkle アイコンからエージェントでスペースと対話できる。 — [Creating a space](https://docs.aws.amazon.com/quick/latest/userguide/creating-spaces.html)
- 権限は2種類: "**Owner** – Owners can create, edit, share, and delete a space."、"**Viewer** – Viewers can view ask questions, and download files from spaces."（原文の誤記のまま）。所有者は別のユーザーを共同所有者（co-owner）にでき、共同所有者は所有者と同じ作成後の管理ができる。日本語版は「所有者」「ビューワー」。**Contributor という権限は確認できなかった**（依頼文の例示とは異なる）。 — [working-with-spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)
- Viewer ができること: ファイルのダウンロード、スペース内データへの質問、スペースをエージェントのコンテキストに使う、名前検索、直接 URL でのアクセス、サンプル質問の表示。 — 同上
- 共有: "You can share a space with any other AWS Quick user. When you share a space with a user, you must also choose the permission levels … whether owner or viewer." 手順は、スペースを開き右上の **Share** から "Share space" モーダルでユーザーとグループを追加し、権限を選ぶ。 — [Managing a space](https://docs.aws.amazon.com/quick/latest/userguide/managing-spaces.html)
- 共有してもリソースの権限は広がらない（原文）: "Quick resources added to a space respect user access permissions. If a user can't access a resource outside a space, they won't be able to access it inside a space. Files uploaded to a space are always available to everyone with access to the space." "Sharing a space doesn't automatically grant access to the assets in the space." — [working-with-spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)
- 誰が作成できるか: 管理者は "Control whether users with space creation capabilities can create spaces"。日本語版の表では作成できるユーザーは「Pro ユーザーと Reader Pro ユーザー」（英語版の表は "All other users"。英日で表記が異なる）。 — 同上
- チャットからの使い方（原文）: Spaces 一覧でスペース名を選びチャット欄で話す。または sparkle のチャットを開き、"resource selector menu" の **All resources** → **Choose a resource** → **Add a resource** の **Spaces** から選ぶ。"When you switch between spaces or open up a space during an on-going chat AWS Quick detects your space and focuses your agent to it." スペース内の特定のナレッジソースだけを対象にすることもできる。 — [Managing a space](https://docs.aws.amazon.com/quick/latest/userguide/managing-spaces.html)
- スペース一覧: 左メニューの **Spaces**。**Favorites / Owned by me / Created by me** で絞り込み、Card/List 表示を切り替える。 — 同上
- 削除: 所有するスペースだけ削除できる。"Deleting a space deletes all files associated with the space. Deleting a space unlinks assets associated with the space without deleting the assets." — 同上
- 外部データの取り込み（スペースの画面から）: "You can pull in data from Google Drive, OneDrive, Confluence, SharePoint, web pages, and Amazon S3 into your spaces"。これはスペースの **Knowledge bases** 欄から既存のナレッジベースを選ぶか作る方法で、ファイルのアップロードとは別。 — 同上
- アクションをスペースに追加: "You can use application actions to read and write data to external SaaS applications and MCP servers from within a space. When you add actions to a space, only those actions will be considered when you select the space as your chat context." "Only authors can create connectors." — 同上
- 2026年9月9日: "Quick spaces and Quick apps now run natively on the desktop"、任意のインデックス済みローカルフォルダをスペースにできる（デスクトップ版の話で、ブラウザ版には当てはまらない可能性がある）。 — [What's New 2026-09-09](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/)（公表日 Sep 9, 2026。本文は要約で取得し、引用は断片）

### Inferences
- 社内でスペースだけが使えるなら、ファイル（`.md`、`.pdf`、`.c`、`.h` など）を直接アップロードして、その内容に絞ってチャットできる。
- スペースに入れたアクションを使うには、スペース側でコネクタを追加する必要がある。社内でコネクタが SharePoint、Outlook、Teams に限られるなら、スペースに入れられるアクションもそれらになると考えられる（社内設定の確認が必要）。

### Gaps
- Contributor 権限の有無: 公式ページに Owner/Viewer と co-owner しかなく、Contributor は確認できなかった。
- 日本語 UI の実際の項目名: 日本語版ドキュメントは機械翻訳で、UI の日本語表記と一致する保証がない。スペースの作成手順の日本語版ページは未取得。
- ブラウザ版のスペースに、ナレッジが制限されているときの表示がどうなるか: 公式の記述なし。

## スペースへのファイルの直接アップロードとナレッジベース作成の違い

### Takeaway
ファイルのアップロードは、スペース自体が持つファイルとしてスペースに保存され、スペースにアクセスできる全員が使える。ナレッジベースは外部のデータソースから作成するインデックスで、スペースにはリンクとして追加する。

### Cited Findings
- アップロードしたファイルの扱い: 全員が使える（"Files uploaded to a space are always available to everyone with access to the space."）。スペースを削除するとファイルも削除される。ファイルを削除すると "they are removed from the AWS Quick index in which they are stored"。 — [working-with-spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)、[Managing a space](https://docs.aws.amazon.com/quick/latest/userguide/managing-spaces.html)
- ナレッジベースなどのリソース: スペースからの削除は "unlinks it from the space without deleting it from the AWS Quick system." — [Managing a space](https://docs.aws.amazon.com/quick/latest/userguide/managing-spaces.html)
- ナレッジベースを作る手順は別: 左メニューの **Knowledge** で接続するアプリを選び（Add の + アイコン）、認証し、名前、ファイル・フォルダを選んで **Create**。作成後にデータの同期が自動で始まる。 — [Integration workflows](https://docs.aws.amazon.com/quick/latest/userguide/integration-workflows.html)
- 上限の違い: スペース内のリソースは種類ごとに最大20個、アップロードは最大10,000ファイル／10 GB。ナレッジベースのファイルは標準文書500 MB、表形式50 MB、動画10 GB、音声2 GB。 — [working-with-spaces](https://docs.aws.amazon.com/quick/latest/userguide/working-with-spaces.html)、[Knowledge bases](https://docs.aws.amazon.com/quick/latest/userguide/knowledge-base-integrations.html)
- 同期: アップロードは1回きりの保存で、外部ソースの自動同期はない（ナレッジベースだけが "Automatic synchronization"）。この点は原文の対比記述ではなく、2つのページの記述からの整理。 — 同上

### Inferences
- ナレッジが制限されていても、スペースへの直接アップロードは別機能なので使える可能性が高い。ただし、社内で「ファイルのアップロード」が制限されていないかは確認が必要（依頼者の説明は「ナレッジは制限、スペースは使える」）。
- 外部ストレージ（SharePoint のファイルなど）を自動同期する用途は、ナレッジが使えないと、スペースだけではできない。SharePoint などのファイルを手でダウンロードしてアップロードするか、コネクタのアクション（読み取り）で個別に取得するかになる。

### Gaps
- スペースにアップロードしたファイルがナレッジベースと同じ Quick Index に入るかの明示: "Adding documents to a space consumes index capacity" とあるだけで、内部の関係は確認できなかった。

## ナレッジ（ナレッジベース）とは何か。Quick Index との関係、データソース、同期、権限

### Takeaway
ナレッジベースは、外部データソースの内容を整理したインデックスで、生成 AI による検索と質問応答に使う。複数のナレッジベースが1つの共有 Quick Index の中にあり、アクセス制御はナレッジベース単位（ELAC）。

### Cited Findings
- 定義（原文）: "A knowledge base is an organized, indexed collection of your content, optimized for generative AI-powered retrieval and question answering. Multiple knowledge bases can be created from the same source, and all can reside within a shared Quick Index." "Your knowledge bases can be used individually or shared with team members through AWS Quick spaces." 題名 "Knowledge bases"。公表日: 不明 — [Knowledge bases](https://docs.aws.amazon.com/quick/latest/userguide/knowledge-base-integrations.html)
- Quick Index との関係: 同じインデックスに複数のナレッジベースが入り、"Quick distinguishes between them using the knowledge base id, so queries can be filtered to retrieve only the relevant documents from the desired knowledge base." — 同上。「ナレッジベース」が正式名で、Quick Index はそれらを入れるインデックス側の名前（上の原文から）。
- ナレッジベースはデータアクセス統合の子: "Knowledge bases are children of data access integrations. Add them to spaces or use them directly in chat agents." — [Supported integrations](https://docs.aws.amazon.com/quick/latest/userguide/supported-integrations.html)
- データソース: "Google Drive, OneDrive, Confluence, SharePoint, S3, and a web crawler"。対応表では、ナレッジベースが Yes のものは Amazon S3、Atlassian Confluence Cloud、Google Drive、Microsoft OneDrive、Microsoft SharePoint Online、Web Crawler。**Microsoft Outlook と Microsoft Teams はナレッジベース "No"（アクションだけ）**。 — [Supported integrations](https://docs.aws.amazon.com/quick/latest/userguide/supported-integrations.html)
- 作成の流れ: Data access integration setup → Content selection → Indexing → Availability（スペースと AI エージェントで使える）。 — [Knowledge bases](https://docs.aws.amazon.com/quick/latest/userguide/knowledge-base-integrations.html)
- 同期: "Data refresh frequency is set to daily by default. You can edit the sync frequency"。削除の安全装置（削除率のしきい値）がある。1回の同期の最長は14日。 — 同上
- 権限（ELAC）: "Entity-Level Access Control (ELAC) enables security at the knowledge base level, ensuring that users only receive information from knowledge bases they're authorized to access." 設定は **Customize → Knowledge** → 対象 → **Actions → Edit → Permissions → Add users & groups**。"All users must have valid AWS Quick subscriptions before you can share knowledge bases with them." 役割は Owner/co-owner（編集、同期、アクセス管理、削除）と Viewer（チャット、エージェント、ダッシュボードから問い合わせ）。 — [Managing knowledge bases in Quick](https://docs.aws.amazon.com/quick/latest/userguide/managing-knowledge-bases-managing-knowledge-bases.html)
- 元システムのアクセス権の引き継ぎ（SharePoint の場合）: user-managed と admin-managed の2方式。admin-managed は "AWS Quick automatically syncs access control lists from SharePoint and verifies each user's permissions at query time. Users see answers only from documents that they are authorized to access." user-managed 方式では、この文書単位の ACL の記述は同ページにない。 — [SharePoint knowledge base integration](https://docs.aws.amazon.com/quick/latest/userguide/sharepoint-knowledge-base.html)
- 共同所有者: 2026年4月23日、admin-managed の SharePoint と Google Drive のナレッジベースが複数オーナーに対応。それ以外のナレッジベースは Viewer としての共有のみ（検索結果の要約。原文は未確認）。 — [What's New 2026-04](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-quick-sharepoint/)（検索スニペットのみ。本文未取得）
- 管理者による制限: カスタム権限プロファイルで、ナレッジベースの作成・更新、共有、"all Knowledge Base-related features" を制限できる（検索スニペットのみ。原文ページ未取得）。ナレッジベースとスペースの共有には、管理者が承認ポリシーを有効にしたときだけ承認が必要（"Approval workflows are opt-in"、Quick Enterprise edition）。 — [Managing approval workflows](https://docs.aws.amazon.com/quick/latest/userguide/approval-workflows.html)、[Creating a custom permissions profile](https://docs.aws.amazon.com/quick/latest/userguide/create-custom-permissions-profile.html)
- UI の場所: ナレッジの管理は左メニューの **Knowledge**（または **Customize → Knowledge**）。 — [Integration workflows](https://docs.aws.amazon.com/quick/latest/userguide/integration-workflows.html)、[Managing knowledge bases](https://docs.aws.amazon.com/quick/latest/userguide/managing-knowledge-bases-managing-knowledge-bases.html)

### Inferences
- 依頼者の主張「ナレッジという機能があり、スペースとは別に制限できる」は、公式の構成と整合する。ナレッジは Customize → Knowledge で管理する別機能で、管理者はカスタム権限プロファイルでナレッジ関連だけを制限できると読める（プロファイルの項目名は未確認）。
- 「Quick Index」はナレッジベースの置き場（インデックス）の名前で、ナレッジベースの旧称ではない。

### Gaps
- カスタム権限プロファイルの正確な項目名（"Restricts the ability to create or update knowledge bases" など）は検索スニペットで、ページ原文を取得できていない。
- 元システムの権限の引き継ぎは SharePoint の admin-managed でだけ確認。ほかのデータソースの扱いは確認できなかった。
- 旧称「Amazon Q Business」との関係（サービスプリンシパルに qbusiness.amazonaws.com が出る）は、原文の記述にとどまる。

## コネクタの呼び名と種類（データソース接続、アクション、MCP、拡張機能）

### Takeaway
現在の公式名は「Connectors（コネクタ）」で、Integrations ページで管理する。ナレッジのためのデータソース接続とは分かれており、Outlook と Teams はアクション専用、SharePoint と OneDrive は両方（アクションとナレッジベース）。

### Cited Findings
- 定義（原文）: "A connector links AWS Quick to an external application or a native tool so agents can access data and act on your behalf. You manage connectors from the **Integrations** page. Connectors cover four capabilities." 4つ: Cloud connectors（Outlook、SharePoint、OneDrive、Slack、Jira など、およびリモートの MCP サーバー）、System tools（画像生成、ブラウザ自動化、リサーチなど）、Local connectors（自分のマシンで動くローカル MCP サーバー。デスクトップアプリの機能）、Coding agents（Kiro、Claude Code。デスクトップアプリの機能）。題名 "Connectors"。公表日: 不明 — [Connectors](https://docs.aws.amazon.com/quick/latest/userguide/connector-tool-permissions.html)（この URL の .html で取得。.md は 404）
- 操作の場所: **Customize** → **Connectors** タブ。カタログは **Browse all**、作成は **Create** → **Cloud connector**。 — [Microsoft Outlook integration](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-outlook-integration.html)、[Connectors](https://docs.aws.amazon.com/quick/latest/userguide/connector-tool-permissions.html)
- 統合の対応表の定義: "**Actions** Call APIs and perform actions in external applications directly from AWS Quick." "**Knowledge base** Create searchable repositories of information from external sources." 表では SharePoint Online と OneDrive が Actions Yes / Knowledge Base Yes、Outlook と Teams が Actions Yes / Knowledge Base No、MCP は Actions Yes / Knowledge Base No。 — [Supported integrations](https://docs.aws.amazon.com/quick/latest/userguide/supported-integrations.html)
- MCP: "AWS Quick supports the Model Context Protocol (MCP), an open standard that extends Quick with custom tools and integrations." リモートの MCP サーバーは Cloud connector として作成する（OAuth の DCR と CIMD に対応）。ローカルの MCP サーバーはデスクトップアプリの Local connector（stdio または Streamable HTTP）。 — [Connectors](https://docs.aws.amazon.com/quick/latest/userguide/connector-tool-permissions.html)
- 用語の食い違い: 古い題名 "Microsoft Outlook アクションコネクタ"（日本語版）、"Integrations - Amazon Quick Suite"（旧ページ）、現在の本文は "connector"、題名は "integration"（"Microsoft Outlook integration"）。"action connector" は旧称で、現在のページでは "connector" と "action" が併用される（スペースの節は "application actions"）。 — [Outlook 日本語版](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/exchange-integration.html)
- 拡張機能（extensions）: 今回の範囲では、Outlook の "Amazon Quick Microsoft Outlook extension"（Outlook アプリ内で使うアドインの案内ページ）が見つかったが、内容は未確認。 — [Outlook extension guide](https://docs.aws.amazon.com/quick/latest/userguide/outlook-extension-guide.html)（検索結果の題名のみ）
- 利用できる機能（Microsoft 3種）: Chat Agents、Flows、Dashboard Visuals、Dashboard Alerts、Automations、Companions のすべてで ✓（SharePoint、Outlook、Teams、OneDrive）。認証: "Chat Agents and Companions - Support user authentication (Default OAuth app, Custom OAuth app, Basic)"、"Automations - Support system authentication (Service-to-Service OAuth)"。 — [Supported connector types and available tools](https://docs.aws.amazon.com/quick/latest/userguide/action-connector-apis-supported-types.html)

### Inferences
- 勉強会では、(a) ナレッジ（インデックスを作るデータソース接続）、(b) コネクタ（アクションを実行する）、の2つに分けて説明すると、公式の分類に沿う。SharePoint はこの両方に出てくるので混同しやすい。
- 読者はブラウザ版だけなので、Local connectors と Coding agents（デスクトップアプリ限定）は説明しなくてよい。

### Gaps
- 「拡張機能」の公式の定義: 確認できなかった。
- 日本語 UI の「コネクタ」「統合」の実際の表記: 機械翻訳の日本語版のみで、UI での確認はできていない。

## SharePoint、Outlook、Teams のコネクタでできること（アクション一覧）

### Takeaway
3つとも、読み取りのアクションと書き込みのアクションの両方を持つ。公式ページに、アクションの一覧表がある。

### Cited Findings
**Microsoft Outlook**（[Microsoft Outlook integration](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-outlook-integration.html)。説明: "you can access Outlook's email, calendar, and contact APIs directly in AWS Quick through natural language."）
- Email: List User Mails（"Lists emails in a mailbox."）、List Folder Messages、View Email（"Retrieves email details by ID."）、Send User Email（"Sends a new email message."）、Reply To Email、Forward User Email、Update Email（"Edits email properties."）、Delete Email（"Removes an email from a mailbox."）、Move Email To Folder、List Email Attachments、Get Attachment
- Calendar: List Calendar Events、List Calendar View（"Lists meetings in a specified date range."）、Create Calendar Event（"Creates a new meeting or appointment."）、Update Calendar Event、Delete Calendar Event、Find Meeting Times
- Contacts: List Contacts。Users: List Users。Settings: Get Mailbox Settings。Places: List Places

**Microsoft Teams**（[Microsoft Teams integration](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-teams-integration.html)。説明: "send messages, manage channels, schedule meetings, and manage team collaboration"）
- Chats: List Chats、Create Chat、Send Chat Message
- Teams: List Teams、List Team Members、Add Team Member
- Channels: List Channels、Create Channel、List Channel Messages、Send Channel Message、List Channel Members、Add Channel Member
- Users: List Users。Meetings: List Online Meetings、Create Online Meeting、List Meeting Transcripts。Calendar: List Calendar Events、Create Calendar Event

**Microsoft SharePoint**（[Microsoft SharePoint action integration](https://docs.aws.amazon.com/quick/latest/userguide/sharepoint-action-integration.html)。説明: "manage lists, items, files, and Excel workbooks"）
- Lists and items: View items、Get Item、Get List、Update Item、Delete Item
- Files: Upload File（"Supports files up to 250 MB."）、Search Site Drive Items
- Excel workbooks: List Sheets、Add Sheet、Read Sheet、Update Sheet、Delete Sheet、Read Cell、Write Cell、Read Range、Write Range、Clear Range、Delete Range、Get Used Range
- 注意: SharePoint のアクション一覧には、ドキュメントライブラリのファイルの内容を読み取るアクションとしては Search Site Drive Items と Excel の Read 系があるが、ファイルのダウンロード／内容取得を名前に持つアクションは一覧にない。ファイルの検索・読み取りでナレッジを使う場合は SharePoint の knowledge base 統合（別ページ）になる。
- 読み取り／書き込みの分類: 公式ページはアクションを read/write に分類した表を載せていない。上の一覧の動詞（List、View、Get、Read、Search = 読み取り。Send、Reply、Forward、Update、Delete、Move、Create、Add、Upload、Write、Clear = 書き込み）からの分類は、当方の整理。Quick 自体は MCP の tool を、サーバーが `readOnlyHint` を付けたものだけ read、それ以外を write として扱う（クラウドコネクタのアクションの read/write の判定基準は原文に明記なし）。
- Entra のアクセス許可（Microsoft 側の許可）: Outlook の委任権限に Mail.Read、Mail.ReadWrite、Mail.Send、Calendars.ReadWrite など。Teams は ChannelMessage.ReadWrite、ChannelMessage.Send、Chat.ReadWrite など。SharePoint は Sites.ReadWrite.All、Files.ReadWrite。**これらは書き込みを含む権限を要求する**（カスタム OAuth アプリの場合の表。既定の OAuth アプリの権限は原文に明記なし）。

### Inferences
- 3つのコネクタのアクション一覧には、書き込みのアクション（メールの送信、予定・会議の作成、チャットやチャンネルへの投稿、SharePoint の更新・アップロード）が多い。依頼者の「書き込みは制限」は、これらを無効化または承認制にしている状態と読める。

### Gaps
- 一覧は「After you set up the connector, the following actions are available」とあり、組織の設定で表示されるアクションが減る可能性は、次の節で扱う。
- 日本語 UI でのアクション名: 英語のまま表示されるのか、日本語化されているのか、確認できなかった（Outlook の日本語版ページ題名は「Microsoft Outlook アクションコネクタ」。本文は未取得）。

## 読み取りと書き込みを分ける管理者の設定

### Takeaway
公式の設定は、ツール（アクション）ごとの「Tool permissions」。コネクタの所有者または管理者が、ツールごとに Let users choose / Always ask / Disabled を設定でき、これが「書き込みだけ無効化または承認制」にする方法に当たる。組織全体でコネクタの使用を禁止するには、カスタム権限プロファイル（管理者）を使う。

### Cited Findings
- ツール権限（原文）: "Because a tool can make changes in an external application, AWS Quick can pause for a consent step before a tool runs, which keeps a human in the loop on the changes an agent makes. … Tool permissions … are set at two levels: a connector owner level and a user preference level." 所有者側: **Let users choose**（既定）、**Always ask**（"The tool always pauses for a consent step before it runs, for every user."）、**Disabled**（"The tool is turned off and is not available to users."）。ユーザー側: Always allow、Ask each time、Always deny。 — [Connectors](https://docs.aws.amazon.com/quick/latest/userguide/connector-tool-permissions.html)
- 既定値（原文の表）: Write tasks は connector-level Let users choose、user-level "Ask each time (can be changed by the user)"。Read tasks は Let users choose、"Always allow (can be changed by the user)"。 — 同上。つまり既定では、書き込みは毎回確認、読み取りは確認なし。
- 設定できる人: "Connector owners, usually the application admins who share connectors with users, control one level of settings, and those settings are enforced for everyone who uses the connector." 自分のコネクタでは **Create → Cloud connector** のときに "setting a connector's name, description, who it is shared with, and its tool permissions" ができる。各コネクタのメニューでも "you can manage tool permissions and enable or disable the connector." — 同上
- 2026年9月2日の変更: "Connector owners and admins can now selectively enable or disable individual tools within a connector."（要約から。原文の逐語確認は断片）。ツール権限で同意が要るツールを所有者が決める、または利用者に任せる。MCP sync でコネクタが外部 MCP サーバーの変更に追従する。全 AWS リージョンで利用可。公表日 Sep 2, 2026。 — [Amazon Quick adds new tool settings and MCP sync support for connectors](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-adds-tool-settings-mcp-sync/)
- 公開範囲: 発行（Publish）時に "choose who can access the connector. You can enable access for everyone in your organization or search for specific teams or groups." — [Microsoft Outlook integration](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-outlook-integration.html)
- 管理者がコネクタ種別ごとに使用を制限: カスタム権限プロファイルの Action Connectors タブで "Use action – Restricts the ability to use actions for the connector"（検索スニペット）。プロファイルは Enterprise edition、アカウント／ロール／ユーザー単位。許可を付与はできず、制限だけ。"Deny by Default" を選ぶと、後から追加される機能も制限される。 — [Creating a custom permissions profile](https://docs.aws.amazon.com/quick/latest/userguide/create-custom-permissions-profile.html)（検索スニペットのみ。原文ページは未取得）
- Smart Approvals（自動レビュー）: 検索結果の要約では、既定でオン、管理者がカスタム権限で利用を制御、"Denied actions remain denied, and mandatory human approvals still apply."。常に人の承認が必要なアクションは、コネクタのアクション権限で設定する。 — [Smart approvals](https://docs.aws.amazon.com/quick/latest/userguide/smart-approvals.html)（検索スニペットのみ。ページ原文は未取得）
- 承認ワークフロー（approval workflows）は別機能で、スペース、ナレッジベース、カスタムエージェントの共有に対する承認。アクションの実行の承認ではない。 — [Managing approval workflows](https://docs.aws.amazon.com/quick/latest/userguide/approval-workflows.html)
- 非公式の事例: re:Post の質問で、M365 コネクタの書き込みアクションの毎回の Allow/Deny の確認を止める方法を尋ねている（既定の挙動と整合）。回答の有無は未確認。 — [re:Post](https://repost.aws/questions/QUwdc0oE9gSv6t3Zs8TG0yxg/amazon-quick-how-to-disable-per-action-allow-deny-prompts-for-connector-write-actions-m365)（二次情報、ユーザー投稿）

### Inferences
- 依頼者の「読み取りはできるが書き込み系は制限」は、公式の設定では、コネクタの所有者が書き込みのツールを Disabled または Always ask にしている状態に最も近い。ただし、実際にどの設定なのか（Disabled か Always ask か、そもそもカスタム権限か）は社内の管理者への確認が必要。
- 「Disabled」なら利用者に書き込みのツールが出ない。「Always ask」なら毎回の同意が必要になり、書き込みはできる。両者は勉強会で区別して説明する価値がある。

### Gaps
- カスタム権限プロファイルの Action Connectors タブで、コネクタごとに具体的に何を制限できるか（アクション単位か、コネクタ単位か）の原文。
- Smart Approvals の原文ページ。
- 「Disabled のツールがチャットでどう見えるか（エラー表示など）」: 記述なし。

## 利用者がコネクタに接続する手順

### Takeaway
ブラウザ版では、Customize → Connectors → Browse all から追加して Microsoft にサインインする。既定の OAuth アプリならユーザー単位の認証で、追加の資格情報は不要。

### Cited Findings
- 認証方式（原文、Outlook・Teams・SharePoint 共通）: "**Default OAuth app** – Uses an OAuth application managed by AWS. No additional credentials are needed. Users authenticate directly with their Microsoft account."、"**Custom OAuth app** – … Users authenticate on behalf of a signed-in user (delegated permissions)."、"**Service-to-Service OAuth** – Uses client credentials for server-to-server authentication without user interaction (application permissions). Suitable for automated workflows." — [Microsoft Outlook integration](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-outlook-integration.html) ほか
- 接続手順（Default OAuth app）: **Customize** → **Connectors** タブ → **Browse all** → Microsoft Outlook を見つけ + アイコン → Microsoft のサインインと権限の許可。 — 同上（Teams ページでは "Find **MSTeams**"、SharePoint ページでは "Find **SharePoint**" と表記が異なる）
- Connectors ページの説明: 既定では "AWS Quick connects to the external service through an Amazon-hosted OAuth application for that service. … An end-user sign-in is also required." サインインが必要なコネクタは詳細ページに **Sign in** ボタンが出る。**Re-Connect** で再認証。**Test action APIs** で個別のアクションを試せる。 — [Connectors](https://docs.aws.amazon.com/quick/latest/userguide/connector-tool-permissions.html)、[Integration workflows](https://docs.aws.amazon.com/quick/latest/userguide/integration-workflows.html)
- 組織が第三者アプリの許可を制限している場合: "a Microsoft 365 administrator must grant one-time consent before users can connect." グローバル管理者などが同意ダイアログで "Consent on behalf of your organization" を選ぶか、Entra 管理センターで同意を付与する。"After consent is granted, any user in your organization can connect without being prompted for individual consent." — [Microsoft Outlook integration](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-outlook-integration.html)
- ユーザー単位かサービス単位か: Service-to-Service の場合、"all actions execute as the service account. Any user with access to this integration can perform actions across all mailboxes that the service account can access."（Outlook。Teams と SharePoint も同様の注意あり）。ユーザー認証（Default／Custom OAuth）では、ユーザー本人の Microsoft 権限で実行される。 — 同上、[Teams](https://docs.aws.amazon.com/quick/latest/userguide/microsoft-teams-integration.html)、[SharePoint action](https://docs.aws.amazon.com/quick/latest/userguide/sharepoint-action-integration.html)
- チャット／フロー／自動化からの使用: コネクタは "available for use in AWS Quick chat, workflows, and Amazon Q Apps"（原文のまま。"Amazon Q Apps" は旧名の残りの可能性がある）。連携表では Chat Agents ✓、Flows ✓。スペースにアクションを追加すると、そのスペースをチャットのコンテキストに選んだときは、追加したアクションだけが対象になる。 — [Integration workflows](https://docs.aws.amazon.com/quick/latest/userguide/integration-workflows.html)、[Supported connector types](https://docs.aws.amazon.com/quick/latest/userguide/action-connector-apis-supported-types.html)、[Managing a space](https://docs.aws.amazon.com/quick/latest/userguide/managing-spaces.html)
- 前提: サブスクリプション要件は別ページ（"Set up integrations in the console"）。検索結果の要約では、Outlook は Pro 以上が必要（ドイツ語版の記述から。未確認）。 — [Outlook ドイツ語版](https://docs.aws.amazon.com/de_de/quicksuite/latest/userguide/exchange-integration.html)（二次的な確認）
- 「作成」は誰でもできるわけではない: "Only authors can create connectors." — [Managing a space](https://docs.aws.amazon.com/quick/latest/userguide/managing-spaces.html)。一般の利用者は、共有されたコネクタを追加して使う。

### Inferences
- 一般の利用者のブラウザ版での操作は、「共有された（または Browse all の）コネクタを追加 → Microsoft でサインイン → チャットで依頼する → 書き込みなら毎回の同意」という流れになる。依頼者の環境では、書き込みが制限されているので、同意の画面まで進むかどうかは設定による。

### Gaps
- サブスクリプション（Professional／Enterprise）の要件の原文（"Set up integrations in the console"）は未取得。
- 実際のチャット画面で、アクションを呼び出すときの表示（同意のダイアログの見た目）: 画面の説明は公式ページで確認できなかった。

## 2026年9月〜12月の変更点

### Takeaway
確認できた変更は2026年9月分の2件。10月から12月14日までのスペース、ナレッジ、コネクタの変更は、検索では見つからなかった。

### Cited Findings
- 2026年9月2日: コネクタのツール設定（個別のツールの有効・無効、同意の要否）と MCP sync。 — [What's New](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-adds-tool-settings-mcp-sync/)
- 2026年9月9日: スペースとアプリがデスクトップでネイティブに動作、ローカルフォルダをスペースにできる、インライン引用、管理者向けにユーザー単位のカスタム権限、Microsoft Purview の DLP 連携、MDM 対応。 — [Amazon Quick adds always-on agents, a sharper feed, and enterprise controls](https://aws.amazon.com/about-aws/whats-new/2026/09/amazon-quick-always-on-agents-sharper-feed-enterprise-controls/)
- 参考（9月より前）: 2026年4月23日 SharePoint／Google Drive のナレッジベースに複数オーナー、4月28日 新しいコネクタ13種、6月16日 新しいコネクタ16種（Adobe、Figma、WhatsApp など。スペースでも使える）。 — [2026-04 sharepoint](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-quick-sharepoint/)、[2026-04 connectors](https://aws.amazon.com/about-aws/whats-new/2026/04/amazon-quick-google-workspace-zoom/)、[2026-06 connectors](https://aws.amazon.com/about-aws/whats-new/2026/06/amazon-quick-adobe-figma-whatsapp)
- 現行ドキュメントには、ナレッジ関連の細かい変更（動画・音声・画像の上限、同期の最長14日、承認ワークフロー、approval policies for sharing = 2026年8月）が載っている。 — [Knowledge bases](https://docs.aws.amazon.com/quick/latest/userguide/knowledge-base-integrations.html)、[What's New 2026-08](https://aws.amazon.com/about-aws/whats-new/2026/08/amazon-quick-approval-policies-sharing/)（題名のみ確認）

### Gaps
- 2026年10月〜12月の What's New: 検索で見つからなかった。AWS の What's New 一覧ページの直接確認ができておらず、「変更がなかった」とは言えない。
- 9月9日のページの本文は、取得ツールの要約経由（逐語の確認ではない）。

## 依頼者の主張の裏付けと反証

### Takeaway
2つの主張とも、公式ドキュメントと整合する。ただし「書き込みの制限」は公式に1つの設定名があるわけではなく、複数の仕組みのどれかに当たる。

### Cited Findings
- 主張1「コネクタ（SharePoint、Outlook、Teams）は、アクセスはできるが、書き込み系の操作を制限できる」: 裏付け = ツールごとに Disabled / Always ask を所有者・管理者が設定できる、書き込みの既定は毎回確認（上記）。 — [Connectors](https://docs.aws.amazon.com/quick/latest/userguide/connector-tool-permissions.html)。食い違い = (a) 3コネクタは書き込みを含む広い Entra 権限（Mail.Send、Sites.ReadWrite.All など）を要求し、Microsoft 側の権限は読み取り専用にはならない（Custom OAuth 表の場合）、(b) 「制限」が Always ask（書き込みは可能で毎回の同意）なのか Disabled（不可）なのかは設定による、(c) 公式ページに read/write の分類表はない。
- 主張2「ナレッジという機能があり、スペースとは別に制限できる」: 裏付け = ナレッジは **Customize → Knowledge** の別機能、ELAC でナレッジベース単位に制御、管理者のカスタム権限でナレッジ関連だけを制限できる（スニペット）。 — [Managing knowledge bases](https://docs.aws.amazon.com/quick/latest/userguide/managing-knowledge-bases-managing-knowledge-bases.html)、[custom permissions](https://docs.aws.amazon.com/quick/latest/userguide/create-custom-permissions-profile.html)。食い違い = スペースにはナレッジベースを追加でき、"Knowledge bases" がスペースのリソースの一種。ナレッジが制限されると、スペースに追加できるナレッジベースがなくなる（推測。公式の記述なし）。

### Gaps
- 社内の実際の設定（どの機能をどの方法で制限しているか）は公式ドキュメントからはわからない。管理者への確認が必要。
