# 組み込み・車載・規制産業における AI 生成コードの品質判定（再調査）

調査日: 2026-12-13。検証方法: 原文を WebFetch / pdftotext で取得できたものは「原文確認」、検索要約のみのものは「二次・未確認」と明記する。
全体の結論: 車載・医療・航空の各社で「規模あたりの指標を基準値と比べて工程移行を判定する」方式を AI 向けに変えた、または変えないと明言した一次情報は見つからなかった。AUMOVIO の論文が、違反数（規則違反件数）を品質の指標にすることへの具体的な反証を含む唯一の一次情報。

## 1. AUMOVIO（旧 Continental の車載事業）

### Takeaway
AUMOVIO と AWS の論文は、AI 生成コードの品質を「関数あたりの規則違反数」で測ったところ、AI のコードが本番の人手コードより少ない違反数になったが、開発者はその数値を信頼につなげなかった、と報告している。著者自身が「違反数は、安全なコードの指標としては最適化できてしまう（満たさなくても点が上がる）」と述べている。コミットの条件は、レビュー、要求へのトレース、コーディング標準の確認の3つで、AI 生成コードも同じと読める。

### Cited Findings
- 論文は REALM 2026（Budapest、2026年10月、pp. 557–570）。著者は AWS 6名と AUMOVIO 2名（Amir Mahdi Namazi、Martin Kraus）。原文確認（PDF を pdftotext で全文取得） — [Generation and Verification（ACL Anthology）](https://aclanthology.org/2026.realm-1.38/)、[PDF](https://aclanthology.org/2026.realm-1.38.pdf)
- 問題（なぜ従来の判定が AI 生成物に合わないか）。コミット前の条件を次のように述べる: "every change is reviewed, traced to a requirement, and checked against coding standards before it can be committed."（Introduction）。また "The practical question is therefore not only whether the model can write compliant code, but how the agent should collaborate with the developer so that compliance can be verified, audited, and trusted." — 同上
- 測った指標: 822 の保持データ（C 574、C++ 248）の本番関数に対し、独自のルールセット（コーディング規則 C 57・C++ 107、アーキテクチャ規則 C 37・C++ 30、重大度は info/warning/error/critical の4段階）で「関数あたりの平均パターン違反数」を採点。人手の本番コード（アシスタント導入前）を基準（ベースライン）にして比べた。"we score code against the rule sets of Section 3.3, comparing generated functions to a human baseline of production code written before the assistant was introduced on 822 held-out functions (574 C, ..." — 同上（Section 4）
- 結果（Table 1、関数あたり平均違反数、C のコーディング／アーキテクチャ）: 人手の本番コード 2.45 / 2.20、Qwen3 32B プロンプト調整 1.22 / 0.54、Sonnet 4 1.80 / 1.84、Nova Pro 1.63 / 1.48。C++ は逆で、人手コード 0.84（コーディング）が最良。 — 同上（Table 1, 5.1–5.2）
- 違反数への反証（本調査の核心）。"Read naively, LLM-generated C code adheres to automotive rules better than code written by the AUMOVIO's own engineers and shipped in production vehicles. However, inspecting the outputs hints why this reading does not hold: generated functions apply defensive constructs, ... and our checkers reward these surface patterns." — 同上（5.2）
- "The checker counts an absent local check as a violation whether or not the property holds non-locally, so it penalizes code that reasons beyond the function boundary and rewards code that re-checks everything. Such redundancy is not free in embedded settings, where extra branches cost code space and complicate timing analysis." — 同上
- "The problem is that a pattern-matching proxy for a standard can be optimized without being satisfied: a model raises its score by emitting recognized constructs rather than by producing safer code. Such checkers are therefore limited but are still useful as a fast pre-commit filter and as generation context." — 同上
- 表の注記: "Counts reflect conformance to patterns our custom checkers can match, not MISRA/AUTOSAR compliance or functional correctness." 本番利用には "established automotive linters" が必要と述べる。類似度指標は採用しなかった: "closeness to a reference implementation is a weak proxy for the standards adherence developers must certify." — 同上（Table 1 caption, Section 4）
- 開発者の信頼: パイロット（2週間、9名、自己申告）で、標準適合を「いつも／ほとんど」と答えたのは6名、うち「いつも」は1名、「時々」2名、「ない」1名。"Developers do not internalize the favorable automated numbers as trust." 小規模のため「大きな差だけを情報として読む」と断っている。 — 同上（5.3）
- verify ツールを開発者が任意に呼び出す設計の理由: "Safety-critical review practice resolves this through independence, where a different party controls the check. Exposing verify as a peer tool the developer invokes on demand preserves that independence."（生成したエージェント自身に確認させない） — 同上（3.3）。verify は最も使われたツール（選択10件中4件）で、既存の人手コードにも使われた。
- 結論: "Together, these results suggest that coding assistants for safety-critical domains should be judged on more than generation quality. What mattered to our developers was checking code themselves, getting answers fast enough to stay in a review loop, and knowing where the automated verdict held." — 同上（6 Conclusion）
- 限界の明記: 機能の正しさは報告していない（"We also report no functional correctness"）。 — 同上（Limitations）
- AWS ブログ（2026-01-15、著者は論文と同じ AWS・AUMOVIO のメンバー）。V 字の工程に沿って開発し、過去の工数データから効率化の余地が大きい工程を選んだ。PoC は「定義した成功基準と指標」で評価した、と書くが、本文に具体的な閾値・工程移行の基準は書かれていない（取得できた範囲）。"By maximizing code reuse and thus minimizing the required changes, the assistant significantly reduces the efforts of the other V-model steps." 学習データの前処理で「関数がカスタムのルールセットに適合するか」を検証した。 — [AUMOVIO Boosts Software Development with an Agentic Coding Assistant Powered by Amazon Bedrock](https://aws.amazon.com/blogs/industries/aumovio-boosts-software-development-with-an-agentic-coding-assistant-powered-by-amazon-bedrock)（本文は curl で取得し確認。後半の結果の節までは読み切っていない）
- 別記事（検索要約のみ・二次）: AUMOVIO と AWS の「problem finder」（マルチエージェント、過去の問題報告のパターンから検出テンプレートを作る）。コンパイラや静的解析は信号マッピングの意味的な意図を判断しない、という趣旨。公表日未確認 — [AUMOVIO improves quality of automotive software at scale using multi-agent AI](https://aws.amazon.com/blogs/industries/aumovio-improves-quality-of-automotive-software-at-scale-using-multi-agent-ai-on-amazon-bedrock/)
- AUMOVIO の ASPICE ウェビナー（2025年12月、検索要約のみ）: VDA のガイドラインは評価証拠が客観的・安定・検証可能であることを求め、AI が生成した要求や設計は曖昧さのリスクがある、とされる。PDF は取得できていない — [AI_ASPICE_WEBINAR.pdf](https://engineering-solutions.aumovio.com/wp-content/uploads/2025/12/AI_ASPICE_WEBINAR.pdf)

### Inferences
- 「規模あたりの違反件数や指摘件数を基準値と比べる」判定は、AI のコードでは数値が人手コードより良く見えても品質を表さない、という実例になる（本資料の主張を裏付ける）。ただし対象は「自社が作ったパターン検査」で、MISRA 準拠そのものや本物の静的解析の違反数ではない。「違反数が品質指標として破綻した」と一般化はできない。
- AUMOVIO は工程移行の閾値を示していない。判定の単位は「変更（commit）ごとのレビュー・トレース・標準確認」で、人の確認が前提。
- 論文の結論は「生成の品質だけでなく、検証の独立性と開発者の信頼で判断する」であり、規模あたりの指標に代わる新しい数値基準は提案していない。

### Gaps
- AWS ブログ後半（結果、成功基準の具体値）の読み込みが不十分。problem finder 記事の本文は未取得。
- AUMOVIO の ASPICE ウェビナー PDF の本文は未取得。
- AUMOVIO が実際の工程移行（V 字の各工程の完了）で AI 生成物の基準値を変えたかどうかの記述は見つからなかった。

## 2. Bosch、デンソー、トヨタ（Woven）、ZF、Mercedes-Benz、BMW、CARIAD、Siemens

### Takeaway
Woven by Toyota 以外は、AI 生成コードの品質指標・リリース基準を述べた一次情報が見つからなかった。Woven の事例は MISRA 違反を AI が修正する PoC で、人がプルリクエストで受け入れを判断する。

### Cited Findings
- Woven by Toyota（2025-11-19、公式サイト）: MISRA Copilot は MISRA 違反の修正案を生成する。"MISRA Copilot never alters code automatically; instead, it generates annotated proposals as GitHub pull requests." "Acceptance or rejection of these proposals depends on the expertise and discernment of seasoned engineers." 数値は社内 ADAS 開発コードでの PoC 評価で "81.5% of violations resolved automatically"、"97.1% syntactically correct code generation"。まだ導入の可否を評価中。Evaluator が "checks compliance, provides rationales, and assigns confidence scores" — [Agentic AI for a zero accident future](https://woven.toyota/en/news/agentic-ai-for-a-zero-accident-future)。注意: 違反の「解消率」を測る指標で、AI が書いたコードの品質判定ではない。公表は2025-11（約13か月前）で、その後の更新は未確認。
- GM（SD Times 掲載、2026-08-14、GM の Arun Adiththan・Daniel Struck）: "AI accelerates the path to a candidate; engineers decide what clears the bar."、"Logical issues in generated code still required human review."。数値は、小さな範囲のリファクタリングで循環的複雑度が約30%低下。検証・改善・承認は人が担う。具体的なリリースゲートの記述はない。GM は課題の対象外（質問の対象は Bosch ほか）だが、車載 OEM の一次情報として記録 — [How AI is helping GM build better vehicle software, faster](https://sdtimes.com/augmented-software-development/how-ai-is-helping-gm-build-better-vehicle-software-faster/)
- 組み込みの AI エージェント活用の調査研究（Sun・Staron、Chalmers／Gothenburg 大、arXiv:2601.10220、2026-01-15）。4社の上級専門家10名へのインタビュー。ASPICE、品質指標、リリース基準の議論は含まない。引用: "traditional certification frameworks are built for deterministic systems."、"We cannot guarantee the same output each time, which complicates reproducibility."、"How to validate and verify the system with the generated code?"（答えは示されていない問い） — [Agentic Pipelines in Embedded Software Engineering](https://arxiv.org/html/2601.10220v1)
- Bosch、デンソー、ZF、Mercedes-Benz、BMW、CARIAD、Siemens: 2回の検索（社名と「品質ゲート」「リリース基準」「コード生成」の組み合わせ）では、AI 生成コードの品質指標を述べた一次情報は出なかった（BMW が AWS ブログで多数のエージェントのガバナンスを述べた記事があるが、コード品質指標ではなく、本調査では未読。URL: https://aws.amazon.com/blogs/machine-learning/how-the-bmw-group-governs-hundreds-of-agents-across-thousands-of-developers/）。

### Inferences
- 一次情報が出ない理由は、公開していないか、検索の範囲が狭いか、のどちらか。判別できない。「各社が基準を変えた」とは書けない。

### Gaps
- Bosch、デンソー、ZF、Mercedes、BMW、CARIAD、Siemens の公式発表・講演（Embedded World 2026、SAE WCX、ICSE SEIP、ESEC/FSE の論文は個別に検索していない）。
- BMW の AWS 記事の本文（ガバナンスの内容が品質ゲートに関わるか）。
- SAE の GM 論文（2026-01-01 系、組み込み C の品質改善）の本文。

## 3. 規格団体・業界団体

### Takeaway
ASPICE、ISO 26262、ISO/PAS 8800 で、AI 生成コード向けの新しい指標・基準を定めた一次情報は見つからなかった。iNTACS は AI が関わる作業成果物をアセッサーがどう扱うかの指針を作成中（新しい PAM/PRM は作らない）。

### Cited Findings
- iNTACS が SPICE4AI ワーキンググループを設置（2025-12-19）。"The main goal is to create guidelines for assessors who encounter AI content during their assessments." "The aim is to create guidelines for practical use, not additional PAM/PRM or extensions." 原文確認 — [new intacs working group spice4ai](https://www.intacs.info/component/content/article/new-intacs-working-group-spice4ai?catid=2)
- iNTACS の2026年5月の地域イベント資料（検索要約のみ。PDF は取得時に 404 で未確認）: AI の利用がプロセスのガバナンスより速く広がっており、人の承認が形骸化しうる、という趣旨 — [Guidance Needed - AI Deployment Challenges](https://www.intacs.info/images/uploads/2026-05-Intacs_Regional_Event/Guidance%20Needed%20-%20AI%20Deployment%20Challenges.pdf)、[Introduction to SPICE4AI WG](https://www.intacs.info/images/uploads/2026-05-Intacs_Regional_Event/Introduction%20to%20SPICE4AI%20WG.pdf)
- VDA QMC の Yellow Volume「AI in QM」（2026-03、草案）は品質マネジメントでの AI 利用の推奨で、車両機能の AI は対象外とされる（検索要約。本文は未確認）。Automotive SPICE PAM 4.1 Preview（2026-04）は公開されているが、生成 AI の扱いは未確認。 — [VDA AI in QM](https://vda-qmc.de/wp-content/uploads/2026/03/VDA-AI-in-QM_Yellow-Volume.pdf)、[PAM 4.1 Preview](https://vda-qmc.de/wp-content/uploads/2026/04/Automotive-SPICE-PAM-4.1_Preview.pdf)
- ASPICE 4.0 の ML 工程（MLE.1〜MLE.4）は ML モデル開発の工程で、AI でコードを生成する開発の工程ではない（二次） — [UL Pocket Guide](https://www.ul.com/sites/default/files/2024-10/Automotive_Spice_Pocket_Guide.pdf)
- ISO/PAS 8800:2024（2024-12）は、安全関連システムに使う AI の安全保証が対象。コード生成ツールの指針は示さない（ISO ページ要約） — [ISO/PAS 8800](https://www.iso.org/standard/83303.html)
- MISRA: Qt/Axivion（2026-10-16、ベンダー）は "MISRA C:2025 explicitly establishes that AI-generated code must comply with the exact same rules as handwritten code." と書く（MISRA 原文は未確認。前回調査で記録、今回は再取得していない） — [Qt blog](https://www.qt.io/quality-assurance/blog/build-safety-critical-software-with-misra-compliance)
- SAE 2026-01-0067（Roben Automotive、WCX 2026-04）は ASPICE のプロセス負担を問題とし "Against popular belief, the application of generative AI ... will not solve the problem." — [SAE](https://saemobilus.sae.org/papers/cure-overgrown-process-garden-engineers-given-aspice-2026-01-0067)（前回調査から。今回は再確認していない）

### Inferences
- 規格側は新しい数値基準を置かず、アセッサー向けの指針と従来の証拠要求の枠で扱っている。ただし本文を読めたのは iNTACS の告知のみ。

### Gaps
- ISO 26262 第3版（改訂）の AI ツールの扱い、SAE・VDA の AI 生成コード向け文書、IEC 62304 第2版の公式な状況は未確認。

## 4. 医療機器・航空

### Takeaway
規制当局が AI 生成コードの品質指標・リリース基準を定めた一次情報は見つからなかった。確認できた当局文書は、AI でなくソフトウェア全般への「リスクに基づく保証」。

### Cited Findings
- FDA のコンピュータソフトウェア保証（CSA）ガイダンスの最終版は2026-02-03付（検索要約）。製造・品質システム用ソフトが対象で、検証の労力はリスクに見合うものとする。医療機器本体のコードや AI 生成コードを対象としたものではない — [FDA CSA（HHS 掲載）](https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/FDA/guidance-computer-software-assurance-production-quality-system.pdf)
- コンサルの見解（二次）: Innolitics は、IEC 62304 は工程を定めるもので、AI が書いたコードも準拠したプロセスで包めば受け入れられうるとする。BIOT は、AI コード支援ツールを QMS のツールとして扱いリスクに応じて適格性確認し、AI 生成コードは設計入力・出力を置き換えず他のコードと同様にレビュー・検証する、とする — [Innolitics](https://innolitics.com/articles/ai-generated-code-fda-clearance/)、[BIOT](https://www.biot-med.com/resources/vibe-coding-in-medical-devices-faster-build-same-burden-of-proof)
- 航空（二次・ベンダー）: Parasoft（2025-08-19）が NASA の「LLM による保証議論の作成・評価」の文書の懸念を紹介。コード生成ではない — [Parasoft](https://parasoft.com/blog/addressing-nasa-concerns-llm-safety-critical-development/)
- Qt/Axivion（2026-06-22、ベンダー）: "AI tools attack the part of the development curve that was never the constraint." 制約は検証・トレーサビリティ・サインオフ、とする（前回調査から） — [Qt](https://www.qt.io/software-insights/ai-writes-the-code.-who-guarantees-the-quality)

### Inferences
- 医療・航空では、AI 生成コードを人手コードと同じ検証・トレーサビリティの対象にする立場がコンサル・ベンダーの記述として確認できる。規制当局の原文での裏付けはない。

### Gaps
- FDA、EASA、NASA、IEC/RTCA（DO-178C、DO-330）の公式文書での AI 生成コードの扱い。IEC 62304 第2版の発行状況。

## 5. 主張への裏付けと反証

### Takeaway
裏付け（指標が AI に合わない）は AUMOVIO の違反数の議論のみが一次情報。反証（同じ指標・ゲートを適用）は、規制産業の公式な一次情報では確認できず、ベンダー・コンサルの記述にとどまる。

### Cited Findings
- 裏付け: 上記 AUMOVIO 論文 5.2。違反数が AI のコードで良く見えても、チェッカーが表面的な構文を評価するだけで、安全性を表さない。
- 裏付け（間接）: Sun・Staron（2026-01）の専門家は、再現性と認証が AI では難しいと述べる。指標や基準値の話ではない。
- 裏付け（間接）: GM（2026-08）は、AI が候補への道を速くし、基準を満たすかは人が決めるとする。基準そのものを変えたとは述べていない。
- 反証: Woven・GM・AUMOVIO のいずれも、AI のコードを別の指標で判定するとは述べず、人のレビュー・受け入れ（プルリクエスト、コミット前の確認）を維持している。
- 反証（ベンダー、二次）: Qt/Axivion の MISRA ブログ（"provenance ceases to be a separate category" の趣旨。前回調査）— [Qt blog](https://www.qt.io/quality-assurance/blog/build-safety-critical-software-with-misra-compliance)

### Inferences
- 章に使うなら AUMOVIO が中心。「規模あたりの数値を基準値と比べる」判定が AI に合わないことの一次情報は、AUMOVIO の違反数の議論が最も具体的。ただしこれは「違反数が品質を表さない」の話で、「基準値との比較全般が成り立たない」の話ではない。
- 他社は、人の確認を維持し、基準を変えたとは述べていない。この点は反証として別に書く必要がある。

### Gaps
- 「同じ指標・同じゲートを適用している」と明言した組織の一次情報は、規制当局・OEM・サプライヤーの範囲では見つからなかった。
- 直近3か月（2026-09〜12）の一次情報は、AUMOVIO 論文（2026-10）のみ。ほかは GM（2026-08-14）以前で、半年以内。Woven（2025-11）は半年より古く、その後の更新は未確認。

## 6. 追加: 後工程への引き継ぎ（ゾーン分析の目的）から見た整理

依頼者の補足: ゾーン分析の目的は、前工程の成果物が問題なく後工程に引き継げることを、後工程の担当者に定量的に示すこと。この観点で上の事例を見直し、追加検索（2回）を行った。

### Takeaway
後工程・統合チーム・リリースの受け手に対して、AI が作った成果物が引き継げることを「定量的に」示した組織の一次情報は、見つからなかった。AUMOVIO の論文は、受け手（レビューする開発者）が数値を信頼しなかったという形で、「数値で示しても受け手に伝わらない」ことを示す一次情報になる。AUMOVIO の ASPICE ウェビナーは、受け手（アセッサー）に示す証拠として、追跡性と再生成できる記録を挙げる（検索要約のみ）。

### Cited Findings
- 受け手に数値を示しても信頼されなかった例（原文確認）: AUMOVIO のパイロットで、自動の数値（違反数）が人手コード以上でも、"Developers do not internalize the favorable automated numbers as trust." 受け手が重視したのは「自分でコードを確認できること」「自動判定がどこまで当てになるかを知ること」。 — [Generation and Verification](https://aclanthology.org/2026.realm-1.38.pdf)（5.3, 6）
- 受け手が受け入れる前の条件（原文確認）: 後工程に渡る前に "reviewed, traced to a requirement, and checked against coding standards" を満たす。数値の閾値ではなく、3つの確認が済んでいることが引き継ぎの条件。 — 同上（Introduction）
- 受け手への証拠の形（検索要約のみ・二次）: AUMOVIO のウェビナー（2025年12月）は、AI の入力に基づいて何を決めたかを記録で示せること、AI のシステム・設定・入力を成果物の定義に含め、出力を再生成できるようにすること、AI の出力を正式な証拠とみなせるかは客観性と追跡性の基準を満たすかによる、としているとされる。PDF 本文は未取得 — [AI_ASPICE_WEBINAR.pdf](https://engineering-solutions.aumovio.com/wp-content/uploads/2025/12/AI_ASPICE_WEBINAR.pdf)
- 研究（デンソー系の著者かどうかは未確認）: Cheng ほか、arXiv:2602.19614（2026-02-23）。要求の差分から SysML v2 のアーキテクチャ更新、再試験までを生成し、"validate updates via compilation and static analysis"、仕様の変数とアーキテクチャのポート・状態の対応から試験を生成して追跡性を保つ。抄録に数値の結果はない。引き継ぎの判定基準の記述もない — [arXiv abs](https://arxiv.org/abs/2602.19614)
- 研究（検索要約のみ。全文未確認）: MBSE と生成 AI の統合の論文が、レビューのゲートと来歴の記録（プロンプト、モデルのバージョン、受け入れた人）を成果物に付ける統治層を提案し、生成コードが安全重視の構造基準を満たす率は52.4%、コンパイル成功は91.2%、と報告するとされる。数値は未確認 — [ResearchGate](https://www.researchgate.net/publication/415195276_Integrating_Generative_Artificial_Intelligence_With_Model-Based_Systems_Engineering_for_Automotive_Safety-Critical_Software)
- Intellias（ベンダーブログ、二次）: 人のレビュー、通常のビルド・試験、静的解析、プロジェクトごとの受け入れ基準が、生成コードが使えるかを決める。ASPICE はプロセス能力を評価するもので、個々のコードを認証するものではない — [Intellias](https://intellias.com/ai-in-automotive-software-development/)
- 受け手が人である例（原文確認）: Woven は修正案をプルリクエストにして、経験のあるエンジニアが受け入れを判断する。GM は "AI accelerates the path to a candidate; engineers decide what clears the bar." — [Woven](https://woven.toyota/en/news/agentic-ai-for-a-zero-accident-future)、[SD Times](https://sdtimes.com/augmented-software-development/how-ai-is-helping-gm-build-better-vehicle-software-faster/)

### Inferences
- 引き継ぎの観点では、AUMOVIO が最も使える。「受け手に示す数値」の候補（違反数）が、受け手に信頼されず、しかも品質を表さなかった、という一連の事実が一次情報で言える。
- 受け手に示す証拠が「規模あたりの量」から「追跡性・来歴・再生成可能性・独立した確認」に移る可能性が、AUMOVIO のウェビナーと研究から読み取れる。ただしウェビナーは二次、研究は提案で、組織が実際に基準を移したという事実ではない。
- 引き継ぎの数値基準（閾値）を示した組織は見つからなかった。

### Gaps
- 後工程の担当者・統合チーム・リリース判定者に AI 成果物の品質を定量的に示している組織の事例（指標、提示する証拠、基準値）。
- AUMOVIO ウェビナー PDF の本文、MBSE 論文の全文、VDA ASPICE ガイドライン（PAM 4.1 版）の AI 成果物の記述。
