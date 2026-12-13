# 自動車・組み込み企業の AI 活用事例と品質判定、VDA「AI in QM」の中身

調査日: 2026-12-13。読む人は日本の組み込み開発者（ウォーターフォール、ゾーン分析で工程移行を判定）。
原文を読めたものは本文に原語で引用した。読めなかったものは【検索要約のみ】と書いた。
前回ノート（06_regulated_embedded_cases.md）と重複する点は省いた。前回「未確認」だった VDA Yellow Volume と ASPICE 4.1 Preview は、今回 PDF 本文を取得して確認した。
公表日が 2026-06-13 より古い出典には【6か月超】と付けた。

## 全体の結論（書き手向け）

- 「規格に沿った V 字の開発で、AI でコード生成・テスト生成を取り入れ、品質の証拠をどう示しているか」を具体的な仕組みで書いた一次情報は、AUMOVIO（AWS ブログ＋ REALM 2026 論文）が最も具体的。ほかは公式発表が短く、品質判定の仕組みまで書いていない。
- 「レビュー密度・試験密度などの量の指標から、証拠に基づく判定へ移った」と述べた企業の一次情報は、今回も見つからなかった。ゾーン分析、レビュー密度に当たる語を含む出典は、取得した範囲にゼロ（VDA Yellow Volume 本文、ASPICE 4.1 Preview 本文とも）。依頼者の主張 (e)(f) は裏付けも反証もできていない。
- 確認できた共通点は、AI の出力を「人が承認する」「決定的なツール（MISRA・AUTOSAR 規則チェッカー、コンパイラ）で検査する」「要件とのトレーサビリティを保つ」の3点。量の指標を捨てたという話ではなく、従来の検証を AI 生成物にも適用する形。

---

## Q1. 自動車メーカー・サプライヤーは AI によるコード生成・テスト生成・要件分析を開発プロセスにどう組み込み、品質の証拠をどう示しているか

### Takeaway
最も具体的な事例は AUMOVIO。V 字の「実装」と「単体試験」を AI で自動化し、MISRA・AUTOSAR・社内規則への適合を決定的な静的解析（正規表現ベース）で数値化している。そのほかの企業（Mercedes-Benz、Woven by Toyota、GM、Volvo Cars、Astemo）は、AI の使用範囲と効果の数値は公表しているが、品質の判定の仕組みは「人が最終判断する」程度の記述にとどまる。

### Cited Findings

