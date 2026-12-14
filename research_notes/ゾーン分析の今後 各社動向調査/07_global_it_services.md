# 海外の IT サービス会社・コンサルティング会社・フェーズゲートの大企業の動向（AI 駆動開発での定量的品質管理）

調査日: 2026-12-14。対象期間: 2025年10月〜2026年12月。

## 先に読むこと（調査の限界）

- 検索の上限（1ターン200回、他の調査と共有）に達し、後半の検索6回が実行されなかった。そのため、次の会社は検索していない（「未検索」）。Ericsson、Nokia、Bosch、Philips、Intel、Dell、HP、Oracle、Salesforce、ServiceNow、Workday、Adobe、Goldman Sachs、Morgan Stanley、Capital One、ING、DBS、Huawei、ByteDance、Baidu。見つからなかったのではなく、調べられていない。
- 実行できた検索は33回。ページを開いて本文を確認できたのは約16件。ただし WebFetch は小型モデルによる抽出なので、引用は「抽出結果」であり、原文との逐語一致は未確認のものがある。逐語と確認できたものは「原文引用」と書く。
- PDF のうち、Cognizant の CMMI 文書、CGI の SNCE レポート、Deloitte の銀行ケーススタディ（2026版 URL）は、本文が取れず画像メタデータしか読めなかった。内容は未確認。
- 結論の先取り: 依頼した3つの問い（欠陥密度・欠陥流出率の基準値の扱い、契約の SLA・受入基準、フェーズゲートでの追加証拠）に直接答える一次情報は、今回の範囲では**見つからなかった**。最も近いのは Persistent Systems（AI 支援とエージェントの基準値を分ける提案）、Alibaba Cloud（千行あたりの欠陥率を導入前と比較）、Tencent（人あたり千行のバグ率）、CodeRabbit（貢献の種類別に報告。ベンダー資料）、Morgan Lewis（契約の受入基準の法律解説）。

## Key Question 1: IT サービス会社は、欠陥密度・欠陥流出率の指標と基準値を AI の利用でどう扱っているか（変えた／分けた／変えない）

### Takeaway
「AI 支援の作業と人の作業で基準値を分ける」という提案は、Persistent Systems（2026-11-12）と、ベンダー資料（CodeRabbit、2026-10-27）に見つかった。IT サービス会社の大手（TCS、Infosys、Wipro、HCLTech、Cognizant、Accenture、Capgemini、IBM、EPAM など）では、AI の利用を理由に欠陥密度・欠陥流出率の基準値を見直した、または見直さないと述べた公表物は見つからなかった。いずれも、指標の名前を挙げる、または改善の割合を示す段階にとどまる。

### Cited Findings

#### Persistent Systems（インド系。提案。再確認済み）
- 題名: "AI Is Writing More Code Than Ever. Are We Measuring What Matters?"、公表日 2026年11月12日、著者 Najmul Hussain。URL: https://www.persistent.com/blogs/ai-is-writing-more-code-than-ever-are-we-measuring-what-matters/
- 原文（WebFetch 抽出。2回の取得で同じ文を確認）: "The next step is to establish separate baselines for AI-assisted and agentic delivery."（日本語要約: 次の段階は、AI 支援とエージェントによる開発で、基準値を別々に設ける。）
- 直後の文（原文）: "This prevents comparisons that hide fundamentally different levels of autonomy, review effort and operational risk."（要約: 自律の度合い、レビューの工数、運用上のリスクが根本的に違うものを比べて、違いが隠れることを防ぐ。）
- 続く文（原文、途中を省略した抽出）: "Finally, teams should review paired metrics together so that gains in speed or volume are never separated ... from quality, trust and unit economics."（要約: 速度や量の改善を、品質、信頼、単位コストと切り離さず、組にして見る。）
- 前の段落（原文）: "A stronger measurement model starts with a small set of outcome questions rather than a long list of available metrics."（要約: 指標を並べるのではなく、成果に関する少数の問いから始める。）
- 挙げている指標（抽出）: 実装に残るコードの割合（大きな手戻りなしで残る AI 生成コードの割合）、デプロイ前のレビュー工数、escaped defects、rework、code churn、検証済みの変更1件あたりの費用、自律完了率、人の介入率、ロールバック率。従来の指標（コード行数、コミット、ストーリーポイント、プルリクエスト数、節約時間）は不完全と批判している。
- 評価: 何を測るか＝escaped defects などを含む成果指標の組。基準＝AI 支援とエージェントの開発を人の開発と別の基準値にする（具体値なし）。判定＝特定の工程完了や出荷の判定には触れていない。段階＝提案。限界＝数値の基準なし。分母（規模）の問題には触れていない。

