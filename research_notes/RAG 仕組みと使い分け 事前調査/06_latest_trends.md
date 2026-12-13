# 2026年9〜12月の一次情報による補足調査（RAG・エージェンティック検索・長いコンテキスト）

調査日: 2026-12-13。取得は WebFetch（小型モデルの要約を通る）。そのため「引用」は取得ツールが返した文で、ツールの制限（1引用あたり約125文字）で途中までしか返らないものがある。資料に載せる前に、ブラウザで原文を確認すること。「組織」は組織の公式ページ、「個人」は個人の投稿、「二次」は第三者による解説を指す。
全体の結論: 2026-09-13 以降に公表された、検索方式（RAG、エージェンティック検索、長いコンテキスト）を主題にした主要ベンダーの新しい一次情報は、見つけられなかった。直近3か月に日付があるのは、arXiv の論文2件（2026-09-17 提出の 2609.20050、更新 2026-11-19）と、Microsoft Learn（更新 2026-11-24、2026-12-11。02、01 のノートに記載済み）だけである。ほかは日付なしの公式ドキュメントで、現在の記述を確認できた。

## 1. Claude Code の検索方式（Cherny の投稿、Anthropic の公式記述）

### Takeaway
Cherny の X 投稿は、HTTP 402（x.com）と 451（xcancel）で取得できず、英語の原文は確認できなかった。Anthropic の公式ページに「Claude Code は埋め込み・ベクトルインデックスを使わない」と明言した文は見つからなかった。公式ドキュメントが確認できるのは「ファイルをパターンで探し、内容を正規表現で検索する」「CLAUDE.md を毎セッション読み込む」までである。

