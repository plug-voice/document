# IT サービス企業・CMMI 高成熟度組織における、生成 AI 利用時の定量的品質管理

調査日: 2026-12-13。調査量は約15回の検索・取得。結論として、レンズ（基準値の設定 → 測定 → 基準値との評価 → 工程移行・納品受入の判定 → 基準値の更新）に完全に当てはまる事例は見つからなかった。確認できたのは部分的な記述のみ。原文を読んだものと検索スニペットだけのものを区別して書く。

凡例: 【原文】= ページ・PDF を取得して読んだ。【スニペット】= 検索結果の要約のみ（引用は未確認）。【広告】= ベンダー・企業のマーケティング文書。

## 1. IT サービス企業（TCS、Infosys、Wipro、HCLTech、Cognizant、Accenture ほか）は、生成 AI 成果物の品質を定量的にどう測り、保証すると公表しているか

### Takeaway
対象の大手企業（TCS、Infosys、Wipro、HCLTech、Cognizant）から、AI 生成コードの欠陥密度を基準値と比べた数値や、AI 利用時の工程移行基準・納品受入基準の変更を公表した一次情報は、今回の調査では見つからなかった。唯一、基準値を分けるべきだと明記した記述は、Persistent Systems（IT サービス企業、挙げられた企業の外）のブログ（2026-11-12）にある。ただしこれは助言であり、自社の運用の公表ではない。

### Cited Findings

