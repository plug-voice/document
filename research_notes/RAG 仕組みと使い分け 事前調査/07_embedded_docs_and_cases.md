# 半導体ベンダーの AI 向け文書アクセス、規格団体の方針、日本メーカーの RAG 事例（補完調査）

調査日: 2026-12-13。直近3か月は 2026-09-13 以降。半年より古いのは 2026-06-13 より前。
04・05 の既出（Espressif の文書 MCP、MDPI の論文、三菱電機 Metriever）は繰り返さない。
凡例: 【原文確認】= 自分で取得したページ・PDF の本文で確認。【検索要約のみ】= 検索結果の要約だけで、原文は未確認（資料に書く前に原文確認が必要）。【二次】= ブログ・報道・再掲載。
取得の制約: microchip.com、iso.org、docs.nordicsemi.com、devzone.nordicsemi.com、st.com の本体ページ、dev.st.com は 403 または接続不可で取得できなかった。代替として、再掲載、公式コミュニティ、リセラーの規約、JSA の対訳 PDF を使った。

## 1. 半導体ベンダーの公式 AI アクセス（Microchip、ST、NXP、TI、Renesas、Infineon、Nordic）

### Takeaway
Microchip、ST、Nordic が、データシートや技術文書を AI から検索できる公式の仕組みを提供している（Microchip と Nordic はベクトル検索による文書検索、ST は文書・エラッタ・Sidekick 検索を含む）。NXP、Renesas、Infineon は公式の文書検索サーバーを見つけられなかった。TI は文書検索ではなく、Code Composer Studio のビルド・デバッグ用サーバーである。いずれも精度の数値は公表されておらず、ST は自社の検索の取りこぼしを認めている。llms.txt を公式に提供しているベンダーは、今回の調査では見つからなかった。

### Cited Findings