### Cited Findings
- Cherny の投稿の取得結果: x.com は HTTP 402、xcancel.com は HTTP 451 で、本文を取得できなかった。 — [X 投稿](https://x.com/bcherny/status/2017824286489383315)（個人の投稿。取得不可）
- Zenn 記事（二次）は、投稿の URL を `https://x.com/bcherny/status/2017824286489383315?s=20`、日付を 2026-02-01 とし、本文を日本語訳で引用している（「Claude Codeの初期バージョンでは…」で始まり、ローカルのベクトル DB と組み合わせた RAG よりも agentic search が概ね優れていたと述べる）。記事に英語原文はない。取得ツールの返答では、Cherny の引用はこの1か所のみ。 — [Zenn（knowledgesense）](https://zenn.dev/knowledgesense/articles/d015f1b810c05a)
- 検索結果の要約（二次、複数のブログ）は、英語の文言を "Early versions of Claude Code used RAG+a local vector database, but we found pretty quickly that agentic search generally works better." と引用している。ただし、引用元が X 投稿、ポッドキャスト、Hacker News のどれかは、ブログごとに食い違う。この文は一次で確認していないので、資料に逐語で載せない。投稿が2026-02-01 付であることは Zenn の記述だけが根拠である。検索結果の要約は、同じスレッドの別の Claude の技術者が「ベクトル方式を大きく上回り、意外だった」と述べたとも報じるが、これも二次で未確認。
- 検索結果の要約（二次）: 評価の詳細は公表されていない、という指摘がある。リンク先は未取得。 — [vadim-blog](https://vadim-blog.vercel.app/2026/claude-code-no-indexing)（二次）
- Claude Code 公式ドキュメント（組織、日付なし、2026-12-13 に取得）: 検索ツールは "Search | Find files by pattern, search content with regex, explore codebases"。ループは "gather context, take action, and verify results"。CLAUDE.md は "A markdown file where you store project-specific instructions, conventions, and context that Claude should know every session." インデックスや埋め込みへの言及は、取得したページになかった。"Skills load on demand. Claude sees skill descriptions at session start, but the full content only loads when a skill is used." "MCP tool definitions are deferred by default and loaded on demand via tool search" "Subagents work in their own context window... the subagent's tool calls stay out of your context, and Claude gets back a summary when the subagent finishes." — [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)（最終 URL は同じ）
- 同ページは、コンテキストが埋まると自動で要約（compaction）し、"instructions from early in the conversation can get lost. Put persistent rules in CLAUDE.md." と書く。 — 同上
- Anthropic のエンジニアリング記事（組織、2025-09-29。6か月より古い）: 検索結果の要約によれば、"just in time" の手法は「ファイルパスなどの軽量な識別子を保持し、実行時にツールで読み込む」。Claude Code の例は、CLAUDE.md を先に読み込み、glob と grep で必要なファイルを取得するハイブリッド。ページは現在 `https://www.anthropic.com/research/effective-context-engineering-for-ai-agents` でも検索結果に出る（旧 URL の engineering/ とどちらが正かは未確認）。原文の再取得は今回していない。 — [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- Claude Platform ドキュメント「Context windows」（組織、日付なし）も、この記事を参照している: "For more on why long contexts degrade and how to engineer around it, see Effective context engineering." つまり、2025-09 の記事は現在も公式ドキュメントから推奨されている（有効性の確認）。 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

### Inferences
- 「Claude Code はベクトル DB を使わない」ことの根拠は、現時点で Cherny 個人の発言（二次経由）と、公式ドキュメントに埋め込み・インデックスの記述がないことの2つである。後者は不在の証明にすぎず、「使わない」と書くには弱い。資料では「Claude Code の作者が、初期版で試した RAG より agentic search のほうが良かったと述べている」と、個人の発言として書く。それも、X の原文を確認してからにする。
- 2026-09 以降の Anthropic の新しい公式発信（エンジニアリング記事、ドキュメント）で、検索方式に触れたものは見つからなかった。

### Gaps
- Cherny の投稿の英語原文と時刻。原文確認には、ブラウザでの閲覧が必要。
- Anthropic の公式ページで「埋め込み・ベクトルインデックスを使わない」と述べたもの。見つからなかった。
- 2026-09 以降の Anthropic の新しい検索関連の公式記述。

## 2. OpenAI Codex、Cognition SWE-grep、GitHub Copilot、Cursor

### Takeaway
OpenAI の公式ドキュメントで、Codex の検索方式を述べたものは見つからなかった。Cognition の SWE-grep は、grep・read・glob の限定したツールだけを並列で呼ぶモデルである（2025-10-16）。GitHub Copilot のコーディングエージェントには、意味で探すツールが2026-03-17 から入っている。この3社は、方式が分かれている。

### Cited Findings
- OpenAI Codex（組織）: Codex のマニュアル（日付つきの更新履歴を含む。`developers.openai.com/codex/codex-manual.md` は 308 で `learn.chatgpt.com/docs/codex-manual.md` へ転送）の取得結果に、rg、grep、インデックス、埋め込み、セマンティック検索の記述はなかった。あったのは、複数フォルダでの検索 "Secondary folders remain available for file search, reading, and editing."（2026-07-20〜24 の項）、"The primary folder handles 'automatic discovery of AGENTS.md, skills, and config.toml.'" など。 — [Codex manual](https://learn.chatgpt.com/docs/codex-manual.md)
- Codex が ripgrep を使い、組み込みの意味検索を持たず、意味検索は MCP サーバーで足すという記述は、第三者のブログのみ（二次、未確認）: [codex.danielvaughan.com](https://codex.danielvaughan.com/2026/04/27/codex-cli-semantic-code-search-cocoindex-symdex-gitnexus-codebase-navigation/)。`codex index` サブコマンドの提案の Issue はあるが、実装された証拠はない: [openai/codex#5181](https://github.com/openai/codex/issues/5181)（提案。個人の Issue）。
- Cognition の SWE-grep（組織の公式ブログ、公開日 "2025.10.16"。`cognition.ai` は `cognition.com` へ転送）。取得ツールの返答: "The SWE-grep models are given a restricted set of tool calls (grep, read, glob, ...)" / "We trained the SWE-grep models to run 8 parallel tool calls (grep, glob search, reads, etc.) at each turn." / "we found that we can get strong results with only 4 serial turns."（3回が探索、1回が回答）。埋め込み検索については "once the upfront work of indexing the codebase is done, queries are fast." と、利点を認めた上で対比している。SWE-grep が埋め込みを使うかは、ページに明示がない。6か月より古い。 — [SWE-grep](https://cognition.com/blog/swe-grep)
- GitHub（組織の公式 changelog、2026-03-17。URL は `blog.github.com` へ 301 転送）: "Copilot coding agent now has access to a semantic code search tool," "allowing it to find relevant code based on meaning rather than relying on exact text matches with tools like `grep`." "When the agent doesn't know the precise names or patterns to search for, semantic search helps it locate the right code faster." "From testing, we've found that this new tool allows Copilot to complete tasks in 2% less time without any change in quality." 6か月より古い。02 のノートの GitHub Docs「Indexing repositories」（日付なし）と合わせて、Copilot が意味検索とインデックスを持つ根拠になる。 — [Copilot coding agent works faster with semantic code search](https://github.blog/changelog/2026-03-17-copilot-coding-agent-works-faster-with-semantic-code-search/)
- GitHub の changelog は、ほかに次を出している（検索結果の一覧で確認。本文は未取得）: 2026-05-06「GitHub Copilot in Visual Studio Code, April releases」（意味インデックスが全ワークスペースで使えるとの要約）、2026-05-21「Semantic issue search in Copilot Chat」。2026-11-16 の週次リリースノートに、コード検索の項目はなかったとの要約。 — [changelog 2026-05-06](https://github.blog/changelog/2026-05-06-github-copilot-in-visual-studio-code-april-releases/)
- Cursor（組織の公式ブログ、"Nov 6, 2025"、更新注記なし）: "on average 12.5% higher accuracy in answering questions"（6.5%〜23.5%）、A/B テストで code retention が 0.3%（1,000 ファイル以上で 2.6%）。"the combination of these two leads to the best outcomes."（grep と意味検索の併用）。6か月より古い。ドキュメント側（`cursor.com/docs/agent/tools/search.md`）は、取得すると別ドメインの `docs.grok.com` へ 308 で転送されたため、信頼できず使っていない。 — [Improving agent with semantic search](https://cursor.com/blog/semsearch)

### Inferences
- 同じ「コーディングエージェント」でも、Claude Code と Codex は grep 系（Codex は公式の記述が未確認）、Cursor と GitHub Copilot は意味検索のインデックスを持つ（Cursor は grep と併用）。GitHub Copilot を使う読者には、Copilot が意味検索の機能を持つ点が直接関係する。
- GitHub の「2% 短縮、品質は変わらず」は、意味検索の効果が小さいことも示す。効果を強調するなら出典の数値を正確に書く必要がある。

### Gaps
- OpenAI の公式な Codex の検索方式の説明。Codex のマニュアルは取得できたが、記述がなかった。
- 2026-09 以降の、Cursor・OpenAI・Google・Microsoft による検索方式の新しい公式発信は、見つからなかった（一度の検索のみ。完全な網羅ではない）。

## 3. コンテキストウィンドウの上限、品質低下、コスト（2026年12月時点の公式ドキュメント）

### Takeaway
各社の現行モデルは 100 万トークン前後に達している。Anthropic は公式ドキュメントで、長くなるほど精度が下がる context rot を明記している。Contextual Retrieval の「200,000 トークン未満」の文は、今もページにある（ただし、当時の上限が 200k だったことに基づく）。

### Cited Findings
- Anthropic Contextual Retrieval（組織、公開日 2024-09-19、更新日の表示なし）。取得ツールの返答で、文は途中で切れる: "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material), you can just include" 続きは、ナレッジベース全体をプロンプトに入れられ RAG は不要という趣旨（ツールの要約。逐語ではない）。次の文: "A few weeks ago, we released prompt caching for Claude, which makes this approach significantly faster"（以降は切れる。コスト面にも効くという要約）。ページに更新日はなく、フッターは "© 2026 Anthropic PBC"（更新日ではない）。結論: 文は今もページに残っているが、2024年9月の記述で、6か月より古い。 — [Introducing Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
- Claude の上限（組織、日付なし）。"These models have a 1M-token context window:" として、Claude Fable 5.2 / 5.1 / 5、Claude Mythos 5.2 / 5.1 / 5 と Mythos Preview、Claude Opus 5.5 / 5 / 4.8 / 4.7 / 4.6、Claude Sonnet 5.5 / 5 / 4.6、Claude Haiku 5.5。"Other Claude models have a 200k-token context window." 1回のリクエストの出力は "up to 128k output tokens"。 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Claude の品質低下（組織、同ページ）: "A larger context window allows the model to handle more complex and lengthy prompts, but more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*. This makes curating what's in context just as important as how much space is available."（02 のノートの Chroma の研究（2025-07）の主張を、公式ドキュメントが現在も採用していることの確認）。 — 同上
- Claude の長い入力のコスト（組織、日付なし）: "Claude 4.6 and later models (except Claude Haiku 5.5) ... include the full 1M token context window at standard pricing. (A 900k-token request is billed at the same per-token rate as a 9k-token request.)" 例外は Claude Haiku 5.5 で、"a request whose prompt is over 100,000 tokens pays higher prices." 表では、100,000 トークン以下が入力 $0.10 / MTok、超えると $0.50 / MTok。Claude Sonnet 5.5 は入力 $2 / MTok、キャッシュヒット $0.10 / MTok。 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- OpenAI（組織、日付なし）: 現行モデルの一覧に GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra、GPT-6 Luna があり、いずれもコンテキストウィンドウ "1.05M"、最大出力 "128K tokens"（取得結果。ページに "View more" があり、ほかのモデルもありうる）。 — [Models](https://developers.openai.com/api/docs/models)
- OpenAI の長い入力のコスト（組織、日付なし）: 料金ページに "Short context: ≤272K input tokens. Long context: >272K input tokens." の区分がある（Ultrafast の節の注記として返った。どのモデルに適用されるかの価格差は未確認）。 — [Pricing](https://developers.openai.com/api/docs/pricing)
- Google（組織、日付なし。`ai.google.dev/gemini-api/docs/models` は 301 で `aistudio.google.com/docs/models` へ転送）: Gemini 4 Carbon、Neon、Hydrogen は 1M トークン。Live の2モデルは 128K と 16K。Gemini 3、2.5 の値は取得ページになかった。 — [Models](https://aistudio.google.com/docs/models)
- Google の長いコンテキスト（組織、日付なし。02 のノートに記載済み）: "Performance can vary to a wide degree depending on the context." 複数 needle では精度が落ちる。 — [Long context](https://aistudio.google.com/docs/long-context)

### Inferences
- 3社とも 1M 前後が現行の上限になった。「200,000 トークン未満なら全部入れる」の閾値は、2026年12月の公式上限なら約 5 倍になる。ただし、Anthropic 自身がコンテキストが大きいほど精度と再現率が下がる（context rot）と述べているので、「入るなら全部入れる」とは言えない。
- 長い入力のコストの扱いはモデルで異なる。Anthropic は多くのモデルで単価が同じ（Haiku 5.5 のみ 100k 超で5倍）、OpenAI は 272K を境に区分がある。

### Gaps
- OpenAI の長いコンテキストの価格差（倍率）、Google の長いコンテキストの価格区分は未確認。
- OpenAI のドキュメントが長い入力の品質低下に触れているかは、確認していない。
- Contextual Retrieval の「200,000」の続きの文言は、取得ツールの制限で逐語を確認できていない。

## 4. 2026年の研究（長いコンテキスト、RAG、エージェンティック検索の比較）

### Takeaway
直近3か月（2026-09-13 以降）の提出で、3方式を直接比較した論文は見つからなかった。2026年の比較は、結果が割れている。小説の質問応答（SagaScale）では全文投入が優位、リポジトリのコード質問応答（2608.01507）では事前インデックスの意味検索がエージェンティック検索を上回った。

### Cited Findings
- SagaScale（arXiv:2601.09723、v1 は 2025-12-27 提出。著者 Du ら）。設定: 英語・中国語の長編小説（平均で英語 250K 超、中国語 320K 超トークン）、12の最新 LLM、3方式（Naïve RAG、Agentic RAG、Long Context）。抄録（取得ツールの引用）: "(1) Directly supplying the full context to the LLM can outperform other methods by a large margin;" "(2) Most LLMs still struggle with lengthy contexts, but Gemini-2.5-Pro stands out as an exception;" "(3) Agentic RAG effectively addresses the retrieval bottleneck in Naïve RAG." 具体的な数値は取得できていない。検索結果の要約には「長いコンテキストは RAG に対する優位がない」とあるが、抄録と食い違う。抄録（上の引用）を正とする。限界: 小説（物語全体にまたがる質問）の評価で、コードや仕様書ではない。6か月に近い。 — [arXiv:2601.09723](https://arxiv.org/abs/2601.09723)
- Deep Agentic Search for Repository-Level Code Question Answering（arXiv:2608.01507、2026-08-02 提出、cs.SE。Oskooei ら。3か月よりわずかに古い）。設定: ベンチマーク SWE-QA、事前に作ったベクトルインデックスの Semantic Search と、計画エージェントがサブエージェントに探索を任せる Deep Agentic Search（grep 検索）を比較。結果（取得ツールの要約）: 正答率は 65.2% 対 46.2%、正解1件あたりのコストは意味検索が半分未満。エージェンティック検索の失敗の 41.8% が、計画役からサブエージェントへの引き継ぎで起き、多くは気づかれないまま「自信のある誤答」になった。著者の結論: インデックスできるリポジトリでの読み取りだけの質問では、検索のほうが強く安い。限界: 読み取りだけの質問。モデル数（検索結果の要約では4モデル、15の Python リポジトリ）は要約のみで、取得ページでは確認できていない。学術誌に査読中。ベンチマークは Python で、C 言語ではない。 — [arXiv:2608.01507](https://arxiv.org/abs/2608.01507)
- The Missing Complement（arXiv:2609.20050、2026-09-17 提出、v3 は 2026-11-19。Feng ら、cs.IR。直近3か月）。設定: SERBench（45リポジトリ、500のエージェント状態）。提案手法 MSS-Complement は、意味検索の呼び出し3回で「次の判断に足りない証拠」を集める。ベースラインは Qwen3 埋め込み＋リランキング。結果: 完全な証拠の集合を回収できた状態は、5件で 73.0%（ベースライン 61.4%）、8件で 80.6%（72.4%）。AMA-Bench で回答プロンプトが 76.2% 小さく、精度は 2.08 ポイント上。著者の主張: エージェント向けの検索は、類似度による並べ替えではなく「判断に足りないものを回収する」ことと捉えるべき。限界: 設定は較正データで決めている、評価は1つのベンチマークと外部の1つ、実行役は2種類。grep とは比較していない。長いコンテキストとの比較でもない。 — [arXiv:2609.20050](https://arxiv.org/abs/2609.20050)
- Agent Retrieval Bench（arXiv:2607.24882、2026-07 と推定。検索結果の一覧のみ。本文は未取得）: リポジトリのファイル検索で、字句検索、リポジトリマップ、オープンな埋め込みモデルを比較した、と要約されている。タスクごとの勝者は大きく分かれる。 — [Hugging Face](https://huggingface.co/papers/2607.24882.md)（二次の要約。確認が必要）
- 02 のノートの既出: Cao ら arXiv:2603.20432（2026-03-20。コーディングエージェントにファイルシステム上で処理させると、公表済みの最高水準を平均 17.3% 上回る）。ContextBench（arXiv:2602.05892、コーディングエージェントの検索の評価。検索結果の要約では、LLM は適合率より再現率を優先する）。arXiv:2602.16069（コーディングのベンチマークは長いコンテキストの能力を測っていない、との主張）。

### Inferences
- 結果が割れる理由は、設定が違うことと考えられる。全文が1つの物語で、質問が全体にまたがる場合は全文投入、リポジトリが大きく質問が局所的な場合は検索が有利、というのが、今回の2件と整合する。ただし、これは推論で、同じ条件で3方式を比べた研究ではない。
- 2608.01507 は、エージェンティック検索が常に優れるわけではないことを示し、Cherny の発言（個人）と対立する。比べているのは Claude Code そのものではなく、サブエージェント方式の設計である点に注意。

### Gaps
- 2026-10〜12 に提出された、3方式を同じ設定で比較する論文は見つからなかった（検索は2回のみ。完全な網羅ではない）。
- 2608.01507 のモデル名、2607.24882 の結果の数値は未確認。

## 5. 支持する証拠と反する証拠（RAG／検索インデックス）

### Takeaway
RAG（インデックス）を支持する証拠は、Cursor、GitHub、2608.01507、Microsoft。反する証拠は、Cherny（個人）、Claude Code と Codex の方式、SagaScale（全文投入が優位）、Anthropic の 200k 未満の記述。どちらも、条件つきである。

### Cited Findings
- 支持: Cursor のブログ（組織、2025-11-06）。GitHub changelog（組織、2026-03-17。ただし効果は 2% 短縮）。arXiv:2608.01507（2026-08-02。意味検索が 65.2% 対 46.2%）。arXiv:2609.20050（2026-09-17。検索の枠組みの改善）。Microsoft Learn「Agentic Retrieval Overview」（更新 2026-11-24、02 のノート）。出典は各節のリンクのとおり。
- 反対／限定: Cherny の発言（個人、2026-02-01、原文未確認）。Claude Code の公式ドキュメントは検索をパターンと正規表現で説明（日付なし）。SagaScale（全文投入が大差で優位）。Anthropic Contextual Retrieval の「200,000 トークン未満なら全部入れる」（2024-09-19）。Cognition の SWE-grep（grep・read・glob の並列、2025-10-16）。
- 全文投入への反証: Claude Platform ドキュメントの context rot の記述（日付なし。現行）、Google の複数 needle の記述（日付なし）。

### Inferences
- GitHub Copilot を使う読者には、「Claude Code は grep 型、Copilot は意味検索を持つ」と、ツールごとに方式が違うことを示すのが、事実に沿っている。「RAG は不要になった」と述べる組織の一次情報は、今回も見つからなかった。

## 出典の公表日一覧（今回取得したもの）

| 出典 | 日付 | 区分 |
| --- | --- | --- |
| arXiv:2609.20050 | 2026-09-17（v3 2026-11-19） | 論文。直近3か月 |
| arXiv:2608.01507 | 2026-08-02 | 論文 |
| Codex manual | 日付なし（項目は 2026-07〜08） | 組織 |
| GitHub changelog semantic code search | 2026-03-17 | 組織。6か月より古い |
| arXiv:2601.09723 | 2025-12-27 | 論文。6か月より古い |
| Cursor semsearch | 2025-11-06 | 組織。6か月より古い |
| Cognition SWE-grep | 2025-10-16 | 組織。6か月より古い |
| Anthropic Contextual Retrieval | 2024-09-19 | 組織。6か月より古い。記述は今もある |
| Claude Code How it works、Context windows、Pricing | 日付なし | 組織。現行 |
| OpenAI Models、Pricing | 日付なし | 組織。現行 |
| Google Models | 日付なし | 組織。現行 |