#### Alibaba Cloud（中国。導入前との比較。運用の指針）
- 題名: "Qoder CN Series: A practical guide to evaluating the impact of Qoder CN"（旧称 Tongyi Lingma。検索結果の題名は Tongyi Spirit Code）。最終更新 2026年10月21日。URL: https://www.alibabacloud.com/help/en/lingma/use-cases/practice-guide-for-evaluating-the-application-effect-of-tongyi-spirit-code
- 原文（WebFetch 抽出）: コード欠陥率の定義 "(Number of new bugs in production during the period / Thousands of new or changed lines of code in the same period)"、比較は "compared to the same period before adoption."、"The denominator should be the amount of code actually changed during the period, not the total size of the codebase."
- 事例の数値: "0.54% code defect rate, an improvement from 0.62% in the same period last year"（前年同期との比較）。
- 評価: 何を測るか＝本番のバグ数÷変更行数（千行）。基準＝導入前の同期間の自チームの値（過去の実績）。判定＝工程完了や出荷の判定ではなく、導入効果の評価。段階＝運用中の評価ガイド（利用者向けの手引き。製品のドキュメント）。限界＝対照群なし。前後比較で、AI の効果とほかの変化を分けられない（ガイド自身が対照群に触れていない）。AI 生成コードと人のコードを分けて測る指示はない。
- 注意: 上の 0.54% は、検索結果の要約では「匿名アンケート由来」とされたが、取得できたページの抽出では定義が上記のとおりで、アンケートとは書かれていなかった。食い違いは未解決。
- 2025-26 の別の二次情報（besthub.dev 経由、未確認）: 会計年度2026年度は2025年度に比べ、欠陥率がフロントエンドで30%、バックエンドで55%減少と、検索結果の要約に記載。原文未確認のため採用しない。

#### Tencent（中国。実績の報告）
- 題名: 腾讯首次系统披露研发进展：AI生成50%新增代码，研发自动化水平同比提升67%（華爾街見聞。Tiger Brokers が転載）、公表日 2025年10月25日。URL: https://www.itiger.com/news/2578457747 （元は https://wallstreetcn.com/articles/3757907 。Tencent の公式報告「2025腾讯研发大数据报告」の原文は未確認）
- 原文（WebFetch 抽出）: 「人均千行代码BUG率降低31.5%」。Tencent Cloud の Codebuddy が新規コードの65%を生成。AI による事前レビューで「直接发现并被采纳修复的代码缺陷占28%」、「有效问题检出量增长了44%」、「全年修复了超过540万个代码缺陷与安全漏洞」。
- 評価: 何を測るか＝人あたり千行あたりのバグ率（規模あたりの指標。分母は千行）。基準＝記載なし（比較の期間や母集団は不明）。判定＝記載なし。段階＝実績の報告。限界＝31.5% は Tencent Cloud のみ、測り方は不明、二次報道。工程完了の判定に使うとは書かれていない。2025年10月は、依頼の期間の始まりに当たるが、「2026年6月より古い」ので、現在も同じ方針かは未確認。
- 別の検索で、Tencent の「千行あたりのバグ率の低下」は全社の数値としては見つからなかった（中国語の検索結果の要約）。

#### Geely 系の研究者による学術研究（中国の自動車メーカーのデータ。IT サービス会社ではないが、規模あたりの欠陥密度を実データで測った例）
- 題名: "The Promise and Peril of AI-Assisted Programming: Effects on Software Defects"、PACIS 2026（2026年7月）、著者 Wei Zhang（Geely Holding Group）ほか。URL: https://aisel.aisnet.org/pacis2026/general_topic/general_topic/2/
- 原文（抽出）: "AI adoption is not associated with a statistically significant reduction in defect density." ただし欠陥が出たときの重大度は高い関連。Q&A/チャットの利用は欠陥密度と重大度が高い関連、コード補完は欠陥密度が低い関連だが重大度は高い。差の差の分析（difference-in-differences）。データは「中国の大手自動車メーカーの内部の開発ログ」（社名はページに書かれていない）。
- 評価: 区分（利用の種類）で欠陥密度の変化が異なるので、基準値を一本化できない根拠になりうる。欠陥密度の算出方法はページからは不明（本文 PDF は未確認）。

#### EPAM（欧米系。指標の名前のみ）
- ブログ記事 CodeMie（https://www.epam.com/insights/ai/blogs/codemie-to-enable-ai-native-software-delivery）。検索結果の抜粋: システム全体の指標として cycle time、release accuracy、defect escape rate、rework percentage などを挙げ、タスク単位の指標（開発者の生産性、コード生成の速さ）と対比。別記事の抜粋: 人がハンドオフ（引き継ぎ）でエージェントの出力を検証すると品質が保たれ、検証なしで自律させると低下する、段階の境界に検証ゲートを置く。
- 評価: 検索結果の要約のみ。ページ本体は403のため開けなかった（https://www.epam.com/insights/ai/blogs/ai-engineering-metrics-kpis-to-measure-success も403）。基準値の扱い（分ける／変えない）の記述は未確認。

