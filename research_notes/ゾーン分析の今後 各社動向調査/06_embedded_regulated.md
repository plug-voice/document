# 組み込み・車載・医療・航空・鉄道など工程審査のある分野で、AI 駆動開発の品質指標・基準値・工程完了審査がどう扱われているか

調査日：2026年12月14日。ノートは日本語。原文を開いて確認したものと、検索結果の要約だけのもの（未確認）を分けて書く。

先に結論を書く。ゾーン分析のような「規模あたりの密度を自組織の過去実績の基準値と比べて工程完了を判定する」方法を、AI 生成物について見直した、または見直さないと述べた公表物は、この調査の範囲では1件も見つからなかった。見つかったのは次の3種類だった。(1) 審査で AI 生成物を人のコードと同じ規則・同じ証拠で扱うという立場（Qt/Axivion、WITTENSTEIN、Innolitics、MISRA C:2025 についてのベンダー記述）。(2) 従来の密度指標が AI では不十分になるという指摘（NTT データ品質保証部）。(3) AI のコードの違反数を人の出荷済みコードと比べた研究（AWS・AUMOVIO）。「AI 用に基準を分けた」例も見つかっていない。

## Q1. 欠陥密度・テスト量・レビュー量を基準値と比べて AI 生成コードを評価している事例はあるか。基準は人の実績か、AI 用か

### Takeaway
工程完了判定の基準値として密度指標を使った AI 生成コードの評価事例は見つからなかった。近いものは、AI 生成の C 関数のルール違反数を、人が書いて出荷した同種コードの違反数と比べた AWS・AUMOVIO の研究（基準は人の実績。ただし著者自身が「チェッカーが評価する点を反映しただけで品質の優劣ではない」と注意している）と、AI 導入前後の欠陥密度を比べた Geely の研究（欠陥密度は有意に下がらず、重大度は上がった）の2件。