#### 事例候補 A: Persistent Systems のブログ（基準値を分ける明確な記述あり。自社運用の公表ではなく助言）【原文】
- 題名: "AI Is Writing More Code Than Ever. Are We Measuring What Matters?"、著者: Najmul Hussain（Principal Solutions Consultant, Persistent Systems）、公表日: 2026-11-12 — [Persistent Systems blog](https://www.persistent.com/blogs/ai-is-writing-more-code-than-ever-are-we-measuring-what-matters/)
- 基準値の記述（原文引用、WebFetch による抽出。ページ全文の目視ではなく、抽出結果）: 「establish separate baselines for AI-assisted and agentic delivery」 — 同上
- 品質の測り方（引用）: 「Is quality improving?」「How many defects escape into production?」。スループットと組み合わせて「code churn, code turnover and escaped defects」を測ると推奨 — 同上
- 検証の観点（引用）: 「A pull request contributes value only when it survives verification.」「How much AI-generated code survives without substantial rework?」「How much review effort is required before deployment?」 — 同上
- 欠陥密度への言及はなく、具体的な基準値の数値も、納品受入基準の定義もない — 同上
- 区分: 助言（マーケティング寄りのブログ）。Persistent 自身の受入基準の変更を述べたものではない。
- 注意: 引用は取得ツールの抽出結果。報告書に使う前に、原文ページで文言を目視確認すること。

#### 事例候補 B: Cognizant のホワイトペーパー（CMMI 運用に生成 AI を使う話。AI 成果物の品質管理ではない）【原文】
- 題名: "Elevating excellence: Integrating generative AI into CMMI for improved efficiency, quality and performance"、Cognizant、著作権表示 2024（公表月は PDF 内に記載なし。PDF メタデータの最終更新は 2024-06-24。半年以上前の情報） — [Cognizant PDF](https://cognizant.com/en_us/services/documents/elevating-excellence-integrating-generative-ai-into-cmmi.pdf)
- 内容は、CMMI V3.0 の各プラクティス領域の作業（要件、ピアレビュー、測定・分析など）を、生成 AI アシスタント（16種）で支援する話。AI が作った成果物の品質を基準値と比べる話ではない。
- 引用: 「Track performance using statistical techniques, ensuring the correct responses are deployed to maintain the required performance levels」「Determine measures and performance objectives based on client expectations and analyze performance against those goals」（Managing Performance and Measurement の節） — 同上
- 引用: 「Since December 2000, Cognizant has secured CMMI Maturity Level 5」「reassessed against CMMI Version 2.0 at Maturity Level 5 in December 2022」 — 同上
- 本文に「process performance baseline」「defect density」「AI 生成物用の基準値」の語は出てこない（PDF 全文を pdftotext で検索して確認。baseline は比喩的な用法と「cost baselines」のみ）。
- 区分: 【広告】。範囲外（AI を使った CMMI 運用の効率化）なので、事例としては使えない。「CMMI 高成熟度企業が AI 活用を CMMI の運用側に向けている」という背景としてのみ使える。

#### 事例候補 C: Infosys の記述（品質管理の記述は見つからず）
- Infosys の Neelmani Verma（Industry Principal）が Testμ Conf 2026 で、一回限りの承認から継続的な検証への転換を提案。仕様から検証用のアサーションを作る、リスク階層で検査の範囲を決める、という枠組みで、欠陥指標の数値はない — 検索結果の要約のみ【スニペット】（元ページは未取得）。範囲外（テスト生成・検証手法）に寄る内容でもある。
- Infosys と Cognition（Devin）の提携発表（2026-01）に「engineering quality and efficiency」の改善という表現があるが、欠陥の数値はない【スニペット】。[Infosys press release](https://www.infosys.com/newsroom/press-releases/2026/collaboration-accelerate-ai-value-journey.html)（本文は未取得）。【広告】。
- Infosys Topaz の資料が「20–40% higher productivity」と述べるが、何を基準にした値かの記載はない【スニペット】。【広告】。[Infosys Topaz insights](https://www.infosys.com/services/data-ai-topaz/insights/rewiring-enterprise-agentic-era.pdf)（本文は未取得）。
- Infosys のアナリスト説明会の文字起こし "AI services playbook"（2026）は取得を試みたが HTTP 403 で読めなかった。品質に関する発言の有無は不明。[URL](https://www.infosys.com/investors/news-events/analyst-meet/2026/india/transcripts/ai-services-playbook.pdf)

#### 事例候補 D: 決算説明会（TCS、HCLTech、Wipro、Infosys）
- 検索結果の範囲では、AI による生産性、価格の下落圧力、成果報酬型モデルへの移行の話が中心で、品質指標や欠陥の話は見つからなかった【スニペット】。[The Register 2026-04-28](https://www.theregister.com/2026/04/28/tcs_infosys_wipro_hcl_fy26/)、[Business Today 2026-07-23](https://www.businesstoday.in/technology/artificial-intelligence/story/ai-deals-grow-but-indias-it-services-revenue-model-faces-a-reset-544547-2026-07-23)、[TCS Q1 FY27 transcript (2026-07-09)](https://www.tcs.com/content/dam/tcs/investor-relations/financial-statements/2026-27/q1/Management%20Commentary/Transcript%20of%20the%20Q1%202026-27%20Earnings%20Conference%20Call%20held%20on%20Jul%209,%202026.pdf)（いずれも本文は未取得）
- 決算説明会の文字起こし全文での「defect」「quality」の検索は未実施。

#### 事例候補 E: Deloitte（IT サービス企業の周辺。2024年のため古い）【原文】
- 題名: "How can organizations engineer quality software in the age of generative AI?"、Deloitte Center for Integrated Research、著者: Faruk Muratovic ほか、公表日: 2024-10-28 — [Deloitte](https://www.deloitte.com/us/en/insights/industry/technology/how-can-organizations-develop-quality-software-in-age-of-gen-ai.html)
- 引用: 「This includes tracking both the acceptance and rejection rates of code submissions.」 — 同上
- 欠陥率、基準値、品質ゲートの定義は記載なし（取得結果の抽出による）。人によるコードレビューが標準になると述べる。2年超前の情報で、今も成り立つかは未確認。範囲外（人のレビューの要否）に寄る。

### Inferences
- 大手 IT サービス企業は、AI 生成物の品質の数値や基準値の変更を、公開文書ではほとんど出していない（見つからなかったことは、存在しないことを意味しない。社内文書や顧客向け資料にある可能性がある）。
- 基準値を AI 支援の納品と分ける、という考え方は、Persistent のブログに助言の形で現れた。ゾーン分析の読者には「AI 利用時の基準値を別に持つ」という論点の裏付けになるが、実運用の事例ではない。
- Cognizant の文書は、CMMI の高成熟度企業が AI をまず CMMI の運用効率化に使っていることを示す。AI 成果物の統計的管理の話は、この文書にはない。

### Gaps
- TCS、Wipro、HCLTech、Accenture、Capgemini、Tech Mahindra、LTIMindtree、IBM Consulting、EPAM、Globant の、品質指標・基準値・納品受入の公表は見つからなかった（今回は個別の検索をしていない企業が多い。Infosys、Cognizant 以外は網羅できていない）。
- Infosys 説明会の文字起こしが読めず、決算説明会の本文検索も未実施。
- ICSE SEIP、ESEM、ISSRE（2025–2026）の IT サービス企業共著論文は未検索。

## 2. CMMI Institute / ISACA、SEI の AI 関連ガイダンス

### Takeaway
CMMI Institute（ISACA）は2026年7月に「CMMI AI Maturity（AIM）モデル」を公開した。AI 向けの文脈を既存のプラクティス領域に加えるモデルで、公開されている概要には、プロセス性能基準値（PPB）やプロセス性能モデル（PPM）への影響の記述はなかった。SEI は AI 拡張ソフトウェア工学の研究ページを持つが、品質測定を扱う記事は検索で見つからなかった。

### Cited Findings
- 公表日: 2026-07-15。「new CMMI AI Maturity (CMMI AIM) model」。成果の一つに「Ability to measure progress over time」、目標に「measurable enterprise performance outcomes with AI adoption」。開発ドメインは「The design, development and use of high-quality AI solutions aligned with customer needs and expectations.」。ページに「baseline」の語はなく、「a new benchmark view through the lens of CMMI AIM」とある — [ISACA プレスリリース](https://www.isaca.org/about-us/newsroom/press-releases/2026/cmmi-institute-launches-new-ai-maturity-aim-model)【原文（取得ツールの抽出）】
- AIM は8つのドメイン（Data、Development、People、Safety、Security、Services、Suppliers、Virtual）と31のプラクティス領域にまたがる、とされる。プラクティスの約半数に AI 固有の追加がある、とする情報源もある。クロスウォークは ISO 42001、23053、23894、31000 に対応づけられる【スニペット】 — [ISACA ブログ 2026](https://www.isaca.org/resources/news-and-trends/isaca-now-blog/2026/cmmi-aim-provides-path-for-responsible-ai-integration)（本文は未取得）
- 重要な点: AIM の対象は「AI ソリューションを開発・導入する組織の成熟度」であり、「AI で生成したソフトウェア成果物の品質管理」を直接扱うものとは読み取れなかった。この解釈は推測を含む。
- AIM 概要の PDF（CMMI-AIM-Executive-Summary-2026.pdf）は URL が 404 で読めなかった。内容は未確認。
- IBM が CMMI Institute の AI コンテンツ開発に参加（2025）【スニペット】 — [ISACA 2025](https://www.isaca.org/about-us/newsroom/press-releases/2025/ibm-joins-cmmi-institutes-ai-content-development-initiative)
- SEI: AI-Augmented Software Engineering のトピックページ。LLM の調達・開発での利用の記事はあるが、品質測定の記事は見つからなかった【スニペット】 — [SEI](https://sei.cmu.edu/blog/topics/ai-augmented-software-engineering/)
- CMMI 風の成熟度モデルとして、"The AI Codebase Maturity Model"（Andy Anderson、arXiv 2604.09388、2026-04-10 提出、04-27 改訂）。6段階。単一プロジェクトの自己報告で、公式の CMMI 成果物ではない。カバレッジ 91% などの数値があるが、基準値と比べた判定の話ではない — [arXiv](https://arxiv.org/abs/2604.09388)【原文（要旨）】

### Inferences
- CMMI の公式な AI 関連の動きは「AI の採用・ガバナンスの成熟度」で、AI 成果物の PPB・PPM をどう扱うかの指針は、公開情報の範囲では見つからなかった。

### Gaps
- CMMI v3.0 の定量的管理のプラクティス（Managing Performance and Measurement など）への AI 向け追加の中身。AIM の本体は有料の可能性が高い。
- SEI の2025–2026年の報告書・論文（検索で特定できず）。

## 3. World Quality Report 2025-26（Capgemini / Sogeti / OpenText）

### Takeaway
第17版（2025-26）は、AI 活用の採用・拡大の状況と、品質指標をビジネス成果に結びつける必要性を述べる。生成 AI で作ったコードの基準値や品質ゲートの変更に関する記述は、確認できた範囲では見つからなかった。

### Cited Findings
- Sogeti の記事（著者: Sathish Natarajan、2025-12-22）: 「Quality must speak the language of business value.」「Automation coverage remains low at 33%」「Quality as continuous feedback, not sequential gates.」「Gen AI now contributes to 25% of new script generation.」。基準値の定義はなし — [Sogeti](https://www.sogeti.com/featured-articles/the-future-of-quality-engineering-trust-velocity-and-ai-readiness/)【原文（取得ツールの抽出）】
- 同報告書について、品質指標をビジネス成果に結びつけている組織は25%、AI を企業全体に拡大できた組織は15%、という要約がある。欠陥密度や自動化カバレッジのような技術指標から、収益保護・リスク低減・市場投入までの時間のような成果指標へ移るべき、との趣旨 — [OpenText WQR 17版 PDF](https://www.opentext.com/en/media/report/world-quality-report-17th-edition-2025-26-en.pdf)（PDF は容量超過で取得失敗。数値は検索結果の要約【スニペット】で、Sogeti の記事と CIO の広告ページ由来。原文での確認が必要）
- 報告書の内容の大半は、品質エンジニアリングに AI を使う話（テスト設計、スクリプト生成）で、本調査の範囲外（テスト生成）。

### Inferences
- WQR は、AI 生成物の欠陥密度を基準値と比べる話より、品質指標自体をビジネス成果へ寄せる方向を述べている。ゾーン分析の読者への示唆は限定的。
- WQR 2026-27 は、12月13日時点で見つからなかった。

### Gaps
- PDF 本文の確認（取得失敗）。基準値・品質ゲートに関する直接の記述の有無は未確認。

## 4. ISO/IEC・IEEE の動き

### Takeaway
AI 生成コードの品質測定を扱う ISO/IEC・IEEE の改訂は、今回の調査では見つからなかった。

### Cited Findings
- ISO/IEC 25010:2023 は9つの品質特性（Usability が Interaction capability に、Portability が Flexibility に変更）。AI 生成コードに固有の測定規定は含まれない。Sonar の解説は二次情報【スニペット】 — [Sonar](https://www.sonarsource.com/resources/library/iso-iec-25010-explained/)
- ISO/IEC DIS 25059（第2版）は AI システムの品質モデルで、策定中【スニペット】 — [ISO 88234](https://www.iso.org/standard/88234.html)（ページの内容の詳細は未確認。番号と対応が正しいかは原文で要確認）
- ISO/IEC 25023/25040、5338、IEEE 730 は未検索。

### Gaps
- 上記の標準の AI 関連改訂。本調査では確認できず。

## 5. 反証（品質指標・ゲートは変えない、という主張）

### Takeaway
「AI 成果物でも指標とゲートは変えない」と明言した一次情報は、見つからなかった。近い立場の記述は、人によるコードレビューを標準とするという Deloitte（2024）のみ。

### Cited Findings
- Deloitte（2024-10-28）: 「Human-in-the-loop code review is expected to be the standard for gen AI automated coding tools.」（今後2〜3年を想定）— [Deloitte](https://www.deloitte.com/us/en/insights/industry/technology/how-can-organizations-develop-quality-software-in-age-of-gen-ai.html)【原文（抽出）】。基準値に触れていないので、「変えない」の証拠ではなく、範囲外（人のレビュー）の話でもある。
- 検索で得た AI 生成コードの品質の統計（出典は大半が二次情報で、本調査の範囲では未確認）: AI 生成コードの静的解析アラートは1 KLOC あたり10.04件で、人が書いたコードの13.56件より少ない（arXiv 2603.27130、実リポジトリの大規模測定）。一方、CodeRabbit は AI の PR に約1.7倍の問題があると報告【スニペット】 — [arXiv](https://arxiv.org/pdf/2603.27130)、[DevOps.com](https://devops.com/analysis-surfaces-rising-wave-of-software-defects-traced-to-ai-coding-tools/)。静的解析のアラート数は範囲外の手法に近く、AI 生成物の欠陥密度が人の基準値と違うかを見る材料としてのみ使える。KLOC あたりの密度という尺度は、ゾーン分析の読者になじむ。

### Gaps
- 大手 IT サービス企業が「変えていない」と述べた資料は見つからなかった。

## 全体のまとめ（書き手向け）
- レンズに合う一次情報の事例は、今回は0件。部分的に使えるのは Persistent（基準値を分ける助言、2026-11-12）のみ。
- 資料に使うなら、「IT サービス企業の事例は公開情報が乏しい」と書くか、この領域は使わないのが妥当。確実に言えるのは、Persistent の1文と、CMMI AIM（2026-07）が AI 成果物の PPB・PPM を扱うとは確認できなかったこと。
- 追加調査の候補: TCS・Wipro・HCLTech・Accenture の個別検索、各社決算説明会の文字起こし全文、CMMI AIM 本体、ICSE SEIP 2026 の産業界論文。