#### Capgemini（欧米系）
- "How to measure the impact of Gen AI on software coding and unit testing?"（Capgemini India）。公表日はページに記載なし。URL: https://www.capgemini.com/in-en/insights/research-library/how-to-measure-the-impact-of-gen-ai-on-software-coding-and-unit-testing/
- 原文（抽出）: "Metrics: Coding velocity, unit test coverage, code efficiency, security, code smells, duplication." "Define timeline, preparation, baseline, and execution process." 品質は静的解析と手動レビューで「劣化なし」を確認。欠陥の指標には触れていない。
- 評価: 導入前後の基準値を置く測定プロトコルはあるが、欠陥密度や欠陥流出率ではなく、コードの臭いや重複、テストカバレッジ。基準値の値や設定方法は書かれていない。
- クライアント事例 "The road to heightened quality at speed with Capgemini"（https://www.capgemini.com/in-en/news/client-stories/the-road-to-heightened-quality-at-speed-with-capgemini/）: 欧州の自動車メーカーで "75% cut in defect leakages where most critical defects were identified in the integration phase"。ページの日付は不明（アップロードのパスは2022年）。AI が原因とは書かれていない。AI 駆動開発の根拠としては使えない。
- World Quality Report 2025-26（Capgemini、Sogeti、OpenText）: 検索結果の要約のみ（2026年1月のイタリアの記事によれば、89% が QE で生成 AI を試験または利用中、企業規模で導入は15%）。公式ページ https://www.capgemini.com/resources/world-quality-report-2025 は404。本文未確認。

#### Tech Mahindra（インド系。指標の名前のみ）
- IDC のスポットライト（Peter Marston）を自社サイトに掲載: "Our Service Token framework measures quality engineering outcomes such as test coverage, build success rate, defect escape rate, and mean time to complete"。日付なし。値や基準はなし。URL: https://www.techmahindra.com/insights/analyst-insights/agentic-ai-for-quality-engineering-transformation-insights/
- ベルギーの通信事業者の事例で "76% reduction in CAT defect density"（2024年6月〜2025年4月のリリース）。検索結果の要約のみ。AI が原因とは書かれていない。URL: https://www.techmahindra.com/insights/case-studies/belgian-telecommunications-provider-achieves-76-percentage-reduction-in-cat-defect/ 。ページ本体は未開封。

#### HCLTech、Infosys、Wipro、TCS、Cognizant、Accenture、IBM、Thoughtworks、CGI、Hexaware、LTIMindtree など
- いずれも、AI を理由に欠陥密度や欠陥流出率の基準値を扱い直したという記述は見つからなかった。個別の内容は下の「会社ごとの結果の一覧」を参照。

#### 反対の立場（従来の指標のまま／AI 専用の基準は不要）の探索
- Sonar の解説（検索結果の要約。SAP の検索で出現）: コードの健全性は、人と AI のどちらが書いたかで変えるべきでない。必要な検査を名前とバージョンの付いた組にする。URL: https://www.sonarsource.com/resources/library/ai-code-quality-metrics/ 。ページは未開封で、ベンダー資料。
- Thoughtworks: AI を使っても品質ゲートは緩めない（カバレッジ90%以上、複雑度などの自動検査）。URL: https://www.thoughtworks.com/insights/blog/generative-ai/experiment-github-copilot-practical-guide （検索結果の要約のみ。日付不明）。
- Cisco: AI を理由に既存の統制を外していない（下の Key Question 3）。

### Inferences
- 欠陥密度の分母（変更行数、千行）は AI でも維持して使う例（Alibaba、Tencent）がある一方、分母そのものが意味を失うという議論は、今回の対象会社の公表物には見つからなかった。分母の問題は別の調査（研究者、ベンダー）に当たる必要がある。
- 「分ける」の主張は、実務者・ベンダー（Persistent、CodeRabbit）に見つかるが、大手 IT サービス会社の顧客向けの欠陥報告の基準値を実際に分けたという事例は未確認。
- Alibaba のガイドは、導入前の自チームの値を基準にする点で、ゾーン分析の基準値（過去の実績）と考え方が近い。ただし変更行数あたりの本番バグ数で、レビュー工数密度やテスト密度ではない。

### Gaps
- TCS、Infosys、Wipro、HCLTech、Cognizant、IBM、Accenture のいずれも、検索では、基準値を変えた／分けた／変えないという記述に当たらなかった（社内資料や顧客向けの報告は公開されていないと推測できるが、推測）。
- EPAM の記事本文と Capgemini の World Quality Report の本文は開けず、未確認。
- Hexaware のブログは本文が空で取得できなかった。

## Key Question 2: 契約の SLA や受入基準（acceptance criteria）に、AI が作成した成果物の品質の指標を入れた例はあるか

### Takeaway
指標を契約の SLA に入れた会社の実例は、見つからなかった。見つかったのは、法律事務所の解説（Morgan Lewis、2026年9月）で、市場は定まっておらず、顧客が試験の義務、測定可能な精度の基準、人の確認の節目を求める傾向がある、という記述まで。