#### AUMOVIO（旧 Continental の車載部品事業）
- 公表: AWS for Industries ブログ「AUMOVIO Boosts Software Development with an Agentic Coding Assistant Powered by Amazon Bedrock」、2026年1月15日【6か月超。後継の Kiro 移行の記述はあるが、今も成り立つかを確かめる新しい一次情報は見つからなかった】。執筆者に AUMOVIO の Amir Mahdi Namazi らと AWS の担当者が混在する（AWS 側のブログで、顧客事例の宣伝を兼ねる）。全文を curl で取得して確認した — [AWS ブログ（英語）](https://aws.amazon.com/blogs/industries/aumovio-boosts-software-development-with-an-agentic-coding-assistant-powered-by-amazon-bedrock/)
- AI を使う範囲（V 字の工程）: 「AUMOVIO develops code following the V-Model development process. Thanks to the immense historical data showing the efforts spent in each step, AUMOVIO was able to point to the steps with highest potential of efficiency gain.」その結果、コーディングアシスタントが生成するのは「Automotive-oriented method bodies from system designs (1st release of the coding assistant)」と「Unit tests out of system designs (2nd release of the coding assistant)」 — 同上
- 問題（従来のやり方で何が問題か）: 「development teams must adhere to domain-specific software development standards such as AUTOSAR, MISRA-C/C++ guidelines, supplemented by their own in-house rulesets」。汎用モデルは「even if the generated code was good, it was not making use of existing libraries and thus causing duplicates or slight variations of existing implementations」。RAG（ベクトル検索）は「semantic search could not retrieve the relevant code for the given task in a single query」だったため、エージェント型（段階的に検索）に切り替えた — 同上
- 何を変えたか: 自社の C/C++ リポジトリ約7千関数を、関数、Doxygen コメント、DOORS から取り出した要件テキスト、PlantUML の振る舞い図、関連ヘッダーの組にして学習データにし、Qwen3-32B を LoRA で微調整した。データ作成の段階で「Functions are validated against custom rule sets with automotive safety and architecture patterns」。要件 ID から要件テキストへのひも付けを学習データに組み込んでいる — 同上
- 品質の測り方（証拠）: 「Code adherence with custom Automotive Coding rule sets, verified by custom-built static analyzers based on REGEX (measured in average number of errors per function)」と、同じく Architecture rule sets への適合（関数あたり平均違反数）、および生成の遅延（秒／関数）の3指標。人が書いたコードも比較対象（「the human code benchmark」）に入れている。例: Qwen3 32B (PE) の C は Architecture 違反 1.22／関数、Coding 違反 0.54／関数。Qwen3 32B – V2 (FT) の C++ は Architecture 違反 0.02、Coding 違反 1.25 — 同上
- 人の関与: 生成コードは IDE に反映する際に「asks the user for confirmation」 — 同上
- 効果の数値・声明: 数値で示された効果は逸話のみ。「Fix a bug in a few minutes which took 5 full days of a senior developer's time」「Refactor a very large file ... reducing the size by 50%」。AUMOVIO 担当者の声明「delivering significantly faster development cycles and increased code quality」には数値がない。開発期間の短縮率や欠陥数の変化は書かれていない — 同上
- 今後: 「AUMOVIO is gradually migrating its projects to Kiro as it supports spec-driven development, which covers multiple steps of V-model lifecycle」 — 同上
- ISO 26262 や ASPICE の工程判定、ツール適格性確認には、このブログは言及していない（本文を検索したが該当語なし）。
- 同じチームの論文: 「Generation and Verification: Human-Agent Collaboration for Safety-Critical Automotive Software Engineering」（Zinovyeva ら、REALM 2026、2026年10月、pp.557–570）。要点（ACL Anthology のページを取得。原文の全文は未読）: 「every change is reviewed, traced to a requirement, and checked against industry standards such as MISRA and AUTOSAR」が commit の前提。ツールは generate、edit、verify の3つを MCP で公開し、「Developers can run verify on any code on demand rather than relying on the agent to check its own output」。AUMOVIO の本番コードで作ったデータセット（関数と、満たすべき要件・UML の組）。2週間のパイロット（稼働中の本番プロジェクト）で、verify が最も使われたツールで、開発者は生成コード以外の自分のコードにも使った。「75% of developers preferred the faster prompt-engineered configuration over the fine-tuned one」。ISO 26262 への言及はない — [ACL Anthology](https://aclanthology.org/2026.realm-1.38/)

#### Mercedes-Benz
- 2026年4月28日付の自社ページ【6か月超。その後の更新は見つからず】。Cognition の Devin と Windsurf を開発者が使う。「provide targeted support to developers in their day-to-day work」「AI takes on complex and repetitive tasks」「Professional responsibility and decision-making remain with the development teams」。数値は「accelerated by up to 25 per cent」（開発サイクル）のみ。レビュー・試験・品質判定の記述はない。ツールの対象が車載の量産ソフトか、社内の開発全般かも書かれていない — [Mercedes-Benz Group](https://group.mercedes-benz.com/technology/digitalisation/artificial-intelligence/partnership-with-cognition.html)

#### Woven by Toyota
- Microsoft の顧客事例（2025年6月2日付【6か月超】）。MISRA 違反の自動修正。3つのエージェント（Coder が修正、Reviewer が確認して差し戻す、Evaluator が理由と確信度を出す）で、Azure OpenAI を使う。「When we tested the o1 model in January 2025, the success rate for automatic code correction jumped to about 80 percent」。別の記述で、社内の概念実証（PoC）で「automatically corrected 81.5 percent of MISRA compliance errors」。人の関与は「Humans confirm the result and make the final decision on acceptance or rejection」。本番の展開は書かれていない。ISO 26262 やツール適格性確認の言及なし — [Microsoft Customer Stories](https://www.microsoft.com/en/customers/story/24108-woven-by-toyota-inc-azure-openai)
- 検索要約（原文未確認、二次）: 2025年11月時点で、なお展開の評価中で、修正は GitHub のプルリクエストとして提案する形（コードを自動で書き換えない）。 — [IntelligentHQ](https://www.intelligenthq.com/microsoft-ecosystem/case-studies/woven-by-toyota-misra-copilot/)【検索要約のみ】

#### GM
- Built In（2026年9月25日）: AI は「most useful when it works inside a structured engineering loop」「produces bounded first drafts that engineers can verify」。用途は、レガシー組み込みコードのリファクタリング、要件からテストケース・スクリプトへの変換、準拠のリアルタイム案内（Intelligent Virtual Advisor）。生成コードは MISRA に違反せず、モジュールに戻したときにコンパイルできることが条件。数値は「Smaller-scope refactoring reduced cyclomatic complexity by about 30 percent」のみ。ASPICE、ISO 26262、ゲートの基準の言及なし。本文は WebFetch の要約経由（原文の逐語確認は一部のみ） — [Built In](https://builtin.com/articles/how-general-motors-uses-ai-build-better-vehicle-software)

#### Volvo Cars
- 検索要約【検索要約のみ、公表日不明】: GitHub Copilot を全開発者へ展開。150人のパイロットから開始。効率の期待は約20%、単体試験の作成で最大40%。Copilot を使う社員の75%が、コーディングが楽しくなったと回答。利用率は約40%（当時）。品質判定の記述はなし。Microsoft の顧客事例ページ（pulse.microsoft.com）が出典 — [Microsoft Pulse](https://pulse.microsoft.com/sv-se/work-productivity-sv-se/manufacturing-sv-se/fa1-developers-are-happier-and-more-satisfied-in-their-coding-environment/)
- 2026年の Chalmers の修士論文（Volvo Cars の担当者が産業側の指導者）は、要求とテストの間に、トレーサビリティのリンクはあるのにテストが要求の振る舞いを検証していない「alignment gaps」があると述べ、RAG と LLM で整合を支援する。Volvo の運用の事例ではなく、研究 — [Chalmers ODR](https://odr.chalmers.se/bitstreams/453e4371-97a6-40cb-934c-9887a85d1127/download)【検索要約のみ】

#### 日本企業
- Astemo（日立 Astemo の SDV 子会社 Astemo Cypremos）: MONOist 2026年6月10日【6か月超】。「Cypremos SDV Engineering Suite」を人とくるまのテクノロジー展2026（5月27〜29日）で展示。テスト生成（手書きのテキストのテスト仕様から、内容の改善、テストケースとテストスクリプトを生成）と FTA 作成の2機能。AI エンジンはデモで Claude で、切り替え可能。数値は「大幅な短縮」のみで、人の確認やトレーサビリティの記述はない（記事の記述。WebFetch の要約。文字化けの復元あり） — [MONOist](https://monoist.itmedia.co.jp/mn/articles/2606/10/news057.html)
- Astemo と日立の運転支援 AI 開発基盤（2026年5月20日発表）は、車載 AI の学習・検証基盤で、コード生成ではない【検索要約のみ】 — [MONOist](https://monoist.itmedia.co.jp/mn/articles/2605/27/news061.html)
- デンソーテン（2026年6月16日）の生成 AI は、車載機器上で動く RAG 技術で、開発での AI 活用ではない【検索要約のみ】。
- トヨタ（Woven 以外）、ルネサス、デンソー本体、アイシン、パナソニック オートモーティブ、本田技研、日産、マツダ、スバル: コード生成・試験生成の公式発表は、検索で見つからなかった。

#### 横断的な研究
- SANER 2026 の論文「Agentic Pipelines in Embedded Software Engineering: Emerging Practices and Challenges」（Sun と Staron）。4社（通信、電子機器、エネルギー制御、機械）の上級技術者10人へのフォーカスグループ。11の実践と14の課題。「Human oversight is treated as essential」（人の関与）。C2社「We observed that if you just give the LLM access to the compiler, it becomes much better.」。トレーサビリティの課題として C3社「We need to store prompts and model hashes, but there's no process for that yet.」、C2社「We can check in the compiler from ten years ago, but not the LLM.」。認証の課題として C2社「We need to certify agentic systems, but it's unclear how to do that when models keep changing.」欠陥率や生産性など測定した結果は報告していない（定性的）。社名は匿名 — [arXiv 2601.10220](https://arxiv.org/html/2601.10220v1)
- TASKING（Gerard Vink、2026年11月19日、Electronic Design）: ISO 26262 の下で AI を使う場合、「a person must comprehensively review the output of the code」「there's a need for a human-in-the-loop」「requirements traceability is critical to the implementation of software code, the creation of tests, and the overall testing process」。ツール適格性確認と MC/DC には言及なし。ベンダー（コンパイラ・テストツールの販売元） — [Electronic Design](https://www.electronicdesign.com/technologies/embedded/machine-learning/article/55420223/tasking-agentic-ai-workflows-certifiable-multicore-software-development-for-safety-critical-automotive-applications-part-1)
- Automotive World（2026年6月1日、Perforce のスポンサー記事）: 「trust, validate, audit, and certify what AI contributes」。誰が AI 生成コードを承認したか、どの要件に影響するか、どの試験の証拠が変更を検証したか、AI モデル自体が承認されたか、に答えられるべきとする。数値の指標はない。スポンサー付きでベンダーの主張 — [Automotive World](https://www.automotiveworld.com/topics/software-defined-vehicle/ai-defined-development-governing-automotive-software-at-sdv-scale/)

### Inferences
- AUMOVIO の「違反数／関数」は、規模あたりの指標（密度）に近い量の指標である。つまり「量の指標をやめて証拠に移った」のではなく、AI 生成コードの品質を、決定的なチェッカーの違反数で比較・測定している。ゾーン分析のように「レビュー密度と指摘率の組み合わせで工程移行を判定する」仕組みとは別の話。依頼者の主張の裏付けにはならない。
- 逆に、AUMOVIO の事例は「AI が書くコードに、従来から求められている規則適合（MISRA、AUTOSAR、社内規則）を自動で機械的に確認する」点で、読む人（組み込みの開発者）に近い。章の事例としては使える（ただし効果を示す数値は、逸話と違反数に限られる）。
- GM の「生成コードは MISRA に違反せずコンパイルできること」も、AUMOVIO と同じく、決定的な検査を通すことを条件にしている。

### Gaps
- Bosch（コード生成・試験生成の自動車向け一次情報は見つからず。見つかったのは SAP Joule を使う Bosch Digital の ABAP の事例で、自動車の組み込みではない。生産性15〜20%は SAP の顧客事例で、ベンダー報告）、ZF、BMW、Rivian、Tesla、Qualcomm、Siemens の公式発表は、検索では見つからなかった（Siemens は EDA の TCL の記事のみ）。
- Mercedes-Benz と Woven の効果の数値の算出方法、対象工程。
- AUMOVIO の AWS ブログの公表後の続報（Kiro への移行後の結果）と、ISO 26262・ASPICE の扱い。

---

## Q2. ISO 26262-8 のツール適格性確認を、AI コーディングツールにどう適用しているか

### Takeaway
AI コーディングツールに ISO 26262-8 のツール適格性確認を適用した企業の事例は見つからなかった。得られたのは、(1) VDA の Yellow Volume が、TI と TD を使うリスクベースの評価手法を示していること（ただし対象は ML モデルの開発ツール）、(2) ベンダーとコンサルが、AI を適格性確認の対象の外に置き、決定的なツールで出力を検査する構成を勧めていること。

### Cited Findings
- VDA「Artificial Intelligence in Quality Management」1st edition, March 2026 の第7章「Excursion: Risk-based assessment of AI development tools」。定義: 「AI development tools are tools that are used in the AI life cycle to develop AI applications, AI components of applications or complete AI systems.」つまり ML モデルを作る道具（ML フレームワーク、学習環境など）が対象で、コード生成 AI は対象としていない。手法: 「The approach is based on established practices in safety domains (including ISO 26262, DO-330/DO-178C) and uses their core variables tool impact (TI) and tool error detection (TD)」。TI は TI-0／TI-1、TD は TD-0（検出の可能性が高い）〜TD-2（検出されない可能性が高い）の3段階とする。手順は、(1) 開発タスクのリスク（誤り状態）の特定、(2) ツールの影響度、誤り検出の可能性から TCL（tool confidence level）を決め、推奨の対応を出す。注記で「rather than a formal classification in the sense of ISO 26262, but rather as a guide」（正式な ISO 26262 の分類ではなく目安）とする。例は架空のツール「MLtoolExample」で、実企業の事例ではない — [VDA AI in QM Yellow Volume（PDF 本文）](https://vda-qmc.de/wp-content/uploads/2026/03/VDA-AI-in-QM_Yellow-Volume.pdf)
- 同じ Yellow Volume の「Overall classification」: 「the need for qualification is not derived abstractly from the type of tool, but rather from the systematic linking of error state, risk group, process context and detectability of tool errors」 — 同上
- Renesas のブログ（2022年9月30日【6か月超。ML 用ツールの話で、コーディングアシスタントではない】）: AI/ML モデルは検証が難しく、「it's almost impossible to judge whether the model is correct by examining the model」。学習ツールの TD は高い（TD3）とするのが通常 — [Renesas](https://www.renesas.com/en/blogs/renesas-fusa-support-automotive-4-confidence-use-software-tools-aiml-development)
- Siemens EDA のブログ（2022年4月13日【6か月超】）は、EDA ツールの TCL を述べるだけで、AI も LLM も扱っていない。「TCL is a classification of the tool by its function performed in the context of the project activities.」 — [Siemens Verification Horizons](https://blogs.sw.siemens.com/verificationhorizons/?p=17148)
- Qt（Axivion）: 現在の生成 AI は ISO 26262・IEC 61508 のツール適格性確認の基準を満たせないとして、解析は決定的で AI を使わず、AI を適格性確認の経路の外に置く。ベンダーの主張（IAR/Qt の製品の位置づけ）。前回ノートと同じページで、今回も本文は取得していない — [Axivion](https://www.qt.io/quality-assurance/axivion/axivion-for-ai-powered-workflows)【検索要約のみ】
- ISO 26262-8 第11節（ソフトウェアツールの信頼度）の TCL の決め方（11.4.5、11.4.6）を、実務者の記事が AI ワークフローに当てはめて述べている。コンサル（LHP）の主張は、AI ワークフローごとに TCL を決め、TCL1 と決めつけない。チェックと確認（checks and balances）を設計の流れに置けば TCL1 にでき、適格性確認を避けられるが、その主張は裏付けとなる検証の強さしだい — [LHP](https://www.lhpes.com/blog/ai-in-safety-critical-engineering)【検索要約のみ。規格原文は未確認】
- REALM 論文（AUMOVIO）は、生成ツールとは別に、開発者が任意のコードに実行する verify ツールを用意しており、「rather than relying on the agent to check its own output」と書く。ツール適格性確認の言葉は使っていない — [ACL Anthology](https://aclanthology.org/2026.realm-1.38/)

### Inferences
- 実務上の形は「AI を TCL の分類対象にして適格性確認するより、AI の出力を決定的なツール（静的解析、コンパイラ、MISRA・AUTOSAR のチェッカー）と人のレビューで検査して、TCL1 相当に収める」ほうに寄っているように見える。ただし、この構成を企業が自社の ISO 26262 の評価で採用したと述べた一次情報は見つかっていないので、ベンダー・コンサルの推奨として書く。
- VDA の第7章を「AI コーディングツールの適格性確認の指針」と書くと誤り。対象は ML モデル開発ツール。

### Gaps
- ISO 26262-8 の原文（有料）。ISO 26262 第2版改訂での AI ツールの扱い。
- AI コーディングツールの TCL を決めて公表した企業の事例。

---

## Q3. VDA QMC「AI in QM」Yellow Volume と ASPICE 4.1 Preview の中身

### Takeaway
どちらも PDF 本文を取得して確認した。「AI in QM」は品質マネジメント（QM）での AI 利用の指針で、ソフトウェア開発のコード生成の品質判定の指標は規定していない。ASPICE 4.1 Preview の本文には、生成 AI やコード生成 AI に関する新しい要求は見つからなかった（AI の語が出るのは ML 工程のみ）。

### Cited Findings

#### VDA「AI in QM」（PDF 本文を確認）
- 表紙: 「Artificial Intelligence in Quality Management」「1st edition, March 2026」「Online download document」。「Non-binding VDA recommendation」（拘束力のない推奨）。VDA は会員が QM システムの導入と維持でこの巻を適用することを推奨する。出典: PDF 本文 — [VDA](https://vda-qmc.de/wp-content/uploads/2026/03/VDA-AI-in-QM_Yellow-Volume.pdf)
- 目次（章）: 1 Introduction、2 Terminology、3 Successfully using AI in QM、4 AI competences in QM、5 Approving AI systems in QM、6 Recommended actions and application examples、7 Excursion: Risk-based assessment of AI development tools。約190ページ。6章に12の応用例: 6.1 AI-powered optical quality control、6.2 8D 支援のエージェント、6.3 AI-powered audit、6.4 AI-powered FMEA、6.5 Predictive process control、6.6 Preventive maintenance、6.7 Field data analysis、6.8 Review of development work products、6.9 VDA chatbot、6.10 Speech mining for work instructions、6.11 Comparing documents、6.12 Interactive learning — 同上
- 対象外: 「This volume does not cover applications relating to vehicle functions with an AI component or the practical implementation of the EU AI Act.」 — 同上
- ソフトウェア開発での AI に最も近い節は 6.8「Review of development work products」。品質エンジニアが行う開発成果物のレビューを AI が支援する。例1は制御ユニットのソフトウェア要件を品質基準（traceability、formulation、consistency、testability）に照らしてレビュー、例2はサプライヤー部品（AUTOSAR スタックなど）の errata に対する実装の確認。コードの生成ではなく、成果物のレビューの AI 支援。判定の仕組み: 「Rule-based assessment: The work product is classified as ready for release according to clear criteria based on the frequency and severity of the deviations found」。指針: 「the AI only makes suggestions, not final release decisions」「the work product is released exclusively by the responsible quality engineer」「Human review and release is mandatory」。AI の出力の評価として「Measurement of compliance rate: The agreement between the AI suggestion and the result of the manual expert review is measured and documented」、既知の逸脱を入れた参照文書での検証（検出数、誤検出、見逃し）、各指摘に品質基準への参照をつけるトレーサビリティ、レポートの版管理 — 同上
- 4章の注記: 「Program code can be generated via an LLM and be used to form complete applications.」「Agentic workflows that act independently and make decisions. Particular caution is required here and employees must be aware of the associated risks.」（QM 担当者が、LLM でコード生成できる点に注意を促す記述。開発での品質判定の規定ではない） — 同上
- ASPICE の言及: 役割の一覧に「Quality auditor (system, process, product) and quality assessor (ASPICE)」があるのみ。ASPICE の工程と AI の関係の規定はない（本文 grep の結果） — 同上
- 検索要約（VDA 公式ページ）: 本巻は、章構成として用語、QM での AI 利用、AI コンピテンス、AI システムの承認（リスククラスとリスク評価）を含む。フィードバック期限は、VDA の Yellow Volumes ページで2026年5月12日、2026年6月のプロジェクト状況表で2026年6月30日まで（食い違い。ブラウザ検索の要約）。同6月の状況表は、最終版（Red Volume）を2026年第4四半期に出すと記す。今日（2026-12-13）時点で最終版が出たかは確認できていない — [VDA Yellow Volumes](https://vda-qmc.de/en/publikationen-und-apps/gelbbaende/)、[VDA 2026年6月のプロジェクト状況](https://vda-qmc.de/wp-content/uploads/2026/06/JUN-VDA-QMC-Project-groups_status-26-06-03.pdf)【検索要約のみ】
- 本文の版は「1st edition, March 2026」で、「草案（draft）」という表記は本文の取得範囲にはなかった（依頼文は「草案」だが、Yellow Volume は意見募集のための版。表紙の表記は上記のとおり）。

#### ASPICE PAM 4.1 Preview（PDF 本文を取得）
- 表紙: 「Automotive SPICE Process Reference Model / Process Assessment Model, Version 4.1 (Preview)」、日付 2026-04-16、状態 Preview、VDA Working Group 13（VDA QMC）。版履歴の 4.1 の備考は「t.b.c.」。 — [VDA ASPICE PAM 4.1 Preview](https://vda-qmc.de/wp-content/uploads/2026/04/Automotive-SPICE-PAM-4.1_Preview.pdf)
- 構成: MLE（MLE.1 Machine Learning Requirements Analysis、MLE.2 Architecture、MLE.3 Training、MLE.4 Model Testing）と SUP.11 Machine Learning Data Management は 4.0 から続く。Annex C.2 に ML 工程の統合。本文を AI、generative、LLM、coding assistant、code generation で検索した結果、ML 工程以外にコード生成 AI に関する記述はなかった。
- 自動生成コード: 「Examples for preconditions for starting the software integration are qualification of pre-existing software components, off-the-shelf software components, open-source-software, or auto-code generated software.」（ソフトウェア結合の開始条件の例に auto-code generated software が出る。AI 生成コードではなく、モデルベース開発の自動コード生成を指すと読める）
- トレーサビリティとカバレッジ: 注記に「Bidirectional traceability further supports consistency, and facilitates the impact analysis of change requests, and the demonstration of coverage. Traceability alone, e.g., the existence of links, does not necessarily mean that the information is consistent.」複数の工程（SYS、SWE の要求・設計・試験）に同じ注記がある。また「The documented selection of verification measures shall have sufficient coverage」の記述がある。ASPICE は、リンクがあるだけでは一貫性を示さないと明記する。
- 今回の検索では、レビュー密度、試験密度、ゾーン分析、MC/DC に相当する語は PAM 4.1 Preview 本文になかった（「coverage」はあるが、数値の基準は規定していない）。

### Inferences
- ASPICE は工程の目的と成果（outcome）を求めるモデルで、レビュー密度のような量の基準は元から規定していない。ゾーン分析は組織の運用の仕組みであって、ASPICE の要求ではない。したがって「規格が変わって指標が使えなくなった」という筋では書けない。
- ASPICE の注記「リンクがあるだけでは一貫性を示さない」は、Volvo の論文の alignment gaps と同じ問題を指す。量（リンクの有無、件数）ではなく中身の整合を求める点は、ゾーン分析の議論に使える材料だが、AI 駆動開発に限った話ではない。

### Gaps
- VDA の最終版（Red Volume）が2026年第4四半期に出たかどうか。
- ASPICE 4.1 の正式版の公表日と、4.0 からの変更点の一覧（本文の差分は取っていない）。
- 日本語の解説（JASPAR、intacs Japan など）は未調査。

---

## Q4. 量の指標から、証拠に基づく判定（トレーサビリティ、MC/DC、静的解析違反ゼロ）へ移ったと述べた企業の一次情報

### Takeaway
見つからなかった。取得できた範囲で近いのは、AUMOVIO（違反数／関数で生成コードを評価）、GM（MISRA 違反なし・コンパイル可を条件）、VDA 6.8（逸脱の頻度と重大度によるリリース判定、人が最終判断）。いずれも「移行した」という記述ではない。

### Cited Findings
- 探した範囲: AUMOVIO、Mercedes-Benz、Woven by Toyota、GM、Volvo Cars、Astemo の公式発表・ブログ・顧客事例、VDA Yellow Volume 本文、ASPICE 4.1 Preview 本文、SAE 論文（前回）、ベンダー記事（Parasoft、Qt、TASKING、Perforce）。「レビュー密度」「試験密度」「ゾーン分析」に当たる語を、AI 駆動開発の文脈で使った一次情報はなかった。
- 近い記述（ベンダー）: Parasoft（2026年5月14日、前回ノートに記載）は「static analysis and test-driven validation become the guardrails that enable teams to build trust in AI-generated code」と述べ、要求トレーサビリティ、MC/DC カバレッジ目標、静的解析違反を AI エージェントに MCP で渡す構成を説明する。ベンダーの提案で、導入企業の移行事例ではない — [Embedded Computing Design](https://embeddedcomputing.com/technology/software-and-os/tool-integration-provides-ai-with-the-guardrails-needed-for-embedded-code-generation)
- 近い記述（研究）: SANER 2026 の論文は、リスクに応じて人の関与を変える「risk-tiered autonomy model」を今後の方向として示すが、実証された実践ではないとする — [arXiv 2601.10220](https://arxiv.org/html/2601.10220v1)
- 近い記述（VDA 6.8）: レビュー結果の判定は「frequency and severity of the deviations found」に基づく明確な基準で行い、リリース判断は人。これは AI のレビュー支援の設計で、工程移行の判定ではない — [VDA](https://vda-qmc.de/wp-content/uploads/2026/03/VDA-AI-in-QM_Yellow-Volume.pdf)

### Inferences
- 依頼者の主張 (e)(f)「世界の企業でこの問題が起き、各社が取り組み、シフトしている」は、今回の調査では一次情報で確認できない。章にするなら「事例として確認できたのは、AI 生成物を決定的なツールと人の承認で検査する構成」にとどめる。「ゾーン分析が破綻した」という筋は、別の根拠（日本の SQuBOK、IPA、JUSE など、前回までの調査）が必要。

### Gaps
- 上記のとおり、一次情報なし。ゾーン分析を運用する日本の企業の事例は、本調査の範囲外。

---

## Q5. 日本の自動車・組み込み企業の生成 AI によるソフトウェア開発の公式発表

### Takeaway
今回確認できたのは、Astemo Cypremos のテスト生成デモ（2026年6月）と、Woven by Toyota の MISRA 修正の PoC（2025年6月）の2件のみ。ほかの企業は、検索では開発向けの公式発表が見つからなかった。

### Cited Findings
- Astemo（Q1 参照）: 要件からテストケースとスクリプトを生成するデモ。品質判定の記述なし — [MONOist](https://monoist.itmedia.co.jp/mn/articles/2606/10/news057.html)
- Woven by Toyota（Q1 参照）— [Microsoft Customer Stories](https://www.microsoft.com/en/customers/story/24108-woven-by-toyota-inc-azure-openai)
- 日本語の検索（デンソー、日立 Astemo、トヨタ、ルネサス、日産、ホンダ、アイシン、パナソニック オートモーティブ）で出た記事は、他に開発向けのものがなかった。MONOist（2025年8月26日）の AWS の CES 2025 デモ（要件変更を生成 AI に指示すると数日の仕様変更が数分で済む）は、デモの紹介で、実運用の成果ではない【検索要約のみ、6か月超】 — [MONOist](https://monoist.itmedia.co.jp/mn/articles/2508/26/news056_3.html)

### Gaps
- 日本企業の技報、決算資料、講演資料、JASPAR の発表は未調査。

---

## Q6. 反証：AI 生成コードを量産ソフトに使わない方針、従来のプロセス・指標をそのまま適用する方針

### Takeaway
「AI 生成コードを量産ソフトに使わない」と公式に決めた自動車メーカー・サプライヤーは、見つからなかった。「従来と同じ検証を適用する」立場は多数ある（規格・ベンダー・企業事例）。

### Cited Findings
- 禁止の方針: 「automotive OEM bans OR restricts AI-generated code」で検索したが、OEM の禁止の方針は出なかった。出たのはガバナンスの提案（人の監督、リスクに応じた区分）。Foley（法律事務所、2026年11月）は、安全重要なコードを検証するツールには、より厳しい統制が必要と述べる【検索要約のみ】 — [Foley](https://www.foley.com/zh/insights/publications/2026/11/auto-ai-moves-from-pilot-to-production-governance-liability-and-contracting-in-2026/)
- 従来の検証をそのまま適用: GM「AI accelerates the path to a candidate」、エンジニアが基準を満たすかを判断（Built In、2026年9月25日）。Mercedes-Benz「Professional responsibility and decision-making remain with the development teams」。VDA 6.8「Human review and release is mandatory」。TASKING「a person must comprehensively review the output of the code」。Woven「Humans confirm the result and make the final decision」。出典は Q1 のとおり。
- 企業が安全重要なコードでの利用に慎重な例: Cline のブログ（ベンダー）は、セキュリティ部門が商用 AI コーディングツールをブロックすることが多いと述べる。ソースコードを外部に送ることがコンプライアンスと衝突するため。特定企業の方針ではない【検索要約のみ】 — [Cline](https://cline.bot/blog/navigating-ai-coding-tool-adoption-in-automotive-environments)
- SAE 論文（Roben Automotive、2026年4月、前回ノート）: ASPICE の負担は生成 AI では解決しないと述べる。AI 生成物の判定の話ではない。

### Inferences
- 反証側は、「従来の検証を適用する」という立場がほぼ全体を占める。これは依頼者の主張（従来の指標が破綻する）と衝突するというより、指標の中身を論じていない。章の筋は「従来と同じ検証を求める企業が多い。その中で AUMOVIO は、AI が書くコードの規則適合を、決定的なチェッカーで毎回自動確認している」の形なら、裏付けのある事実で書ける。

### Gaps
- OEM・サプライヤーの AI 利用ポリシー（社内文書）は公開されていないと思われるが、確認できていない。

---

## 章にできるかの判断材料（書き手向けの要約）

| 判断 | 内容 |
| --- | --- |
| 章の材料になる | AUMOVIO（V 字の実装・単体試験を AI 化、MISRA・AUTOSAR・社内規則を決定的チェッカーで測定、人が確認、要件との紐付けを学習データに使用）。一次情報の本文を確認済み。公表日 2026年1月15日（6か月超）、論文は2026年10月 |
| 補強に使える | GM（MISRA 違反なし・コンパイル可、エンジニアが確認、2026年9月）。Woven by Toyota の MISRA 修正（80%、人が最終判断。2025年6月で古い） |
| 使いにくい | Mercedes-Benz（数値は「最大25%」のみ、品質判定の記述なし）、Astemo（数値なし）、Volvo（検索要約のみ） |
| 書けない | 「量の指標から証拠に基づく判定へ移行した企業」「ゾーン分析が AI で破綻した」「各社がシフトしている」（一次情報なし）、「VDA が AI コード生成の品質判定を規定」（規定なし）、「AI コーディングツールを ISO 26262-8 で適格性確認した企業」（事例なし） |
