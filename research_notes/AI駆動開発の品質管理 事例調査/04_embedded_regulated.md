# 組み込み・自動車・医療機器・航空・産業機器の企業における、AI 生成物の品質管理（目標・測定・評価・工程移行判定）

調査日: 2026-12-13。読み取りの区分は次のとおり。
- 【原文確認】PDF や Web ページの本文を自分で読んだ。引用は原文のまま。
- 【スニペットのみ】検索結果の要約だけを見た。原文は未確認。資料に使う前に原文確認が必要。
- 調査の制約: ツール呼び出しは約 15 回まで。AUMOVIO のサイト（engineering-solutions.aumovio.com）は WebFetch が 403 を返し、本文を読めなかった。

## 結論（調査全体）

「AI 生成物に対して、企業が品質目標・基準値を設定し直し、測定・評価して工程移行を判定した」と一次情報で確認できた事例は、ほぼ見つからなかった。確認できたのは次の 2 点だけ。
1. AUMOVIO + AWS の論文（REALM 2026）が、規則違反数（関数あたり）という密度型の指標について、人手コードの基準値との比較を報告し、「違反が少ない = 安全なコード」とは言えないと結論づけている【原文確認】。
2. AUMOVIO の ASPICE ウェビナー資料が、AI 生成の作業成果物を「管理された作業成果物」として受け入れる条件を述べている【スニペットのみ】。

Bosch、ZF、Denso、Toyota、Honda、日本の組み込みメーカー各社について、品質指標・基準値・出荷判定を AI 生成物向けに述べた一次情報は、今回の検索では出てこなかった（Gaps に記載）。

## Q1. 企業の一次情報: AI 生成コードの品質指標・基準値・評価・工程移行判定（AUMOVIO ほか）

### Takeaway
AUMOVIO + AWS の論文が、AI 生成コードの規則違反数を人手の本番コードの基準値と比較した唯一の定量事例。ただしこの指標は MISRA/AUTOSAR 準拠ではなく独自チェッカーのパターン適合数で、著者自身が「少ない違反 = 安全」とは読めないと述べている。工程移行や出荷の判定基準を変えた記述はない。

### Cited Findings

#### AUMOVIO + AWS: REALM 2026 論文【原文確認。PDF を pdftotext で全文抽出して読んだ】
- 題名: Generation and Verification: Human-Agent Collaboration for Safety-Critical Automotive Software Engineering
- 著者: Elizaveta Zinovyeva, Aiham Taleb, Nikita Kozodoi, Daniel Schleicher, Levent Kent, Brian Jensen（Amazon Web Services, Germany）、Amir Mahdi Namazi, Martin Kraus（AUMOVIO, Regensburg）
- 掲載: The Proceedings of the Second Workshop for REsearch on Agent Language Models (REALM 2026), pages 557–570（PDF 内の記載）。公表日は PDF 内に記載なし。2026 年（arXiv 版は arxiv.org/pdf/2610.35982。こちらは検索結果で題名一致を確認しただけ【スニペットのみ】）。
- URL: https://aclanthology.org/2026.realm-1.38.pdf
- 測定の対象: AUMOVIO の本番の自動車 C/C++ コード 822 例（C 574、C++ 248）に対して、生成した関数あたりの「パターン単位の規則違反数の平均」。2 種類のチェッカー（Coding patterns、Architecture patterns）。
- Table 1（PDF の 563 ページ）の数値（C のコーディング／C のアーキテクチャ／C++ のコーディング／C++ のアーキテクチャ）:
  - Human code (production): 2.45 / 2.20 / 0.84 / 0.06
  - Qwen3 32B (PE): 1.22 / 0.54 / 1.73 / 0.10
  - Qwen3 32B (FT): 1.31 / 0.84 / 1.81 / 0.09
  - Qwen3 32B (FT, curated): 1.67 / 1.67 / 1.25 / 0.02
  - Sonnet 4 (PE): 1.80 / 1.84 / 2.61 / 0.12
  - Nova Pro (PE): 1.63 / 1.48 / 2.88 / 0.24
  - 注意: C では人手コード 2.45 / 2.20 に対し AI 生成 1.22〜1.80 台（依頼文の「1.22–1.80」は Sonnet 4 の 1.80 までの範囲。FT curated は 1.67、Sonnet 4 は 1.80）。C++ では逆に人手コード（0.84）のほうが AI より少ない（1.25〜2.88）。C++ のアーキテクチャは人手 0.06 が最小級。