### Cited Findings
- Morgan Lewis "AI deliverables and liability: a balanced approach to risk allocation"（2026年9月）。URL: https://www.morganlewis.com/blogs/sourcingatmorganlewis/2026/09/ai-deliverables-and-liability-a-balanced-approach-to-risk-allocation 。取得を試みたが404で本文は開けなかった。以下は検索結果の要約のみ（未確認）。AI のコーディングツールで作ったソフトウェアのモジュールを例に、ベンダーは仕様、受入基準、試験の義務を満たす責任を負い、顧客が未検証の環境で使ったり改変したりした場合は顧客がリスクを負う。市場は1つの方式に定まっておらず、顧客は試験の義務、測定可能な精度の基準、人による監督の節目を求め、ベンダーは結果の保証に抵抗する。
- Norton Rose Fulbright（2026年4月、SCL 経由）: AI が受入、性能監視、責任などの標準条項に与える影響（検索結果の要約のみ、未確認）。URL: https://www.scl.org/outsourcing-contracts-and-ai-the-new-considerations/
- Monterail の契約の手引き（2026年10月更新、検索結果の要約のみ。ベンダー資料）: 使ってよい AI ツール、顧客データを学習に使わないこと、AI 生成コードのマージ前の人によるレビューを契約に書くよう勧める。URL: https://www.monterail.com/blog/software-development-outsourcing-contract
- CIO.com の記事（検索結果の要約）: 受入基準は合否が付けられるものにする、変更の大きさに応じて証拠（契約テスト、結合検査、セキュリティ、性能）と人の承認を求める。URL: https://www.cio.com/article/4251514/what-developers-and-qa-need-from-each-other-when-ai-writes-the-code.html
- Protiviti の KPI（検索結果の要約）: AI で強化した開発の指標に「本番の欠陥÷リリース数」を挙げる。URL: https://www.protiviti.com/us-en/insights-paper/reimagining-software-development-lifecycle-age-of-ai
- 「AI 生成コードの欠陥密度を SLA に入れた」という公表は、検索で見つからなかった（"defect density AI generated code service level agreement" の結果は、ベンダーのガイドと SLO の解説のみ）。

### Inferences
- 契約上の受入基準は、AI かどうかではなく、仕様と試験で定義する考え方が主流に見える（Morgan Lewis の要約より。原文未確認）。AI 専用の欠陥密度の SLA は、公開情報では確認できない。

### Gaps
- Morgan Lewis の本文が開けなかった。再度の取得が必要。
- 実際の契約の条項、SLA の雛形は公開されていない可能性が高く、見つからなかった。

## Key Question 3: フェーズの完了判定（stage gate、toll gate、quality gate review）で、AI が作成した成果物について追加の証拠を求める例はあるか

### Takeaway
プロジェクトの工程の審査として、AI 成果物に追加の証拠を求めると述べた大企業の公表物は見つからなかった。近い記述は、EPAM（段階の境界に検証ゲート）、SAP（コード生成の前に依存関係の監査をゲートにする。プロジェクトの工程のゲートではなく開発の手順）、Cisco（既存の統制を維持し、全コミットを人がレビュー）にあるが、いずれもマージや開発手順の話に近く、工程完了判定ではない。

### Cited Findings
- Cisco Security Blog "AI Writes the Code. Our System Decides if It Ships."、2026年12月8日、Larry Lidz（Vice President, Software Security）。URL: https://blogs.cisco.com/security/ai-writes-the-code-our-system-decides-if-it-ships
  - 原文（WebFetch 抽出）: "We have removed no control from CSDL and no deterministic security tool from our pipelines, to make room for AI." "must peer review every commit before it merges into a production branch." "AI augments the review. It does not own the decision." "constraints at every phase, hard gates, and an intact evidence chain." セキュリティ要件のライブラリは400件超。
  - 評価: 品質指標の基準値ではなくセキュリティ要件。工程完了の審査基準や数値の閾値はない。コミットごとの人のレビューは、依頼者の定義では採用しない種類（マージの判定）。AI を理由に統制を緩めない（変えない）という反対の立場の例としてのみ記録。
