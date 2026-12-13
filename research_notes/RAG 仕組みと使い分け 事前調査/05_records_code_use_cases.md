# 組み込み開発の3つのユースケース（不具合記録・ソースコード・試験仕様/結果）での RAG と他手法の適合性

調査日: 2026-12-13。凡例: 【一次】= 組織の公式発表・論文原文・公式ドキュメント。【二次】= ブログ・報道・検索要約。【個人】= 個人の発言。
注意: 本調査はツール数の制限のため、WebFetch（要約モデル経由）で確認できた範囲のみ「確認済」とした。引用は WebFetch が返した原文断片で、逐語確認が不十分なものは「要原文再確認」と明記した。

## 1. 不具合報告・障害記録（過去の類似不具合と原因の検索）

### Takeaway
国内製造業の実例は、「全文検索（Elasticsearch・n-gram・類義語辞書）＋ベクトル検索＋LLM」の併用が中心で、純粋な埋め込み RAG 単独の事例ではない。三菱電機はソフトウェア障害検索で、まず Elasticsearch/n-gram 検索を Redmine プラグインとして実装している。埋め込みによる重複不具合検出の研究は 2025〜2026 年も続くが、「どの検索器が勝つかは事前に予測できない」という結果もあり、併用が妥当。

### Cited Findings
- 三菱電機技報は、ソフトウェア開発向けの類似不具合検索を「Elasticsearch や n-gram などの自然言語処理を用いて、単語又は自然文を基に類似する過去の障害情報を検索するシステム」として開発したと述べる。類義語辞書、複数カラム切替、n-gram と単語の重みづけ、ハイライト、完全一致検索も実装。Redmine のプラグインにして「閲覧権限の制御や、追加のハードウエアリソースを抑えた低コストでの導入」を実現した。【一次・企業技報】 [三菱電機技報 2025年9月号「生成AIを活用した社内技術文書検索システムの構築と展開」](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2025/2509106.pdf)（PDF メタデータの更新日 2025-09-10。公表日は技報 2025 年 9 月号。PDF を自分で取得し pdftotext で原文確認済）
- 同技報は、課題として「時間が経（た）つにつれて情報が肥大化・複雑化・老朽化し、ブラックボックス化しやすくなる」と述べる。また、図3「類似障害検索の生成AI活用のメカニズム」では、質問のベクトル化 → 「ベクトル＋テキスト検索」（Elasticsearch）→ LLM、という流れが示されている（図中の語。本文の詳細は要再確認）。【一次】同上
- 同技報の全体は、RAG 基盤 "Metriever" を全社展開し、「ファインチューニングにかかる膨大なコスト」を避けるため RAG を採用したと述べる。効果は「情報探索時間の削減、手戻りの抑制」とあるが、本文確認の範囲では数値は見つからなかった。【一次】同上
- 日本精工は、過去の品質トラブルデータ約4000件を対象にした社内向け生成AIアプリを 2025 年 6 月に運用開始と発表。応答は約30秒、ハルシネーション対策として自社専用環境と AI 管理・運用ルールを整備。検索方式の技術詳細（ベクトルかキーワードか）は記事に詳述なし。【二次・報道（MONOist 記事、日付 2025-07-04）。WebFetch が文字化けのため要約。原文引用は未確認】 [MONOist 製造IT導入事例](https://monoist.itmedia.co.jp/mn/spv/2507/04/news065.html)
- 論文: 重複不具合報告検出で、LLM 埋め込みと古典的単語埋め込みを比較し、複数 LLM の組み合わせが個別モデルを上回り recall-rate@k は 68%〜74%（Ammu ら、CMC 2025, 83(1), 435–453）。【二次・検索要約。論文原文は未確認】
- GPTrace: ファズで得たクラッシュの重複排除に LLM 埋め込み＋クラスタリング。"The deduplication results produced by GPTrace show a noticeable improvement over hand-crafted stack trace comparison methods."（30万件超の入力、50 ラベル、14 ターゲットで評価）。【一次・arXiv、2025-12-01、ICSE'26 とされる点は未確認】 [GPTrace: Effective Crash Deduplication Using LLM Embeddings (arXiv:2512.01609)](https://arxiv.org/abs/2512.01609)
- 課題管理システム側: GitHub MCP server は `search_issues`（自然言語クエリ）、`list_issues`（状態・ラベル等のフィルタ）、`issue_read` などの issues ツールを提供する。重複検出ツールは機能フラグで制限されている。【一次・公式 README、日付なし】 [github/github-mcp-server](https://github.com/github/github-mcp-server)
- Redmine/Jira の MCP サーバーは今回確認できなかった（Gaps）。

### Inferences
- 不具合記録は短い自由文＋ステータス・機種・原因分類などの構造化項目が混在する。三菱電機の例から、「語句の完全一致・類義語・構造化項目での絞り込み」と「意味的類似」を併用するのが現実的で、埋め込みだけに頼る根拠は今回の一次情報には無い。
- 不具合管理が GitHub Issues や Redmine なら、MCP 経由で検索 API を直接使う手段が、インデックス作成なしで試せる最小構成になる（要検証）。

### Gaps
- 不具合記録に対する埋め込み RAG の失敗・不要だった事例（反証）は見つからなかった。
- 重複不具合報告検出の 2026 年の論文（直近3か月）は未確認。Ammu ら論文の原文確認も未実施。
- 日本精工の検索方式と、三菱電機技報の図3の詳細と効果の数値は未確認。
- Jira（Atlassian 公式）・Redmine の MCP サーバー公式リポジトリは未調査。
- 過去トラ検索の他社公式発表（Co-Labo AI、新潟県工技総合研究所、静岡県資料等）は検索結果に出たのみで、原文未確認（ベンダーのプレスリリースは二次的な宣伝性に注意）。

## 2. ソースコード（大規模な既存 C コードベース：変数の変更箇所、影響範囲）

### Takeaway
ベンダーの一次情報は割れている。Cursor は「grep と意味検索の併用が最良」と自社評価で報告し、Claude Code 作者は「初期は RAG とローカルのベクトル DB を使ったが agentic search の方が概ね優れていた」と述べる。2026-11 の論文は「密検索の優位は評価設計に由来する面がある」とし、融合を勧める。C 言語や組み込みコードに限った証拠は見つからなかった。

### Cited Findings
- Cursor（公式ブログ、2025-11-06「Improving agent with semantic search」）: 「Achieving on average 12.5% higher accuracy in answering questions (6.5%–23.5% depending on the model)」。コード保持率は「agent code retention increases by 0.3% when semantic search is available」、「This effect increases to 2.6% on large codebases with 1,000 files or more.」。grep と併用で最良とも述べる（検索スニペット由来の語。原文の逐語は要再確認）。埋め込みモデルは、エージェントのセッションで LLM が付けた有用度ランキングに合わせて学習。【一次・ベンダー自社評価（Cursor Context Bench は内部ベンチ）。公表が6か月以上前（2025-11）のため、現在も同様かは未確認】 [Cursor: Improving agent with semantic search](https://cursor.com/blog/semsearch)
- Claude Code 作者 Boris Cherny の X 投稿（2026-02-01）: 「Claude Codeの初期バージョンではRAGとローカルのベクトルDBを使用していたが、agentic searchの方が概ね優れていることがすぐに判明した。」（日本語は Zenn 記事による訳。英語原文は未確認）。【個人の発言（Anthropic 社員だが公式発表ではない）。引用元は二次の Zenn 記事】 投稿 URL: https://x.com/bcherny/status/2017824286489383315 ／ [Zenn 記事](https://zenn.dev/knowledgesense/articles/d015f1b810c05a)
- Anthropic の公式ドキュメントでの「RAG を使わない」説明は未確認（検索では見つからず、二次ブログのみ。二次ブログは「更新が即反映される」「index の同期・プライバシーの問題がない」と説明するが、一次ではない）。
- GitHub Copilot / VS Code（公式ドキュメント）: `#codebase` は「Finds code that matches the meaning of your question, not just exact keywords.」「Semantic search requires an index so that it can run quickly, even on very large codebases.」インデックスが未完了でも、エージェントは「text search, grep, file search, and language intelligence」を使える。grep ツールは「Works without an index.」。ページ末尾の日付 12/9/2026（更新日と明記はない）。【一次・公式】 [VS Code Docs: How Copilot understands your workspace](https://code.visualstudio.com/docs/agents/reference/workspace-context)
- GitHub のドキュメントでは、GitHub 上のリポジトリは GitHub がインデックスを作る。GitLab やローカル等のリポジトリへの意味インデックスは、組織・Enterprise ではポリシーで既定は無効との記述が日本語ページにある（検索結果の要約。原文要再確認）。【一次・公式（未確認要約）】 [GitHub Docs: repository indexing](https://docs.github.com/ja/enterprise-cloud@latest/copilot/concepts/prompting-and-context/repository-indexing)
- 論文「Embeddings vs. Grep: Rethinking the Dense Advantage in Code Search」（arXiv 2611.20455、2026-11-16）: 「Expanding the query with LLM-written identifiers (generate-then-grep) helps BM25 far more than dense retrieval.」密検索の優位は BM25 に対する不公平な評価条件（例: ファイルのチャンク化）とクエリにコード固有の語が欠けることによると主張。「No method we tried predicts which retriever will win on a given query.」指針は、公平な語彙ベースの基準と比較する、BM25 と密検索を融合する、クエリにコードの語を足す、の3点。91 リポジトリ、PR は 2022〜2026。対象言語は Python、JavaScript、TypeScript、Go、Rust、Java で C は含まれない。【一次・arXiv、直近3か月】 [arXiv:2611.20455](https://arxiv.org/abs/2611.20455)
- コードグラフ系（検索結果の要約のみ。各論文の原文は未確認）: RANGER（arXiv 2509.25257、変数レベルのクロスファイル依存まで知識グラフ化）、CodexGraph（2408.03910、グラフ DB へのクエリをエージェントが書く）、Code Graph Model（2505.16901、SWE-bench Lite で Graph RAG により 43.00%）、GRACE（2509.05980、関数呼び出しグラフ）。【二次・検索要約。公表が6か月以上前のものが多く、現在の優位性は未確認】
- 他: 「Is Grep All You Need?」（arXiv 2605.15184、2026-05）は LongMemEval での比較で、grep が概ね高精度だが結果は harness に依存する（コード特化ではない）。ContextBench（arXiv 2602.05892）はコーディングエージェントの文脈検索を測るベンチ。【二次・検索要約】

### Inferences
- 変数の変更箇所や影響範囲のように識別子が明確な問いは、grep・LSP・呼び出し関係（コードインテリジェンス）の領域で、埋め込みの出番は「名前が分からない概念検索」に限られる（Cursor の docs 記述の分担は、検索要約による。要原文再確認）。
- GitHub Copilot では #codebase の意味検索と grep が併存し、インデックスなしでも grep で動く。C の組み込みコードで意味検索が効くかの証拠は無い。
- C の `#ifdef`・マクロ・関数ポインタ・レジスタ名による間接参照は grep や LSP でも追いにくいが、これに触れた一次情報は今回は見つからなかった（推測）。

### Gaps
- C 言語・組み込みコードベースに特化した RAG／grep の比較研究は見つからなかった。
- Anthropic 公式の「なぜ RAG ではないか」の一次記述、OpenAI Codex、Sourcegraph の公式記述は未調査。
- Cursor ブログの原文のうち、grep と併用に関する逐語引用は未確認。2025-11 の情報で、現在の Cursor の挙動は未確認。
- コードグラフ系の論文は原文未確認。C を対象にした呼び出しグラフ検索の証拠なし。
- ctags・LSP・clangd を使うエージェントの公式な根拠は未調査。

## 3. 試験仕様書・試験結果（Excel などの表）

### Takeaway
表形式データを通常のテキスト用チャンク化で RAG にすると、複数行ヘッダーやセル結合で構造が壊れる、という点は 2025-12〜2026-05 の論文で一致している。対策は、構造を保つチャンク化、SQL など構造化クエリへの振り分け、またはエージェントによる反復的なツール利用。試験項目の再利用検索に特化した一次情報は少なく、見つかったのは試験スクリプト生成の事例ベース推論の論文程度。

### Cited Findings
- SQuARE（arXiv:2512.04292、2025-12-03）: 「Multi-row headers, merged cells, and unit annotations break naive chunking」、固定 SQL ビューは一貫したスキーマのないファイルで失敗する。シート単位で構造の複雑さ（ヘッダー深さ・結合密度）を採点し、構造保持チャンク検索か、自動生成した関係表への SQL に振り分ける。単一戦略のベースラインと ChatGPT-4o を上回る（数値は未確認）。【一次・arXiv、公表6か月以内ではあるが 2025-12 のため、6か月超（2026-06-13 より前）に該当。後続研究（下記）と方向は一致】 [SQuARE](https://arxiv.org/abs/2512.04292)
- 「Structure-Aware Chunking for Tabular Data in RAG」（arXiv:2605.00318、2026-05-01）: 一般的な RAG のチャンク化はテキスト用で、CSV・Excel を扱うと性能が落ちると主張。行を key-value ブロックにした階層構造で分割する STC を提案。MAUD データセット（法務）で、ハイブリッド検索の MRR 0.3576 → 0.5945、BM25 のみで Recall@1 0.366 → 0.754。著者は、関連性判定が文字列一致の経験則で、512 トークンのみ、生成の評価なしという限界を述べる。【一次・arXiv、公表は6か月以上前】 [arXiv:2605.00318](https://arxiv.org/abs/2605.00318)
- FRTR（arXiv 2601.08741）は行・列・ウィンドウの多粒度索引、BRTR は反復的なツール呼び出しで検索を行う。【二次・検索要約のみ。原文未確認】
- 試験関連: 「Optimizing Case-Based Reasoning System for Functional Test Script Generation with LLMs」（arXiv 2503.20576）は、過去の試験意図とスクリプトの事例を検索して再利用する方式。「ground-truth scripts が検索事例にない関数を呼ぶことが多い」と指摘。「LLM-based Unit Test Generation via Property Retrieval」（arXiv 2410.13542）は、リポジトリ内の既存試験を関連メソッド経由で検索。【二次・検索要約。公表が2025年以前】
- 「機能に対する既存試験項目を、Excel の試験仕様から検索する」ことを直接扱う一次情報は見つからなかった。

### Inferences
- 試験仕様書は、列が決まった表（機能名・条件・期待値・判定）であることが多く、列による絞り込みや SQL・pandas のほうが、意味検索より確実に網羅できる可能性が高い（SQuARE の振り分けの考え方と整合。組み込み現場の試験表で実証した資料は無い）。
- Excel は CSV や Markdown に変換して直接読ませる、またはエージェントがスクリプトで検索する方法が考えられるが、一次情報での直接の裏付けは今回得られなかった。

### Gaps
- Excel の変換（CSV・Markdown）と LLM 精度の公式ドキュメント・研究は未調査。
- 試験仕様書・試験結果の RAG 事例（企業の公式発表）と失敗事例は見つからなかった。
- SQuARE の数値、論文 2603.06503・2609.20732（検索結果に出現。原文未確認）の内容は未確認。
- Microsoft の公式ドキュメントでの表データ RAG の推奨は未調査。

## 全体に関わる注意
- 「RAG が合う/合わない」を断定できる一次情報は、ユースケースごとに少ない。ベンダー評価（Cursor）は自社ベンチ、Cherny の発言は個人の投稿。
- 本調査では Atlassian/Redmine の MCP、Sourcegraph、OpenAI、Microsoft GraphRAG、Anthropic 公式の記述まで届いていない。必要なら追加調査が要る。
