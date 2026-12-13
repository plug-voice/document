# RAG と代替手段の比較・使い分け、2026年12月時点の動向

調査日: 2026-12-13。「確認済み」は今回、原文ページを取得して引用を確かめたもの。「未確認」は検索結果の要約だけで、原文を確かめていないもの（資料に書く前に原文確認が必要）。
注意: WebFetch は小型モデルによる要約を返すため、「引用」は取得ツールが返した文言である。一部は要約文が混ざるので、資料に載せる前にブラウザで原文を確認すること。

## 1. ベンダーは RAG と長いコンテキスト（全文投入）の使い分けをどう述べているか

### Takeaway
Anthropic（2024年9月）は「200,000 トークン未満ならナレッジベース全体をプロンプトに入れる」と述べた。Google は長いコンテキストを RAG の代替と位置づけるが、複数の needle では精度が落ちる、とも述べている。RAG が必要になる条件（規模、更新頻度、コスト、アクセス制御）を明示するのは主にベンダーのブログで、公式ドキュメントではない。

### Cited Findings
- Anthropic の Contextual Retrieval の記事に、全文投入の記述が今もある。公開日 2024-09-19（最終更新日は取得できず）。原文: "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material),"（続きの文言「プロンプトに全体を入れればよく RAG は不要」は今回の取得では引用が途中までしか返らず、続きは未確認）。組織の公式記事。 — [Introducing Contextual Retrieval（ページ題名: Contextual retrieval in AI systems）](https://www.anthropic.com/news/contextual-retrieval)
- 2024年9月の記述なので、6か月より古い。「200,000 トークン」は当時のコンテキストウィンドウの大きさに基づく。2026年の上限は別途確認が必要（検索結果の二次情報では「Anthropic が2026年3月に 100 万トークンのウィンドウを一般提供」。未確認）。
- Google（Gemini API）の Long context ページ（https://ai.google.dev/gemini-api/docs/long-context は 301 で https://aistudio.google.com/docs/long-context に転送。題名 "Long context"、日付なし）。組織の公式ドキュメント。
  - "Gemini's extensive context window invites a more direct approach: providing all relevant information upfront."（取得ツールの返答。RAG を小さいウィンドウへの回避策として説明している、との要約）
  - "Matching prefixes receive a 95% input token discount with no storage fees and no cache lifecycle code."（Gemini 4 モデルの暗黙キャッシュ。プレフィックスが 4,096 トークン以上のとき）
  - "Performance can vary to a wide degree depending on the context."
  - needle-in-a-haystack は単一 needle の結果で、複数 needle では "the model does not perform with the same accuracy."
  — [Long context](https://aistudio.google.com/docs/long-context)
- Progress（ベンダー。Agentic RAG 製品を販売）のブログ、Adam Bertram、2026-09-30。個人（ベンダー所属）の見解で、資料の根拠には使えない。参考として: "The length where accuracy holds up, called effective context, is often a fraction of the advertised window." / "Send one percent of what you store and you move a hundred times fewer tokens." / 全文投入が向く条件: "what you store is small and stable, and the answer connects clues scattered across all of it." — [Do Agents Still Need RAG with Million-Token Context Windows?（二次・ベンダーブログ）](https://www.progress.com/blogs/do-agents-still-need-rag-with-million-token-context-windows)

### Inferences
- 全文投入が向く条件（規模が小さい、内容が安定、全体にまたがる推論）と、RAG が向く条件（大規模、更新が多い、問い合わせ数が多い、権限管理）は、ベンダーの一次情報では Anthropic（2024）と Google の記述に限られる。組み込み開発の読者向けには「仕様書数十ページ程度は全文投入、大量の過去資料は検索」と整理できる。

### Gaps
- OpenAI の公式ドキュメント（File search、Retrieval）の RAG 対 長いコンテキストの記述は、今回の調査では取得していない。
- Anthropic の最新の公式ドキュメント（2026年）で全文投入と RAG の使い分けを述べたページは見つけていない。
- Anthropic の「200,000 トークン」の一文が 2026年12月時点で記事に残っているかは、ページ取得で確認できた範囲では「残っている」が、更新日が不明。

## 2. コーディングエージェントは検索にどの方式を使うか（Claude Code はベクトルインデックスを使わないか）

### Takeaway
Claude Code が grep、glob によるエージェント検索（agentic search）を使うことは、公式ドキュメントと Anthropic のエンジニアリング記事で確認できた。「ベクトルインデックスを使わない」と明言した Anthropic の公式ページは、今回は見つけていない。一次に近い証言は Claude Code 作者 Boris Cherny の個人の投稿（2026-02-01、原文未確認）。Cursor は埋め込みインデックスを自前で構築し、grep と併用する方が精度が高いと測定している。GitHub Copilot はリポジトリをインデックスする。

### Cited Findings
- Claude Code の公式ドキュメントは、検索ツールを「パターンでファイルを探す、正規表現で内容を検索する」と説明している。インデックスや埋め込みへの言及は、取得したページにはない。更新日なし。組織の公式ドキュメント。"Search | Find files by pattern, search content with regex, explore codebases" / "Claude decides what each step requires based on what it learned from the previous step" / "MCP tool definitions are deferred by default and loaded on demand via tool search, so only tool names and server instructions consume context until Claude uses a specific tool." / "Skills load on demand. Claude sees skill descriptions at session start, but the full content only loads when a skill is used." / CLAUDE.md は "project-specific instructions, conventions, and context that Claude should know every session" — [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- Anthropic のエンジニアリング記事（2025-09-29、組織の公式）。取得ツールの返答: Claude Code は "CLAUDE.md files load up front" で、"primitives like glob and grep allow it to navigate its environment and retrieve files just-in-time." — [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Boris Cherny（Claude Code 作者、個人の投稿）の 2026-02-01 の X 投稿。日本語訳の引用: 「Claude Codeの初期バージョンではRAGとローカルのベクトルDBを使用していたが、agentic searchの方が概ね優れていることがすぐに判明した」。原文の英語は未確認。元投稿 URL（Zenn 記事が示すもの）: https://x.com/bcherny/status/2017824286489383315 — 二次情報: [Zenn（knowledgesense）](https://zenn.dev/knowledgesense/articles/d015f1b810c05a)
- Cherny が2025年5月の Latent Space ポッドキャストで、初期版が Voyage 埋め込みの RAG を使っていたと話したという記述は、二次ブログ（要約）のみ。未確認。
- Cursor（組織の公式ブログ）、"Improving agent with semantic search"、2025-11-06。取得ツールの返答: "Achieving on average 12.5% higher accuracy in answering questions (6.5%–23.5% depending on the model)." A/B テストでセマンティック検索ありのグループは code retention が 0.3% 上がり、1,000 ファイル以上のコードベースでは 2.6%。"we've trained our own embedding model and built indexing pipelines for fast retrieval." grep とセマンティック検索の併用が最良。6か月より古い（2025-11）ため、最新の Cursor ドキュメントで確認が必要。ドキュメント側（https://cursor.com/docs/agent/tools/search.md）に同様の記述があるとの検索結果要約（未取得）。 — [Improving agent with semantic search](https://cursor.com/blog/semsearch)
- turbopuffer（ベクトル DB ベンダー、利害関係あり）の Kuba Rogut の発表、AI Engineer Europe 2026（日付なし）。50 タスクの ContextBench で、ファイル precision は素の Claude Code 65%、ウィンドウ読み込み＋セマンティック検索 87%。素の Claude Code のファイル recall は 49%で最高。grep 側の勝ちが 7 タスク、セマンティック検索側が 8 タスク。例示トレースで grep と読み込みの反復 6,314 トークン、インデックス済みチャンクの取得 424 トークン（平均ではなく1例）。 — [Benchmarking semantic code retrieval on Claude Code（二次・ベンダー発表）](https://ai.engineer/talks/zKk7sDMGDEQ-benchmarking-semantic-code-retrieval-on-claude)
- GitHub Copilot（組織の公式ドキュメント、日付なし）: "the repository is automatically indexed to improve context-enriched answers to your questions about the code's structure and logic." Copilot cloud agent は "uses semantic code search to find relevant code based on meaning." 初回のインデックスは大規模リポジトリで最大 60 秒。GitHub 以外のリポジトリの VS Code ワークスペースインデックスは "This feature uploads your data to GitHub to make it searchable." 既定で無効、Business/Enterprise はポリシーで有効化。 — [Indexing repositories for GitHub Copilot](https://docs.github.com/en/copilot/concepts/context/repository-indexing)
- Cognition（Windsurf を2025年7月に買収と二次情報）の SWE-grep、SWE-grep-mini: 1ターンに 8 個の並列ツール呼び出し（grep、glob、読み込み）、4 ターン。検索結果の要約のみ。原文（https://cognition.ai/blog/swe-grep は 301 で https://cognition.com/blog/swe-grep）は未取得。
- OpenAI Codex CLI が ripgrep を使い埋め込みインデックスを持たないという記述は、第三者ブログのみ（二次、未確認）。OpenAI の公式の記述は未取得。
- 2026年の研究: Cao ら「Coding Agents are Effective Long-Context Processors」arXiv:2603.20432、2026-03-20。コーディングエージェントにテキストをファイルシステムに置いて処理させると、"outperform published state-of-the-art by 17.3% on average"（取得ツールの要約）。意味検索やウィンドウ拡大の代替として、コーディングエージェントへの委任を提案。 — [arXiv:2603.20432](https://arxiv.org/abs/2603.20432)

### Inferences
- grep 型と埋め込み型の優劣は、タスクと規模で分かれる。公表された測定は Cursor（併用が最良）と turbopuffer（ベクトル DB ベンダー）で、いずれも埋め込み側に利害がある。中立の2026年ベンチマークは見つけていない。
- 組み込み開発（C 言語、数百〜数千ファイル）では、識別子が決まっているので grep が効く。曖昧な自然言語の問い合わせには意味検索が効く、とまとめられるが、これは推論であり出典はない。

### Gaps
- Claude Code が「インデックスを持たない」と述べた Anthropic の公式ページ、Cherny の投稿の英語原文、日付の確認ができていない。
- Sourcegraph の公式な記述（context compare ページが検索結果に出たが未取得）、OpenAI Codex の公式な記述、Cognition の原文は未取得。
- 2026年の grep 対 埋め込み検索のベンチマーク（Codex CLI の core bench を扱うブログが検索結果に出たが二次で未取得）は未確認。

## 3. エージェンティック RAG（agentic retrieval）とは何か、従来の RAG との違い

### Takeaway
Microsoft Learn は、agentic retrieval を「複雑な質問を LLM がサブクエリに分解して並列に実行し、再ランクして統合する複数クエリのパイプライン」と定義し、従来の単一クエリより遅延が増えると明記している。

### Cited Findings
- Microsoft Learn（組織の公式）、"Agentic Retrieval Overview - Foundry IQ (Azure AI Search)"、更新日 2026-11-24。"In Foundry IQ (Azure AI Search), agentic retrieval is a multi-query pipeline designed for complex questions posed by users or agents in chat and copilot apps. It's intended for retrieval-augmented generation (RAG) patterns and agent-to-agent workflows." / "Can use LLM-based query planning to break down a complex query into smaller, focused subqueries for better coverage" / "Runs subqueries in parallel. Each subquery is semantically reranked" / "Agentic retrieval adds latency compared to a single-query pipeline, but it handles query complexity that a single query can't." / 課金は従来が "Query based"、agentic が "Token based"。GA の REST API は `2026-10-01`。 — [Agentic Retrieval Overview](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview)
- 同ページ: エンドポイントとして "retrieve action or MCP endpoint" でナレッジベースを照会できる（MCP が検索の経路になる実例）。
- Progress のブログ（二次・ベンダー）は、検索で絞ってから推論する2段構成を主張。

### Inferences
- 「エージェンティック RAG」には少なくとも2つの意味がある。(1) Azure のように、検索パイプラインの内部で LLM がクエリを分解する。(2) エージェントがベクトル検索ツールを繰り返し呼ぶ。資料では区別して書くのがよい。(2) の公式定義（LlamaIndex、OpenAI など）は今回取得していない。

### Gaps
- OpenAI、LlamaIndex の公式な定義は未取得。

## 4. コンテキストエンジニアリングは検索をどう位置づけるか

### Takeaway
Anthropic は、事前計算した埋め込み検索（pre-inference time retrieval）と、エージェントが実行時に取得する just-in-time の2方式を対比し、ハイブリッドが向く場合を挙げている。

### Cited Findings
- Anthropic Engineering、"Effective context engineering for AI agents"、2025-09-29（6か月より古い。最新の Claude Code ドキュメントで grep、glob と CLAUDE.md の先読みは今も同じ。上の節2を参照）。取得ツールの返答:
  - "Rather than pre-processing all relevant data up front, agents built with the “just in time” approach" はファイルパスなどの軽量な参照を保持し、実行時にツールで取得する。
  - "many AI-native applications employ some form of embedding-based pre-inference time retrieval to surface important context"
  - "The hybrid strategy might be better suited for contexts with less dynamic content, such as legal or finance work."
  - "Studies on needle-in-a-haystack style benchmarking have uncovered the concept of context rot."
  — [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- 常時読み込み（CLAUDE.md、AGENTS.md）と必要時読み込み（スキル、MCP ツール定義）の区別は、Claude Code の公式ドキュメント（節2の引用）で確認済み。
- GitHub Copilot 向けのカスタム指示とスキルの公式な説明は、今回取得していない。

### Gaps
- 2026年の Anthropic の新しい記事（context engineering の続報）は検索していない。

## 5. 長いコンテキストの限界

### Takeaway
入力が長くなるほど性能が下がることは、Chroma の研究（2025-07）と Google の記述で裏づけられる。ただし Chroma は2025年7月の研究で、6か月より古く、最新モデルで同じかは未確認。

### Cited Findings
- Chroma（ベクトル DB ベンダー）の研究、"Context Rot: How Increasing Input Tokens Impacts LLM Performance"、2025-07-14、Kelly Hong、Anton Troynikov、Jeff Huber。"model performance varies significantly as input length changes, even on simple tasks." / "Across all experiments, model performance consistently degrades with increasing input length." — [Context Rot](https://www.trychroma.com/research/context-rot)（https://research.trychroma.com/context-rot は 301 で転送）
- Google は複数 needle で精度が落ちると述べる（節1）。
- 検索結果の要約（未確認）: SagaScale（arXiv 2601.09723）は、全文投入が単一ラウンドの RAG や反復的な agentic RAG を大きく上回る場合があるとする。arXiv 2602.16069 は、エージェントの軌跡が約 20k トークン未満に収まるので、コーディングの成績は長いコンテキストの能力を示さない、と論じる。「The Token Tax of Epistemic Accuracy」（2026-06）は、長いコンテキスト 73.1% 対 意味検索 RAG 65.4%、クエリあたり 26 倍のトークンと報告（ブログ経由のみで論文未確認）。

### Gaps
- 2026年9月以降の長いコンテキストの劣化に関する一次研究、トークン単価の公式の数字は未取得。

## 6. MCP を検索の経路として使う

### Takeaway
MCP は LLM アプリと外部のデータ源・ツールをつなぐ標準プロトコルで、検索専用ではない。ベクトル DB や Azure AI Search が MCP 経由で検索を提供する例がある。

### Cited Findings
- MCP 仕様（版 2026-07-28）: "MCP provides a standardized way to connect LLMs with the context they need." サーバーの機能は Resources（"Context and data, for the user or the AI model to use"）、Prompts、Tools（"Functions for the AI model to execute"）。拡張に "Skills over MCP"（"Rich, structured instructions for agent workflows, discovered and consumed through MCP"）がある。 — [Specification](https://modelcontextprotocol.io/specification/latest)
- Azure AI Search のナレッジベースは MCP エンドポイントで照会できる（節3）。
- Claude Code は MCP ツール定義を既定で遅延読み込みし、使うまでは名前だけがコンテキストを消費する（節2）。
- Zilliz の claude-context-mcp（セマンティックコード検索を MCP で追加）は検索結果要約のみ（未確認、ベンダー）。

### Gaps
- ベクトル DB ベンダーの公式 MCP サーバーのドキュメント（Pinecone、Qdrant など）は未取得。

## 7. 支持と反証の証拠の整理（「RAG は不要」対「RAG は必要」）

### Takeaway
「RAG は死んだ」という論調は個人ブログが中心で、組織の公式見解としては見つかっていない。多くは「素朴な RAG が廃れ、ハイブリッドになる」と述べる。

### Cited Findings
- 「RAG は不要」側（個人の見解または研究）: Cherny の投稿（個人、2026-02-01、節2）。Cao ら arXiv:2603.20432（2026-03）。akitaonrails のブログ（個人、2026-04-06）「Is RAG Dead? Long Context, Grep, and the End of the Mandatory Vector DB」（検索結果の要約のみ）。 — [ブログ（二次）](https://akitaonrails.com/en/2026/04/06/rag-is-dead-long-context/)
- 「RAG は必要」側: Cursor の測定（組織、2025-11、埋め込み併用で精度向上）。Progress（ベンダー、2026-09-30）。Microsoft の agentic retrieval の GA（組織、2026-11 更新）。Chroma（ベンダー、2025-07）。
- 検索結果の要約: 全体の論調は「ハイブリッド。小さく安定した文書は全文投入、大規模で更新が多いものは検索」（二次）。

### Inferences
- 組織の公式な動きは、RAG を捨てるのではなく検索を高度化する方向（Microsoft の agentic retrieval、Cursor のインデックス、GitHub Copilot のインデックス）。一方、Claude Code と Codex は grep 型を主とする。ツールにより方針が分かれる、というのが現時点の事実。

## 8. 常時読み込みの指示ファイルとオンデマンドのスキル（検索ではなく手順・規約の提供）

### Takeaway
CLAUDE.md は毎セッション読み込み、スキルは説明だけ先に読み込み本文は使うときに読み込む。Claude Code の公式ドキュメントで確認できた。

### Cited Findings
- 節2の Claude Code ドキュメントの引用のとおり。AGENTS.md は "If your repository has an AGENTS.md for other coding agents, Claude can read that in place of a CLAUDE.md."（同ページ）。
- GitHub Copilot の同等の公式記述は、今回は取得していない。

### Gaps
- Copilot のカスタム指示、スキルの公式ドキュメントは別の調査担当の範囲の可能性が高い。

## 9. ファインチューニング（対比として）

### Gaps
- 今回は一次情報を取得していない。記述するなら別途、OpenAI または Anthropic の公式ドキュメントで確認が必要。

## 出典の公表日一覧（資料作成時の確認用）
- 2024-09-19 Anthropic Contextual Retrieval（6か月以上前、記述の現在性は未確認）
- 2025-07-14 Chroma Context Rot（6か月以上前）
- 2025-09-29 Anthropic Effective context engineering（6か月以上前。Claude Code の最新ドキュメントと矛盾なし）
- 2025-11-06 Cursor semsearch（6か月以上前、最新のドキュメントでの確認が必要）
- 2026-02-01 Cherny の X 投稿（6か月以上前、原文未確認）
- 2026-03-20 arXiv:2603.20432（6か月以上前）
- 2026-09-30 Progress ブログ（二次、ベンダー）
- 2026-11-24 Microsoft Learn Agentic Retrieval（直近3か月）
- 2026-07-28 版 MCP 仕様
- 日付なし: Google Long context、Claude Code How it works、GitHub Copilot indexing