- Cisco と Sonar の事例 "How Cisco ships AI-generated code at scale"（日付なし、© 2026）: "Up to 3x productivity gains, with defect density down." 数値は27,000件の指摘を3か月で修正のみ。欠陥密度の値、基準値、比較の期間は書かれていない。URL: https://www.sonarsource.com/resources/how-cisco-ships-ai-generated-code-at-scale/ 。ベンダーの顧客事例で、検索結果の要約にあった「40% の品質ゲート合格率改善」は、取得した本文では確認できなかった。
- SAP Architecture Center "The Agentic Code Quality Funnel"、2026年4月27日、Guilherme Segantini。URL: https://architecture.learning.sap.com/news/2026/04/27/agentic-engineering 。原文（抽出）: MCP で根拠付けしないと、15件の推奨のうち4件が誤り（"A 27% error rate on architectural decisions from a frontier model."）。セキュリティスキャンで53件の脆弱性。依存関係の監査を "make that a gate before any application code is written." と提案。数値の合否基準や正式なリリース基準はない。AI の提案の誤り率であり、成果物の欠陥密度ではないので、採用基準の範囲外に近い（AI が作った設計や推奨の誤りを測る点でのみ参考）。
- EPAM（検索結果の抜粋、未確認）: 人がハンドオフで検証すると品質が保たれる、段階の境界に検証ゲートを置く。URL は Key Question 1 の EPAM を参照。
- CGI "Redesigning software delivery for the age of AI"（日付なし、© 2026）: 原文（抽出）"Embed security and quality gates, automated code analysis and continuous testing throughout the SDLC." 品質と信頼性の指標として "Defect and change failure rates, test coverage, rework, technical debt and application reliability." 人のレビューが必要な箇所と、AI 生成物に責任を持つ者を決める。基準値や工程完了の審査には触れていない。URL: https://www.cgi.com/en/insight/redesigning-software-delivery-for-the-age-of-ai
- Accenture "AI makes coding faster. Your delivery model slows it down."、2026年7月10日、Ram Ramalingam、Rajeev Kaul。URL: https://www.accenture.com/us-en/blogs/cloud/ai-native-software-delivery 。原文（抽出）: "Leaders must define upfront how success will be measured." 品質は日常のワークフローに組み込む。品質ゲートという語は使っていない。小売業の事例で欠陥対応の時間が約100時間から約30分に。欠陥密度や基準値の言及なし。
- Deloitte "How can organizations engineer quality software in the age of generative AI?"、2024年10月28日（半年より古い）。URL: https://www.deloitte.com/us/en/insights/industry/technology/how-can-organizations-develop-quality-software-in-age-of-gen-ai.html 。原文（抽出）: AI 生成コードの人による承認率・却下率を追跡することを提案。"defect" や "quality gates" の語は使っていない。受入基準の設定はなし。今も成り立つかの確認はしていない。
- Tricentis 2026 の調査（Retail Banker International 経由、検索結果の要約のみ、未確認）: 金融サービスの64%が未テストのコードをリリース、リリース可否の基準で開発者と経営層が一致しているのは38%。URL: https://www.retailbankerinternational.com/news/ai-adoption-outpaces-governance-readiness-tricentis/ 。ベンダー（試験ツール会社）の調査。
- AI プロジェクト向けのゲートレビューの枠組み（個人の著者のサイト、vannifr.github.io/ai-project-blueprint）は、AI システムそのものの開発向けで、採用基準の範囲外。

### Inferences
- フェーズゲートで AI 成果物に追加の証拠を求める例は、大企業の公開資料では確認できない。公開されているのはコミットやマージ単位の統制の話が多く、依頼者の関心（プロジェクトの工程審査）とは階層が違う。

### Gaps
- 上の製造・通信・半導体・銀行の大企業は、ほとんど検索できていない（先頭の「調査の限界」を参照）。工程審査（フェーズゲート）に関する公開情報は、特に未探索。
- Deloitte の銀行の事例（"A bank's software developers can't get by on speed alone"、2025年版 https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/about/2025/us-deloitte-case-study-a-banks-software-developers-cant-get-by-on-speed-alone.pdf と HTML https://www.deloitte.com/us/en/what-we-do/case-studies/a-banks-software-developers-cant-get-by-on-speed-alone.html）は、検索結果の要約のみ。8週間、約15人の試験導入で、品質指標は不明。2026版 URL のPDFは写真のメタデータのみで本文なし。

## 会社ごとの結果の一覧

凡例: 見つかった＝依頼の問いに関係する記述がある。見つからなかった＝検索したが該当なし。未検索＝検索の上限で未実行。「検索のみ」は検索結果の要約だけで、ページ本文は未確認。

### インド系
| 会社 | 結果 | 要約 | URL |
| --- | --- | --- | --- |
| TCS | 見つからなかった | 検索で TCS の公表物に当たらず（一般的な記事のみ） | — |
| Infosys | 見つからなかった（検索のみ） | 品質エンジニアリングの白書は、欠陥数だけでなく利用者満足や事業成果に合わせた指標へと述べる。CMMI の事例で欠陥流出率の目標を超えたとあるが、数値なし。PDF（from-coding-intent）は403で開けず | https://www.infosys.com/industries/financial-services/insights/documents/embracing-ai-enhance-quality-engineering.pdf 、 https://cmmiinstitute.com/getattachment/acdc6afd-4bf7-42de-9d56-c4b5b4ddfd04/CMMI_Infosys_CaseStudy.pdf |
| Wipro | 見つからなかった | QE の提供サービスと製品の説明のみ。State of Quality 2025（200の QA プログラムの調査）は、ページに指標や基準の記述なし | https://www.wipro.com/cloud/reports/state-of-quality-edition-4-quality-engineering-in-an-ai-first-world/ |
| HCLTech | 見つかった（弱い） | 事例で欠陥流出率が高いことを課題にしたが、削減の数値なし。別の事例は単体テストのカバレッジ80〜90%以上。QMetrix は欠陥の予測可能性などを追跡（検索のみ） | https://www.hcltech.com/case-study/genai-accelerates-software-engineering-financial-services 、 https://www.hcltech.com/de-de/blogs/qmetrix-ai-quality-engineering-framework |
| Tech Mahindra | 見つかった（弱い） | Service Token 指標に defect escape rate を含む（値なし）。ベルギーの通信事業者で CAT 欠陥密度76%減（AI とは明記なし） | https://www.techmahindra.com/insights/analyst-insights/agentic-ai-for-quality-engineering-transformation-insights/ |
| LTIMindtree（LTM） | 見つからなかった（検索のみ） | UAT 欠陥の防止99%超の事例（自社の宣伝）。基準値の扱いの記述なし | https://www.ltm.com/insights/case-studies/ai-powered-software-quality-engineering |
| Persistent Systems | 見つかった | AI 支援とエージェントで別の基準値を設けることを提案（2026-11-12）。原文を再確認済み | https://www.persistent.com/blogs/ai-is-writing-more-code-than-ever-are-we-measuring-what-matters/ |
| Mphasis | 見つからなかった | 検索結果は分析会社のリストのみ | — |
| Hexaware | 見つからなかった（検索のみ） | ブログが KPI として defect escape rate を挙げるとの要約。本文は取得できず | https://hexaware.com/blogs/ai-powered-automation-transforming-enterprise-software-delivery/ |