- 表の注記（563 ページ）: "Counts reflect conformance to patterns our custom checkers can match, not MISRA/AUTOSAR compliance or functional correctness."
- 5.2 節 Comparison with the Human Baseline（562〜563 ページ）: "Human production code records 2.45 and 2.20 violations per function on the two C checkers, worse than every generated variant. Read naively, LLM-generated C code adheres to automotive rules better than code written by the AUMOVIO's own engineers and shipped in production vehicles."
- 同節の結論（563 ページ）: "The problem is that a pattern-matching proxy for a standard can be optimized without being satisfied: a model raises its score by emitting recognized constructs rather than by producing safer code. Such checkers are therefore limited but are still useful as a fast pre-commit filter and as generation context."
- 理由づけ（563 ページ）: 生成コードは null チェックなどの防御的な記述を一律に入れるので違反数が減る。人手のコードは組織固有の規約に従っており、パターンの一律挿入では評価が高くならない、という説明。
- 5.2 節の結論の要約: "the checkers measure how closely code resembles a pattern vocabulary, which generated code matches well when the rules are local and less well when they encode organization-specific structure."
- 限界の節（ページ番号は特定できていない。564 ページより後）: "False confidence, where code that passes pattern checks still violates functional or timing requirements; Section 5.2 is a concrete case, since adding defensive patterns everywhere raises the score without making the code safer, and the extra branches can themselves affect code size and worst-case execution time."
- 同論文: "Defective code in the automotive setting can harm people, so the assistant is not meant to automate compliance work: everything it produces needs review by qualified engineers."（限界の節。ページ番号は未特定）
- 評価指標の選び方（Section 3 付近）: 参照実装との類似度は、規格適合の代理指標として弱いので主指標にしない（検索スニペットの要約による【スニペットのみ】。原文の該当箇所は 263 行付近にあるが未精読）。
- 開発者パイロット（5.3 節）: AUMOVIO の開発者 9 人が 2 週間使用。総合評価 3.89/5、推奨意向 4.00/5、生産性向上 4.67/7。品質の定量データ（欠陥数・レビュー指摘数）ではなく、アンケート。
- この論文が示さないもの: 工程移行・出荷判定の基準の変更、基準値の更新方法、欠陥流出率。人手コードの基準値は「出荷済みの本番コードの違反数」で、基準値を AI 向けに設定し直したという記述ではない。
- 資料に使うときの注意（スキルの方針）: 試験・lint の技法の話ではなく、「密度型の指標が AI 出力では歪む」例として扱う。lint の仕組みの話は範囲外。

#### AUMOVIO: AI & ASPICE ウェビナー資料【スニペットのみ。WebFetch が 403】
- URL: https://engineering-solutions.aumovio.com/wp-content/uploads/2025/12/AI_ASPICE_WEBINAR.pdf（資料の日付は 2025-12-08。ウェビナーは AUMOVIO のページでは 12 月 10 日とされ、日付が一致しない）
- 関連ページ: https://engineering-solutions.aumovio.com/?p=9773 （題名「AI & ASPICE: innovation driver or compliance risk?」。403 で未読）
- 登壇者: Rodrigo Freitas、Ashish Pullabhotla（検索結果の要約による）
- 検索結果の要約によると、資料は次の主張をしている（原文の引用は取れていない。英文は要約者の文面で、資料の原文とは限らない）:
  - AI システムが決定的（固定のプロンプト、データセット、パラメータ）で、出力がバージョン管理・保存されるほど、生成された作業成果物は管理された状態になる。
  - 受け入れ可能にするには、AI システム + 構成 + 入力を作業成果物の定義に含め、出力を再生成できるようにする。
  - SUP.1 品質保証での AI 利用例として、文書・コード・モデルの自動準拠チェックと、QA 指標（欠陥率、カバレッジの抜け）の異常検知を挙げている。
