# 海外のソフトウェア計測・ベンチマーク機関と AI 駆動開発（欠陥密度・基準値・工程判定の扱い）

調査日：2026-12-14。検索は29回実行した（共有の検索上限に達し、残りの検索は実行できなかった。実行できなかった検索は末尾に一覧にした）。本文まで読んだ一次情報は ISBSG の PDF、SIG の PDF、Google の論文 PDF、COSMIC のページ、Sonar のページ、CMU（SEI）のニュース、NASA ハンドブックなど。「未確認」は、検索結果の要約だけで原文を確かめていないもの。

総括（先に結論）：計測の専門機関（ISBSG、COSMIC、IFPUG、Nesma）が「AI 支援開発のベンチマーク（欠陥密度、DRE）」や「ベースラインの作り直し」の公式助言を出した事例は、見つからなかった。見つかったのは、(1) ISBSG が「AI/ML を製品とするプロジェクト」を既存の機能規模の指標で測れないと述べた文書、(2) COSMIC が AI ソフトウェアの規模測定の手順を作業中と述べた記録、(3) SIG と Google の AI 生成コードの品質の実データ、(4) ベンダー（Sonar）による「自分たちのベースラインが基準」という助言、(5) 米国防総省の AI 生成コードの扱い（指標なし）。「従来の指標のままでよい」と明示した機関は見つからなかった。ただし NASA の旧資料は、モデルからの自動生成コードで SLOC が規模の尺度に合わないと述べており、規模の分母の問題として参考になる（AI ではない）。

## 1. ベンチマークデータで、AI を使ったプロジェクトの欠陥密度・DRE は使わないプロジェクトと比べてどうか（数値、標本数、定義）

### Takeaway
ISBSG と QSM から、AI 支援開発の欠陥密度・DRE の公表データは見つからなかった。実データは SIG（保守性、セキュリティ違反）、Google（C++ の静的解析の指摘、差し戻し率）、学術論文（自動車メーカーの欠陥密度）にあり、定義も母集団もそれぞれ異なる。DRE を AI 生成コードで測ったデータは見つからなかった。