### 欧米系
| 会社 | 結果 | 要約 | URL |
| --- | --- | --- | --- |
| Accenture | 見つかった（弱い） | 成功の測り方を事前に決める、品質をワークフローに組み込む。欠陥密度、基準値、ゲートの記述なし（2026-07-10） | https://www.accenture.com/us-en/blogs/cloud/ai-native-software-delivery |
| Capgemini（Sogeti） | 見つかった（弱い） | 生成 AI の効果測定のプロトコルで導入前の基準値を置くが、指標は欠陥でなくコードの臭い・重複・カバレッジ。クライアント事例の欠陥流出75%減は AI の効果と書かれていない | https://www.capgemini.com/in-en/insights/research-library/how-to-measure-the-impact-of-gen-ai-on-software-coding-and-unit-testing/ |
| Cognizant | 見つからなかった | Flowsource の資料に導入前の基準値の測定の工程はあるが、品質指標なし。CMMI と生成 AI の PDF は本文が取れず未確認 | https://www.cognizant.com/assets/en_us/field-marketing/documents/CMP-005644/Elevate%20developer%20experience%20-%20Deck.pdf |
| IBM Consulting／IBM（製品開発） | 見つからなかった | watsonx Code Assistant の事例は自己申告の生産性のみ。欠陥密度の数値なし | https://www.ibm.com/case-studies/ibm-software-team |
| Deloitte | 見つかった（弱い） | 2024-10 の記事で AI コードの承認率・却下率の追跡を提案（半年より古い）。銀行の事例は検索のみ | https://www.deloitte.com/us/en/insights/industry/technology/how-can-organizations-develop-quality-software-in-age-of-gen-ai.html |
| DXC | 見つからなかった | 検索結果に出なかった | — |
| Atos／Eviden | 見つからなかった | 検索結果に出なかった | — |
| CGI | 見つかった（弱い） | AI を含む開発の測定を5領域で提案し、品質と信頼性に欠陥率・変更失敗率などを挙げる。基準値は未記載 | https://www.cgi.com/en/insight/redesigning-software-delivery-for-the-age-of-ai |
| EPAM | 見つかった（弱い。検索のみ） | システム全体の指標に defect escape rate、rework。段階の境界に検証ゲート。ページは403 | https://www.epam.com/insights/ai/blogs/codemie-to-enable-ai-native-software-delivery |
| Thoughtworks | 見つかった（弱い。検索のみ） | Copilot の実験でカバレッジ90%以上などの品質ゲートを維持。DORA 指標を重視 | https://www.thoughtworks.com/insights/blog/generative-ai/experiment-github-copilot-practical-guide |
| Globant | 見つからなかった | 公表された品質指標なし | — |
| Endava | 見つからなかった | 同上 | — |
| Slalom | 見つからなかった | 同上 | — |

### 韓国・中国・その他
| 会社 | 結果 | 要約 | URL |
| --- | --- | --- | --- |
| Samsung SDS | 見つからなかった | 生成 AI の運用の完了率などの話は、AI サービスの品質評価で、開発成果物の品質管理ではない（採用基準の範囲外） | https://www.samsungsds.com/en/insights/enterprise-generative-ai-why-operation-is-harder-than-adoption.html |
| LG CNS | 見つからなかった（検索のみ） | AI 開発プラットフォームの宣伝のみ。品質の数値なし | https://www.cio.com/article/3996315/lg-cns-생성형-ai-기반-개발-체계-전면-도입ax-프로젝트-생산.html |
| SK C&C | 見つからなかった | 検索結果に出なかった | — |
| Huawei | 未検索 | 検索の上限のため | — |
| Tencent | 見つかった | 人あたり千行のバグ率31.5%減（Tencent Cloud のみ、2025-10、二次報道） | https://www.itiger.com/news/2578457747 |
| Alibaba | 見つかった | 千行あたりの本番バグ数を導入前の同期間と比較する評価ガイド（2026-10-21） | https://www.alibabacloud.com/help/en/lingma/use-cases/practice-guide-for-evaluating-the-application-effect-of-tongyi-spirit-code |
| ByteDance | 未検索 | 検索の上限のため | — |
| Baidu | 未検索 | 検索の上限のため | — |

