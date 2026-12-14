# Amazon Quick の日本語の用語と、日本語で書かれた活用例・注意点

調査日: 2026年12月14日。ツール呼び出しの上限（約15回）のため、広く浅く確認した。WebFetch の要約は小さいモデルによるので、引用は原文との照合が必要（資料に書く前に原文を確認すること）。

## 用語の対応表（日本語 UI と日本語の公式ページ・記事での表記）

### Takeaway
日本語 UI のスクリーンショットを載せた記事で確認できたのは、「高速／バランス／スマート」「スペース」「チャットエージェント」「ナレッジを追加」「精緻化」まで。スキル、フロー（UI の細部）、拡張機能、エフォート、Library、Feed などの日本語 UI 表記は確認できなかった。日本語版ユーザーガイドは機械翻訳と明記されており、表記が揺れている（「クイックチャット」「クイックラン」など）。

### Cited Findings

製品名:
- 日本語の製品ページは製品名を「AWS Quick（略称: Quick）」と書いている（取得日 2026-12-14。ページ上に「Amazon Quick」ではなく「AWS Quick」）。「Think Quick」というシリーズ名もある — [AWS Quick 製品ページ（日本語）](https://aws.amazon.com/jp/quick/)（公表日: 不明）
- 日本語版ユーザーガイドの「Amazon Quick とは」は「Amazon Quick」と書き、「Amazon Quick は Amazon QuickSight から進化しました。QuickSight は、Quick の機能である Amazon Quick Sight として継続されます」と書く。同ページに「機械翻訳により提供されています」の注記あり — [Amazon Quick とは（日本語版ユーザーガイド）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/what-is.html)（公表日: 不明）
- 同じユーザーガイドの別ページの題名は「AWS Quick のセキュリティ」。つまり公式の日本語ページの中で「Amazon Quick」と「AWS Quick」が混在している — [AWS Quick のセキュリティ](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/security.html)（検索結果の題名による。公表日: 不明）
- Classmethod の記事（2026-11）は「AWS Quick」と書く（記事題名「新しくなった AWS Quick の Flows」「AWS Quick の Web アプリの UI が一新されて」）。旧称は「Amazon Quick Suite」— [Classmethod 2026-11-26](https://dev.classmethod.jp/articles/20261125-aws-quick-flows-chat/)
- 推測: 2026年11月ごろに「Amazon Quick」から「AWS Quick」へ名称が変わった可能性がある。名称変更を告知した一次情報は確認できなかった。

機能名（日本語製品ページの表記）— [AWS Quick 製品ページ（日本語）](https://aws.amazon.com/jp/quick/)
- チャット、スペース（「チームの共有スペース」）、フロー、エージェント（プランの利用量は「エージェント時間」）、ナレッジ、オートメーション、拡張機能（「Microsoft 365 拡張機能」）、接続（Slack、E メール、QuickBooks など）、成果物、調査、カスタムアプリ、ダッシュボード、アクティビティフィード、アセット（認証と発行）、デスクトップ上の Quick
- ページ上に「コネクタ」「スキル」の語は見当たらなかった（取得結果の要約による）。

日本語版 FAQ の表記 — [AWS Quick FAQ（日本語）](https://aws.amazon.com/jp/quick/faqs/)
- 「AWS Quick Free では、チャット、Spaces、カスタムエージェント、ナレッジベース、拡張機能など、Quick の AI 機能のほとんどにシングルユーザーが無料でアクセスできます。」（Spaces は英語のまま）
- 「Quick Extensions を使えば…」（英語のまま）。対応先は Chrome、Edge、Firefox、Slack、Outlook、Word、Excel、PowerPoint、Teams
- 接続先の説明で「コネクタ」の語が使われる（「会社のファイル、E メール、…に接続できる」）

日本語版ユーザーガイド（機械翻訳）の表記 — [チャットの使い方（日本語版）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/using-quick-chat.html)
- 「チャット」「エージェントピッカー」「チャットエージェント」「システムエージェント My Assistant」「スペース」「ナレッジベース」「アクション」「フロー」「アーティファクト（アーティファクトパネル）」「トピック」「データセット」「ダッシュボード」「ウェブ検索」「メモリ」「ソース引用」「会話履歴」「レスポンスイベント」
- 「すべてのデータとアプリケーション」「一般的な知識」「特定のデータとアプリケーション」というナレッジモードがある
- 同ページの機械翻訳の誤り: 「クイックチャット」「クイックラン」（"Quick" を「クイック」と訳している）。同ユーザーガイドの別ページでは Amazon Quick Chat、Quick Sight、Quick Flows、Quick Automate、Quick Index、Quick Research、「Amazon Quick のアプリ」が列挙される — [Amazon Quick とは](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/what-is.html)

日本語 UI のスクリーンショットを載せた記事の表記:
- 「新しいチャット」（左メニュー）、「スペース」、「チャットエージェント」（「ブランク」から作成）。モデル選択は「高速」「スマート」「高度」の3種と書く（2026-08-10 公表、2026-10-29 更新）— [NHN テコラス Chorus Journal](https://journal.nhn-techorus.com/entry/archives/45006)
- 「ナビゲーションペインで [スペース] を選びます」「[スペースを作成する]」「[ナレッジを追加]」「[チャットエージェント]」「[精緻化]」「[プレビューを更新]」「[チャットエージェントを起動]」「[スペースをリンクする]」（2026-08-03、AWS Japan の builders.flash）— [builders.flash](https://aws.amazon.com/jp/builders-flash/202608/quick-read-legacy-program/)
- 新しい Web UI のモデル選択は「高速」「バランス」「スマート」（2026-11-22）— [Classmethod いわさ](https://dev.classmethod.jp/articles/aws-quick-launches-new-web-experience-updated/)

依頼者の主張の裏付けと反証:
- 「チャットで『スマート』『高速』を選べる」: 裏付けあり。「高速」「バランス」「スマート」の3段階（Classmethod 2026-11-22）。依頼者の説明に「バランス」はなかったが、3段階である。NHN テコラス（2026-08、旧 UI の可能性）は「高速」「スマート」「高度」と書く。UI は2026年8月から11月の間に変わった可能性がある（Classmethod の記事題名「UI が一新された」）。
- 「スマートは Opus や Sonnet」: 部分的に反証。画面の表示は、スマート＝「Opus、GPT Sol、または同等モデル」、バランス＝「Sonnet、GPT Terra、または同等モデル」。Sonnet はバランスに当たる — [Classmethod 2026-11-22](https://dev.classmethod.jp/articles/aws-quick-launches-new-web-experience-updated/)
- 「高速は Nova（『ルナ』）や Haiku」: 「ルナ」は Nova ではなく「GPT Luna」と判明した。高速＝「Haiku、GPT Luna、または同等モデル」。Nova の記載は確認できなかった — 同上。筆者は「バージョンまで書いてほしい」「『または同等モデル』が気になる」と指摘している。
- 「エフォートレベルらしきものを選べる」: 検索結果の要約では、公式ドキュメントのデスクトップ版の説明に、応答モード（Fast/Balanced/Smart）とは別に思考の度合い（Off/Low/Medium/High）があり、Balanced と Smart で設定でき、Fast は拡張推論なしとある。ただし、この要約の元ページ（英語版 desktop-interface）は再取得で 404 になり、原文を確認できなかった。ブラウザ版にこの設定があるか、日本語 UI での表記は確認できなかった。日本語の記事で「思考の度合い」を載せたものは見つかっていない。
- 「機能の名前は、スペース、フロー、スキル、ナレッジ、コネクタ、アドインである」: スペース、フロー、ナレッジは日本語ページの表記と一致。「アドイン」は不一致の可能性が高い。日本語の製品ページ、FAQ、公式発表は「拡張機能」（Extensions）と書く（Word 拡張機能のユーザーガイドの題名は「Amazon Quick Microsoft Word拡張機能」）。「スキル」は英語版ユーザーガイドに Skills のページがあるが、日本語のページ・記事は確認できなかった。「コネクタ」は FAQ の本文には出るが、製品ページには出ない。機能名としては、ユーザーガイドでは「アクション」「統合」「ナレッジベース」も使われる。

英語の用語ごとの確認状況（確認できなかったものは明記）:

| 英語 | 確認できた日本語の表記 | 出典・状況 |
| --- | --- | --- |
| Chat | チャット | 製品ページ、UI 記事 |
| Chat agent | チャットエージェント | UI 記事（builders.flash、NHN テコラス）、ユーザーガイド |
| Custom agent | カスタムエージェント（FAQ）、カスタムチャットエージェント（記事）。UI 上の表記は「チャットエージェント」から作成 | FAQ、builders.flash |
| Space | スペース | UI 記事、製品ページ |
| Knowledge base | ナレッジベース（ユーザーガイド、FAQ）。UI に「ナレッジを追加」。製品ページは「ナレッジ」 | 同左 |
| Flow | フロー（製品ページ、記事）。Flows と英語のまま書く記事も多い | 記事 |
| Automate | オートメーション（製品ページ） | 製品ページ |
| Research | 調査（製品ページ） | 製品ページ。UI の表記は確認できなかった |
| Action | アクション（ユーザーガイド） | ユーザーガイド |
| Integration / Connector | 統合（ユーザーガイド）、接続（製品ページ）、コネクタ（FAQ、記事） | 表記が揺れている |
| Extension | 拡張機能（製品ページ、Word 拡張機能の日本語ガイド）。「アドイン」とは書かれていない | 製品ページ、FAQ（Quick Extensions は英語のまま） |
| Skill | 確認できなかった | 日本語ページ・記事なし |
| Model の選択肢 | 高速／バランス／スマート（2026-11）。旧: 高速／スマート／高度（2026-08） | Classmethod、NHN テコラス |
| effort | 確認できなかった（英語では思考の設定 Off/Low/Medium/High という検索結果の要約のみ） | 原文未確認 |
| Artifact | アーティファクト（ユーザーガイド）、成果物（製品ページ） | 表記が揺れている |
| Feed | アクティビティフィード（製品ページ） | UI の表記は確認できなかった |
| Library | 確認できなかった | |
| Dashboard | ダッシュボード | 製品ページ、ユーザーガイド |
| Topic | トピック | ユーザーガイド |
| Quick Sight | Amazon Quick Sight（QuickSight は継続） | ユーザーガイド |
| Quick Index | Amazon Quick Index（英語のまま） | ユーザーガイド |
| Autonomous agent / Always-on agent | 確認できなかった | |

日本語 UI の提供有無: 日本語の UI 画面を載せた記事（builders.flash、NHN テコラス、Classmethod）があり、提供されていると判断できる。公式の提供開始の告知は確認できなかった。

### Inferences
- 資料の用語は、UI の表記（高速、バランス、スマート、スペース、チャットエージェント、ナレッジを追加）を優先し、機械翻訳の表記（クイックチャット）は使わない。
- 「アドイン」ではなく「拡張機能」と書くのが公式の日本語に合う。依頼者の用語との差は、依頼者に伝える必要がある。
- 製品名は「Amazon Quick」と「AWS Quick」が公式で混在する。勉強会での統一は依頼者に確認が要る。

### Gaps
- 「スキル」「エフォート（思考の度合い）」の日本語 UI 表記。ブラウザ版にある設定かも未確認。
- 英語版デスクトップ版ドキュメントの 404 のため、応答モードと思考の設定の原文を確認できていない。
- 「Amazon Quick」から「AWS Quick」への名称変更の一次情報。

## 日本語の発表・資料での用途の説明

### Takeaway
AWS Japan は、物流の異常対応などの業務自動化のデモと、東京リージョンの提供開始を発信している。ソフトウェア開発者向けの用途は、builders.flash のレガシー言語の解読の例だけ確認できた。

### Cited Findings
- 2026年3月に東京リージョンで提供開始（ap-northeast-1）。データ主権の要件に対応できるとある — [AWS What's New（英語）](https://aws.amazon.com/about-aws/whats-new/2026/03/amazon-quick-now-available-in-the-aws-tokyo-region)
- 2026年3月27日に東京リージョンのローンチイベントがあり、東急電鉄株式会社が導入企業名として挙がる（検索結果の要約による。本文は取得できず、用途は未確認）— [AWS Japan ブログ](https://aws.amazon.com/jp/blogs/news/amazon-quick-tokyo-region-launch-event-report/)
- AWS Summit Japan 2026（2026年6月25日開催）の流通小売・消費財ブースで、物流業務の一気通貫自動化のデモを展示。導入事例ではない（検索結果の要約）— [AWS Japan ブログ](https://aws.amazon.com/jp/blogs/news/aws-summit-2026-japan-amazon-quick-automates-logistics-anomaly-resolution-from-detection-to-action/)
- 製品ページの説明は「業務専用の AI アシスタント」— [AWS Japan ブログのナビゲーション表記](https://aws.amazon.com/jp/blogs/news/amazon-quick-tokyo-region-launch-event-report/)
- 2026年4月30日に Excel、PowerPoint の拡張機能（プレビュー）を追加し、Word の拡張機能を更新。対応リージョンに東京を含む（検索結果の要約）— [AWS What's New（日本語）](https://aws.amazon.com/jp/about-aws/whats-new/2026/04/amazon-quick-microsoft-excel/)。半年より古い情報。現在も同じかは未確認。

### Inferences
- AWS Summit Japan 2026 の6月の発表を、勉強会の根拠にするなら、現在の仕様か最新ドキュメントで確認が要る。

### Gaps
- AWS Summit Japan 2026、re:Invent 2026、Black Belt のセッション資料の内容は確認できなかった。
- 東急電鉄の事例の用途と公表日（本文を取得できなかった）。

## 日本の技術者の記事（2026年9月以降を優先）

### Takeaway
2026年9月以降で確認できたのは、Classmethod の2本（11月）。ほかは8月以前（半年以内だが、直近3か月より古い）。UI は11月に一新されたので、8月以前の記事の画面は今と違う可能性がある。

### Cited Findings
- 2026-11-26、石川覚（Classmethod）「新しくなった AWS Quick の Flows で、決定論的ステップとバリデーションを試してみた」。請求書 CSV と発注書 CSV の突き合わせフローを作成。うまくいったこと: 期待どおりの判定、検証ルールごとの PASS/FAIL の記録、チャットでの編集と公開前の取り消し。困ったこと: エージェントのステップが、決定論的ステップで正しく計算された請求書の合計を「不一致」と誤って記述した。決定論的ステップのコードは UI で読み取り専用で、変更はチャット経由。公開すると下書きと版の履歴が破棄される。既存のフローは旧版のまま動き、2027-03-01 が切り替えの期限とある。未検証: デスクトップ・モバイル、スケジュール実行、エージェント時間の消費 — [Classmethod](https://dev.classmethod.jp/articles/20261125-aws-quick-flows-chat/)
- 2026-11-22、いわさ（Classmethod）「AWS Quick の Web アプリの UI が一新されて…確認してみた」。モデル選択が「高速／バランス／スマート」で、各モードの説明に「Haiku、GPT Luna、または同等モデル」などと出る。困った点: 見た目が変わって迷う、管理者メニューが左下のアカウント系メニューに移動、右上に意味のわからない表示、モデルのバージョンが書かれていない。使用量は新しい「設定」画面で確認しやすくなった — [Classmethod](https://dev.classmethod.jp/articles/aws-quick-launches-new-web-experience-updated/)
- 2026-08-10（更新 2026-10-29）、フクナガ（NHN テコラス）「業務で役立つ Amazon Quick のベーシックな機能と活用をご紹介！」。社内規定を模した Markdown をスペースに登録し質問、「企画部の先輩」というチャットエージェントを作成、AWS Knowledge MCP Server と接続して技術ブログのレビュー用エージェントを構成、グループでスペースとエージェントを共有。評価: モデル選択が分かりやすい、登録ファイルにない内容に「ないと回答」する、英語資料のキャッチアップに有効、エージェントを自然言語で作れて楽。注意点: グループ操作は権限不足だと実行できない。数ファイルの共有なら RAG 構築よりスペースが向く — [Chorus Journal](https://journal.nhn-techorus.com/entry/archives/45006)
- 2026-08-03、皆川元（AWS Japan）「少量のレガシー言語プログラムを Amazon Quick で解読してみた」。HLASM のマニュアル PDF をスペースに格納し、専用のカスタムチャットエージェントでプログラム説明書（機能概要、処理フロー、入出力、レジスター割り当て）を Markdown で生成。処理フローを Mermaid で出力し VS Code でプレビュー。困ったこと: アップロードから処理完了まで時間がかかる、手順が英語で生成され「精緻化」で日本語化が必要、情報の少ない言語はハルシネーションしやすい、スペースとカスタムエージェントの作成は無料プランでは不可で「プラス」以上が必要 — [builders.flash](https://aws.amazon.com/jp/builders-flash/202608/quick-read-legacy-program/)
- 2026-08-27 の Zenet Tech Blog「Amazon Quick Flow で AWS ブログのネタ探しを自動化してみた」、sunnycloud、Zenn、Qiita、usize-tech のフロー関連の記事は、検索結果の題名のみ確認。内容は未確認（多くは Quick Suite 時代の記事の可能性があり、公表日も未確認）— [Zenet Tech Blog](https://media.zenet-web.co.jp/entry/2026/08/27/174259)

### Inferences
- 組み込み機器の開発者向けの例としては、builders.flash の「マニュアルをスペースに格納し、専用エージェントで既存コードを説明書にする」が近い。データシートやリファレンスマニュアルに置き換えられる。
- フローで計算や集計をするなら、エージェントのステップに任せず、決定論的ステップに分ける。Classmethod の試験が根拠になる。

### Gaps
- 2026年9月〜10月の記事は見つからなかった。スキル、拡張機能（Word・Excel・PowerPoint）を実際に使った日本語の記事は見つからなかった。
- 仕様書・設計書レビュー、議事録、障害報告の要約、試験項目の洗い出し、Excel の集計、発表資料の作成を、Amazon Quick で行った日本語の具体例は見つからなかった。

## 注意点（データの扱い、誤り、料金・上限）

### Takeaway
学習に使われないという公式の記述は確認できた。回答の誤りへの公式の注意書きは FAQ には見当たらなかったが、拡張機能のガイドには記載がある。

### Cited Findings
- 「AWS は、無料プランでも有料プランでも、AWS Quick プランのモデルのトレーニングにお客様のデータを使用しません。」— [AWS Quick FAQ（日本語）](https://aws.amazon.com/jp/quick/faqs/)
- データの保存場所のリージョンの記述は FAQ になかった。東京リージョンで提供されている — [AWS What's New](https://aws.amazon.com/about-aws/whats-new/2026/03/amazon-quick-now-available-in-the-aws-tokyo-region)
- チャットにアップロードしたファイルは、90日間操作がないと会話とともに削除される。会話は最大90日保存。1回に最大20ファイル、画像とスプレッドシートは10 MB、その他は50 MB、合計の解析済み内容は665,000文字未満。ファイルや文字数が超えるときはスペースを使う。音声・動画は非対応 — [チャットの使い方（日本語版）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/using-quick-chat.html)
- ウェブ検索は管理者が有効にした場合のみ使える。回答にはソース引用が付く — 同上
- PowerPoint 拡張機能のガイドに「AI が誤った内容や不正確な操作をする可能性がある」旨と、会話・関連ファイルが30日間操作がないと自動削除される旨がある（検索結果の要約。プレビュー時点）— [PowerPoint 拡張機能（日本語版）](https://docs.aws.amazon.com/ja_jp/quick/latest/userguide/powerpoint-extension.html)
- 無料プランでもチャット、スペース、カスタムエージェント、拡張機能などを使えるとある（FAQ）。一方 builders.flash はスペースとカスタムエージェントの作成に「プラス」以上が必要と書く。矛盾の可能性があり、プランの仕様は未確認 — [FAQ](https://aws.amazon.com/jp/quick/faqs/)、[builders.flash](https://aws.amazon.com/jp/builders-flash/202608/quick-read-legacy-program/)
- 利用量の上限の数値（回数、エージェント時間）は、FAQ に記載がなかった。使用量は新しい「設定」画面で確認できる（Classmethod 2026-11-22）。

### Inferences
- 社内の利用条件（ナレッジが使えない）は、プランや管理者設定による。資料に書く仕様は、社内の管理者に確認するのが確実。

### Gaps
- ハルシネーションへの公式の注意書き（チャット）。
- 料金と利用上限の数値。

## 日本での導入事例

### Takeaway
日本企業の事例で、企業名・用途・公表日が確認できたものはない。

### Cited Findings
- 日本語の顧客事例ページに掲載されているのは GoDaddy、NFL Next Gen Stats、Amazon Books、New York Life、Mondelez、Genpact、Kitsa、3M で、日本企業はなかった。公表日の記載もなかった — [AWS Quick のお客様事例（日本語）](https://aws.amazon.com/jp/quick/customers/)
- 東急電鉄株式会社が東京リージョンのローンチイベントで挙がる（用途は未確認）— [AWS Japan ブログ](https://aws.amazon.com/jp/blogs/news/amazon-quick-tokyo-region-launch-event-report/)
- オタフクの事例は QuickSight（2025年7月時点）で、Amazon Quick の事例としては使えない — [AWS 事例](https://aws.amazon.com/jp/solutions/case-studies/otafuku-case-study)

### Gaps
- 東急電鉄の用途、日本企業の技術ブログ・事例の公表日。