- 資料に使うなら、PDF を別の方法（ブラウザや curl）で取得して原文確認が必要。品質指標の基準値の具体値は、検索結果には含まれていなかった。

#### AUMOVIO + AWS: ブログ（AWS for Industries）【スニペットのみ。本文は未読】
- URL: https://aws.amazon.com/blogs/industries/aumovio-improves-quality-of-automotive-software-at-scale-using-multi-agent-ai-on-amazon-bedrock/ （WebFetch ではナビゲーションだけが返り、本文を読めなかった）
- 検索結果の要約では、定量的な指標値は確認できていない（「複数のエージェントで部品をまたぐ問題を検出する」という趣旨）。
- 日本語版: https://aws.amazon.com/jp/blogs/news/aumovio-boosts-software-development-with-an-agentic-coding-assistant-powered-by-amazon-bedrock-jp/ （未読）

#### 業界団体: iNTACS（Automotive SPICE の認定機関）【原文確認（1 件）＋スニペット】
- SPICE4AI ワーキンググループ設立の告知【原文確認】。URL: https://www.intacs.info/component/content/article/new-intacs-working-group-spice4ai?catid=2 、公表日 2025-12-19、iNTACS（UserSupport Admin）。
  - "The main goal is to create guidelines for assessors who encounter AI content during their assessments."
  - "The aim is to create guidelines for practical use, not additional PAM/PRM or extensions."
  - 成果物の期限・名称の記載なし。2026 年のワーキンググループの成果物は、今回の検索では見つからなかった。
- 「SPICE アセスメントでの AI 利用の原則」【一部のみ原文確認】。URL: https://www.intacs.info/component/content/article/principles-for-the-use-of-ai-in-spice-assessments?catid=110 、公表日 2026-07-07（PDF のファイル名は 2026-05-29、v1.0）。内容は「アセッサーが AI を使うときの原則」（録音・文字起こし・機密など）で、AI 生成物の受け入れ基準ではない。範囲外の可能性が高い。
- 2026-05 の iNTACS Regional Event 資料 "Guidance Needed - AI Deployment Challenges"【スニペットのみ。URL は 404（WebFetch で再試行も同じ）】。URL: https://www.intacs.info/images/uploads/2026-05-Intacs_Regional_Event/Guidance%20Needed%20-%20AI%20Deployment%20Challenges.pdf 。検索結果の要約では、AI 生成の作業成果物（要求・試験仕様書の作成、ソースコード生成、文書作成）がスコープに入っている。受け入れ基準や指標の記述は確認できていない。

### Inferences
- AUMOVIO の論文は、依頼者の部門の「規模あたりの違反数を基準値と比べる」判定が、AI 出力では指標の意味を失いうることの具体例になる（違反数が人手より少なくても、安全とは言えない）。ただし測っているのは独自チェッカーのパターン適合で、レビュー指摘密度・試験誤り検出率ではない。
- 「AI 生成物でも ASPICE の作業成果物として受け入れる条件は、再現性（構成・入力・出力の管理）」という方向性は、AUMOVIO の資料（スニペット）から読めるが、定量指標の基準の話ではない。

### Gaps
- AUMOVIO の ASPICE ウェビナー資料と AWS ブログの本文を読めていない（403、本文未取得）。
- 論文の公表日（ACL Anthology 上の日付）は PDF 内に記載がなく未確認。
- 工程移行・出荷判定の基準を変えたという AUMOVIO の記述は、論文には見当たらなかった。

## Q2. そのほかの企業（Bosch、ZF、Denso、Toyota、Honda、GM、Ford、VW/CARIAD、Mercedes、BMW、Siemens、Infineon、NXP、Renesas、Vector、Elektrobit、Airbus、Boeing、医療機器各社、日本の組み込みメーカー）

### Takeaway
AI 生成物の品質指標・基準値・工程移行判定を述べた一次情報は、今回の検索では見つからなかった。検索に出たのは、ベンダー（IAR、Sonar、Qt）と解説記事で、企業の一次情報ではない。