### Cited Findings
- AWS と AUMOVIO（Regensburg）の共著論文。AUMOVIO の本番コードから作った822関数（C 574、C++ 248）で、AI 生成コードの「関数あたりのパターン違反数」を測り、人が書いた本番コードと比較している。人のコードは C で 2.45 と 2.20（2つのチェッカー）、AI（Qwen3 32B の prompt engineering）は 1.22 と 0.54。C++ では人 0.84 と 0.06、AI は 1.25〜2.88 と 0.02〜0.24 で、人のほうが少ない。表の注記は "Counts reflect conformance to patterns our custom checkers can match, not MISRA/AUTOSAR compliance or functional correctness." と書き、本文は人のコードとの比較を "this reflects what the checkers reward rather than a genuine quality advantage" としている。基準は「人の出荷済みコード」で、AI 用に分けた基準ではない。ゾーン分析のような上限・下限の基準値や工程判定には使っていない。試験運用（9人の開発者、2週間のパイロット）。 — [arXiv 2610.35982（2026年10月26日）](https://arxiv.org/pdf/2610.35982)（PDF 本文を読んだ。一次情報。調査済みの REALM 2026 論文とは別の arXiv 版かどうかは未確認。依頼で内容は不要とされた AUMOVIO・AWS の論文の可能性が高いので、詳述しない）
- Geely Holding Group などの PACIS 2026 論文 "The Promise and Peril of AI-Assisted Programming: Effects on Software Defects"（PACIS2026-1235、2026年7月）。中国の大手自動車メーカーの社内開発ログ（Copilot 型アシスタントの導入）を差の差分析し、"AI adoption is not associated with a statistically significant reduction in defect density" とある。欠陥が起きたときの重大度は上がった。チャット（Q&A）の利用は欠陥密度・重大度とも高く、コード補完の利用は欠陥密度が低いが重大度は高い。抄録のみ確認。本文の統計は未確認。欠陥密度の定義（分母）は抄録に書かれていない。 — [AIS eLibrary](https://aisel.aisnet.org/pacis2026/general_topic/general_topic/2/)
- 同じ AWS 論文が引く既存研究として、人気の LLM は既定では MISRA に準拠したコードを出しにくいとされる。 — [arXiv 2610.35982](https://arxiv.org/pdf/2610.35982)（二次引用。Umer 2025 の原文は未確認）
- Woven by Toyota の MISRA Copilot。AI が MISRA 違反の修正案を作る。概念実証（社内の ADAS 開発コード）で「違反の81.5%を自動で解消」「構文的に正しい生成が97.1%」。AI の出力は、コーダー、レビュアー、評価者の3エージェントで確認し、評価者が修正ごとに確信度を付ける。コードは自動では変更せず、GitHub のプルリクエストで提案し、「採否は経験のあるエンジニアの判断による」。指標は違反の解消率で、規模あたりの密度ではなく、工程完了判定にも触れていない。概念実証。 — [Woven by Toyota（2025年11月19日、Koide ほか）](https://woven.toyota/en/news/agentic-ai-for-a-zero-accident-future)（原文を読んだ。公表が2025年11月で、直近3か月の外。今も成り立つかは未確認）
- Chalmers と Volvo Group の共著（SAFECOMP 2025）。ADAS 向けの LLM 生成コードの「妥当性チェック」のパイプラインと故障モードの一覧を提案。6つの LLM を4つの安全関連課題で比較。具体的な指標は抄録に書かれておらず未確認。 — [Chalmers Research](https://research.chalmers.se/en/publication/548123)（掲載年が2025年と2026年で食い違う）
- Chalmers と Gothenburg 大の質的研究。4社（通信、電子機器、エネルギー制御、機械）の上級技術者10人へのフォーカスグループ。定量的な指標は報告していない。生産性の指標（スプリントの速度）が実験を妨げるという発言がある。 — [arXiv 2601.10220（2026年1月15日）](https://arxiv.org/html/2601.10220v1)（内容は WebFetch の要約。原文の逐語確認は未了）

### Inferences
- ゾーン分析に直接対応する「AI 生成コードの密度を、自組織の基準値の上下限と比べる」公表事例は、公開情報の範囲では存在しないか、公開されていない。
- AWS・AUMOVIO の研究は、人の出荷済みコードを基準に AI を比べる点が「人との比較」の例になるが、数値が小さい＝高品質と読めないことを著者自身が述べている。規則違反数を品質の代理にする難しさの裏付けになる。
- Geely の研究は、欠陥密度を AI 導入の前後で比べた数少ない実データで、密度が下がらず重大度が上がる点が、密度だけでは判定できない根拠になりうる（抄録のみなので、使うときは本文を確かめる）。

### Gaps
- Ericsson、Nokia、Huawei、Samsung の欠陥密度（fault density）の報告は見つからなかった（Q3 に詳細）。
- 車載の Tier1・OEM（Bosch、ZF、Denso、BMW、CARIAD、Honda、Nissan など）が AI 生成コードの密度指標を公表した事例は見つからなかった（会社別の一覧を参照）。

## Q2. ASPICE や機能安全の審査（アセスメント、セーフティケース）で、AI が作成した成果物の品質の証拠として何を求めているか

### Takeaway
標準化団体の公式文書は、AI 生成物向けの追加の指標や基準値をまだ示していない。intacs の SPICE4AI WG（2025年12月設立）は評価者向けの指針を作る段階で、PAM の拡張はしないと明言している。審査での証拠については、AI 生成物を人のものと同じ規則・同じ証拠で扱い、出所の記録、再現性、決定論的な検証を求めるという立場が、ベンダー・実務者の記述に多い（一次の規格文書ではない）。

### Cited Findings
- intacs が2025年12月19日に SPICE4AI WG の設立を公表。"The main goal is to create guidelines for assessors who encounter AI content during their assessments. This could be in products, e.g., for autonomous driving, or in tests, simulations, or requirements analysis. The aim is to create guidelines for practical use, not additional PAM/PRM or extensions." 成果物の公開は確認できなかった。 — [intacs 新着記事](https://www.intacs.info/component/content/article/new-intacs-working-group-spice4ai?catid=2)（原文を読んだ）。なお WG の対象は「評価者が出会う AI の内容」で、AI が作成したコードの品質評価に限らない。2026年5月の紹介資料（Introduction to SPICE4AI WG.pdf）は、検索結果では存在したが、URL を開くと404だった。計画された成果物（評価の指針、ユースケース集、研修資料、白書）の記述は検索結果の要約のみで未確認。 — [検索結果に出た URL（404）](https://www.intacs.info/images/uploads/2026-05-Intacs_Regional_Event/Introduction%20to%20SPICE4AI%20WG.pdf)
- VDA QMC の「Artificial Intelligence in Quality Management」（イエローボリューム第1版、2026年3月、拘束力のない推奨）。本文を読んだ範囲では、AI システム自体（機械学習モデル、生成 AI の利用）のリスクとガバナンスの質問票が中心で、AI が作成したコードの品質指標、基準値、工程完了判定の記述は見つからなかった（「AI 生成コード」「ASPICE」に関する語を検索しても該当なし。生成 AI については「検証されない生成物」「安全に関わる領域では使用を制限」といった一般的なリスクの記述のみ）。範囲外。 — [VDA QMC](https://vda-qmc.de/wp-content/uploads/2026/03/VDA-AI-in-QM_Yellow-Volume.pdf)（全文のテキストを検索した。精読はしていない）
- VDA QMC の「Kennzahlen zur Softwarequalität」（2025年12月16日）。工程完了の判定に近い、ソフトウェア品質の KPI の定義。CUS_ACCEPTED、SW_IMPLEMENTED、SW_TC、SW_VERIFIED、SW_TC_VERIFIED、CODE_QUALITY がある。いずれも比率（Soll 100%）か判定（ACCEPTED／TEMP. ACCEPTED／NOT ACCEPTED）で、規模あたりの密度ではない。CODE_QUALITY は "Nachweis, dass alle vereinbarten Kodierrichtlinien und Code Metriken eingehalten und die Umsetzung bewertet wurde"、評価は独立した役割（Vieraugenprinzip）が行い、逸脱の受け入れも可能。AI や生成コードに言及する記述は見つからなかった。ゾーン分析（密度と過去実績の基準値）とは別の考え方で、ASPICE 4.0 の PAM に沿った「達成率が100%か」の KPI であり、AI の利用を理由に変えたとは書かれていない。 — [VDA QMC（PDF）](https://vda-qmc.de/wp-content/uploads/2026/01/Kapitel_11-2_Kennzahlen-zur-Softwarequalitaet.pdf)（原文を読んだ）
- VDA QMC のプロジェクトグループの一覧（2026年6月3日付）。WG 13「Automotive SPICE Guidelines 3rd edition（改訂）」は承認済みで、公表予定は2026年7月。「PG AI in Q Methods」は2026年第4四半期の公表予定。一覧に、AI 生成コード専用の指針は見当たらなかった（PDF のテキストから確認）。 — [VDA QMC 状況（2026年6月）](https://vda-qmc.de/wp-content/uploads/2026/06/JUN-VDA-QMC-Project-groups_status-26-06-03.pdf)。Automotive SPICE Guidelines 第3版の本文は未確認（AI の記述の有無も不明）。
- Qt Group（Axivion）の白書「AI-Powered Software Development, Done Right」（2026年6月5日付のファイル名）。ベンダー文書。"AI-generated code must be treated exactly like human-written code. The same rules, the same gates, the same evidence. Origin does not change obligation." "Do not relax quality rules for AI code"（AI がルールに違反しても抑制したり例外にしたりしない）。IEC 61508、ISO 26262、IEC 62304、EN 50716 は、作成方法を問わず、コードが規則に適合する追跡可能な証拠を要求する、と書く。ISO/PAS 22440（AI を安全関連ソフトウェアに用いる場合）は策定中とする（この規格番号と内容は、白書の記述のみで未確認）。 — [Qt 白書（PDF）](https://www.qt.io/hubfs/Axivion_documents_EN/Whitepaper_AI-Powered%20Software%20Development_Done%20Right_20260605.pdf?hsLang=en)（本文を読んだ）
- Qt Group（IAR）の記事「AI Writes the Code. Who Guarantees the Quality?」（Rafael Taubinger、2026年6月22日）。ベンダー文書。ISO 26262 と IEC 62304 は、成果物を作ったツールの構成を文書化し再現できることを求める、と主張。"AI generates code. It doesn't generate compliance." 規則の判定は決定論的な静的解析が担う。ASPICE への言及はなかった。 — [Qt Software Insights](https://www.qt.io/software-insights/ai-writes-the-code.-who-guarantees-the-quality)
- MISRA C:2025 についての Qt の記述（Julia Probst、2026年10月16日付）。ベンダーの言い換えとして "MISRA C:2025 explicitly establishes that AI-generated code must comply with the exact same rules as handwritten code." MISRA 公式の原文は確認していない（Qt のページに MISRA の逐語の引用はない）。 — [Qt blog](https://www.qt.io/quality-assurance/blog/build-safety-critical-software-with-misra-compliance)（未確認の二次情報）
- WITTENSTEIN high integrity systems の Andrew Longhurst（2026年2月28日）。DO-178C について "From a DO-178C perspective, AI-generated code is treated no differently from human-written code." 低レベル要求へ追跡できること、承認された規約への適合、独立したエンジニアによるレビュー、決定論的テストによる検証を挙げ、DO-330 のツール認定を避けるため AI 出力は「助言」扱いにする組織が多い、と書く。規制当局の文書ではなく、実務者の意見。 — [Aerospace Global News](https://aerospaceglobalnews.com/opinion/ai-aerospace-software-do-178c-certification/)（原文を読んだ）
- Innolitics の Yujan Shrestha（2026年4月27日、医療機器、IEC 62304 と FDA）。"Compliance is not a property of the code itself; it is a property of the evidence and provenance surrounding the code." "The FDA never sees the code itself, only the documentation, risk file, and verification evidence that describe it." 複雑度などの上限を仕様に定めるよう勧めるが、具体的な数値は示さない。コンサルティング会社の意見で、FDA の AI 生成コード向けの指針は引いていない。 — [Innolitics](https://innolitics.com/articles/ai-generated-code-fda-clearance/)（原文を読んだ）
- AUMOVIO の2025年12月のウェビナー資料「AI ASPICE WEBINAR」。検索結果の要約では、SUP.1 を例に、AI は成果物の走査やギャップの指摘に使えるが、保証の承認は人が行う、AI の出力が正式な証拠になるのは客観性と追跡可能性を満たす場合だけ、決定論的でない出力は再現性を求める ASPICE との相性が課題、とされる。 — [AUMOVIO（PDF）](https://engineering-solutions.aumovio.com/wp-content/uploads/2025/12/AI_ASPICE_WEBINAR.pdf)。**開けなかった（WebFetch も curl も 403/接続不可）ので、この要約は未確認**。AUMOVIO のブログ「AI & ASPICE: innovation driver or compliance risk?」（https://engineering-solutions.aumovio.com/?p=9773）も403で開けなかった。なお、この資料の対象は「ASPICE の評価に AI を使う」場合が中心で、AI 生成物の品質指標の話かどうかは未確認。
- itemis の Pierre Dammé（2026年9月1日）。LLM エージェントに ASPICE のプロセス評価をさせる話で、評価の格付けは LLM ではなくコードが PAM 4.0 の表に基づき計算し、LLM は証拠にあたる成果物の判断だけを行う。AI 生成コードの品質の話ではない。範囲外だが、「AI に判定させず、決定論的な処理で格付けする」という考え方の例。 — [itemis blog](https://www.itemis.com/en/blog/compliance-intelligence/requirements-traceability/train-your-ai-for-aspice/)（原文を読んだ）
- Microsoft の Learn「AI pair programmer」（更新日2026年1月23日）。開発ツールは ASPICE のベストプラクティスに対応する必要があると書くが、品質指標や基準値の記述はない。 — [Microsoft Learn](https://learn.microsoft.com/en-us/industry/mobility/architecture/ai-pair-programmer)

### Inferences
- 現時点の「審査で求めること」は、新しい指標ではなく、(a) 出所（人か AI か、モデルとプロンプト）の記録、(b) 決定論的なツールでの検証、(c) 人による独立したレビュー、(d) 追跡可能性、に集約されている。判定の基準値を AI 用に変える動きは公表物に出ていない。
- ベンダー（Qt、IAR）の「人と同じ基準・同じ証拠」は、基準値を AI 用に分けないという立場の反証側の材料として使えるが、販売目的の文書である。規格・規制当局の原文での裏付けは取れていない。

### Gaps
- ASPICE 4.0 の MAN.6、SUP.1 の原文、VDA の ASPICE ガイドライン第3版、ISO 26262、ISO/PAS 8800、ISO/SAE 21434、AUTOSAR の原文で AI 生成物に触れた箇所は確認していない。検索で、AI 生成物の品質指標について述べたものは出なかった。
- intacs の SPICE4AI WG の成果物（指針）は、2026年12月14日時点で公開を確認できていない。

## Q3. Ericsson、Nokia、Huawei、Samsung など、欠陥密度を長年使ってきた会社は、AI の利用で指標がどう変わったと報告しているか

### Takeaway
4社とも、欠陥密度の変化や指標の見直しを述べた一次情報は見つからなかった。Ericsson は、スウェーデンの研究プロジェクト GENESIS（Axis とともに参加、2025年9月〜2028年12月）で、生成 AI のコスト、品質、利点を定量化する指標を開発する計画があるだけで、結果は出ていない。

### Cited Findings
- GENESIS（Blekinge 工科大学）。"to develop metrics to quantify costs, quality and benefits." パートナーは Axis Communications と Ericsson。期間は2025年9月1日〜2028年12月31日。 — [BTH](https://www.bth.se/english/research/research-projects/genesis---generative-ai-agents-for-software-engineering-skills-integration-and-peace-of-mind)（原文を読んだ。計画で、結果はない）
- Ericsson の AI ネイティブな開発の取り組み（1,500人以上のエンジニア、成熟度モデル ML0〜ML3）を述べた steady.page の投稿。欠陥データの記述はないとされる。 — [steady.page](https://steady.page/software-insights/posts/47037961-ecfc-4855-9bc1-595fbb69a3db)。**403で開けず、未確認**（検索結果の要約のみ）。
- Nokia：Cursor の導入事例で、Core Networks の2人のエンジニアが5,000万行超のコードを2週間で分析した、とされる。欠陥率の記述はない（ベンダーの事例）。 — [Cursor blog](https://cursor.com/blog/nokia)（検索結果の要約のみで、ページは開いていない。未確認）
- Samsung：System LSI が Claude Code を設計と検証に使い、エラーメッセージの握りつぶしなどの誤りがあったため、出力を人が確認してから広げている、という報道。欠陥密度は述べていない。 — [TechRadar](https://www.techradar.com/uk/pro/samsung-thinks-claude-code-can-help-it-boost-chip-design-but-admits-the-ai-still-makes-some-worryingly-big-mistakes)（検索結果の要約のみ。記事は開いていない。二次情報で未確認）。Samsung Semiconductor の社内ツール Code Mate の技術ブログに欠陥指標の記述はない（要約のみ）。
- Huawei：該当する公表物は見つからなかった。

### Inferences
- 通信・機器の会社が欠陥密度を使い続けている、あるいは見直したという公表物は、少なくとも英語・日本語の検索で出なかった。社内の品質管理は公表されていない可能性が高い（推測）。

### Gaps
- Ericsson の EASE 2025（テストコード生成）の論文は、品質結果を確認していない。
- Huawei、Samsung、Nokia の中国語・韓国語の資料は検索していない（検索の上限に達した）。

## Q4. 日本語の資料（組み込み・車載）

### Takeaway
NTT データ品質保証部の2025年10月の記事が、バグ検出密度という従来指標だけでは生成 AI の開発の品質を評価しにくいと明言している。これが今回の調査で最も直接的な「ゾーン分析型の指標の見直し」についての記述だが、事例ではなく、考え方の提案である。

### Cited Findings
- NTT データグループ 技術革新統括本部 品質保証部（町田欣史、伊東武史）、2025年10月16日。「生成AIが出力する成果物は、完成品ではなく「たたき台」です。」「しかし、生成AIを使った開発では、この指標だけでは品質を十分に評価することが難しくなります。」（この指標＝バグ検出密度）。理由は、生成のたびにコードの内容と量が変わること、生成 AI の誤りの量を事前に予測しにくいこと。保守性、例外処理の妥当性、コーディング規約の順守など複数の観点を組み合わせる必要があるとし、「観点カバレッジ」「DDP モニタリング」という密度に依存しない手法を紹介している。提案（運用中かは不明）。公表日が2025年10月で、直近3か月より前。 — [NTT データ](https://www.nttdata.com/jp/ja/trends/data-insight/2025/1016)（原文を読んだ。観点カバレッジ、DDP モニタリングの定義は未確認）
- ベリサーブの QA4AIDD（AI 駆動開発の導入支援サービス、車載の SDV 向け）。MONOist の PR 記事（2026年1月27日）。「品質面については一定の品質を確保できる保証がなく、その確認作業に手間がかかることが課題になっている」。具体的な品質指標や工程完了の判断基準の記述はない（目標設定、アクション、効果測定の4段階のサイクルと説明）。広告記事。 — [MONOist](https://monoist.itmedia.co.jp/mn/spv/2601/27/news048.html)（原文を読んだ）
- 産業技術総合研究所「生成AI品質マネジメントガイドライン 第1版」（2025年5月26日、IPRI-TR-2025-01）。検索結果の要約のみ。車載や組み込み向けか、生成 AI 利用のシステムの品質管理か、本文は未確認（開いていない）。範囲外の可能性が高い。

### Inferences
- 「従来指標（バグ検出密度）が使いにくくなる」という主張は、依頼者の部門の3章（課題）の裏付けになる。ただし NTT データの記事は事例ではなく提案で、規模・基準値の具体的な代替案の数値は示していない。

### Gaps
- 日本の自動車メーカー・部品メーカー（Denso、Aisin、Hitachi Astemo、Toyota、Honda、Nissan）や Hitachi、三菱電機、ルネサスについての公表物は、検索の上限に達して調べられなかった。

## Q5. 会社・団体ごとの結果の一覧

凡例：見つかった＝品質指標・基準・工程審査に関わる記述がある。見つからなかった＝検索で該当なし（調べていないものは「未調査」）。

### 車載
- Bosch：見つからなかった。「AI 生成コードの品質指標」の検索は一般論のみ。Bosch が生成 AI で年1億ユーロ超の節約と述べた報道があるが、品質指標の記述なし（二次情報）。
- Continental／AUMOVIO：一部見つかった。(1) AWS との共著論文（人の出荷済みコードとのルール違反数の比較。arXiv 2610.35982）、(2) ASPICE ウェビナー（2025年12月、403で未確認。要約では「AI は走査を支援するが保証の承認は人。AI の出力が証拠になる条件は客観性と追跡可能性」）。AI 生成物の ASPICE 品質指標を定義した公開文書は見つからなかった。
- ZF：見つからなかった。
- Valeo、Magna、Aptiv、Aisin、Hitachi Astemo、Panasonic Automotive、Honda、Nissan、Mercedes-Benz、Renault（Ampere）、Stellantis、Elektrobit、Vector、dSPACE、KPIT、Tata Elxsi、Luxoft：未調査（検索の上限）。
- Denso：見つからなかった（一般論のみ）。
- Toyota（Woven by Toyota）：見つかった。MISRA Copilot（違反の81.5%を自動解消、概念実証、人が採否を判断）。密度や工程判定の記述なし。https://woven.toyota/en/news/agentic-ai-for-a-zero-accident-future
- BMW：見つからなかった。生成 AI の品質検査（工場）の話のみで、ソフトウェア品質の指標は出なかった。
- Volkswagen（CARIAD）：見つからなかった。
- Volvo：一部見つかった。Volvo Group の研究者が参加した、LLM 生成コードの妥当性チェックの研究（SAFECOMP 2025）。指標は未確認。https://research.chalmers.se/en/publication/548123
- Geely（依頼リスト外）：見つかった。PACIS 2026 論文（欠陥密度に有意な低下なし、重大度は上昇）。https://aisel.aisnet.org/pacis2026/general_topic/general_topic/2/

### 規格と評価
- Automotive SPICE 4.0（MAN.6、SUP.1）：AI 生成物の指標を述べた一次情報は見つからなかった。VDA QMC のソフトウェア品質 KPI（2025年12月）は AI に言及せず。https://vda-qmc.de/wp-content/uploads/2026/01/Kapitel_11-2_Kennzahlen-zur-Softwarequalitaet.pdf
- VDA QMC：AI 生成コード向けの指針は見つからなかった。「AI in QM」イエローボリューム（2026年3月）は AI システムの品質管理で範囲外。ASPICE Guidelines 第3版は2026年7月公表予定（本文未確認）。https://vda-qmc.de/wp-content/uploads/2026/03/VDA-AI-in-QM_Yellow-Volume.pdf
- intacs SPICE4AI WG：見つかった（設立のみ）。2025年12月19日設立。評価者向けの指針を作る。PAM の拡張はしない。成果物は未確認。https://www.intacs.info/component/content/article/new-intacs-working-group-spice4ai?catid=2
- ISO 26262：AI 生成コードの指標についての原文は見つからなかった。ベンダー（Qt、IAR）の主張のみ。
- ISO/PAS 8800、ISO/SAE 21434、AUTOSAR：AI 生成コードの品質指標の記述は見つからなかった（ISO/PAS 8800 は AI システム自体の安全が対象で範囲外のため、深追いしていない）。
- MISRA：MISRA 公式の AI 指針は見つからなかった。Qt が「MISRA C:2025 は AI 生成コードにも同じ規則」と述べる（二次情報）。https://www.qt.io/quality-assurance/blog/build-safety-critical-software-with-misra-compliance

### 医療
- IEC 62304、FDA：見つからなかった（一次情報）。Innolitics（コンサル）の意見のみ。FDA の AI 生成コード向けの指針は見つからなかった。https://innolitics.com/articles/ai-generated-code-fda-clearance/
- Siemens Healthineers、Philips、GE HealthCare、Medtronic：未調査（検索の上限）。

### 航空・宇宙・防衛
- DO-178C：規制当局の文書は見つからなかった。WITTENSTEIN の意見（人のコードと同じ扱い）のみ。https://aerospaceglobalnews.com/opinion/ai-aerospace-software-do-178c-certification/
- EASA：AI 生成コード向けの指針は見つからなかった。AI Concept Paper（AI を組み込んだシステムの保証）は範囲外。
- FAA、Airbus、Boeing、Thales、Collins、NASA、ESA、JAXA：未調査（検索の上限）。

### 鉄道・産業・重電
- EN 50716、IEC 61508：見つからなかった。Qt が「EN 50716 などは作成方法を問わず追跡可能な証拠を要求する」と述べるのみ（ベンダー）。
- Siemens：見つからなかった（fortiss と Siemens の SDLC への影響の測定の枠組みの話のみ。未確認）。
- ABB、Schneider Electric、Honeywell、Hitachi、Mitsubishi Electric、Alstom：未調査（検索の上限）。

### 半導体・機器
- Ericsson：一部見つかった（GENESIS の計画のみ。結果なし）。
- Nokia：見つからなかった。
- Huawei：見つからなかった。
- Samsung：見つからなかった（欠陥密度の公表なし）。
- NXP、Infineon、Renesas、STMicroelectronics、Texas Instruments、Arm、Qualcomm、LG：未調査（検索の上限）。

## 実行した検索と、開けなかった URL

### 実行した検索（成功したもの。すべてWebSearch。英語のものは指定どおりの文言）
1. Automotive SPICE AI-generated code quality metrics measurement MAN.6
2. ASPICE AI coding assistant quality assurance SUP.1 evidence
3. intacs SPICE4AI working group guideline 2026
4. VDA QMC AI generated code guideline 2026
5. ISO 26262 AI-generated code metrics verification evidence 2026
6. MISRA AI generated code guidance 2026
7. Bosch AI-generated code quality gate metrics software development（文言を一部変更）
8. Bosch generative AI software engineering quality KPIs
9. Continental AUMOVIO AI software development ASPICE quality metrics
10. ZF generative AI embedded software quality metrics
11. Denso generative AI software development quality metrics
12. Woven by Toyota AI coding quality metrics safety
13. BMW generative AI software development quality KPI
14. CARIAD AI coding quality gate metrics
15. Siemens AI-generated code quality metrics industrial software
16. Ericsson generative AI software development quality metrics fault density
17. Nokia AI-assisted development fault density
18. Huawei AI code generation defect density quality
19. Samsung AI code generation defect density
20. DO-178C AI-generated code certification credit 2026
21. large Chinese automaker AI coding assistant logs defect density no significant reduction severity（追加）
22. EASA AI assisted software development guidance 2026
23. IEC 62304 AI-generated code verification FDA 2026
24. IEC 61508 AI-generated code tool qualification 2026
25. embedded software AI coding agents defect density baseline
26. fault density AI-generated code telecom
27. 車載ソフトウェア 生成AI 品質指標 工程
28. 組み込み 生成AI コード 品質 メトリクス 基準

合計28回。作業量の指定（30回以上）に届いていない。29回目以降は、検索の上限（1ターンあたりの回数）に達し、実行できなかった。実行できなかった検索：「A-SPICE 生成AI 品質保証 メトリクス」「機能安全 生成AI コード 検証 指標」、および追加で計画していた Qt Axivion の ASPICE、Hitachi・三菱電機・ルネサスなどの検索。追加調査が必要な場合は、上限を上げるか、続きの依頼で再開する必要がある。

### 開いて読んだ一次情報・原文（10件以上）
arXiv 2610.35982（PDF）、VDA QMC Kennzahlen（PDF）、VDA AI in QM（PDF、全文を検索）、VDA プロジェクトグループ状況（PDF）、Qt 白書（PDF）、intacs の SPICE4AI 設立記事、BTH GENESIS、PACIS 2026（抄録）、Woven by Toyota、NTT データ、MONOist（ベリサーブ）、Aerospace Global News、Innolitics、Qt（IAR）記事、Qt MISRA 記事、itemis、Microsoft Learn、arXiv 2601.10220（要約）。

### 開けなかった URL
- https://engineering-solutions.aumovio.com/wp-content/uploads/2025/12/AI_ASPICE_WEBINAR.pdf（WebFetch は403。curl は接続できず）
- https://engineering-solutions.aumovio.com/?p=9773（403）
- https://www.intacs.info/images/uploads/2026-05-Intacs_Regional_Event/Introduction%20to%20SPICE4AI%20WG.pdf（404）
- https://www.intacs.info/images/uploads/2026-05-Intacs_Regional_Event/Guidance%20Needed%20-%20AI%20Deployment%20Challenges.pdf（404）
- https://steady.page/software-insights/posts/47037961-ecfc-4855-9bc1-595fbb69a3db（403）
- https://liang-y-yu.github.io/files/Thesis.pdf（10 MB 超でエラー。BTH の博士論文、2026年。品質ゲートと指標の章があるとされるが未確認）

### 開いていないが、検索結果に出たもの（未確認）
Cursor の Nokia 事例、TechRadar（Samsung）、AIST の生成 AI 品質マネジメントガイドライン、Ericsson EASE 2025 の論文、fortiss と Siemens の枠組み、Qt の「deterministic automated quality assurance」日本語ブログ、EASA AI Concept Paper Issue 3（2026年6月3日、AI を組み込んだシステム向けで範囲外）。