### フェーズゲートの大企業
| 会社 | 結果 | 要約 | URL |
| --- | --- | --- | --- |
| SAP | 見つかった（弱い） | 依存関係の監査をコード生成前のゲートにする提案（2026-04-27）。数値の基準なし | https://architecture.learning.sap.com/news/2026/04/27/agentic-engineering |
| Oracle | 未検索 | 検索の上限のため | — |
| Siemens | 見つかった（弱い。検索のみ） | fortiss が Siemens 向けに、生成 AI の SDLC への影響を測る枠組み（速度、品質、保守性など）を作成。公表日不明、指標の定義は未確認 | https://www.fortiss.org/en/research/case-studies/case-study-igaise |
| Philips | 未検索 | 検索の上限のため | — |
| Bosch | 未検索 | 検索の上限のため | — |
| Ericsson | 未検索 | 検索の上限のため | — |
| Nokia | 未検索 | 検索の上限のため | — |
| Cisco | 見つかった | 既存の統制を外さず、全コミットを人がレビュー（2026-12-08）。欠陥密度は低下と述べるが値なし（Sonar の事例）。マージの統制が中心で、工程審査ではない | https://blogs.cisco.com/security/ai-writes-the-code-our-system-decides-if-it-ships |
| Intel | 未検索 | 検索の上限のため | — |
| Dell | 未検索（Samsung SDS の検索に Dell の事例が出たのみ） | — | — |
| HP | 未検索 | 検索の上限のため | — |
| Salesforce | 未検索 | 検索の上限のため | — |
| ServiceNow | 未検索 | 検索の上限のため | — |
| Workday | 未検索 | 検索の上限のため | — |
| Adobe | 未検索 | 検索の上限のため | — |
| JPMorgan | 見つからなかった | 10〜20%の生産性向上（自己申告）と、AI の利用を人事評価に結び付けるとの報道のみ。欠陥や障害の指標なし | https://www.americanbanker.com/news/pressure-fomo-some-big-banks-are-rolling-ai-out-too-fast |
| Goldman Sachs | 未検索 | 検索の上限のため | — |
| Morgan Stanley | 未検索 | 検索の上限のため | — |
| Capital One | 未検索 | 検索の上限のため | — |
| ING | 未検索 | 検索の上限のため | — |
| DBS | 未検索 | 検索の上限のため | — |

### 会社以外の参考（反証・補強。依頼者の関心の (b)(c) に近いもの）
- CodeRabbit "Code quality metrics that matter in agentic development"、2026-10-27、Manpreet Kaur（AI コードレビュー製品のベンダー。資料としては参考）。原文（抽出）: "Defect density measures confirmed defects relative to the amount of code changed, often per thousand lines." "Compare with the repository's historical defect density and changes of similar risk." "Compare them by contribution type, since a combined figure can hide significant differences" 。AI が書いた変更は、少し人が直しても AI 支援とラベル付けする。URL: https://www.coderabbit.ai/guides/code-quality-metrics-agentic-development 。評価: 過去の実績との比較は維持しつつ、貢献の種類（人、AI 支援、エージェント）で分けて報告する提案。運用や判定の実績はない。
- arXiv 2609.04681 "Beyond Code Generation: Reliability, Verification, and Cost Economics in the Agentic Software Development Lifecycle"、Happy Bhati、2026-09-04。既存の文献の統合で、新しい実験はない。提案概念: Production-Qualified Change、Verification Tax、Agentic SDLC Control Plane。ページ（アブストラクト）に工程ゲートや基準値の定義はなく、"first-pass qualification" や "evidence coverage" は、検索結果の要約にあった語だがアブストラクトには出てこない。本文は未読。URL: https://arxiv.org/abs/2609.04681

## 実行した検索の一覧（33回）と結果

結果の「0」は、依頼の問いに直接答える一次情報なし。

