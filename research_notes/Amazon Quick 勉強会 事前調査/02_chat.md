# Amazon Quick チャットの仕様（2026年12月14日時点、ブラウザ版）

調査日: 2026-12-14。公式ユーザーガイドのページに公表日・更新日の記載はない（以下「不明」）。取得日を 2026-12-14 とする。
注意: 公式ドキュメントの英語版は「AWS Quick」「Quick」と表記する。日本語版（ja_jp）は機械翻訳で、旧版の内容のまま古い（下の「食い違い」参照）。依頼者の指摘の名称（Amazon Quick）と公式の名称（AWS Quick）が違う点も、書くときに注意。

## チャット画面の構成と基本の操作

### Takeaway
チャットは右上のチャットバブルアイコンから開く。エージェントは「エージェントピッカー」で選ぶ（既定は My Assistant）。新しい会話（+）、履歴（時計アイコン、365日）、固定、フォルダ、検索、アーカイブがある。会話を他のユーザーと共有することは、英語版の最新ページでも「サポートされていない」。

### Cited Findings
- チャットを開く: "You can open up the chat interface at any time by selecting the chat bubble icon from the top right navigation menu." 表示モードは Collapse mode（既定）と Expand mode。 — [Ask questions, explore data, and get insights with chat in AWS Quick](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)（更新日: 不明。2026-12-14 取得）
- エージェントの選択: "You can pick any agent you've created to use during chat, or use the system agent **My Assistant** for your conversations."（Agent picker）。設定の Preferences で既定のエージェントと既定のナレッジスコープを選べる。 — 同上
- 新しい会話: "Choose **+** from the chat controls menu to start a new conversation."（日本語 UI での名称は未確認） — 同上
- 履歴: "Choose the clock icon to view all conversation history for the last 365 days. You can filter conversation history to specific agents." — 同上
- 管理機能: フォルダ（作成・名前変更・削除・ドラッグ移動、自動整理）、固定（"Pin conversations ... at the top of your conversation history"）、検索、アーカイブ、スレッド、編集して再実行（Edit and rerun）、再試行（Retry）、ブランチ移動。 — 同上
- 共有は不可: "Sharing conversations with other users is not supported." — 同上
- 保持期間: 固定なし・フォルダなしの会話は365日、固定した会話とフォルダ内の会話は750日。 — [Usage limits](https://docs.aws.amazon.com/quick/latest/userguide/usage-limits.html)（更新日: 不明）
- スラッシュコマンド: /clear, /compact, /export, /mode, /rename, /copy, /skills, /connectors, /goal, /help。 "/mode: Switches the response mode and thinking effort." "/goal: Gives the agent a job to finish rather than a single question to answer. Quick keeps working on its own until the job is complete, checks its own work, and then hands it back." — 同上チャットページ。この表が Web 版にも当てはまるかは、ページが「デスクトップ限定」と明記する節（"Chat features in the desktop app"）の外にあるため、Web 版でも使えると読めるが、明示はない。
- メンション: "type an at sign (@), and then choose from the list" でエージェント・項目・人を指定。 — 同上
- バックグラウンド実行: "send the task to the background and keep working in another conversation." 追加メッセージのキューもできる。 — 同上
- 最大同時チャットセッション数は3。 — [Usage limits](https://docs.aws.amazon.com/quick/latest/userguide/usage-limits.html)
- 推奨プロンプト: システムエージェントでは編集不可、カスタムエージェントは作成者が設定可。 — チャットページ

### Inferences
- 勉強会の「基本」としては、チャットを開く → エージェント（My Assistant）→ モード → 範囲 → 添付、の順で説明できる。

### Gaps
- 日本語 UI での各ボタン名は、公式の日本語版が旧版のため確認できなかった。実画面での確認が必要。
- 会話の共有: 英語最新版は「不可」。日本語旧版も「共有はサポートされていません」。一次情報どうしの食い違いはない。

## モデルの選択（Fast / Balanced / Smart）

### Takeaway
依頼者の主張「スマートや高速などを選べる」は裏付けられる。正式名は Fast / Balanced / Smart の3つ（ほかに Auto の記述が二次情報にあるが公式で確認できず）。ただし、各モードがどの LLM（Opus、Sonnet、Haiku、Nova など）を使うかは、公式の原文に書かれていない。「スマートは Opus や Sonnet、高速は Nova や Haiku」という主張は、一次情報では裏付けられなかった。

### Cited Findings
- 3つのレスポンスモード（原文の表）: "Fast | Optimized for speed on everyday tasks. Quick generates responses quickly with the lowest latency." / "Balanced | Balances quality and speed. Quick provides high-quality responses with moderate latency." / "Smart | Provides the highest-quality responses, with the most thorough reasoning and longer response times." 切り替えは "use the response preferences selector in the chat input area"。 — [using-quick-chat（Response preferences）](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)
- 料金上の違い: "Fast is the lightest option and consumes agent hours at the lowest rate"、"Smart applies the most reasoning and consumes at the fastest rate"、Balanced はその中間（取得ツールの要約。原文の完全な引用は未確認）。 — [AWS Quick pricing](https://aws.amazon.com/quick/pricing/)（公表日: 不明）。モデル名、プランごとのモデル制限、チャット回数の上限の記載はなかった。
- モデル名: 公式ユーザーガイドのチャットページには、モード別のモデル名の記載がない（ページ全体を確認）。
- 二次情報（AWS 社員の builder.aws.com 投稿、2026-07-13）: 3つのモードは "Fast = Lightweight Model"、"Smart = More capable Model"、"Advanced = Smart + extended thinking" と書かれ、モデル名は書かれていない。"powered by Anthropic's Claude models served through Amazon Bedrock" とある。このモード名（Advanced）は公式ドキュメントの Balanced と食い違う（古い版の可能性）。 — [Enable Local Inferencing in Amazon Quick](https://builder.aws.com/content/3GSEfDXh8rimhWplqrOQqYanCAC/enable-local-inferencing-in-amazon-quick)
- 二次情報（DevelopersIO、2026-05-03、デスクトップ版のデータ取り扱いの解説）: "D4 describes four model modes (Fast, Balanced, Smart, and Auto), but specific model names are not disclosed." Nova は "Amazon Nova Canvas for image generation" のみ開示されている（画像生成。チャットのモードのモデルではない）。 — [DevelopersIO](https://dev.classmethod.jp/en/articles/amazon-quick-desktop-data-handling-policy/)
- 反証側の二次情報（未検証）: 検索結果の要約が、集約サイト（agihunt.info。取得は 403 で原文を確認できず）の記述として「Smart=Opus、Balanced=Sonnet、Fast=Haiku」と「GPT SOL / Terra / Luna」を挙げていた。公式で確認できないので、事実として使わない。

### Inferences
- 依頼者の「ルナ」は、上の二次情報の「Luna」（GPT モデル名として書かれていた、未検証）の聞き間違いではなく、そのとおりの名称の可能性がある。「Nova」の聞き間違いとは断定できない。実画面（モデル選択の説明文）で確認が必要。
- 画面にモデル名が書かれているなら、公式ドキュメントより新しい UI の文言の可能性がある。

### Gaps
- Fast / Balanced / Smart が使う LLM の名前とバージョンは、一次情報で確認できなかった。
- 選べるモードが管理者の設定やプランで変わるか: 確認できなかった。料金ページでは、モードごとにエージェント時間の消費率が違うことだけが書かれている。
- Auto モード: 公式ユーザーガイド（チャット）に記載なし。DevelopersIO の記事が「Auto」に触れるが、原文の引用はなかった。
- 日本語 UI でのモード名: 日本語版ドキュメントが旧版のため確認できなかった。

## エフォートレベル

### Takeaway
依頼者の主張は裏付けられる。「Thinking effort（思考の労力）」が、レスポンスモードとは独立した設定として、Off / Low / Medium / High の4段階で選べる。Fast では使えず、Balanced と Smart で設定できる。

### Cited Findings
- "You control the thinking effort independently from the response mode. Thinking effort determines how much reasoning Quick applies before it responds." — [using-quick-chat（Thinking effort）](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)
- 段階: "Off | Quick responds directly, with no extended reasoning." / "Low | Quick applies minimal reasoning before responding." / "Medium | Quick applies moderate reasoning, a good balance for most tasks." / "High | Quick applies extended reasoning for complex problems." — 同上
- 使えるモード: "You can set thinking effort on **Balanced** and **Smart** modes. **Fast** mode responds without extended reasoning." 操作は "adjust the thinking effort picker"（response preferences selector の中）。 — 同上
- /mode コマンドでモードと思考の労力をまとめて切り替えられる。 — 同上

### Gaps
- 検索結果の要約に「Max」という段階の記述があったが、取得した公式ページには Max がない。確認できなかったので、書かない。
- 日本語 UI の名称（「思考の労力」など）は確認できなかった。モデルごとの対応（どのモデルで使えるか）も、モードの単位でしか書かれていない。

## 参照する情報の範囲、Web 検索

### Takeaway
ナレッジモードは、All data and apps / General knowledge / Specific data and apps の3つ。Web 検索は既定でオンで、地球儀アイコンでクエリごとにオフにできる。管理者が有効にしている場合だけ使える。

### Cited Findings
- "**All data and apps** – AWS Quick will use all available knowledge sources (including spaces, dashboards, datasets, topics, knowledge bases, action integrations, and LLM knowledge)..." / "**General knowledge** – AWS Quick will only use LLM knowledge ... It won't use any knowledge from AWS Quick resources." / "**Specific data and apps** – Chat with a specific or multiple spaces, dashboards, datasets, topics, knowledge bases, or actions. To choose specific resources, select **Choose resource**." — [using-quick-chat（Scoping response generation to specific data）](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)
- 日本語版（旧版）の名称: 「すべてのデータとアプリケーション」「一般的な知識」「特定のデータとアプリケーション」「リソースの選択」。後の Preferences の節では「一般知識」。 — [日本語版](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/using-quick-chat.html)（機械翻訳）
- 事前定義の知識を持つカスタムエージェントでは、"Pre-defined knowledge"（変更不可）と "Additional data and apps" になる。 — 英語版
- スペースの添付: "choose the **Add context** icon in the chat input area, choose **Spaces**"。添付したスペースの外に答えがなければ、そう伝える。新しい会話では何も添付されない。 — 英語版
- Web 検索: "AWS Quick chat automatically searches both your connected data sources and the web ... You can turn web search off for any query by choosing the globe icon in the chat panel." "Web search is available to users only if it has been enabled by admin." — 英語版・日本語版とも同趣旨
- Preferences で、既定のエージェントと既定のナレッジスコープを設定できる。 — 英語版
- コンテキスト認識: 開いている Quick のリソースが自動でチャットの範囲になる。 — 英語版

### Gaps
- 社内で Web 検索が管理者により有効かどうかは、公式ドキュメントからはわからない。
- 日本語 UI の最新の名称は確認できなかった。

## ファイルの添付、画像、出力

### Takeaway
1回に最大20ファイル。画像・表計算は10MB、そのほかは50MB。解析後の内容の合計は665,000文字未満。画像（jpeg、png）は添付できる。音声と動画は不可。出力は「アーティファクト」としてパネルに保存され、複数の形式でダウンロードできる。

### Cited Findings
- 上限: "You can upload up to 20 files at one time with the following size limits: 10 MB for images (.jpeg, .png); 10 MB for spreadsheet files (.csv, .xls, .xlsx); 50 MB for other supported formats" "The total parsed content for all files combined has to be under 665,000 characters." — [using-quick-chat（Upload files and chat）](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)
- 対応形式: Word (.docx)、Excel (.xls, .xlsx)、PowerPoint (.ppt, .pptx)、PDF、画像 (.jpeg, .png)、テキスト (.csv, .txt, .rtf, .md)、Outlook (.msg)、構造化データ (.json, .yaml, .xml, .vtt, "and common code files")。 "Audio and video files are not supported as file uploads." — 同上
- 添付の方法: 新しい会話の開始時に、新規アップロード、最近のドキュメントの一覧から選択、ドラッグ＆ドロップ。 — 同上
- 保持: 英語版は "deleted with the associated conversation after 365 days of inactivity"。日本語旧版は90日。 — 食い違い（英語版が新しい）
- 超える場合は、スペースにアップロードする。 — 同上
- 1メッセージに添付するファイルの最大サイズは50MB。生成される成果物は1つ500MB、ユーザーあたり合計50GB。 — [Usage limits](https://docs.aws.amazon.com/quick/latest/userguide/usage-limits.html)
- アーティファクト: "any AWS Quick generated content ... for example: contracts, email drafts, social media posts, tables, interactive charts, code blocks, or any AWS Quick visuals." 保存先は artifact panel（回答の下の **View more** で開く）。ダウンロード形式: "text, CSV, code files, Word documents, Excel spreadsheets, PowerPoint presentations, PDFs, and infographics. Saving artifacts to a Space is not currently supported." — [using-quick-chat（Artifact panel）](https://docs.aws.amazon.com/quick/latest/userguide/using-quick-chat.html)。詳細は [Create documents and business visuals](https://docs.aws.amazon.com/quick/latest/userguide/document-and-visual-creation.html)（本調査では未取得）。
- データセットとのチャット: SPICE と、Redshift、Athena、Aurora PostgreSQL、S3 Tables、Databricks、Snowflake の Direct Query。回答に Explanation（データソース、フィルター、前提、計算、生成 SQL）が付く。 — 同上

### Gaps
- コード実行（クラウド側のサンドボックス）の可否と仕様は、取得した範囲で確認できなかった。デスクトップ版のローカル実行は "isolated sandbox that blocks common coding commands" とある（デスクトップ限定）。
- 画像の「入力」は対応形式に含まれるが、画像の理解の精度や制約の記載は確認できなかった。

## Research（Deep research）と長いタスク

### Takeaway
Web 版のチャットでは、調べたいテーマを依頼すると Deep research が始まる。専用のボタンの有無は確認できなかった。長いタスクは /goal と、バックグラウンド送信で任せられる。

### Cited Findings
- "To start deep research, ask Quick to research a topic or perform a comprehensive investigation. To follow along while Quick works, choose **View research progress** on the research plan card." 進捗は "research plan card" に表示され、成果は "a comprehensive deliverable"（レポート）になる。 — 英語版 Deep research
- /goal: 上述。バックグラウンド送信: "choose the send-to-background control. The task continues to run, and Quick notifies you when it finishes." 長いバックグラウンド作業の監視は Mission Control。 — 英語版（[Mission Control](https://docs.aws.amazon.com/quick/latest/userguide/mission-control.html) は未取得）
- 料金ページ: Research は全プランに含まれる（取得ツールの要約。回数上限の記載なし）。 — [pricing](https://aws.amazon.com/quick/pricing/)
- Plan mode は "In the desktop app" の機能（Web 版にはない）。

### Gaps
- Deep research の所要時間、回数上限、使えるモード: 確認できなかった。

## プロンプトライブラリ、メモリ、パーソナライズ、カスタム指示

### Takeaway
メモリとパーソナライズはある。メモリはエージェントごとに保持され、Preferences で確認・編集・削除できる。「保存したプロンプト」や「プロンプトライブラリ」に当たる機能は、取得した範囲では確認できなかった。カスタム指示は、カスタムエージェントの指示（最大50,000文字）が近い。

### Cited Findings
- メモリ: "Memory in AWS Quick chat helps personalize your conversations by remembering your preferences, context, and past interactions." 好み、よく使うアセット、役割、一般的なタスクを覚える。 "Memories are specific to you and are not shared with other users." — 英語版 Memory and response personalization
- 記録の方法: **Told**（明示的に伝えた）と **Learned**（活動から推測）。操作: **Boost**、**Forget**、**Edit**。設定のトグルで学習のオン・オフ、"Forget all memories" で全削除。 — 英語版 Managing your memories
- 確認の場所: "You can review chat memory by going to **Conversation History** and choosing **View Memories**." または Preferences（アカウント名 → Preferences）。 — 英語版
- 制限: AWS KMS のカスタマーマネージドキーで設定したアカウントでは、チャットメモリは未対応。 — 英語版
- パーソナライズ: 呼び名と仕事の重点領域を Preferences で伝えられる。 — 英語版
- 日本語旧版では、メモリの操作は「表示、検索、個別削除、全削除」の4つだけ。 — [日本語版](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/using-quick-chat.html)
- カスタムエージェントの指示は最大50,000文字、カスタムエージェントは最大100、スキルは1ユーザー1,000（1つ最大6MB）。 — [Usage limits](https://docs.aws.amazon.com/quick/latest/userguide/usage-limits.html)
- Incognito mode（メモリと履歴を更新しない会話）は "In the desktop app" の機能。 — 英語版

### Gaps
- プロンプトライブラリ、保存したプロンプト: 取得した公式ページに記載なし。「確認できなかった」。
- 「カスタム指示」という名称の機能（ユーザー全体向けの指示）は確認できなかった。

## 引用元の表示

### Takeaway
回答の文末に番号付きの引用が付き、番号を選ぶと題名・URL・抜粋、末尾の Sources で一覧を見られる。データセットやダッシュボードとのチャットでは、Explanation で計算と SQL まで確認できる。

### Cited Findings
- "AWS Quick chat responses provide in-text source citations in a numbered list. To view the source for a response, choose the number at the end of the sentence. The dialog box shows the title, URL, and a snippet ... To view the full list of sources, choose **Sources** at the end of the response." Web から取得した内容も引用される。メモリを使った回答は Sources にメモリも含まれる。 — 英語版（日本語旧版は「[ソース]」）
- Explanation の構成: Found data in / Filters / Assumptions / Calculation explained / Generated SQL（データセットのみ）。 — 英語版。詳細は [chat-explanations](https://docs.aws.amazon.com/quick/latest/userguide/chat-explanations.html)（未取得）
- 回答への評価: サムズアップ／ダウン、ダウンの理由は7種類（Inaccurate, not factually correct ほか）。 — 英語版

## チャットの制限

### Takeaway
取得できた制限は、同時セッション数、ファイルのサイズと数、保持期間など。1日の回数、コンテキストの長さ（トークン数）、プランごとの回数の違いは、公式ページに数値がなかった。

### Cited Findings
- 同時のアクティブなチャットセッション: 3。エージェントの同時実行: ユーザーあたり30。承認の有効期間: 12時間。 — [Usage limits](https://docs.aws.amazon.com/quick/latest/userguide/usage-limits.html)
- コンテキスト: "The **Context used** indicator shows how much of the conversation context window is in use ... choose **Summarize** to compact the conversation history, or start a new conversation." /compact でも圧縮できる。トークン数の記載はない。 — 英語版
- 料金は「エージェント時間」で測る（Essentials 月1時間、Professional 8時間、Enterprise 18時間、超過は1時間3ドル。Essentials は2027-01-31まで月3時間のキャンペーン）。Free、Plus、Max の配分は記載なし。モードにより消費率が違う。 — [pricing](https://aws.amazon.com/quick/pricing/)（プラン名は、最近の What's New「Amazon Quick Essentials」（2026年10月）の追加を反映しているとみられるが、原文は未確認）

### Gaps
- 1日の回数上限、コンテキストの長さの数値、社内で契約しているプラン（どれか）: 確認できなかった。

## 2026年9月〜12月の変更点

### Takeaway
チャットまわりの公式発表は、Flows のチャット作成（11月）、音声会話のプレビュー（12月、デスクトップとモバイル）、承認の自動化（10月）、Essentials プラン（10月）を確認した。モードや思考の労力の追加を告知する What's New は見つからなかった。

### Cited Findings
- 2026-11-20: Flows をチャットから作成・改善できる。"Users describe a process in chat, and Quick builds the flow, with no coding needed." — [Build more capable automations through chat with Flows in AWS Quick](https://aws.amazon.com/about-aws/whats-new/2026/11/aws-quick-flows-automations-chat/)
- 2026-12-09: "You can now talk with AWS Quick (Preview)" — 音声会話は "desktop and mobile" で、Web 版の記載はない。ガイドの Voice mode の節（Preview）は Web 版のチャットページに載っているが、対応する画面は未確認。 — [What's New](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-quick-talk-preview/)
- 2026年10月: "Quick now supports smart approvals for agentic actions"（原文は未取得、検索結果の題名のみ）。 — [What's New](https://aws.amazon.com/about-aws/whats-new/2026/10/quick-smart-approvals-agentic-actions/)
- 2026年10月: "Amazon Quick Introduces Quick Essentials"（原文は未取得、題名のみ）。 — [What's New](https://aws.amazon.com/about-aws/whats-new/2026/10/amazon-quick-essentials/)
- 公式ガイドのチャットページは、スラッシュコマンド、メンション、スレッド、ブランチ、Context used、Preferences のメモリ管理など、新しい機能を含む。追加された時期は、ページに更新履歴がないため特定できなかった。

### Gaps
- モード（Fast/Balanced/Smart）と思考の労力の導入時期は、公式の告知を見つけられなかった。
- 2026年9月以降のそのほかの What's New は網羅していない。

## 依頼者の主張の検証まとめ

| 主張 | 結果 |
| --- | --- |
| 「スマートや高速などを選べる」 | 裏付けあり。Fast（高速）/ Balanced / Smart が公式ドキュメントにある。日本語 UI の名称は未確認。 |
| 「スマートは Opus や Sonnet、高速は Nova や Haiku と書いてある」 | 一次情報では裏付けなし。公式ガイドと料金ページにモデル名はない。AWS 社員の投稿は「Anthropic の Claude を Bedrock で提供」とだけ書く。Nova は画像生成の Nova Canvas だけが開示されている（二次情報）。画面上の説明文に書いてあるなら、実画面のスクリーンショットで確認する必要がある。 |
| 「エフォートレベルらしきものも選べそう」 | 裏付けあり。Thinking effort（Off/Low/Medium/High）。Balanced と Smart のみ。 |

## 食い違い・鮮度の注意

- 日本語版ガイドのチャットページは、英語版より古い機械翻訳で、モードと思考の労力の節がなく、会話の保持期間が90日（英語版は365日）、アップロードの保持が90日（英語版は365日）、メモリの操作が4つだけ（英語版は Told/Learned、Boost、Edit を含む）。勉強会では英語版を現在の仕様とする。日本語 UI の名称は実画面で確認する。
- 英語版の公式ページには公表日・更新日の記載がなく、直近3か月の内容かどうかを日付で確認できなかった。Usage limits や Flows など、12月・11月の What's New と整合する記述（Voice mode）が含まれるため、最新に近いと判断できる。
- 公式の製品名は、取得したドキュメントでは「AWS Quick」（URL は quick、一部は quicksuite のまま）。「Amazon Quick」の表記は、料金ページの題名にもある（Amazon Quick と AWS Quick が混在）。
- 取得できなかったもの: デスクトップ版のチャットの別ページ（working-with-chat-desktop.md は404、.html は Web 版と同じ内容を返した）、agihunt.info の原文（403）。
