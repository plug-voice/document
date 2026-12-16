# コンテキストウィンドウ（定義、中身、制限、劣化、コスト）

調査日: 2026年12月16日。出典は今日取得したページ。WebFetch は小型モデルによる要約を介しているため、引用は「取得結果に含まれていた原文」であり、資料に書く前に原文ページで再確認すること。

## 1. 各社の公式の定義は何か。依頼者の「LLM が参照する領域」と合うか

### Takeaway
各社の定義は「1回のリクエストで扱える情報の範囲（トークン数の上限つき）」で、依頼者の説明と合う。Anthropic は "working memory"、Google は "short term memory" の比喩を使う。OpenAI は「1回のリクエストで使えるトークンの最大数」と、上限の面から定義する。

### Cited Findings
- Anthropic: "The "context window" refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a "working memory" for the model." — [Context windows（Anthropic API Docs。公表日不明、2026-12-16 確認）](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Anthropic の同ページ: "A larger context window allows the model to handle more complex and lengthy prompts, but more context isn't automatically better." — 同上
- OpenAI: "The context window is the maximum number of tokens that can be used in a single request." 入力、出力、推論（reasoning）のトークンがすべて数えられる — [Conversation state（OpenAI API Docs。公表日不明、2026-12-16 確認）](https://developers.openai.com/api/docs/guides/conversation-state)
- Google: "An analogy for the context window is short term memory."（Gemini API の long context ページは aistudio.google.com/docs/long-context に転送された） — [Long context（Google。公表日不明、2026-12-16 確認）](https://aistudio.google.com/docs/long-context)
- VS Code: "The context window is the maximum amount of information a language model can process in one request." — [Understand context in AI agents（VS Code Docs、ページ日付 2026-12-15）](https://code.visualstudio.com/docs/copilot/concepts/context)
- Claude Code: "Claude Code's context window holds everything Claude knows about your session: your instructions, the files it reads, its own responses, and content that never appears in your terminal." — [Explore the context window（Claude Code Docs。公表日不明、2026-12-16 確認）](https://code.claude.com/docs/en/context-window)
- Anthropic は学習データ（学習済みの知識）とコンテキストウィンドウを区別している（上記 Anthropic の引用）。これは依頼者の1.2の図「学習した知識（パラメータ）」とも整合する。

### Inferences
- 「LLM が参照する領域」は Anthropic の定義（"all the text a language model can reference"）とほぼ同じで、成り立つ。「サイズ制限がある」は OpenAI・VS Code の定義（"maximum"）で裏付けられる。
- 依頼者の「LLM につき一つ」という見方は、定義の上では「1リクエストごとの範囲」。会話が続くと履歴が加わって埋まっていく、と書くと正確（Anthropic の図: 各ターンの入出力が次のターンの入力になる）。

### Gaps
- 各ページの公表日・更新日は取得できなかった（「不明」）。
- GitHub Docs 側の context window の定義（Copilot CLI のページ）は URL が 404 で、確かめられなかった。

## 2. コンテキストウィンドウに入るもの

### Takeaway
入力（システムプロンプト、ツール定義、会話履歴、ツールの実行結果、ファイル、画像）だけでなく、モデルの出力と思考（thinking）も数えられる。エージェントでは、利用者のプロンプトを入力する前に、指示ファイル、MCP のツール名、スキルの説明などがすでに入っている。

### Cited Findings
- Anthropic: "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions. The output Claude generates for the turn, including its extended thinking, counts too." — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Anthropic: "all input and output tokens, including thinking tokens, count toward the context window limit". 過去の thinking ブロックを履歴に残すかはモデルで異なる。Opus 4.5 以降、Sonnet 4.6 以降、Haiku 5.5、Fable、Mythos は既定で残し、それより前のモデルは自動で取り除く — 同上
- Anthropic: "Cached prompt prefixes still occupy the context window: prompt caching changes what you pay for those tokens, not whether they count." — 同上
- OpenAI: 入力、出力、推論トークンがすべて上限に数えられる — [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- VS Code: "The user message, conversation history, instructions, referenced files, and tool outputs all use space in this window."（取得結果の要約では、ツール定義が数えられるかは明記なしとされた） "Explicit references still count toward the context window." — [Understand context in AI agents](https://code.visualstudio.com/docs/copilot/concepts/context)
- Claude Code: "Before you type anything: CLAUDE.md, auto memory, MCP tool names, and skill descriptions all load into context. AGENTS.md files can load in place of CLAUDE.md." — [Explore the context window](https://code.claude.com/docs/en/context-window)
- Claude Code の例（"illustrative"、実際の値は環境で変わる）: 入力前の時点で、システムプロンプト 4,200、auto memory 680、環境情報 280、MCP ツール名 120、スキルの説明 450、ユーザーの CLAUDE.md 320、プロジェクトの CLAUDE.md 1,800 トークン。作業中は、ファイル読み取り 2,400 / 1,100 / 1,800 / 1,600、`npm test` の出力 1,200 など。`/compact` 前は 22,225 トークン — 同上
- 内訳の表示: "run `/context` for a live breakdown by category with optimization suggestions, including which CLAUDE.md and auto memory files loaded."（全画面モードで `/context all` は1ファイルごとの一覧） — 同上
- ツール定義が占める分を減らす手段として、tool search tool で定義を遅延させる方法がある — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- サブエージェントは別のコンテキストウィンドウを持ち、大きな読み取りを自分の側に置く。親には要約だけが戻る — [Explore the context window](https://code.claude.com/docs/en/context-window)（マルチエージェントは別調査の範囲）

### Inferences
- 資料の図に入れる内訳は、「システムプロンプト」「ツール定義」「指示ファイル」「会話履歴」「読んだファイル」「ツールの実行結果」「モデルの出力・思考」にできる。一次情報で裏付けがあるのは Anthropic と Claude Code。Copilot（VS Code、Copilot CLI）が同じ内訳をどう表示するかは確かめられていない。

### Gaps
- Copilot CLI の `/context` や `/usage` 相当の公式説明は、GitHub Docs の URL が 404 で確認できなかった。VS Code のページには、使用量の表示機能の記述が取得結果になかった（要再確認）。
- OpenAI で、ツール定義やシステムプロンプトが数えられるという明示の記述は、今回の取得では確認していない。

## 3. サイズの上限と、超えたときの挙動

### Takeaway
2026年12月時点で、Anthropic の主力モデルの大半と OpenAI の GPT-6 系が約100万トークン。上限を超えると、API ではエラーか生成の停止になり、エージェントのハーネス（VS Code、Claude Code）は自動で要約（compaction）する。

### Cited Findings
- Anthropic（100万トークン）: Claude Fable 5.2 / 5.1 / 5、Mythos 5.2 / 5.1 / 5 / Preview、Opus 5.5 / 5 / 4.8 / 4.7 / 4.6、Sonnet 5.5 / 5 / 4.6、Haiku 5.5。"Other Claude models have a 200k-token context window." 1リクエストの出力は最大 128k トークン — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 100万トークンは既定で、ベータヘッダー不要。長いコンテキストも標準料金。ただし Haiku 5.5 は10万トークン超のプロンプトで高くなる — 同上
- OpenAI: GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra、GPT-6 Luna はいずれもコンテキストウィンドウ 1.05M、最大出力 128K トークン — [Models（OpenAI API Docs。2026-12-16 確認）](https://developers.openai.com/api/docs/models)
- Google: "Many Gemini models come with large context windows of 1 million or more tokens." "Earlier Gemini 3 and 2.5 models use separate 1M input and 64K output budgets." — [Long context](https://aistudio.google.com/docs/long-context)
- 超過時（Anthropic API）: "If the input alone already exceeds the model's context window, the API returns a 400 `invalid_request_error` ("prompt is too long") on every model." Claude 4.5 以降は、入力＋max_tokens が上限を超えても受け付け、生成が上限に達すると `stop_reason: "model_context_window_exceeded"` で止まる。それ以前のモデルは検証エラー — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 超過時（OpenAI）: "Tokens generated in excess of the context window limit may be truncated in API responses." — [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- claude.ai などのチャット画面は、先入れ先出し（"rolling first in, first out"）で管理する場合がある — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- VS Code: "When a conversation approaches the limit, VS Code automatically compacts older parts of the conversation into a summary." "You can also enter `/compact` in the chat input to compact the conversation manually." "Compaction makes room for new information, but details from earlier messages might be summarized or omitted." — [Understand context in AI agents](https://code.visualstudio.com/docs/copilot/concepts/context)
- Claude Code: "Claude Code compacts automatically as you approach the auto-compact window, so a long conversation doesn't end your session." `/compact`、`/clear`（"when switching to unrelated work. Old conversation crowds out the files you need next and costs tokens on every message."）、`/autocompact 500k` などがある — [Explore the context window](https://code.claude.com/docs/en/context-window)
- Anthropic API の server-side compaction は、Claude 4.6 以降などでベータ。"summarizes earlier parts of the conversation on the server" — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 画像・PDF は1リクエストに最大600（200k モデルは100）。トークン上限の前にリクエストサイズの上限に達することがある — 同上

### Inferences
- 勉強会資料には、モデル名の表より「各社とも主力は約100万トークン。ただし 200k のモデルも残る」と書くほうが寿命が長い。モデル名は入れ替わりが速い（調査時点で Anthropic は Fable 5.2、OpenAI は GPT-6.3 Astra が最新）。
- 「超えると古い履歴が切り捨てられる」は、API ではなく claude.ai のようなチャット画面の挙動。エージェントのハーネスは要約する。API は切り捨てず、エラーにする。この3つを書き分ける必要がある。

### Gaps
- Gemini の最新モデル名と正確な上限、Copilot が各モデルに実際に割り当てるウィンドウの大きさ（GitHub のモデル表）は確かめられなかった。
- 依頼者が挙げた「各社4段階」のモデル名と、このページのモデル名の対応は、別の調査で確認すること。

## 4. コンテキストが長くなると精度が下がる（context rot）

### Takeaway
Anthropic の公式ドキュメントが context rot を認めている。Chroma の研究（2025年7月、18モデル）は入力が長くなるほど性能が不安定になると示した。一方、2026年の資料では、最新の100万トークンのモデルは約900Kまで単純な検索が維持されたという報告があり、劣化は課題と条件による。

### Cited Findings
- Anthropic: "As token count grows, accuracy and recall degrade, a phenomenon known as context rot. This makes curating what's in context just as important as how much space is available." — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Anthropic Engineering: "Context, therefore, must be treated as a finite resource with diminishing marginal returns."（2025年9月29日） LLM は "attention budget" を使う。context rot は "the model's ability to accurately recall information from that context decreases" と述べる（取得結果は要約を介した引用） — [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Chroma（2025年7月14日、技術レポート）: 18モデル（Claude Opus 4 / Sonnet 4 ほか、GPT-4.1、o3、Gemini 2.5、Qwen3）を評価。"Across all experiments, model performance consistently degrades with increasing input length." "models do not use their context uniformly; instead, their performance grows increasingly unreliable as input length grows." "Even a single distractor reduces performance relative to the baseline (needle only)". 研究はタスクが単純でも劣化すると述べる — [Context Rot（Chroma。research.trychroma.com から 301 転送）](https://www.trychroma.com/research/context-rot)
- Google: "Performance can vary to a wide degree depending on the context." — [Long context](https://aistudio.google.com/docs/long-context)
- 日本語: @IT の用語辞典は context rot を、会話や入力が長くなると「本筋とは無関係な話題（distractions）」や「途中で行き止まりになった試行（dead ends）」のノイズが蓄積し、出力品質が急速に落ちる現象と説明し、10万トークン前後で顕在化するとある（2025年12月4日。二次情報） — [コンテキストの腐敗（Context Rot）とは？（@IT）](https://atmarkit.itmedia.co.jp/ait/articles/2512/04/news016.html)
- 日本語: @IT「『100万トークンはAIのコンテキストを腐らせる』Claude Codeを賢く保つ5つの選択肢と使い分け方」（2026年6月9日、URL 内の 2606/09 から。二次情報。本文は未取得） — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2606/09/news050.html)
- 反証・新しい報告（いずれも二次情報、検索結果の要約のみ。未検証）: OpenRouter のブログは「2026年10月22日、100万トークンの5モデルで、1つの事実の検索、設定の最新値の追跡、冒頭のルールの遵守が約900Kトークンまで100%」と述べるとされる。プロンプトキャッシュはコストを下げるが、モデルは全履歴を読むので context rot には効かない、とも述べるとされる — [OpenRouter: Context Rot](https://openrouter.ai/blog/tutorials/context-rot/)
- 新しい研究（二次情報の要約のみ）: arXiv 2606.29718（2026年6月、deep search）は、コンテキストが長くなると、モデルが諦めたり、確信のない答えを早く出したりする問題が悪化すると報告するとされる — [Hugging Face Papers](https://huggingface.co/papers/2606.29718)
- Anthropic の Claude Code 向け説明は、ウィンドウが大きくても管理を勧める。"If you need a larger window rather than a smaller conversation, choose a model with a 1 million token context window." — [Explore the context window](https://code.claude.com/docs/en/context-window)

### Inferences
- 「100万トークンあるから全部入れてよい」は、Anthropic 自身が否定している（"more context isn't automatically better"）。一方で「100万トークンでは使えない」とも言い切れない。課題（単純な検索か、推論か）と、ノイズの量による、と書くのが安全。
- Chroma のレポートは2025年7月で、調査対象は旧世代のモデル。半年以上前の情報なので、「現行モデルでも成り立つか」は Anthropic の最新ドキュメント（2026-12-16 時点で context rot を現象として記述）で確かめた。ただし最新モデルでの定量的な劣化の大きさは確認できていない。

### Gaps
- 2026年の査読つき・一次の「最新モデルの劣化が小さい」を示す研究は、確認できなかった。OpenRouter などは二次情報で、原文未確認。
- lost in the middle（Liu et al., 2023）は今回取得していない。必要なら別途確認。
- arXiv 2606.29718 の原文と著者は確認していない。

## 5. 会話が続くと毎回の入力が増える。プロンプトキャッシュはどう緩和するか

### Takeaway
クライアントは毎回、会話履歴の全体を送る。入力トークン（と料金）はターンごとに増える。プロンプトキャッシュは、同じ先頭部分（プレフィックス）の処理料金を下げるが、ウィンドウを占める量は変わらない。

### Cited Findings
- Anthropic: "The input and output of turn 1 become part of the input of turn 2"（図の説明）。"Input phase: Contains all previous conversation history plus the current user message" — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- OpenAI: `previous_response_id` を使っても "all previous input tokens for responses in the chain are billed as input tokens." — [Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- Anthropic のプロンプトキャッシュ: 既にキャッシュされたプレフィックスがあればそれを使い、"reducing processing time and costs"。"Cache read tokens are 0.1 times the base input tokens price"（Fable 5.2 / Mythos 5.2 / 5.1 は 0.025x、Opus 5.5 と Sonnet 5.5 は 0.05x）。書き込みは5分 TTL で基本入力の1.25倍、1時間 TTL で2倍。既定の TTL は5分で、使うたびに延長される。最小長はモデルにより 512〜4,096 トークン。マルチターンの例は毎回全履歴を列挙している — [Prompt caching（Anthropic API Docs）](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- OpenAI: "Pay the model's reduced cached-input rate for reused tokens, discounted up to 95%." 最小は 1,024 トークン（GPT-5.6 以降）。"It does not guarantee that every request reuses stored KV tensors or has lower latency." — [Prompt caching（OpenAI API Docs）](https://developers.openai.com/api/docs/guides/prompt-caching)
- Google: 暗黙のキャッシュは共通のプレフィックスが 4,096 トークンに達すると働く。"Matching prefixes receive a 95% input token discount" — [Long context](https://aistudio.google.com/docs/long-context)
- Claude Code: `/clear` は「古い会話が次に必要なファイルを押し出し、メッセージごとにトークンを消費する」と説明（上記）。キャッシュを無効にする操作は Claude Code の Prompt caching ページに書かれている（今回は未取得） — [Explore the context window](https://code.claude.com/docs/en/context-window)

### Inferences
- 「会話が長いほど毎回送るトークンが増える」は、API の仕組みの説明。Copilot のようなハーネス経由では、料金の単位が「リクエスト数」や「プレミアムリクエスト」で、トークン単価がそのまま見えない場合がある。これは別調査（単価）の範囲。
- キャッシュは料金と遅延を下げるが、context rot（精度）は下げない。Anthropic は「何を払うかを変えるだけで、数えられるかは変えない」と明記している。

### Gaps
- Copilot（VS Code、Copilot CLI）でのキャッシュの扱いと課金の見え方は未確認。

## 6. 「コンテキストエンジニアリング」の定義

### Takeaway
Anthropic Engineering の定義が最も引用しやすい。「LLM の推論中に、最適なトークン（情報）の集合を選び、維持するための戦略」。

### Cited Findings
- Anthropic: context engineering "refers to the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference"（Anthropic Engineering、2025年9月29日。取得結果は要約を介した引用） — [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- Anthropic の API ドキュメントは同記事にリンクし、"curating what's in context just as important as how much space is available" と述べる — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 日本語: @IT の用語辞典は、コンテキストエンジニアリングを「モデルに必要な情報を選別・整理する技法」として扱っている（取得結果は文字化けを含み、正確な文言は未確認） — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2512/04/news016.html)

### Gaps
- OpenAI、Google、GitHub / VS Code の公式な定義は、今回は確認していない。
- 記事の定義の原文は、資料に書く前にブラウザで確認すること（要約を介しているため）。

## 7. 日本語での呼び名

### Takeaway
日本の実務者向けメディア（@IT）は、context window を「コンテキストウィンドウ」、context rot を「コンテキストの腐敗」（記事の見出し。本文や別記事では「コンテキストの腐る」「コンテキストロット」の表記もある）、context engineering を「コンテキストエンジニアリング」と書く。compaction の定訳は確認できなかった。

### Cited Findings
- 「コンテキストの腐敗（Context Rot）とは？AI・機械学習の用語辞典」「コンテキストウィンドウ」「トークン」「コンテキストエンジニアリング」 — [@IT（2025年12月4日）](https://atmarkit.itmedia.co.jp/ait/articles/2512/04/news016.html)
- 別の @IT 記事（2026年6月9日）の見出しは「100万トークンはAIのコンテキストを腐らせる」。自動要約を「autocompact」と書き、手動の `/compact` で「要約」して続ける、`/clear` で新しいセッションを始める、と説明（検索結果の要約による。本文は未取得） — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2606/09/news050.html)
- 検索結果に、「コンテキストロット」と書く資料もある（Qiita、MemoryLake。個人・企業ブログ。未確認） — 同検索
- VS Code の公式（日本語版は未確認）は "compacts" を使う。日本語の実務者が「コンパクション」と書くか「要約」と書くかは、@IT の見出し周辺では「自動要約（autocompact）」。

### Inferences
- 資料では「コンテキストウィンドウ」「コンテキストの腐敗（コンテキストロット）」「コンパクション（要約）」と書いておけば、日本の読者に通じる可能性が高い。`/compact` が実コマンド名なので、「コンパクト」「コンパクション」のどちらも使われる余地がある。依頼者の語は「コンパクトコマンド」。

### Gaps
- 日本の著者の書籍・技報での context rot と compaction の呼び名は、今回は確認できなかった。