1. TCS AI-assisted development quality metrics defect density baseline — TCS の公表物 0。AWS の指針、Exceeds AI のブログ（ベンダー）、CMU の研究など
2. Infosys generative AI software delivery quality metrics defect density — Infosys の白書（欠陥密度の数値 0）、CMMI の事例
3. Wipro generative AI SDLC quality gates metrics — Wipro の製品ページと State of Quality（指標 0）
4. HCLTech AI-assisted engineering quality KPIs defect leakage — 事例（欠陥流出の数値 0）、QMetrix
5. Cognizant AI-generated code quality metrics delivery baseline — Flowsource、モダナイゼーションの資料（品質指標 0）。Persistent のブログも出現
6. Accenture generative AI software delivery quality metrics defect — 2026-07-10 のブログ、GitHub Copilot の研究（2024年）
7. Capgemini generative AI software engineering quality measurement report 2026 — 測定プロトコル、World Quality Report
8. IBM AI-assisted development quality metrics defect density watsonx — 欠陥密度 0
9. Thoughtworks AI-assisted delivery quality metrics — DORA、Copilot の実験
10. EPAM AI-native SDLC quality metrics — 指標の名前、検証ゲート
11. Samsung SDS generative AI development quality metrics — 開発の品質指標 0
12. Tencent AI generated code defect rate quality — 31.5%、28%、44%
13. Alibaba AI coding defect density — Qoder CN ガイド、PACIS 2026
14. SAP AI-generated code quality metrics release criteria — Agentic Code Quality Funnel
15. Siemens generative AI software development quality metrics release — fortiss の枠組み
16. Cisco AI generated code quality metrics defect — Sonar の事例、Cisco Security Blog
17. JPMorgan AI coding assistant quality metrics defects production incidents — 品質の指標 0
18. bank generative AI software development quality metrics release governance 2026 — Tricentis、Deloitte
19. defect leakage AI-assisted development baseline — Qodo、CIO（ベンダー・メディア）
20. defect density AI generated code service level agreement — CodeRabbit、Sonar。SLA の実例 0
21. AI-assisted delivery contract quality SLA defect density — Quinnox、Protiviti、CIO。実例 0
22. outsourcing contracts AI-generated code quality acceptance criteria 2026 — Morgan Lewis、Norton Rose Fulbright、Monterail
23. escaped defects AI-assisted development metrics baseline separate — Qodo、Augment（ベンダー）
24. quality engineering metrics agentic SDLC defect removal efficiency — arXiv 2609.04681、Sonar、CodeRabbit
25. stage gate review AI generated deliverables quality evidence — 個人の枠組み、IBM（AI システム向け）。採用基準の範囲外
26. Deloitte case study a bank's software developers can't get by on speed alone AI — 事例のページ
27. 腾讯 AI 生成代码 千行代码 缺陷率 下降 研发大数据报告 — 千行あたりの低下は全社では見つからず（Tencent Cloud のみ）
28. Tech Mahindra AI-assisted software engineering quality defect metrics 2026 — Service Token、ベルギー事例
29. LTIMindtree Mphasis Hexaware AI-native SDLC quality KPIs defect leakage — Hexaware、LTM の宣伝
30. Sogeti Capgemini AI-augmented testing quality metrics defect escape agentic — World Quality Report
31. DXC Atos Eviden CGI generative AI software delivery quality metrics defects — CGI のみ。DXC、Atos、Eviden は 0
32. Globant Endava Slalom AI-native delivery quality metrics defect — 0
33. LG CNS SK C&C AI 개발 품질 지표 결함 밀도 생성형 AI 소프트웨어 개발 — LG CNS の宣伝のみ

実行できなかった検索（上限）: Ericsson/Nokia、Bosch/Philips/Siemens（ASPICE）、Intel/Dell/HP/Oracle、Salesforce/ServiceNow/Workday/Adobe、Goldman Sachs/Morgan Stanley/Capital One/ING/DBS、Huawei/ByteDance/Baidu。必要なら、検索の上限を上げて再実行する。

## 開けなかった、または本文が取れなかった URL

- https://www.epam.com/insights/ai/blogs/ai-engineering-metrics-kpis-to-measure-success — 403
- https://www.infosys.com/engineering-services/insights/documents/from-coding-intent.pdf — 403
- https://www.capgemini.com/resources/world-quality-report-2025 — 404
- https://www.morganlewis.com/blogs/sourcingatmorganlewis/2026/09/ai-deliverables-and-liability-a-balanced-approach-to-risk-allocation — 404
- https://hexaware.com/blogs/ai-powered-automation-transforming-enterprise-software-delivery/ — 本文が空
- https://www.cgi.com/sites/default/files/2026-11/snce-report-reducing-the-software-delivery-lifecycle-rv.pdf — 画像のメタデータのみ（本文なし）
- https://cognizant.com/en_us/services/documents/elevating-excellence-integrating-generative-ai-into-cmmi.pdf — 画像のメタデータのみ（本文なし）
- https://www.deloitte.com/content/dam/assets-zone3/us/en/docs/about/2026/us-deloitte-case-study-a-banks-software-developers-cant-get-by-on-speed-alone.pdf — 画像のメタデータのみ（本文なし）

## 本文を開いて確認したページ（抽出による確認。逐語は一部のみ）

Persistent（2回）、Deloitte 2024、Capgemini の測定ガイド、Accenture 2026-07、Deloitte/Geely の PACIS 2026、SAP Agentic Code Quality Funnel、Sonar の Cisco 事例、arXiv 2609.04681、Alibaba Cloud の Qoder CN ガイド、CodeRabbit、CGI の insight、Tech Mahindra（IDC）、Cisco Security Blog、Capgemini の自動車事例、Wipro State of Quality、Tiger Brokers の Tencent 記事。