#### Microchip
- Microchip MCP Server の発表（2025-11-06）。製品仕様、データシート、在庫、価格、納期を会話で取得できる。「Through simple conversational queries, the MCP Server enables users to retrieve verified, up to date Microchip public data, including product specifications, datasheets, inventory, pricing and lead times.」「Built on MCP streamable HTTP standards, the server delivers context-aware and JSON-encoded responses optimized for AI clients such as Copilots, AI chatbots, LLM-based IDEs and enterprise AI agents.」「The Microchip MCP Server is publicly available at no cost to the user.」— Microchip のプレスリリースの全文再掲載（【原文確認】だが再掲載。microchip.com の原本は 403）: [Edge AI and Vision Alliance 掲載](https://www.edge-ai-vision.com/2025/11/microchip-technology-unveils-model-context-protocol-mcp-server-to-power-ai-driven-product-data-access/)。原本の URL: https://www.microchip.com/en-us/about/news-releases/products/microchip-technology-unveils-model-context-protocol-mcp-server（取得不可）
  - プレスリリースは精度や限界に触れていない。GitHub Copilot からの利用方法も書いていない（VS Code は MCP クライアントとして接続できるが、この点は Microchip 側の記述では未確認）。
  - 半年より古い（2025-11）。現在も提供されているかは、2026-08-13 のブログ（下記 Veecle）が「Checked 2026-08-13」で一覧に載せている。Microchip 自身のページでの現状確認は 403 のためできていない。
- 文書検索用の別サーバー MPLAB-DOCS MCP Server。エンドポイントは https://ai.microchip.com/tools/mplabdocs/mcp。認証不要。ベクトル検索で関連する箇所を返す。対象はデータシート、評価ボードのユーザーガイド、コンパイラのユーザーガイド、動画など。埋め込みモデル、索引の規模、更新頻度の公開記述は見つからなかった（【検索要約のみ】。microchip.com の MCP ページと developerhelp.microchip.com の MPLAB AI Coding Assistant のページは取得不可）— [Microchip: Model Context Protocol Server](https://www.microchip.com/en-us/resources/model-context-protocol-server)、[Microchip Developer Help: MPLAB AI Coding Assistant](https://developerhelp.microchip.com/xwiki/bin/view/software-tools/ides/extensions/ai-coding-assistant/)
  - 第三者のブログは、同じ MPLAB-DOCS を「semantic search over docs, examples, reference designs」、無償・認証なしと整理している（【二次】、下記 Veecle）。

#### ST（STMicroelectronics）
- STM32Cube for Agentic AI は、AI コーディングエージェントを STM32Cube に接続する。ST のコミュニティ（ST の技術モデレーター、2026-11-03 投稿）: 「STM32Cube for Agentic AI connects AI coding agents to the STM32Cube ecosystem through an installer and project-scoped technical contexts, including: … Official ST documentation, silicon errata, and Sidekick knowledge-base search. …」「This is a beta release for evaluation and integration validation.」【原文確認】— [ST Community: Welcome to the STM32Cube for Agentic AI forum – start here](https://community.st.com/stm32cube-for-agentic-ai-186/welcome-to-the-stm32cube-for-agentic-ai-forum-start-here-169244)
  - 対象 MCU の範囲: ST の担当者の返信（2026-11-08）「Yes indeed the offer is currently aligned with STM32cubeMX2 as a first step. However, for Sidekick, the full products database is already supported.」【原文確認】（同ページ）
  - リリース 1.1.0（2026-11-12）: 「The installer supports GitHub Copilot, Claude Code, and Cursor. Build and debug workflows require the VS Code target. The offer is still in beta and is intended for evaluation and integration validation.」1.1.1 はパッチリリース（2026-11-30）【原文確認】— [ST Community: STM32Cube for Agentic AI 1.1.0](https://community.st.com/stm32cube-for-agentic-ai-186/stm32cube-for-agentic-ai-1-1-0-now-supporting-stm32g5-and-stm32h7p-169402)。GitHub Copilot を明示的にサポートしている点は、組み込み開発者の読者に直接関係する。
  - ST の製品ページは、RAG の語、幻覚の低減、トークン 80% 減、エラッタ確認ツール（Errata Hunter）を述べているとの検索要約があるが、原文は取得できなかった（【検索要約のみ】。数値は ST の自社主張で、第三者の検証は見つからなかった）— [ST: STM32Cube for Agentic AI](https://www.st.com/content/st_com/en/stm32-mcu-developer-zone/stm32-cube-for-agentic-ai.html)
  - 限界（ST 自身の認識）: 文書取得に難があるという報告に ST のモデレーターが「調査中」と返したとの検索要約がある（【検索要約のみ】。該当スレッドの原文は未取得）。
  - STM32 Sidekick（ST の製品文書から回答を生成するチャットボット）は「引用元の文書で重要な情報を必ず確認する」よう求めるとの検索要約がある（【検索要約のみ】）— [ST: STM32 Sidekick](https://www.st.com/stm32-sidekick)
  - 公式のサーバーは確認できたが、公式でない STM32 向け MCP サーバー（stm32-mcp など）は ST が公開・推奨したものではない（【二次】Veecle の調査）。

#### Nordic Semiconductor
- Nordic MCP: nRF Connect SDK、DevAcademy、DevZone Q&A への semantic search を提供。myNordic アカウントが必要。nRF Connect for VS Code 拡張（2026.9.2797 以降）が自動で設定する。エンドポイントは aidev.nordicsemi.com/mcp（【検索要約のみ】。docs.nordicsemi.com と devzone は Cloudflare で 403）— [Nordic MCP](https://docs.nordicsemi.com/r/bundle/nordic-mcp/page/nordic-mcp)、[Nordic DevZone ブログ](https://devzone.nordicsemi.com/nordic/nordic-blog/b/blog/posts/bringing-ai-assisted-development-to-nrf-connect-sdk-and-nrf-cloud)
  - 公開時期は 2026-05（【二次】Veecle による）。ベンダー自身の日付は未確認。直近3か月ではない。
  - 精度、限界の記述は確認できていない。

#### NXP、TI、Renesas、Infineon
- 以下はすべて【二次】の 1 つの出典（個人ブログ）による。ベンダーの一次情報では確認していない — [Veecle: The chip vendors showed up: hardware MCP servers, six months later（2026-08-13）](https://veecle.ai/blog/hardware-mcp-servers-2026)
  - 原文: 「Between October 2025 and August 2026, seven silicon and tooling vendors shipped first-party MCP servers or MCP-driven tooling: Arm, Nordic, Analog Devices, Espressif, Microchip, Silicon Labs and Texas Instruments.」「Three of twelve stop at retrieval」（文書検索だけのサーバーは Espressif の文書、Microchip、Silicon Labs の3つ）。
  - TI: 公式のものは Code Composer Studio 同梱のビルド・デバッグ・SysConfig・シリアル用サーバー（CCS 21.0.0、20.2.0 では experimental）。データシート検索ではない。
  - NXP: 「An NXP engineer demoed a Zephyr-based MCP server for MCX MCUs … The code merged into upstream Zephyr on June 11」。NXP 公式製品ではなく、オープンソースの RTOS の部品。
  - Renesas、Infineon: 「I found no MCP integration in Infineon's ModusToolbox material. I also found no official server from Renesas」。
  - Silicon Labs: 約 2026-01 にドキュメントと SDK の検索サーバー。
  - 筆者自身が、調査方法の限界（ログイン後の開発者ポータルは見えない）を認めている。
- 直接の確認: Renesas、Infineon、NXP、TI の公式サイトや GitHub の組織ページは、今回取得していない（調査の回数制限）。
- llms.txt: ベンダーが公式に llms.txt を提供している証拠は、検索では見つからなかった（Siemens の開発者ページが llms.txt を説明する例が出ただけ）。

### Inferences
- 3社（Microchip、Nordic、Espressif）の文書検索は、いずれも「ベンダーが全文書をベクトル検索で索引化し、MCP で断片を返す」形で、RAG そのものである。ST は文書検索に加え、エラッタ照合、MCU の設定ツール、スキルを同梱し、「文書を検索する」と「ツールで設定・生成する」を組み合わせている。
- GitHub Copilot から使えるかは、ST は公式に明記（Copilot を支援対象に含む）。ほかは MCP クライアント対応を要確認。読者の環境（VS Code と Copilot CLI）に合わせて、資料では ST の記述を根拠にできる。
- 精度の公表数値がないこと、ST が文書取得の取りこぼしを認めていることから、ベンダー公式でも検索結果の出典確認は必要。

### Gaps
- Microchip の原本ページ、MPLAB-DOCS の公式ページ、Nordic MCP の公式ページ、ST の製品ページの原文（403・接続不可）。
- NXP、TI、Renesas、Infineon の公式サイト・GitHub での直接確認（Veecle 1件に依存）。
- 各 MCP が表やレジスタマップをどう扱うか、精度の数値。見つからなかった。
- ST の文書取得に関する限界のスレッドの原文。

## 2. 規格団体の方針（ISO、IEC、MISRA、JSA）

### Takeaway
ISO は、委員会向けの指針で「ライセンスのない AI ツールに ISO の著作物を入力しない」と書く。ライセンス条項（無償閲覧版、オンライン閲覧の規約）には、AI・機械学習・テキストデータマイニングでの処理を禁じ、EU 指令のデータマイニング例外を使わないと明記する、との検索要約があるが、ISO 本体のページは 403 で原文を確認できなかった。ISO の規格を買った場合の社内 RAG への利用可否は、購入時のライセンス条項で決まり、リセラー（PECB）の規約は明確に禁じている。MISRA と JSA の AI 利用方針は見つからなかった。ISO が提供する AI 付きの公式アクセスも見つからなかった。

### Cited Findings
- ISO「Guidance on use of artificial intelligence (AI) for ISO committees」Version 1.1（2025-03）。JSA が英和対訳で公開した PDF で原文確認した【原文確認】。対象は ISO の委員会の役職者と専門家（購入者の社内利用ではない）。
  - 「e) Respect ISO copyright and protected data. Do not feed free, public, or non-licensed AI tools and systems with ISO copyrighted works, personal data, confidential information, or other sensitive materials.」
  - 脚注: 「Non-licensed in this document shall mean without a license held by ISO Secretariat, licensed shall mean with a license …」
  - 「While ISO does not currently provide licensed AI tools to you, this may change in the future as the Central Secretariat reviews and tests available options. For any publicly available tool that is not licensed to you by ISO, you may only use the tool to inspire creativity and guide research.」→ 2025-03 時点で、ISO は AI ツールを提供していない（半年より古い。現在も同じかは未確認）。
  - 「Do not use images or text created by generative AI in any ISO content, either internally or externally.」
  - [JSA（日本規格協会）: Guidance on use of AI for ISO committees（英和対訳）](https://webdesk.jsa.or.jp/pdf/dev/md_6594.pdf)
- 前回の 04 にある「IEC・ISO の著作物を、ライセンスのない AI ツールに入力しない」の IEC/ISO 共通の指針は、検索要約のみで、原文は今回も取得できていない（iso.org の配信 URL は 403）。
- ISO のライセンス条項（【検索要約のみ】。iso.org は 403 で取得不可。資料に書く前に原文確認が必要）
  - 無償閲覧版（No-Cost Access – View Only）の契約: AI・機械学習・類似の計算目的での利用、テキストデータマイニング、スクレイピング、AI の学習・ファインチューニング・評価を禁じる。EU 指令 2019/790 第 4 条を含む法定のデータマイニング例外の適用を認めない（opt-out）— [ISO: End Customer Licence Agreement (No-Cost Access – View Only)](https://www.iso.org/home/store/no-cost-access-cla.html)
  - オンライン閲覧プラットフォーム（OBP）の規約: 埋め込み、プロンプト、AI での問い合わせ・比較を、別の許諾がない限り制限する、との要約— [ISO: Online Browsing Platform Terms of Use](https://www.iso.org/home/store/iso-obp-terms.html)
  - これらは閲覧用のサービスの規約で、ISO ストアで購入した PDF の条件ではない。購入 PDF の条件は未確認。
- リセラー PECB（ISO/IEC 規格の認定販売者）のストア規約。原文確認【原文確認】。日付は規約ページに明示なし（「effective date」への言及はある）。
  - 「2. Prohibition on Artificial Intelligence and Machine Learning Uses You must not access, upload, use or process any Standard, in whole or in part, for or in connection with any artificial intelligence, machine learning or analogues computational purpose, unless separately authorized in writing by PECB. This prohibition includes, without limitation: Text and data mining, training or fine-tuning of machine learning or evaluation of machine learning or large language models, automated content extraction, vectorization, embedding, transformation, or any other computational processing of Standard content.」
  - 「This restriction reflects a condition under which Standards are made available to PECB, and PECB passes it on to you accordingly. Purchasing or accessing a Standard through the PECB Store does not grant you any right or license, express or implied, for any AI, Machine Learning, or analogous computational purpose.」
  - 「vectorization, embedding」を明示している点が、RAG の索引化に直接当たる。この条件は「ISO/IEC の規格が PECB に提供される条件」とされているので、ISO 側の条件も同趣旨と推測できるが、ISO 自身の購入条件の原文は未確認。
  - [PECB Store Customer License Agreement](https://pecb.com/en/about/pecb-store-customer-license-agreement)
- MISRA: 公式の AI 利用方針・規格書の AI 入力に関する方針は見つからなかった。MISRA C:2025 の内容として、LLM などによるコードは「自動生成コード」に当たらず、手書きと同じルール適用が必要、とツールベンダー（Qt、Parasoft）が説明している（【二次】【検索要約のみ】。MISRA 自身の文書は未確認）。これは「規格書を AI に入れてよいか」ではなく「AI が生成したコードの扱い」。— [Qt Axivion: MISRA check](https://www.qt.io/quality-assurance/axivion/misra-check?hsLang=ja-jp)、[Parasoft ブログ](https://parasoft.com/blog/misra-c-2025-rust-challenges/)
- JSA（日本規格協会）: JIS 規格の AI 利用・テキストデータマイニングに関する利用規約は、検索では見つからなかった。JSA の 2026-06 の方針説明に、ISO/IEC 規格を JIS にする生成 AI 翻訳システムの試行が入っているとの要約がある（【検索要約のみ】。JSA が自ら AI を使う話で、利用者への許諾ではない）。
- 標準化団体が提供する AI 付きの公式アクセス: ISO の委員会向け指針は「現時点では提供していない」と述べる（2025-03 時点）。それ以後の提供は見つからなかった。

### Inferences
- 購入した規格 PDF を社内の RAG に入れてよいかは、購入元の契約で決まる。ISO 系の規格は、少なくとも PECB 経由では、ベクトル化・埋め込みを含めて明示的に禁止されている。資料では「規格書を RAG に入れる前に、購入元のライセンスを確認する」にとどめ、規格書そのものを索引化する構成は勧めない。
- 規格の要点を自社の内部規約にまとめた文書は、規格書とは別の文書として扱えるが、転載・翻案に当たるかは条件次第（PECB の規約は derivative work の作成も禁じる。同規約の原文に「modify, adapt, translate, or create any derivative work」がある）。
- ISO の指針は「ISO の委員会の参加者向け」で、一般の購入者への法的拘束力は別。引用するときは、対象を取り違えない。

### Gaps
- ISO ストアで購入する PDF の利用条件（AI の項）。iso.org の原文取得不可。
- IEC のウェブストアの規約、IEC の AI 方針の原文。
- MISRA の著作権表示・AI 方針の原文、JSA の規格利用規約。
- ISO が 2025-03 以降に AI ツールを提供したか。

## 3. 日本メーカーの RAG 事例（仕様書・設計書・不具合記録・試験仕様）

### Takeaway
直近3か月で原文確認できた一次情報は、日立ソリューションズ・テクノロジーの製品発表（2026-10-30）で、RAG の失敗要因（表・図の欠損、文脈の断絶）と対策（構造化、キーワード検索併用、回答前の再検証）を自社で述べている。メーカー自身の事例で、精度の測定値や失敗の記述がある一次情報は、今回ほとんど見つからなかった。トヨタ（AWS Summit の講演記事、2025-07）が数値付きの導入効果を述べる。製造業の品質部門が生成 AI の回答精度を課題とする記述は、IVI の白書（2026-08-01）にある。

### Cited Findings
- 日立ソリューションズ・テクノロジー「設計書・図面の意味を損なわずAIで活用可能なナレッジへ変換する『RAG管理ソフトウェア』を販売開始」（2026-10-30、アットプレス配信の同社プレスリリース。【原文確認】。メーカーではなく、IT ベンダーが製造業向けに販売する製品の発表で、導入事例ではない）— [アットプレス: 株式会社日立ソリューションズ・テクノロジー プレスリリース](https://www.atpress.ne.jp/news/645310)
  - 対象文書: 「社内に眠る設計書や手順書、障害対応記録などの複雑な技術文書」
  - 従来の RAG の問題: 「従来の一般的なAI文書検索（RAG）システムでは、ドキュメントを機械的に分割して読み込むため、章・節の文脈が途切れ、図や複雑な表のデータ構造が壊れてしまうという課題がありました。その結果、LLM（大規模言語モデル）へ不完全な情報が渡され、AIが誤った回答（ハルシネーション）を生成したり、重要な数値を見落としたりする原因となっていました。」
  - 方法: 図の内容の要約、ページをまたぐ表の結合、章節の階層の維持。「言葉のニュアンスまで捉える検索技術と、従来のキーワード検索を組み合わせた上で、『見つけてきた資料が本当に正しいかをAIがもう一度精査する仕組み』を組み込んでいます」
  - 今後の計画: Agentic RAG、Graph RAG への拡張（現時点では未提供）。
  - 精度などの数値の記載はない。「抑制に貢献します」という表現にとどまる。
  - 補足: 製造業向け製品の発表は、ベンダーの自己主張で第三者検証はない。ただし、「表と図の構造が壊れる」「キーワード検索を併用する」という設計の考え方は、本資料の 01〜05 の調査結果と整合する。
- トヨタ自動車: AWS Summit Japan 2025（講演 2025-06-25〜26）の講演を編集した ITmedia の記事（2025-07-09、【二次】だが講演者の発言を引用する報道。原文確認は文字化けを補正して実施）— [ITmedia エンタープライズ: トヨタが直面した生成AIの限界 克服目指し業務特化型RAG SaaSを構築](https://www.itmedia.co.jp/enterprise/articles/2507/09/news024.html)
  - 「過去に実施されたPoC（概念実証）でRAGは有望な成果を見せたものの、実際に業務で活用するとなれば幻覚（ハルシネーション）による誤情報の排除と、根拠の提示が欠かせない。」
  - 効果: 「工数を前年比34％削減する成果が得られた」（記事の記述）。対象は販売店からの問い合わせを支える部門と記事にあるが、本文の詳細は文字化けの補正が不完全で要再確認。
  - 「実際に20以上のプロジェクトでRAGを利用していますが、環境は1つのみ。これにより、コストやオペレーション負荷を20分の1に抑えられた」（時津氏の発言として記事に引用）
  - 設計: ユーザーが「AI の回答をそのまま信じない」よう、根拠を提示し、回答を確認する UI を作り込んだとの記述がある。
  - 半年より古い（2025-07）。製造部門の設計書ではなく、顧客対応業務の事例。
- IVI（インダストリアル・バリューチェーン・イニシアティブ）「製造業における生成AI利活用」白書 Vol.12（2026-08-01 発行、【原文確認】。企業の事例の集成で、IVI 会員の見解を含む。一次の技報ではない）— [IVI 白書 PDF](https://iv-i.org/wp-content/uploads/2026/08/IVI_ASG-025_White-paper.pdf)
  - 設計支援・品質管理・保守の活用例として、「過去設計の類似事例検索（RAG 活用）」「過去不良情報を元に改善案を生成（RAG＋専門チューニング）」「過去保全履歴から予防保全案を提示」を表にしている。
  - 反証・課題: 「RAG に登録する情報に品質管理に関係するようなかなり秘匿性の高い情報の場合とても気になる、というのが現場の意見であると考える。」
  - 反証・課題: 「製造業の 10 のマイナス 6 乗レベルの品質管理をもとめる製造業の品質管理と、そもそも 8 割の回答が正解で良くできているとみなされる生成 AI の相性の悪さとなる。」「RAG に登録してない文書への回答精度についても品証部門は試験を実施する」
  - 回答に再現性がない点も、品質保証の試験との相性が悪いとして述べている。
  - 個別の会社名・数値は、この箇所では示されていない。
- 東芝（東芝レビュー Vol.81 No.2、2026-03）: 東芝デジタルソリューションズが、RAG の検索精度向上のための文書選別技術を発表している（機器名や機能名を文書登録時に付与し、検索時に密集部分を使う）との検索要約。PDF のフォントが読み取れず原文は確認できなかった【検索要約のみ】— [東芝レビュー 2026年3月 PDF](https://www.global.toshiba/content/dam/toshiba/jp/technology/corporate/review/2026/02/5-4.pdf)
- パナソニック コネクト: 2024 年から RAG を使い、社内文書、図面、仕様書と生成 AI を連携させ、2026 年から統合データ基盤と連携する実装フェーズに入る。図面と設計仕様書を照合する「Manufacturing AI エージェント」を社内で使い始めたという記事（【二次・検索要約のみ】）— [Ledge.ai](https://ledge.ai/articles/panasonic_connect_connectai_ai_agent)
- デンソー: 社内文書検索の事例は見つからなかった。デンソーテンの車載エッジ向け省メモリ RAG（2026-06-16）は、開発文書の検索ではなく車載機能の技術（【検索要約のみ】）。
- 日立（本体）、富士通、NEC、ルネサス、ソニー、オムロン、横河電機: 今回は検索していない／見つからなかった。
- 日本精工（品質トラブル約 4000 件）と三菱電機の事例は 05 に既出。ここでは繰り返さない。

### Inferences
- 一次情報で「表・図の構造が壊れる」「キーワード検索と併用する」「根拠を提示し、人が確認する」という3点が、日立ソリューションズ・テクノロジー、トヨタ、三菱電機（05）で共通している。
- 「RAG をやめた、または効果がなかった」という日本メーカーの一次情報は見つからなかった。反証として使えるのは、IVI の白書にある品質保証との相性の問題と、RAG に登録する情報のセキュリティの懸念の2点。
- 日本メーカーの組み込み開発（C、マイコン）の仕様書・試験仕様書に特化した公開事例は見つからなかった。

### Gaps
- 技報・技術ブログで、設計書・不具合記録・試験仕様書の RAG の精度の測定値を示したメーカーの一次情報。
- 東芝レビューの原文（PDF のフォント）、パナソニック コネクトの一次リリース、トヨタ講演の元の資料。
- 直近3か月（2026-09-13 以降）の日本メーカーの一次情報。日立ソリューションズ・テクノロジーの発表（2026-10-30）が唯一。
- 検索の回数制限により、各社の技報サイトの直接検索（デンソー、日立評論、富士通、NEC 技報など）は行っていない。

## 全体の補足（出典の鮮度）
- 直近3か月（2026-09-13 以降）: ST のコミュニティ投稿（2026-11-03、11-12、11-30）、日立ソリューションズ・テクノロジー（2026-10-30）。
- 半年以内: Veecle（2026-08-13、二次）、IVI 白書（2026-08-01）、東芝レビュー（2026-03、要約のみ）。
- 半年より古い: Microchip（2025-11-06。2026-08-13 の Veecle が掲載を確認したが、Microchip の現行ページは未確認）、ISO の指針（2025-03、ISO は AI ツールを提供していないという記述が現在も成り立つかは未確認）、トヨタ（2025-07）。
- 本調査で取得できなかった一次ページ（microchip.com、iso.org、docs.nordicsemi.com、st.com 本体）は、資料に書く前にブラウザで確認すること。
