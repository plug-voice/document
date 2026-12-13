# 組み込みソフトウェア開発の4つの文書での RAG と他の方法の使い分け

調査日: 2026-12-13。直近3か月は 2026-09-13 以降。
調査の限界: 検索と取得は十数回で打ち切った。取得できなかった一次情報（Microchip と ST の公式ページ、ISO と MISRA の AI 方針）は、各節の Gaps に書く。
凡例: 「確認済み」は取得したページの原文で確認した事実。「検索結果のみ」は検索の要約だけで原文を確認していない事実で、資料に書く前に原文を確認すること。

## 1. データシート・リファレンスマニュアル

### Takeaway
半導体ベンダーは、データシートなどの公開文書を意味検索で返す公式の MCP サーバーを提供し始めている（確認できたのは Espressif。Microchip と ST は検索結果のみ）。ただし、表・レジスタマップ・図に対する RAG の精度を示す一次情報は見つかっていない。公式の記述は「幻覚を減らす」止まりで、精度の数値はない。

### Cited Findings
- Espressif の公式ブログ（2026-04-08 公開、2026-06-10 更新。「Espressif Documentation MCP Server: Power Your AI Agents with Espressif Docs」）は、ドキュメント MCP サーバーが「Performs semantic retrieval against the latest Espressif documentation in English and Chinese. It returns the most relevant text fragments with source URLs.」と説明している（確認済み）— [Espressif Developer Portal](https://developer.espressif.com/blog/2026/04/doc-mcp-server/)
  - 対象文書は、チップ・モジュールのデータシート、テクニカルリファレンスマニュアル、ハードウェア設計ガイドライン、ESP-IDF のドキュメントなど。RAG という語は使っていない（確認済み）
  - 精度: 「Reduce hallucinations」と書くが、ベンチマークや第三者評価は示していない（確認済み）
  - 制約: 最新の ESP-IDF のみが対象で、古い版では「may return documentation that does not match your SDK version」。エージェントが MCP を呼ばず、学習データや Web 検索で答える場合がある。1ユーザーあたり 40 リクエスト/時、200 リクエスト/日（確認済み）
  - 取得専用で、コードの実行やファイルの変更はしない（確認済み）
- Microchip は MCP サーバーを発表した。プレスリリースの題は「Microchip Technology Unveils Model Context Protocol (MCP) Server to Power AI-Driven Product Data Access」（検索結果のみ。microchip.com は 403、nasdaq.com は 503 で原文を取得できなかった）— [Nasdaq 掲載のプレスリリース](https://www.nasdaq.com/press-release/microchip-technology-unveils-model-context-protocol-mcp-server-power-ai-driven)（公表日・本文の引用は未確認）
- ST は「STM32Cube for Agentic AI」を公開している。検索結果の要約では、スキルと MCP サーバーを含み、STM32 Sidekick（ST の製品文書から回答を生成するチャットボット）の MCP サーバーにも接続できる（検索結果のみ。原文は 503 で取得できず）— [ST: STM32Cube for Agentic AI](https://www.st.com/content/st_com/en/stm32-mcu-developer-zone/stm32-cube-for-agentic-ai.html)
- 研究（MDPI Electronics 15(11), 2301, 2026-05-26）は、データシートを対象にした RAG アシスタントを提案し、実在する18件の MCU データシート（6ファミリ）で評価した。同系列のデータシートの上位1位の一致は 13/18（72.2%、95% 信頼区間 49.1–87.5%）。PDF は PyPDFLoader で抽出し、図はプレースホルダに置換し、1000文字（重複200文字）でチャンク分割している。この論文は、表・レジスタマップの検索精度を評価していない（確認済み。論文自身の記述の要約）— [MDPI Electronics: Efficient Similarity-Based Datasheet Retrieval and Analysis Using RAG for Electronic Component Selection](https://www.mdpi.com/2079-9292/15/11/2301)
  - 反証: 通信系 SoC のファミリは 0/3。サンプルが小さく、ラベルは非盲検（確認済み）
- NVIDIA の技術ブログ（2025-07-23）は、PDF の抽出手法を比較している。表について「For tables, the VLM sometimes failed to capture the entire structure or omitted rows/columns.」と書く。専用パイプライン（表構造モデル + OCR で Markdown に変換）が VLM を全体で 7.2% 上回った（recall@5。データセットは DigitalCorpora 10K）（確認済み。一般文書のデータで、データシートではない。半年より古い）— [NVIDIA Technical Blog: Approaches to PDF Data Extraction for Information Retrieval](https://developer.nvidia.com/blog/approaches-to-pdf-data-extraction-for-information-retrieval)
- STM32 の PDF データシートから、デバイス ID、割り込み表、ピン配置、レジスタマップを決定的な処理で取り出す研究がある（検索結果のみ）— [eScholarship](https://escholarship.org/uc/item/32z0068j)
- Altium/Octopart の記事（2026-03）は、ローカル LLM でデータシートを抽出する取り組みで、エンジニアが最も必要とするのはレジスタマップだと述べている（検索結果のみ）— [Altium Resources](https://resources.altium.com/p/building-local-llm-datasheet-extractor-ic-driver-development)

### Inferences
- 公式の MCP が検索の形で提供されている（Espressif）ことは、データシートのような巨大な文書では全文を渡さず、検索して断片を返す方式が実際に使われている証拠になる。
- 一方、ベンダーが精度の数値を出していないこと、エージェントが MCP を呼ばない場合があることから、「RAG なら正確」とは言えない。レジスタ値のような誤りが許されない情報は、出典 URL を人が確認する前提になる。
- 表・レジスタマップは PDF 抽出で構造が崩れやすい（NVIDIA の記述）。ベンダー提供の機械可読データ（SVD ファイルなど）との併用は、本調査では確認していない。

### Gaps
- Microchip、ST の公式ページの原文（公表日、精度に関する記述）。403/503 で取得できなかった
- NXP、TI、Renesas、Infineon、Nordic の公式 AI アシスタント、MCP、llms.txt の有無。調査していない。Espressif の llms.txt は検索では見つからなかった
- レジスタマップ・図に対する RAG の精度を測った 2025-2026 の査読付き研究や arXiv 論文は見つからなかった（MDPI の論文は評価していない）
- データシートの全文を直接 LLM に渡す場合の精度の研究は調べていない

## 2. 社内の仕様書・設計書

### Takeaway
日本の製造業では、三菱電機が社内技術文書の RAG を全社展開している（技報に記載）。ただし設計書は表や階層構造が精度の課題になる。見出しで構造化した Markdown は、チャンク分割の単位として公式に使われている。

### Cited Findings
- 三菱電機技報 2025年9月号 論文06「生成AIを活用した社内技術文書検索システムの構築と展開」（PDF 作成日 2025-09-10）は、「社内特有の技術知識を大規模言語モデルに反映させるには，ファインチューニングにかかる膨大なコストが課題になる。そこで，生成AIに検索機能を組み合わせるRAGを採用し，必要な情報を取り出して回答生成に反映させるツール“Metriever”を開発して，全社への展開を進めている」と書く（確認済み）— [三菱電機技報](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2025/2509106.pdf)
  - 対象文書は「設計図書，品質情報，マニュアル，カタログ等」。処理に「図表の検出」の工程があり、「前処理条件やプロンプトの柔軟な設定，図表の取扱いなど，多様なユースケースに応じて，細かなカスタマイズが可能である」（確認済み）
  - ソフトウェア開発向けには、過去の障害を検索する類似不具合検索を、Elasticsearch と n-gram で作成している。つまり、RAG ではなく全文検索を使う用途も併用している（確認済み）
  - LSI 開発では、過去の設計資産（HDL コード）を RAG で検索して生成 AI に与え、設計基準を満たす HDL コードを生成する（確認済み）
  - 精度の数値や失敗事例は、この論文に記載がない（確認済み。短い技報のため）
- 日本情報処理学会系の FIT2025 の発表（F-027）は、表を含む設計書では従来手法で情報が正確に反映されにくいとして、表混在の設計書向けパーサーを提案している（検索結果のみ。取得は 403）— [FIT2025 F-027](https://www.ieice.org/publications/conference-FIT-DVDs/FIT2025/data/html/program/pdf/F-027.pdf)
- 早稲田大学のグループは、数百ページの仕様書から試験観点を抽出する手法を示し、既存の試験仕様書との一致率は全体で 94% と報告している（検索結果のみ。原文未確認）— [早稲田大学 PDF](https://www.waseda.jp/inst/smartse/assets/uploads/2026/09/01a35957192caa66c6c04405070a6b89.pdf)
- Anthropic の「Introducing Contextual Retrieval」（2024-09-19）は、「If your knowledge base is smaller than 200,000 tokens (about 500 pages of material), you can just include the entire knowledge base in the prompt that you give the model, with no need for RAG or similar methods.」と述べる（確認済み。半年より古い。モデルのコンテキストウィンドウの大きさは当時の前提で、現在の値は未確認）— [Anthropic Engineering](https://www.anthropic.com/engineering/contextual-retrieval)
- Azure AI Search には、文書のレイアウトを解析し、Markdown の見出し単位でチャンク分割する機能がある。また Markdown の解析モードは、見出し区切りの節ごとに1件の検索文書を作る（検索結果のみ。原文を取得していない。プレビューの記述あり）— [Microsoft Learn: Chunk and vectorize by document layout or structure](https://learn.microsoft.com/en-us/azure/search/search-how-to-semantic-chunking)

### Inferences
- 社内の仕様書・設計書は、量が多く、プロジェクトをまたいで検索する用途（過去の設計・障害の検索）で RAG が採用されている。1つのプロジェクトの仕様書が数百ページ以内なら、全文を渡す、または Markdown に分割してエージェントに必要なファイルを読ませる方法が成り立つ（Anthropic の記述からの推論。現在のコンテキスト上限での再確認が必要）。
- 見出しで構造化した Markdown は、チャンク分割の境界として使える（Microsoft の機能）。Markdown 化が検索精度を上げるという比較実験は見つかっていない。

### Gaps
- デンソー、パナソニック、日立、東芝、富士通、NEC、トヨタ、ルネサス、ソニーの一次情報（プレスリリース、技術ブログ）は調べられていない
- RAG が失敗した、または別の方法に置き換えた事例は見つからなかった
- 「Markdown 見出しでのチャンク分割で精度が上がる」ことを示す一次情報（比較実験）は見つからなかった

## 3. 規格書（通信プロトコル、MISRA C、ISO 26262 / IEC 61508）

### Takeaway
RAG に入れてよいかは、技術より著作権とライセンスで決まる。MISRA、ISO、IEC が AI での利用を明示的に認めた、または禁じた一次情報は、今回は取得できていない。ISO/IEC の委員会向けの指針は、著作権のある資料を未許諾の AI ツールに入力しないよう求めている。

### Cited Findings
- ISO と IEC の委員会参加者向けの AI 利用指針は、IEC・ISO の著作物を、ライセンスのない AI ツールに入力しないよう求める（検索結果の要約。原文の語は「Do not feed any IEC and/or copyrighted work, personal data, confidential information or other sensitive material into non-licensed AI tools and systems」。この引用は検索の要約内のもので、指針の原文は未確認）— [ISO 配信の文書（URL 要確認）](https://www.iso.org/sd/fetch/prVxpEjZ50919TGuRR4iMehU5JKFD9_JSatfXAIEuTLO0ciuu0qwbX_AcMfjwY2x)
  - これは標準化作業の参加者向けの指針で、購入した規格書を社内の RAG に入れてよいかを定めたものではない
- MISRA の AI に関する方針は、検索では見つからなかった。MISRA の刊行物には、複製や検索システムへの保存を禁じる著作権表示がある（検索結果の要約。MISRA AC INT の PDF）— [MISRA AC INT V2](https://misra.org.uk/app/uploads/2025/01/MISRA-AC-INT-V2.pdf)（AI への入力の可否は、この表示からの推論）
- 学術研究（arXiv 2506.23535）は、評価した LLM は明確なプロンプトでも MISRA 準拠のコードを生成できなかったと報告している（検索結果のみ。原文未確認。半年より古い）— [arXiv:2506.23535](https://arxiv.org/abs/2506.23535)

### Inferences
- 規格書の PDF を購入しても、社内の共有 RAG インデックスや外部の LLM への入力が許諾の範囲かは、規格ごとのライセンスで決まる。資料に書くときは「各規格のライセンス条件を確認する」までにとどめ、可否を断定しない。
- 規格の要点を自社の内部規約にまとめた文書（4章の用途）は、規格書そのものとは別の文書として扱える。ただし、転載にならないかは各規格の条件による。

### Gaps
- MISRA の公式な AI 方針、ISO の TDM（text and data mining）に関する立場、ISO/IEC が提供する AI 付きのアクセスの有無。取得できなかった
- IEC 61508 と ISO 26262 の著作権条項、通信規格（IEEE、IETF の RFC など）のライセンス。調べていない（RFC は公開文書だが、条件は未確認）
- 規格書を RAG に入れた実例と失敗例。見つからなかった

## 4. 社内の開発規約・手順書

### Takeaway
短く常に適用する規約は、RAG ではなく、カスタム指示や AGENTS.md に書くのが GitHub Docs の説明に合う。

### Cited Findings
- GitHub Docs「Custom instructions」（日付なし）は、「Customize GitHub Copilot responses to your preferences, project conventions, and organization requirements.」と書き、「create custom instructions that automatically provide this information to Copilot」と説明している（確認済み）— [GitHub Docs: Custom instructions](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
  - リポジトリ全体の指示は「apply to all requests made in the context of a repository」で、「they should be broadly applicable to most requests you will make in the context of the repository」。短い指示が有効で、「are most effective when they are short, self-contained statements」（確認済み）
  - `AGENTS.md` は「provide instructions to supported AI agents」。プロンプトファイルは「Unlike custom instructions, you choose when to use them in a chat.」（確認済み）
  - スキルを、カスタム指示の代わりに使う基準は、このページに記述がない（確認済み）
- パス別の指示（`.github/instructions/**/*.instructions.md`）は、対象のファイルに限って適用される。リポジトリ全体の指示と併用される。機能ごとに対応状況が異なる（検索結果のみ）— [GitHub Docs: Adding repository custom instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
- Anthropic の 200,000 トークン未満なら全文をプロンプトに入れる、の記述は、2章を参照（確認済み）

### Inferences
- 開発規約や手順書が短く常に適用されるなら、検索で必要な箇所を探す RAG の利点が小さい。常に読み込む指示ファイルに置くほうが、検索の取りこぼしがない。
- 長い手順書は、常時読み込みにするとコンテキストを使い続ける。使うときだけ読み込むスキルや、パス別の指示へ分ける判断になる。公式の使い分け基準は、今回の調査では見つからなかった。

### Gaps
- VS Code Docs、Anthropic の公式ドキュメントにある、規約をどこに置くかの推奨。取得していない
- 開発規約を RAG にして失敗した、または指示ファイルに置き換えた事例。見つからなかった
- 手順書の長さの目安（指示が長すぎると守られなくなる、という公式の記述）。未確認

## 全体の補足（出典の鮮度）
- 直近3か月（2026-09-13 以降）の出典は、確認済みのものでは見つかっていない。確認済みの出典のうち、半年以内は Espressif（2026-04、2026-06 更新）と MDPI（2026-05）。半年より古いのは、三菱電機技報（2025-09）、Anthropic（2024-09）、NVIDIA（2025-07）。
- 半年より古い出典が今も成り立つか: 三菱電機の記述は技報の刊行時点の事例で、現在の運用は未確認。Anthropic の 200,000 トークンの目安は、現在のモデルの上限で再確認が必要。NVIDIA の比較は、現在の VLM では結果が変わる可能性がある。