### Cited Findings（すべて【スニペットのみ】。企業の一次情報ではない）
- GM: エンジニアの説明として「AI を安全に使う鍵は、厳格に管理されたエンジニアリングプロセス」と要約されている。指標の記述なし。 — [Built In: How General Motors Uses AI to Build Better Vehicle Software](https://builtin.com/articles/how-general-motors-uses-ai-build-better-vehicle-software)、[SD Times: How AI is helping GM build better vehicle software, faster](https://sdtimes.com/?p=60911)
- IAR（ベンダーのブログ。反証・補足としての位置づけ）: 検証が詰まり、リリースゲートは変わらない、という論旨。企業の実態ではなく主張。 — [IAR: AI writes the code. Who guarantees the quality](https://iar.com/blog/ai-writes-the-code.-who-guarantees-the-quality)
- Sonar（ベンダー）: 「由来を問わず、すべての変更を同じ強制可能な基準で検証する」と主張。AI 生成コード専用の品質ゲートを説明。 — [Sonar: Cyber Resilience Act compliance for AI-generated code](https://www.sonarsource.com/resources/library/cyber-resilience-act-compliance-for-ai-generated-code/)
- 日本: 産総研「生成AI品質マネジメントガイドライン」第 1 版（2025 年 5 月）の存在を検索結果が示している。バグ検出密度のような従来指標がそのまま使えるかが論点として挙がる、という NTT データの解説あり（産総研の資料の原文は未確認）。 — [NTT データ](https://www.nttdata.com/jp/ja/trends/data-insight/2025/1016)
- Bosch の AI 行動規範は人の判断への AI 関与の話で、開発の品質管理とは別。 — [CIO.de](https://www.cio.de/article/3689282/bosch-verspricht-einschraenkungen-fuer-kuenstliche-intelligenz.html)

### Inferences
- 反証（指標・判定基準を変えていないという企業の声）は、企業の一次情報では確認できなかった。ベンダーが「ゲートは同じ基準」と述べている程度。

### Gaps
- Bosch、ZF、Denso、Toyota/Woven、Honda、Ford、VW/CARIAD、Mercedes、BMW、Siemens、Infineon、NXP、Renesas、Vector、Elektrobit、Airbus、Boeing、Medtronic、Philips、Siemens Healthineers、パナソニック、ソニー、日立、東芝、三菱電機、オムロン、キヤノン、リコー、セイコーエプソン: 個別の検索は行っていない（呼び出し回数の制限）。まとめた検索 2 回で該当が出なかっただけで、「存在しない」とは言えない。
- 産総研のガイドラインの原文、日本の企業の社内基準の公開情報は未確認。

## Q3. 規格・認定機関・規制当局（ISO/PAS 8800、ISO/IEC TR 5469、IEC 62304、FDA、DO-178C、EASA、VDA QMC）

### Takeaway
AI 生成物の受け入れや品質測定を具体的に定めた規格・ガイダンスは、確認できなかった。航空（EASA）は、AI 生成データのレビュー状態の追跡がなければツール認定（DO-330）が必要で、LLM には現実的でない、という講演資料があるのみ。

### Cited Findings（【スニペットのみ】）
- EASA AI Days 2026 の講演資料: AI 生成データにはレビュー状態の追跡が必要で、そうでなければ DO-330 のツール認定レベルが必要になるが、LLM では現状実現が難しい、と要約されている。URL は検索結果で EASA の downloads 配下の複数の資料（https://www.easa.europa.eu/en/downloads/144162/en など）。どの資料かは未特定。
- EASA の AI ルール作成（RMT.0742）は進行中。2026 年 6 月のロードマップ更新が、AI の信頼性のための詳細仕様と分野別の認証の道筋を述べている、と要約されている。AI 生成コードの最終規則は見つからなかった。
- DO-178C は AI が書いたコードも人手と同じに扱う（各行を下位要求にトレースし、コーディング規約に適合させる）という意見記事。 — [Aerospace Global News: Using AI to write aerospace software](https://aerospaceglobalnews.com/opinion/ai-aerospace-software-do-178c-certification/) （意見記事。規制当局の見解ではない）
- FDA: Computer Software Assurance ガイダンス最終版（2026-02-03）は、製造・品質システムのソフトウェアが対象で、機器に組み込むソフトウェアは対象外。生成 AI 搭載機器の討議資料（CDRH、2026-08-18、意見募集は 10 月 19 日まで）は AI を使った機器が対象で、AI が書いたコードの受け入れ基準ではない。 — [Hogan Lovells](https://www.hoganlovells.com/en/publications/fda-finalizes-computer-software-assurance-guidance-for-production-and-quality-system-software)、[WSGR](https://www.wsgr.com/en/insights/fda-introduces-a-potential-review-architecture-for-generative-ai-enabled-medical-devices.html)
- 医療機器向けコンサルの意見: AI 生成コードも設計入力・出力の代わりにならず、ほかのコードと同様にレビュー・検証する。 — [Innolitics](https://innolitics.com/articles/ai-generated-code-fda-clearance/)（コンサルの記事。規制当局の見解ではない）

### Inferences
- 規制側は「AI 生成かどうかにかかわらず、同じ検証・トレーサビリティの要求を課す」方向に見える。ただしこれは検索結果からの推測で、規制文書の原文では確認していない。

### Gaps
- ISO/PAS 8800、ISO/IEC TR 5469、IEC 62304 の改訂、VDA QMC の生成 AI ガイダンス、Automotive SPICE 4.0 のアセッサー声明は、検索していない（回数の制限）。
- iNTACS SPICE4AI の 2026 年の成果物（ガイドライン）は、見つからなかった。
- EASA の講演資料の原文は未読。

## Q4. 学会論文（2025–2026）で、AI 生成コードの品質データを基準値と比べたもの

### Takeaway
基準値との比較を報告した産業界の論文は、AUMOVIO + AWS の 1 件だけ確認できた。ほかは小規模な学術研究。

### Cited Findings
- AUMOVIO + AWS（上の Q1 参照）【原文確認】。
- SAE 2026-01-0103 "Open Source LLM Performance in Automating Embedded C Software Quality Improvements for Automotive"【スニペットのみ。題名のみ。内容は未確認】。URL: https://saemobilus.sae.org/papers/open-source-llm-performance-automating-embedded-c-software-quality-improvements-automotive-2026-01-0103 。コード品質の改善を LLM で自動化する話なので、品質管理（基準値と判定）とは別の話の可能性が高い。
- METU の修士論文（2026 年 1 月）: 6 つの LLM が書いた組み込み C（CRC16、COBS）の MISRA C 違反数を PC-lint Plus で測定。複雑なアルゴリズムでは準拠が下がり、違反が最少のモデルが壊れたコードを出した（「compliance paradox」）。企業の事例ではない。 — [METU](https://open.metu.edu.tr/bitstream/handle/11511/118338/Comparative%20Analysis%20Of%20The%20Commonly%20Used%20Code%20Generated%20By%20Large%20Language%20Models%20For%20MISRA%20C%20Compliance.pdf)（スニペットのみ）。AUMOVIO の「違反が少ないことは安全を意味しない」と同じ方向の補強として使えるが、企業の事例ではない。
- arXiv 2506.23535（MISRA C++:2008、5 つの LLM がいずれも完全準拠せず）。小規模・Web 版モデルの研究で、産業界の基準値ではない。 — [arXiv](https://arxiv.org/abs/2506.23535)（スニペットのみ）

### Inferences
- 依頼者の部門の指標（レビュー密度、レビュー指摘率、試験密度、試験誤り検出率）に直接対応する AI 生成物の企業データは、見つからなかった。AUMOVIO の違反数が最も近い。

### Gaps
- ICSE SEIP、ESEC/FSE industry、SAE WCX、embedded world、VDI、JaSST、SQiP の各プロシーディングは、個別に検索していない。

## Q5. 反証（指標・基準を変えていないと述べる企業）

### Takeaway
企業の一次情報では確認できなかった。

### Cited Findings
- ベンダー（IAR、Sonar）が「ゲートは同じ」と述べる（Q2 参照）。企業の実態を示すものではない。
- AUMOVIO の論文自体が「すべての出力は資格を持つエンジニアのレビューが必要」と述べる（Q1 参照）。人のレビューの要否の話であり、指標の話ではない。

### Gaps
- 企業が「AI 生成物でも、指標・基準値・出荷判定は変えない」と述べた一次情報は見つからなかった。