### Cited Findings
- ISBSG の短報（2026年）は、ISBSG の品質指標を「Defects per function point（テスト中か稼働後1か月）」と定義している。同じ報告は2026年2月の短報で AI コーディングアシスタント（GitHub Copilot、Cursor、Claude Code）が生産性と納期に与える影響を調べたと述べるが、その2月の報告は入手できなかった。 — [ISBSG Short paper "Benchmarking Artificial Intelligence & Machine Learning Projects"（2026年。URL のパスは 2026/09）](https://www.isbsg.org/wp-content/uploads/2026/09/Short-Paper-2026-07-Benchmarking-AI-ML-Application-Projects.pdf)（原文を読んだ）
  - 原文：「Quality: Defects per function point (in test and/or 1st month of production)」
  - 原文：「Our February 2026 short report examined how AI coding assistants — tools such as GitHub Copilot, Cursor and Claude Code — affect the productivity and delivery speed of building ordinary software.」
  - この短報は AI/ML を製品とするプロジェクトが対象で、欠陥密度の数値は載っていない。「リポジトリで確かめた生産性のベンチマークは出さない。タグ付けできる形のデータがまだない」と明記している（原文：「this report does not claim to deliver a repository-verified productivity benchmark for AI/ML application projects. The data to do so does not yet exist in a taggable form.」）。
- SIG（Software Improvement Group）の State of Software 2026：3万超のシステム、4,000億行超のベンチマークを母集団とする。AI 生成コードは企業の本番コードの1.9%。保守性は ISO/IEC 25010 に基づく5つ星モデルで、人が書いたコードより AI 生成コードのほうが低く、システムの規模が大きいほど AI 生成コードで良い評価を得ることが少なくなる。セキュリティリスク違反は、16プロジェクトの実験で AI 生成コードが人の約2倍。 — [SIG State of Software 2026 (PDF)](https://www.softwareimprovementgroup.com/wp-content/uploads/State-of-Software-2026.pdf)（原文を読んだ。発行月は PDF から特定できず未確認。本文に2026年5月の参照があり、2026年後半の発行と推測）
  - 原文：「AI-generated code carries more maintainability issues than human-written code. We see this in Java」「AI-generated code can achieve a good maintainability score, but that becomes rarer as the lines of code, and the size of the system, increase.」
  - 比較の条件（原文の注）：2026年第1四半期に分析した Java システムの大規模データ。AI 生成コードは SIG の検出機能（3つの言語、精度95%超）で特定したため、検出できた分だけを反映し、実際の割合を過小評価している可能性がある。
  - セキュリティの実験（原文の注）：ArchiMate で書いた企業アーキテクチャの記述から生成した16プロジェクトと4つの LLM の比較。「The 16 projects used in this experiment are limited and may not represent diverse architectural patterns.」
  - 欠陥密度・DRE そのものは、SIG の State of Software 2026 には載っていない。
- Google の研究者（Tran ら）の論文：2025年4月〜2026年4月の350万件の変更、C++ 1,046万行を、書いた時点の由来情報（authoring-time provenance）で AI 生成と人の記述に分けて比較した。AI 生成の C++ は、静的解析の指摘の分類で「インターフェースと結合の負担」「コピーとメモリ確保のオーバーヘッド」が多く、レビューの手間が増え（ブロックするスレッド数が1.92倍、コメント数が1.39倍）、本番の計算資源が5〜8%増えた。ビルド失敗率は AI 生成が約1.3倍（中央値）。一方、差し戻し率（revert rate）は人の約0.9倍で低かった。 — [arXiv 2608.06640 "Characterizing the Quality Profile of AI-Generated C++ in Production"（2026-08-06）](https://arxiv.org/pdf/2608.06640)（PDF 本文を読んだ。企業の研究者の論文で、計測の専門機関の公式見解ではない）
  - 原文：「AI-generated changes comprised nearly 70% of submitted code with known authoring provenance by the close of our study window」
  - 原文：「the burden of AI-generated code is not found in acute breakages or reverts.」
  - 原文：「We interpret the empirical results as an initial baseline for code quality during the early stages of large-scale AI adoption.」
  - 指標は「分析した KLOC あたりの重み付き指摘件数」と AI/人の比。欠陥密度（テストでの欠陥検出）ではない。
- 学術論文（PACIS 2026）：中国の大手自動車メーカーの内部開発ログで、Copilot 型アシスタントの導入前後を差の差（difference-in-differences）で分析した。全体では欠陥密度の有意な低下は見られず、欠陥が発生したときの重大度は高い。関数単位では、Q&A・チャットの利用は欠陥密度と重大度が高く、コード補完の利用は欠陥密度が低く重大度が高い。標本数と欠陥密度の定義は、抄録のページに記載がなく未確認。 — [Zhang ら "The Promise and Peril of AI-Assisted Programming: Effects on Software Defects"（PACIS 2026）](https://aisel.aisnet.org/pacis2026/general_topic/general_topic/2/)（抄録のみ読んだ）
- DRE：AI 生成コードの DRE（出荷前に除去した欠陥の割合）を測ったデータは、検索結果に見つからなかった。Capers Jones の資料は、欠陥ポテンシャルと DRE を一般論として述べる古い記事のみで、AI の記述はない（未確認。公表日不明）。 — [CIO Review の記事（公表日不明）](https://www.cioreview.com/leadership-perspectives/high-efficiency-defect-removal-for-software-projects-nid-17637-cid-112.html)
- ベンダーの数値（検索結果の要約のみ。原文は未確認）：CodeRabbit は AI 生成のプルリクエストの指摘件数が人の約1.7倍（470件のオープンソースのプルリクエスト、2025年12月）。CodeScene は、コードの健全性が低い場合に AI の変更で欠陥リスクが30%以上高まると主張（2026年1月のプレスリリース）。いずれも欠陥密度・DRE の定義とは異なり、ベンダーの発表。

### Inferences
- 規模あたりの指標で AI 支援と非 AI を比べた公開データは、機関の外にある（SIG、Google、論文）。ISBSG のリポジトリで AI 支援プロジェクトを区別して欠陥密度を出した公表物は、今回の調査では見つからなかった（2026年2月の ISBSG 短報は未入手のため、そこに数値がある可能性は残る）。
- 欠陥密度（欠陥検出件数÷規模）は、AI 生成コードでは「指摘が多い・少ない」の方向が、指標の定義（静的解析の指摘、欠陥の検出、差し戻し）で逆になる。Google の論文では、静的解析の指摘とビルド失敗は多く、差し戻しは少ない。依頼者の部門のゾーン分析にそのまま当てはめるなら、どの欠陥を数えるかを先に決める必要がある（推測）。

### Gaps
- ISBSG の2026年2月の短報（AI コーディングアシスタントの生産性・納期）：検索で見つからず、isbsg.org/publications/ は 404。欠陥密度の記述があるかは不明。
- QSM の AI 関連のベンチマーク、ブログ、ウェビナー：該当する検索結果なし（検索語が MRI の QSM と混ざった）。QSM のサイトを直接開いて確かめていない（後述の検索の上限のため）。
- DRE を AI 生成コードで示した公開データ：なし。

## 2. 規模の測り方を LOC から機能規模などに変えるべきだと述べた機関はあるか。理由は何か

### Takeaway
IFPUG・Nesma・COSMIC は、AI 生成コードの規模を LOC でなく機能規模で測るべきだ、という助言を AI 支援開発について出した形跡は見つからなかった。各機関の公開物が扱うのは、AI/ML を製品とするソフトウェア（AI の機能そのもの）の規模測定の手順であり、AI がコードを生成する開発の規模ではない。ただし ISBSG の短報は、規模の単位に機能規模（IFPUG、Nesma、COSMIC）を使う前提で書かれている。

### Cited Findings
- ISBSG は、成果物の量を「ISO/IEC 標準の客観的で再現可能な監査できる方法（Nesma、IFPUG、COSMIC の機能規模）」で測るデータを集めていると述べる。 — [ISBSG Short paper 2026](https://www.isbsg.org/wp-content/uploads/2026/09/Short-Paper-2026-07-Benchmarking-AI-ML-Application-Projects.pdf)
  - 原文：「ISBSG collects industry data, where output is measured using ISO/IEC standardized and therefore objective, repeatable, auditable methods, such as Nesma, IFPUG and COSMIC function points.」
- 同じ短報は、COSMIC の AI ソフトウェアの規模測定のタスクフォースが「2024年にワークショップを実施し、2026年にもう1回予定」と述べ、COSMIC 自身の評価を引用する。IFPUG と Nesma は AI 向けの数え方の指針をまだ公表していない。ISBSG の質問票には AI/ML の区分がない。
  - 原文：「a considerable amount of new, highly specialized knowledge must be developed」
  - 原文：「Neither IFPUG nor Nesma has yet published equivalent counting guidance, and the ISBSG Development & Enhancement questionnaire itself has no explicit 'AI/ML' category in its Application Type taxonomy.」
  - 提言：ISBSG に「AI/ML embedded」フラグを足す。AI 機能は「ユーザーに何をするか（予測を返す、文書を分類する）」を数え、モデル自体を規模の測れないものとして扱わない。
  - この文書の対象は AI/ML 製品のプロジェクトで、AI が書くコードの規模ではない（原文：AI 支援開発のツールを扱った2026年2月の報告とは別と明記）。
- COSMIC：AI ソフトウェアの規模測定のタスクフォースを設けている。2026年4月13日にチャットボットの要求の規模測定の比較論文を紹介、2026年11月24日に「Sizing AI Software Requirements Case Study」を公開した（掲載日はサイトの検索結果で確認。本文は未読）。 — [COSMIC 検索結果ページ](https://cosmic-sizing.org/?s=AI+software+sizing+taskforce)、[Artificial Intelligence Software Sizing](https://cosmic-sizing.org/cosmic-projects/artificial-intelligence-software-sizing/)（本文は未読、検索結果の要約のみ）
  - これも AI ソフトウェア（機械学習の文脈）の規模測定で、AI 生成コードの規模の話ではない。
- COSMIC のサイトの記事（2025年10月29日）：Wingie Enuygun Group R&D の研究（UBMK 2025）。AI による「10倍の生産性」の主張を検証するために、COSMIC 機能規模と統計的サンプリングを組み合わせた手法を作った。予備的な結果は「一貫した評価と監視」に有望とだけ述べ、数値は記事にない。LOC には触れていない。 — [COSMIC "Measuring AI Impact on Software Engineering Productivity and Quality"](https://cosmic-sizing.org/2025/10/29/measuring-ai-impact-on-software-engineering-productivity-and-quality/)（原文を読んだ。2025年10月は直近半年より古い）
- NASA ソフトウェアエンジニアリングハンドブック（モデルからの自動生成コード。AI ではない）：自動生成コードの SLOC は元のモデルの規模に比例せず、Orion プロジェクトは「Model Size」の指標を使った。 — [NASA SWEHB 8.11 Auto-Generated Code](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695729/8.11+-+Auto-Generated+Code)（原文を読んだ。版は Ver D、更新日は不明）
  - 原文：「The SLOC count of the auto-code was not consistently proportional to the size of the Model.」
  - 原文：「automatically generated code often had higher CC than hand-coding.」
  - 生成された行数が元の入力の規模と合わないという点で、AI 生成コードの LOC の問題の類例になる。ただし NASA は AI の記述をしていない（ページに AI の記述なし）。
- LOC 以外の指標の議論（機関ではない）：Sonar は、新しいコードの指摘密度を「新規または変更した行数」で割る式のまま、LOC を分母にしている（下記 Q3）。Jellyfish、CodeRabbit などのベンダー・実務家の記事は、LOC や PR 数は出力の量で品質の指標ではないと述べる（検索結果の要約のみ。原文は未確認）。

### Inferences
- 計測の専門機関は、機能規模は「何を実現するか」を測るので AI の利用で変わらない、という立場をとりうる（IRS の IRM の記述や大学の講義の主張はあるが、機関の AI 向けの公式見解ではない。検索結果の要約のみ）。ただし、これを AI 支援開発について述べた機関の文書は見つからなかった。
- 依頼者の部門にとっては、「規模の分母（LOC、ページ数）が AI で膨らむ」問題を、機能規模で解決するという助言は、公式には存在しない。NASA のモデル生成コードの扱い（元のモデルの規模を分母にする）が、設計書やモデルから規模を決める考え方の先例になる（推測）。

### Gaps
- IFPUG、Nesma、MAIN、UKSMA の AI 生成コードに関する見解：検索で該当なし。IFPUG の公式サイトは未確認（検索の上限のため、IFPUG SNAP、Nesma、UKSMA、MAIN は個別の検索ができなかった）。
- COSMIC の taskforce のレポート本文と「Sizing AI Software Requirements Case Study」の本文：未読。
- 「LOC を機能規模に変えるべき」と述べた機関の文書：なし。

## 3. 過去のベースラインを AI を使う開発にそのまま使えるか、分けるべきか、作り直すべきかについての公式の助言はあるか

### Takeaway
標準化団体・計測機関の公式の助言（rebaseline、PPB の作り直し）は見つからなかった。CMMI Institute は AI 成熟度モデル（AIM）を2026年6月に公開したが、公開された文書に PPB や定量的管理の記述は見当たらなかった。ベンダー（Sonar）と実務家の記事は、「AI 導入前の期間を自組織のベースラインにし、AI 生成の変更を分けて測る。外部の基準値を持ち込まない」と助言している。

### Cited Findings
- CMMI Institute / ISACA：CMMI AI Maturity（AIM）は2026年5月19日に試行（pilot）の完了を発表し、2026年6月23〜24日の Capability Creates 2026 で正式公開の予定とされた。AIM は「AI の実装を評価、ベンチマーク、改善する」もので、AI の実践とガバナンスを「測れる、拡大できる成果」に結び付ける。PPB、定量的管理、高成熟度（レベル4・5）、欠陥の記述はプレスリリースにない。 — [ISACA プレスリリース（2026-05-19）](https://www.isaca.org/about-us/newsroom/press-releases/2026/cmmi-institute-completes-pilot-for-new-ai-maturity-aim-framework)（原文を読んだ）
  - 原文：「AIM enables organizations to assess, benchmark and improve how AI is implemented.」
- CMMI AIM のエグゼクティブサマリー（PDF）と、公開後のプレスリリース（businesswire 2026-07-15）：開けなかった（サマリーの URL は 404、businesswire は 403）。検索結果の要約では「31のプラクティスエリア全部に AI の内容が加わり、157の AI 固有の追加がある」「訓練と認証は既存の High Maturity の手法に合わせている」とあるが、原文で確かめていない（未確認）。
- Capability Creates 2026 のセッション「Beyond Compliance: High Maturity in the Agile & AI Era」（講演者は MILSOFT の Burak Baysak。検索結果の要約）：抄録の原文は取得できなかった（セッション一覧の URL が 404）。内容は未確認。 — [CMMI Institute のカンファレンスのページ（検索結果の要約のみ）](https://www.cmmiinstitute.com/conference/general-sessions)
- 注：依頼文の「Capability Counts 2026」は、実際には「Capability Creates 2026」（2026年6月23〜24日、ワシントン DC、初回）。 — [CMMI Institute のプレスリリース（2026年4月）](https://cmmiinstitute.com/news/press-releases/april-2026/cmmi-institute-announces-inaugural-capability-creates-2026-conference,-bringing-partners-and-industr)（検索結果の要約のみ）
- ISACA Journal（2025年5月1日、著者 Jayakumar Sundaram）：測定と分析（MA）と原因分析（CAR）を AI と組み合わせる一般論のみ。PPB と定量的管理の記述なし。 — [ISACA Journal "CMMI in the AI Age"](https://www.isaca.org/en/resources/isaca-journal/issues/2025/volume-3/cmmi-in-the-ai-age)（原文を読んだ。半年より古い）
- SEI（Carnegie Mellon）と Accenture：AI Adoption Maturity Model（2026年6月15日発表）。8つの観点（組織戦略、人材と文化、ワークフローの再設計、リスクとガバナンス、データ、エンジニアリング、運用、エコシステム）、5つの成熟度レベル。評価で組織の「基準（baseline）」の準備度を決めるが、これは AI 導入の準備度の話で、欠陥密度や品質指標ではない。ニュースに品質指標、欠陥の記述なし。 — [CMU ニュース（2026-06-15）](https://www.cmu.edu/news/stories/archives/2026/june/cmus-software-engineering-institute-and-accenture-release-new-framework-to-help-organizations)（原文を読んだ）
  - SEI の AI-Augmented Software Engineering のページ：技術的負債について「rushing to deploy such tools today may be creating a growing wave of future technical debt for industry」とあるが、計測、指標、ベースラインの記述はない。 — [SEI AI-Augmented Software Engineering](https://www.sei.cmu.edu/ai-augmented-software-engineering/)（原文を読んだ）
- Sonar（ベンダー。2026年11月23日）：「AI ツールの本格導入の前の90日などをベースライン期間に定め、導入後の同じ長さの期間と比べる」。「外部の標準的な健全値を持ち込まない。自分のベースラインが基準である」。AI の作成者は、AI ツールのテレメトリ、エージェントが作ったプルリクエストのラベル、commit のトレーラーなど明示的な信号で判別し、信号がなければ「不明」とする。「コードの書き方から作成者を推測しない」。同じ基準で全変更を判定すれば、比較できるデータと1つの方針が得られる。 — [Sonar "AI code quality metrics"](https://www.sonarsource.com/resources/library/ai-code-quality-metrics/)（原文を読んだ。ベンダー。実データなし）
  - 原文：「do not import universal "healthy" benchmarks. Your baseline is the benchmark.」
  - 原文：「Hold every change to one standard, and you get comparable data and a single, defensible policy.」
  - 指標の式：「New-code issue density = new issues ÷ new or changed lines × 1,000」（分母は変更した行数のまま）。
- Sonar（2026年9月29日）：AI 生成の変更の採用率、マージまでの時間、手戻り率、流出した欠陥などのスコアカードを提案。合否のしきい値は定めず、まず自分の AI 生成の変更でベースラインを作る。 — [Sonar "The acceptance gap"](https://www.sonarsource.com/blog/the-acceptance-gap/)（原文を読んだ。マージの判定が主題のため、依頼者の採用基準では周辺。引用の数値はベンダーが他社調査を引いたもので未検証）
- 検索結果の要約のみ（原文未確認）：Augment Code のガイドは、AI 支援と非 AI の KLOC を分けて欠陥密度を出し、AI と人の欠陥密度の比が1.2倍未満なら良好、2倍超なら品質低下と提案（ベンダーの提案で標準ではない）。Datadog の AI Impact は、AI 支援の commit にタグを付けて指標を比べる。
- NASA-STD-8739.8 と NASA ハンドブックの AI の扱い（検索結果の要約のみ。原文未確認）：生成 AI の複雑さはサイクロマチック複雑度のような従来の指標でなく、モデル固有の工学的・数学的・運用上の特性で評価される、とある。ソフトウェア保証の指標は表から各プロジェクトが選ぶ。

### Inferences
- 「ベースラインを AI の有無で分ける、または AI 導入後に新しいベースラインを作る」という助言は、Sonar などのベンダーと実務家に限られる。標準化団体・計測機関の公式な助言ではない。
- ゾーン分析の基準値（過去の実績）を AI 生成の成果物にそのまま使うことの是非を、公式に述べた機関は見つからなかった。公式の根拠はないが、ベンダーの助言は「自組織の AI 導入前後で別のベースラインを作る」で一致している（推測）。

### Gaps
- QSM、Galorath、PRICE、Cast、IDC、Forrester、Namcook の公式見解：検索で見つからない、または検索できていない。
- CMMI V3.0 の PPB / PPM の AI 時代の扱い：公式の文書で確かめられなかった。
- CMMI AIM のモデル本体（PDF、内容）：開けなかった。
- Capability Creates 2026 の発表資料：取得できなかった。

## 4. 「これまでの指標のままでよい」という立場はあるか／フェーズゲート・出荷判定・受入基準の扱い

### Takeaway
「従来の指標のままでよい」と明示した計測機関の文書は見つからなかった。近い立場は、(a) 米国防総省の指示（AI 生成コードを「検証されていない入力」とし、手書きと同じレビューとセキュリティ試験にかける）、(b) NASA の自動生成コードの要求（手書きと同じ基準で検証する。AI の記述はない）、(c) Sonar の「全変更に1つの基準」。いずれも定量的な基準値（欠陥密度のしきい値）は示していない。

### Cited Findings
- 米国防総省（DoD）の指示 DoDI 8430.01「Accelerated Mission Software」：2026年8月31日に署名、9月8日に発効（報道による。DoD CIO の Kirsten Davies）。AI 生成コードは「unverified input」で、開発者の責任は変わらない。手書きのコードと同じ種類のレビューとセキュリティ試験にかける。セキュリティまたは安全に関わる機能の AI 生成の変更は人が確認・承認する。使ったモデル、バージョン、重要なデータセットを記録する（SBOM に類するソフトウェアの証拠のパッケージ）。「performance benchmarks are continuously monitored」とあるが、定量的な指標の記述はない。 — [DefenseScoop（2026-09-14、Jon Harper）](https://defensescoop.com/2026/09/14/pentagon-sets-procedures-for-ai-assisted-software-development/)（報道の本文を読んだ。指示そのものの PDF（esd.whs.mil）は 403 で開けなかった）
  - 原文：「the same types of review and security testing processes as manually written code」
- NASA（モデルからの自動生成コード。AI ではない）：自動生成コードにも手書きと同じコードレベルの要求を適用し、同じ水準で試験する。ハンドブック 8.11 はモデル生成コードに関する旧来の資料で、AI の記述はない。NASA IV&V の所見として「Auto-generated code contained far fewer errors than hand-generated code.」。 — [NASA SWEHB 8.11](https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695729/8.11+-+Auto-Generated+Code)（原文を読んだ）
- Sonar：上記 Q3。全変更に1つの基準をかける。しきい値は示さない。 — [Sonar](https://www.sonarsource.com/resources/library/ai-code-quality-metrics/)
- World Quality Report（Capgemini、Sogeti、OpenText）：最新は第17版「2025-26」。2026-27 版は検索で見つからなかった（2026年秋に出ているという依頼文の前提は確認できなかった）。要約によれば、品質工学の指標を事業成果に結び付けているのは約25%で、多くは欠陥件数とカバレッジなどの活動の指標を追う。推奨する指標は、リリースの予測可能性、欠陥の封じ込め（defect containment）、採用など。 — [OpenText World Quality Report のページ](https://www.opentext.com/resources/world-quality-report)（ページで版を確認。数値は Sogeti と OpenText の要約ページ経由で未確認）
- Gartner（検索結果の要約のみ。本文は有料で未確認。個別の URL は 403）：2026年7月の資料は、エンジニアリングのリーダーは既存の指標に AI の有効性と継続的な成果の測定を加えるべきと述べる。2026年11月の資料は、AI コーディングエージェントに自分の成果物を評価させず、独立した検証と妥当性確認を行うべきと述べる。 — [Gartner 8091465](https://www.gartner.com/en/documents/8091465)、[Gartner 8615933](https://www.gartner.com/en/documents/8615933)
- DORA：2025年の報告は「AI は納品のスループットを高めるが不安定性も高める」と述べる。2026年の報告の原文は見つからなかった（報道と個人ブログのみで未確認）。DORA の指標（変更失敗率など）は、欠陥密度ではなく納品の指標で、依頼者の主題とは別。 — [TechTarget の報道（検索結果の要約）](https://www.techtarget.com/searchsoftwarequality/news/366631712/Google-DORA-Software-delivery-caught-up-to-AI-coding-tools)
- ISO/IEC：ISO/IEC 25058（AI システムの品質評価。AI 製品が対象で依頼者の採用基準の外）が作業項目として進行中。ISO/IEC 15939 を AI 支援開発に結び付けた文書は見つからなかった。 — [ISO/IEC AWI 25058](https://www.iso.org/ru/standard/91881.html)（検索結果の要約のみ）
- 米国 NIST、英国 NCSC・MOD、FDA：検索が上限に達して実行できなかった。

### Inferences
- フェーズゲート、出荷判定の合否のしきい値（欠陥密度など）を AI 生成コード向けに定めた公的な文書は、今回の調査では見つからなかった。公式の立場は、基準値を変えることではなく、AI 生成物を人の成果物と同じ検証にかけ、独立した検証と記録（出所の追跡）を求めることに寄っている（DoD、Gartner）。これは「従来の基準のまま、検証を厳しくする」立場に近い（推測。明示的に「指標を変えない」と述べたわけではない）。

### Gaps
- 「従来の指標のままでよい」と明示した文書：見つからない。
- DoD の指示そのもの（セクション「Security Validation of AI-Generated Code」の本文）：開けなかった。
- NIST、NCSC、MOD、FDA、Forrester、IDC：未調査。

## 5. 機関ごとの結果一覧と検索記録

### 機関ごとの結果（見つかった／見つからなかった）

| 機関 | 結果 | 要約 | URL |
| --- | --- | --- | --- |
| ISBSG | 見つかった（欠陥密度は見つからない） | 2026年の短報。AI/ML 製品のプロジェクトを機能規模で測る標準・リポジトリがまだ整っていない。品質指標は「機能規模あたりの欠陥」。2月の AI コーディングアシスタントの短報は未入手 | https://www.isbsg.org/wp-content/uploads/2026/09/Short-Paper-2026-07-Benchmarking-AI-ML-Application-Projects.pdf |
| QSM | 見つからなかった | 検索語が MRI の QSM と混ざり、SLIM 関連の公表物なし。サイト未確認 | （なし） |
| IFPUG | 見つからなかった | ISBSG の短報が「AI 向けの数え方の指針は未公表」と記述（IFPUG 自身の文書は未確認） | 上の ISBSG の URL |
| Nesma | 見つからなかった | 同上 | 上の ISBSG の URL |
| COSMIC | 見つかった | AI ソフトウェアの規模測定のタスクフォース。2026年11月24日に事例を公開。AI 生成コードの規模の助言はなし | https://cosmic-sizing.org/cosmic-projects/artificial-intelligence-software-sizing/ |
| MAIN、UKSMA | 検索せず（上限） | 未調査 | （なし） |
| CMMI Institute / ISACA | 一部（PPB の記述は見つからない） | CMMI AIM を2026年5月に試行完了、6月に公開。PPB・定量的管理の AI 時代の扱いは原文で確かめられず | https://www.isaca.org/about-us/newsroom/press-releases/2026/cmmi-institute-completes-pilot-for-new-ai-maturity-aim-framework |
| SEI | 見つかった（品質指標は見つからない） | SEI と Accenture の AI 導入の成熟度モデル（2026年6月）。技術的負債の警告。欠陥・ベースラインの助言なし | https://www.cmu.edu/news/stories/archives/2026/june/cmus-software-engineering-institute-and-accenture-release-new-framework-to-help-organizations |
| Capers Jones / Namcook | 見つからなかった | 2026年の AI に関する記述なし。古い DRE の一般論のみ | https://www.cioreview.com/leadership-perspectives/high-efficiency-defect-removal-for-software-projects-nid-17637-cid-112.html |
| Galorath、PRICE | 見つからなかった | Galorath の記事は2021年（更新2023年）で AI の記述なし | https://galorath.com/blog/software-sizing-methods/ |
| Cast Software | 見つからなかった | 検索結果に出ず | （なし） |
| SIG | 見つかった | State of Software 2026。AI 生成コードは保守性が低く、セキュリティ違反が約2倍（16プロジェクトの実験）。欠陥密度・DRE はなし | https://www.softwareimprovementgroup.com/wp-content/uploads/State-of-Software-2026.pdf |
| Gartner | 一部（要約のみ） | 既存指標に AI の有効性を加える。独立した検証を求める（有料で未確認） | https://www.gartner.com/en/documents/8091465 |
| Forrester、IDC | 検索せず（上限） | 未調査 | （なし） |
| Capgemini / Sogeti（World Quality Report） | 見つからなかった（2026-27 版） | 最新は2025-26。品質指標を事業成果に結び付けているのは約25%という要約 | https://www.opentext.com/resources/world-quality-report |
| DORA | 一部 | 2025年の報告のみ確認（AI で不安定性が増加）。2026年の報告は原文未確認 | https://www.techtarget.com/searchsoftwarequality/news/366631712/Google-DORA-Software-delivery-caught-up-to-AI-coding-tools |
| NASA | 一部 | 自動生成コードの要求と SLOC の問題はあるが AI の記述なし。AI の扱いは要約のみ未確認 | https://swehb.nasa.gov/spaces/SWEHBVD/pages/102695729/8.11+-+Auto-Generated+Code |
| 米国防総省（DoD） | 見つかった | DoDI 8430.01。AI 生成コードを検証されていない入力とし、手書きと同じ検証。定量指標なし | https://defensescoop.com/2026/09/14/pentagon-sets-procedures-for-ai-assisted-software-development/ |
| NIST、NCSC、MOD、FDA | 検索せず（上限） | 未調査 | （なし） |
| IEEE、ISO/IEC | 見つからなかった | ISO/IEC 25058（AI システム）のみ。15939・33000・5338 と AI 支援開発の結び付けは見つからない | https://www.iso.org/ru/standard/91881.html |
| （機関外）Google の研究者 | 見つかった | AI 生成 C++ の本番での品質。差し戻し率は人より低く、レビューの手間と計算資源が増える | https://arxiv.org/pdf/2608.06640 |
| （機関外）Sonar | 見つかった | ベースラインは自組織の導入前の期間。外部の基準値を持ち込まない | https://www.sonarsource.com/resources/library/ai-code-quality-metrics/ |

### 実行した検索（29回。すべて英語）と結果

1. ISBSG AI-assisted development defect density 2026：ISBSG の文書なし。PACIS 2026 の論文、SIG、Info-Tech が出た
2. ISBSG generative AI projects benchmark：ISBSG の短報（AI/ML プロジェクトのベンチマーク）が出た
3. QSM AI-assisted development defects benchmark 2026：QSM なし。CodeRabbit、SIG、GitClear が出た
4. QSM SLIM generative AI quality：QSM は MRI の用語と混ざり、該当なし
5. function points AI-generated code sizing 2026：ISBSG 短報、COSMIC、CISQ、Galorath の記事が出た
6. IFPUG generative AI software size lines of code inflation：IFPUG の AI 向け文書なし
7. COSMIC function points AI code generation measurement：COSMIC の AI 測定の論文群
8. CMMI high maturity AI-assisted development process performance baseline：CMMI AIM、ISACA の記事。PPB の記述なし
9. ISBSG short report February 2026 AI coding assistants productivity delivery speed：ISBSG の2月の短報は出ず（Thoughtworks の記事のみ）
10. isbsg.org short paper 2026 AI coding assistants Copilot Cursor Claude Code project delivery rate：同じ ISBSG 短報のみ
11. CMMI V3.0 AI generated code quality measurement：CMMI と AI コードの指標を結ぶ文書なし
12. process performance baseline generative AI rebaseline：rebaseline の公式な手順なし
13. defect removal efficiency AI-generated code 2026：DRE のデータなし。欠陥率のベンダー調査のみ
14. defect density baseline AI-assisted development recalibrate：ベンダーのガイドのみ
15. separate baselines AI-assisted delivery defect density：ベンダーのガイド、Datadog
16. phase gate exit criteria AI-generated code quality metrics：ベンダーの品質ゲートの記事（依頼者の採用基準の外）
17. release readiness criteria AI generated code defect density threshold：しきい値の標準なし
18. software quality metrics obsolete AI coding agents defect density lines of code：LOC は無効、密度は補助的という実務家の記事
19. SEI AI-augmented software engineering measurement 2026：SEI と Accenture のモデル、SEI のページ
20. World Quality Report 2026-27 quality metrics generative AI：2026-27 版は出ず。2025-26 版のみ
21. NASA software assurance AI-generated code metrics：NASA の自動生成コードの要求、AI の扱いの要約
22. DoD AI-generated code software assurance acceptance criteria 2026：DoDI 8430.01
23. ISO/IEC 15939 AI assisted development measurement：15939 の AI 支援開発の文書なし。ISO/IEC 25058 のみ
24. SIG benchmark AI generated code maintainability 2026：SIG State of Software 2026
25. CAST AI generated code quality benchmark 2026：CAST の文書は出ず
26. Capers Jones defect potential defect removal efficiency AI coding Namcook 2026：Jones の2026年の文書なし
27. DORA 2026 report AI software delivery instability quality：2025年の報告のみ
28. Gartner AI-generated code defects metrics recommendation software engineering leaders 2026：Gartner の抄録
29. Capability Counts 2026 CMMI conference AI high maturity：実際の名称は Capability Creates 2026

### 実行できなかった検索（検索回数の上限に達したため）
- QSM Quantitative Software Management blog AI productivity defects SLIM-Metrics
- IFPUG SNAP function points artificial intelligence position paper 2026
- NESMA UKSMA MAIN metrics association AI-assisted software measurement 2026
- CISQ automated function points AI-generated code size technical debt 2026
- Forrester IDC AI-generated code quality defect metrics baseline 2026
- NIST AI-generated code software assurance metrics SSDF 2026
- NCSC AI-generated code vibe coding guidance assurance 2026
- FDA AI-generated software code medical device verification validation 2026 guidance
- 依頼の「必ず実行する検索」のうち、これらに加えて "SEI technical report"、ISO/IEC 33000・5338 の個別の検索も未実行。必要なら、検索の上限を上げて追加の調査を依頼してほしい。

### 開けなかった URL
- https://cmmiinstitute.com/getattachment/464c8c6e-0d96-4339-876e-34a88b75a764/CMMI-AIM-Executive-Summary-2026.pdf：404（"Whoops, that page doesn't exist."）
- https://www.cmmiinstitute.com/conference/general-sessions：404
- https://www.businesswire.com/news/home/20260715812389/en/：403
- https://www.gartner.com/en/documents/8091465：403（抄録は検索結果の要約のみ）
- https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/843001p.pdf：403
- https://www.isbsg.org/publications/：404
- https://arxiv.org/pdf/2512.20334v2：サイズ超過（10MB 超）で読めず

### 原文で確かめた一次情報（本文まで読んだもの）
ISBSG 短報 PDF、SIG State of Software 2026 PDF、Google の論文 PDF（arXiv 2608.06640）、COSMIC の記事とタスクフォース一覧、ISACA のプレスリリースと Journal の記事、CMU のニュース、SEI のページ、NASA SWEHB 8.11、PACIS 2026 の抄録、Sonar の2つのページ、DefenseScoop（DoDI の報道）。

### Inferences（全体）
- 依頼者の部門が叩き台に使えるのは、公式の助言ではなく、(1) 規模の分母が AI で変わる問題（NASA のモデル生成コードの SLOC、COSMIC の機能規模の動き）、(2) 自組織の導入前の期間をベースラインにするという実務の助言（Sonar）、(3) 指標の定義で AI と人の差の向きが変わる実データ（Google）、(4) 従来と同じ検証にかけ、出所を記録する公的機関の姿勢（DoD、NASA）。
- 「AI 時代に欠陥密度・基準値をどう扱うか」を直接述べた公式の文書がないこと自体が、今回の調査の結論の1つ。

### Gaps（全体）
- ISBSG の2026年2月の短報、IFPUG・Nesma・QSM・MAIN・UKSMA・NIST・NCSC・FDA の公表物、CMMI AIM の本体と Capability Creates 2026 の発表、DoDI 8430.01 の本文、SIG の発行月。
