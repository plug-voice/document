# Anthropic の Claude のモデルのラインナップ（2026年12月16日取得）

調査日: 2026-12-16。出典は特記なき限り Anthropic の公式ドキュメント（platform.claude.com/docs、en）と公式発表。原文は英語のまま引用する。

## 1. 現行モデルと段階（Fable / Mythos は公式に存在するか。4段階は合うか）

### Takeaway
公式のモデル一覧（Models overview）の「Latest models」は Fable・Opus・Sonnet・Haiku の4列で、依頼者の「4段階」は公式の記述と合う。Fable と Mythos は公式に存在する。Mythos 5.2 は Fable 5.2 と同じモデルで、検証済みの組織だけに提供される。

### Cited Findings
- 現行モデル（Latest models の表の列）は Claude Fable 5.2、Claude Opus 5.5、Claude Sonnet 5.5、Claude Haiku 5.5 の4つ。「If you're unsure which model to use, start with Claude Opus 5.5 for most workloads. Use Claude Fable 5.2 for demanding reasoning and long-horizon agentic work, or when your evals on Claude Opus 5.5 at higher effort still fall short.」 — [Models overview](https://platform.claude.com/docs/en/models/overview)（確認日 2026-12-16、公表日不明）
- モデル ID（Claude API）: `claude-fable-5-2`、`claude-opus-5-5`、`claude-sonnet-5-5`、`claude-haiku-5-5`。ID は日付なしで、「Every Claude model ID is a pinned snapshot, including the dateless IDs used from the 4.6 generation on.」 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 公開日（各モデルページの「Released」）: Fable 5.2 は 2026-11-09、Opus 5.5 は 2026-09-22、Sonnet 5.5 は 2026-09-28、Haiku 5.5 は 2026-10-07。 — [Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)、[Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/overview)、[Sonnet 5.5](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)、[Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview)
- Mythos: 「Claude Mythos 5.2 offers the same capabilities only to organizations verified through Anthropic's verification programs, such as the Cyber Verification Program. It shares Claude Fable 5.2's specifications and pricing.」 Models overview の All models 表では「Claude Mythos 5.2 (limited availability)」。 — [Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)、[Models overview](https://platform.claude.com/docs/en/models/overview)
- 発表記事（2026-11-09）: 「Claude Fable and Claude Mythos are the same underlying model.」Fable は、より強いサイバーセキュリティ・生物学のセーフガードを付けて全ユーザーに提供できる（取得ツールによる要約。原文の引用ではなく要約）。Mythos は「most capable model for cybersecurity engineering」。 — [Introducing Claude Fable 5.2 and Mythos 5.2（anthropic.com/claude-fable-and-mythos-5-2）](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- Fable と Opus の関係（Anthropic の説明）: 発表記事によれば、Fable 5.2 と Mythos 5.2 は「a step above Opus 5.5 in almost all the capabilities we evaluated」。ほとんどのコーディングと知識作業では Opus 5.5 から始めることを勧め、Opus 5.5 を「our strongest daily driver」と呼ぶ（取得ツールの要約内の引用。原文ページの全文確認はできていない）。 — [同上](https://www.anthropic.com/claude-fable-and-mythos-5-2)
- Choosing a model ページの原文: 「Claude Fable 5.2 (claude-fable-5-2) is Anthropic's most capable model open to all customers.」 — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- 現行の旧世代も All models 表に残る: Opus 5、Opus 4.8〜4.5、Sonnet 5、Sonnet 4.6、Haiku 4.5、Fable 5.1、Fable 5 など。Fable 5 は「Legacy. Released June 9, 2026.」（Fable の初出は2026-06-09）。 — [Fable 5](https://platform.claude.com/docs/en/models/fable-5/overview)
- Models API の `line` フィールド: 「Each model in the response also has a line field, which names the model line it belongs to. ... Anthropic might add more lines, so don't treat the set of values as fixed.」（段階は固定ではない、という公式の注意） — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 段階の呼び名は公式ドキュメント上「tier」とは書かれていない（Models overview と Choosing a model の取得範囲では「tier」「level」の語を確認できなかった）。公式は「model line」「Claude Fable / Opus / Sonnet / Haiku 5.x」の語を使う。

### Inferences
- 価格順の段階は Fable（$8/$40）> Opus（$4/$20）> Sonnet（$2/$10）> Haiku（$0.10/$0.50）。従来の「Opus > Sonnet > Haiku」の3段階の上に Fable が加わった4段階。依頼者の例「フェーブル、オーパス、ソネット、俳句」は公式と一致する。
- 名前の由来の説明（文学の形式など）は公式ページで確認できていない。書かない。

### Gaps
- Fable が「Opus の上位の段階」と公式が明言する一文は、取得できた公式ページには見つからなかった（Opus 5.5 発表記事は Fable 5.1 と同等と説明、Fable 5.2 発表記事は Opus 5.5 より「a step above」と説明）。「上位」は価格と性能の位置づけからの推測。
- Mythos の名前の由来、Fable との名前の関係の公式説明は確認できなかった。

## 2. 段階ごとの公式の位置づけと用途

### Takeaway
Anthropic は、各モデルページと Models overview で、段階ごとに1文の位置づけと「Typical uses」を明記している。Choosing a model には、必要なことごとに最初に検討するモデルを示す選択表がある。依頼者の「各社が用途を公式に発表している」は Anthropic について成り立つ。

### Cited Findings
- Models overview の Description 行（原文）:
  - Fable 5.2: 「For demanding reasoning and long-horizon agentic work」
  - Opus 5.5: 「For long-running agentic coding and knowledge work」
  - Sonnet 5.5: 「The best combination of speed and intelligence」
  - Haiku 5.5: 「For high-volume, latency-sensitive tasks such as classification, extraction, and routing」
  — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 相対的な速さ（Comparative latency）: Fable 5.2 は Moderate、Opus 5.5 は Moderate、Sonnet 5.5 は Fast、Haiku 5.5 は Fastest。 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 各モデルページの概要（原文）:
  - Fable 5.2: 「Typical uses include agent sessions that run for hours, multistep deep research, and analysis carried through to a finished document, spreadsheet, or deck.」 — [Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)
  - Opus 5.5: 「Typical uses include multihour autonomous coding agents, large-scale refactoring, complex systems engineering, vision-heavy workflows, and computer use.」 — [Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
  - Sonnet 5.5: 「built for well-scoped coding, agent, and enterprise workloads. Examples include bug fixes, targeted code generation, data analysis, content creation, visual understanding, and agentic tool use.」 — [Sonnet 5.5](https://platform.claude.com/docs/en/models/sonnet-5-5/overview)
  - Haiku 5.5: 「built for high-volume, latency-sensitive work such as classification, routing, extraction, and subagent tasks.」 — [Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview)
- Choosing a model の「Model selection matrix」（原文。「Most workloads start with Claude Opus 5.5.」）:
  - The highest available capability → Fable 5.2: 「Agent sessions that run for hours, multistep deep research, analysis carried through to a finished document, spreadsheet, or deck」
  - Complex agentic coding and enterprise work → Opus 5.5: 「Multihour autonomous coding agents, large-scale refactoring, complex systems engineering, vision-heavy workflows, computer use」
  - Speed and capability for well-scoped coding, agent, and enterprise workloads → Sonnet 5.5: 「Bug fixes, targeted code generation, data analysis, content creation, visual understanding, agentic tool use」
  - The lowest latency and price → Haiku 5.5: 「Real-time applications, high-volume intelligent processing, cost-sensitive deployments needing strong reasoning, subagent tasks」
  — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- Opus 5.5 発表（2026-09-22）: 「performs at the level of Claude Fable 5.1 on most work」、価格は Opus 5 より20%安い（取得ツールの要約内の引用）。 — [anthropic.com/claude-opus-5-5](https://www.anthropic.com/claude-opus-5-5)
- 公式の「選び方」の要旨（Choosing a model、原文）: 「Option 1: Start efficiency-first ... starting with a faster, more cost-effective model such as Claude Haiku 5.5」、「Option 2: Start capability-first ... Implement with Claude Opus 5.5 ... If your evals at xhigh or max effort still fall short on demanding reasoning or long-horizon agentic work, move to Claude Fable 5.2.」「Having a good evaluation set is the most important step in the process.」 — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- モデルの組み合わせ（原文）: 「Multimodel strategies pair a lower-cost model with a frontier model so that most tokens are billed at the lower rate. The two common patterns are an executor that escalates hard decisions to an advisor, and an orchestrator that delegates bulk work to lower-cost workers.」 — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- 日本語の呼び名: 日本語の解説記事は Opus（オーパス）、Sonnet（ソネット）、Haiku（ハイク）のカタカナ読みを括弧で添える形が見られた。例: 「Opus(オーパス) = いちばん賢い。複雑・重要な作業向け」「Sonnet(ソネット) = バランス型」。ただし取得ツールの要約で、原文のページ本文は確認していない。 — [Zenn（miyaco_log）](https://zenn.dev/miyaco_log/articles/5d119f1af1b517)（検索結果の要約。二次情報）、[clauder-navi.com](https://www.clauder-navi.com/claude-models-comparison/?setlang=ja)（二次情報）。DataCamp 日本語版は「Fable 5」「Opus 5」を英語表記で書いている（検索結果の要約）。 — [DataCamp 日本語](https://www.datacamp.com/ja/blog/claude-opus-5-vs-claude-fable-5)（二次情報）

### Inferences
- 資料の表では、段階ごとに Models overview の Description 行を「公式の位置づけ」、モデルページの Typical uses を「用途」として使える。
- 「Fable」のカタカナ表記（フェーブル）が日本の実務者の資料で定着しているかは確認できなかった。依頼者の語は「フェーブル」。英語表記（Fable）で書き、読みを添えるかは依頼者に確認が要る。

### Gaps
- Fable の日本語表記の実例（日本の著者の資料での「フェイブル」「フェーブル」など）は、検索では確認できなかった。
- 日本語の解説記事のページ本文は取得しておらず、検索結果の要約のみ。カタカナ表記を資料に書く前に、原文で確かめる必要がある。

## 3. API の単価（2026-12-16 時点、1M トークンあたりのドル）

### Takeaway
単価は Fable 5.2 が入力 $8・出力 $40、Opus 5.5 が $4・$20、Sonnet 5.5 が $2・$10、Haiku 5.5 が $0.10・$0.50 から。バッチは全モデル50%引き。1M トークンのコンテキストは Haiku 5.5 以外は標準価格で、Haiku 5.5 だけ10万トークン超のプロンプトで高くなる。

### Cited Findings
- 単価表（原文の Model pricing の該当行。単位は $/MTok）。 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)

| モデル | 入力 | 5分キャッシュ書き込み | 1時間キャッシュ書き込み | キャッシュ読み取り | 出力 | バッチ入力 | バッチ出力 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Fable 5.2 | 8 | 10 | 16 | 0.20 | 40 | 4 | 20 |
| Opus 5.5 | 4 | 5 | 8 | 0.20 | 20 | 2 | 10 |
| Sonnet 5.5 | 2 | 2.50 | 4 | 0.10 | 10 | 1 | 5 |
| Haiku 5.5（プロンプト10万トークン以下） | 0.10 | 0.125 | 0.20 | 0.01 | 0.50 | 0.05 | 0.25 |
| Haiku 5.5（プロンプト10万トークン超） | 0.50 | 0.625 | 1 | 0.05 | 2.50 | 0.25 | 1.25 |

- キャッシュ読み取りの倍率: 「Cache hits and refreshes on Claude Fable 5.2 ... are priced at 0.025x the base input price.」「Cache hits and refreshes on Claude Opus 5.5 and Claude Sonnet 5.5 are priced at 0.05x the base input price.」「All other models use the standard 0.1x multiplier.」 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- キャッシュ書き込み: 5分は入力の1.25倍、1時間は2倍。 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- バッチ: 「The Batch API allows asynchronous processing of large volumes of requests with a 50 percent discount on both input and output tokens.」 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- 長いコンテキスト: 「Claude 4.6 and later models (except Claude Haiku 5.5) ... include the full 1M token context window at standard pricing. (A 900k-token request is billed at the same per-token rate as a 9k-token request.)」「Claude Haiku 5.5 is priced by prompt length: a request whose prompt is over 100,000 tokens pays higher prices.」 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Fast mode（約2.5倍の出力速度、割増価格）: Fable 5.2 は $16/$80、Opus 5.5 は $8/$40。Sonnet 5.5 と Haiku 5.5 は対象外（取得した対応モデルの一覧に含まれない）。 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- 新しいトークナイザー: 「Claude 4.7 and later models ... use a newer tokenizer that ... produces approximately 30% more tokens for the same text.」同じ文章でもトークン数が約30%多くなる（単価の比較時に注意）。 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- 価格の変遷（参考）: Fable 5 / 5.1 は $10/$50。Fable 5.2 で $8/$40 に下がった。Fable 5.2 発表記事は「available at a lower price: $8 per million input tokens and $40 per million output tokens」（取得ツールの要約内の引用）。Sonnet 5 は導入価格が終了予定だったが、「$2/$10 ... is now the standard price. The previously scheduled increase to $3/$15 ... will not occur.」 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- Anthropic の pricing ページ（claude.com/pricing）は今回は取得していない。platform.claude.com の Pricing ページが「For the most current pricing information, see the Claude pricing page」と案内する。

### Inferences
- Fable 5.2 の価格は Haiku 5.5（10万トークン以下）の入力で80倍、出力で80倍。価格差は大きい。
- キャッシュ読み取りは Fable 5.2 で $0.20（入力 $8 の2.5%）。長いセッションを続けるときにキャッシュが効く価格設計。

### Gaps
- GitHub Copilot 経由の Claude の課金（プレミアムリクエストの倍率）は本調査の範囲外。別の調査で確認する。
- サブスクリプション（Claude Pro / Max など）の利用枠は未調査。

## 4. コンテキストウィンドウ、最大出力、知識のカットオフ

### Takeaway
現行の4モデルはすべて、コンテキストウィンドウ 1M トークン、最大出力 128K トークン、知識のカットオフ 2026年6月。100万トークンはベータヘッダー不要で標準。

### Cited Findings
- 4モデルとも「Context window: 1M tokens」「Max output: 128K tokens」「Reliable knowledge cutoff: Jun 2026」「Training data cutoff: Jun 2026」。 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 提供条件（原文）: 「For every model with a 1M-token context window, 1M is the default: you don't need a beta header, and long-context requests are billed at standard pricing, except on Claude Haiku 5.5, where prompts over 100,000 tokens cost more.」 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 100万トークンの目安（原文）: 「1M tokens is roughly 555k words or 2.5M Unicode characters on the current tokenizer ... 200k tokens is roughly 150k words.」 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 200K のモデル: 「Other Claude models have a 200k-token context window.」（Opus 4.5、Haiku 4.5 など。Opus 4.5 は 2027-01-22 に廃止予定） — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- バッチ API では、Opus 5.5、Sonnet 5.5、Haiku 5.5 で最大出力を 300K まで拡張できる（ベータヘッダー `output-300k-2026-03-24`）。Fable 5.2 は一覧に含まれない。 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- コンテキストウィンドウの定義（原文。資料の「コンテキストウィンドウ」の章で使える）: 「The 'context window' refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a 'working memory' for the model.」「more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot.」 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 含まれるもの（原文）: 「Everything in the request counts toward the context window: the system prompt, every message in messages (including tool results, images, and documents), and your tool definitions. The output Claude generates for the turn, including its extended thinking, counts too.」 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 会話の蓄積（原文）: 「each user message and assistant response accumulates within the context window, and previous turns are preserved completely.」 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 圧縮: 「For long-running conversations and agentic workflows, server-side compaction is the primary strategy for context management.」「Compaction automatically summarizes earlier parts of the conversation on the server ... It is available in beta for Claude 4.6 and later models」。ほかに context editing（古いツール結果の削除、thinking ブロックの削除）。 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 上限を超えたとき: 入力だけでウィンドウを超えると 400 エラー（「prompt is too long」）。 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Claude.ai などのチャット画面の挙動: 「Chat interfaces such as claude.ai can also manage the context window on a rolling 'first in, first out' basis.」 — [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- Anthropic のコンテキスト管理の解説記事（関連資料）: Effective context engineering for AI agents（anthropic.com/engineering/effective-context-engineering-for-ai-agents）。ページ自体は今回取得していない。Context windows ページが参照している。

### Inferences
- 1M トークンは現行4段階で共通なので、段階の差は「ウィンドウの大きさ」ではなく、価格・速度・推論の深さに出る。
- 4段階とも 1M が標準になったため、「段階ごとにウィンドウのサイズが違う」という説明は2026年12月時点では成り立たない（旧世代の Opus 4.5、Haiku 4.5 は 200K）。

### Gaps
- Claude Code、GitHub Copilot 上で実際に使えるウィンドウのサイズ（ハーネス側の制限）は未調査。ハーネスの調査で確認する。
- 圧縮（compaction）の仕様の詳細（Claude Code の /compact など）は未調査。

## 5. 推論の深さを調整する機能

### Takeaway
現行モデルの推論は「adaptive thinking」（モデルが考える量を自分で決める）で、深さは `effort` パラメータ（low / medium / high / xhigh / max）で調整する。従来の extended thinking（`budget_tokens` を指定する手動方式）は、Opus 4.6 と Sonnet 4.6 では非推奨で、より新しいモデルでは受け付けない。

### Cited Findings
- 原文: 「Adaptive thinking lets the model decide how much to think, steered by effort. Extended thinking is the manual thinking.type 'enabled' + budget_tokens mode on earlier models; it is deprecated on Claude Opus 4.6 and Claude Sonnet 4.6 and not accepted on later models.」 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- Thinking の列: Fable 5.2 と Opus 5.5 は「Adaptive (always on)」、Sonnet 5.5 と Haiku 5.5 は「Adaptive」。 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 既定の effort: Fable 5.2 は high、Opus 5.5 は medium、Sonnet 5.5 は high、Haiku 5.5 は medium。 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- effort の5段階（原文）: `max`「Absolute maximum capability with no constraints on token spending.」、`xhigh`「Extended capability for long-horizon work.」、`high`「Spends as many tokens as the task needs for excellent results.」、`medium`「Balanced approach with moderate token savings.」、`low`「Most efficient. Significant token savings with some capability reduction.」 — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort)
- effort の説明（原文）: 「The effort parameter lets you control how many tokens Claude spends when responding to requests.」「Effort is a behavioral signal, not a strict token budget.」「The effort parameter affects all tokens in the response, including: Text responses and explanations, Tool calls and function arguments, Thinking (when active)」 — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort)
- Anthropic の推奨（原文）: 「Tuning effort is often a better lever than switching models.」 — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- Fable 5.2 の推奨: 「Start with high. ... Reserve max for measuring the model's ceiling」。Haiku 5.5: 「Start with medium」。 — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort)
- 適応的 thinking は Fable 5.2 と Opus 5.5 で無効化できない: 「Adaptive thinking is always on and can't be turned off.」 — [Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)、[Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- 公式ドキュメントは、段階の名前の語感より「effort」で深さを変えることを推奨している。

### Inferences
- 資料では「モデルの段階（Fable〜Haiku）」と「推論の深さ（effort）」を別の軸として説明できる。GitHub Copilot CLI などのハーネス側での effort の名前・設定方法は別の調査で確認が要る。

### Gaps
- 日本の実務者が「adaptive thinking」「effort」を何と呼ぶか（適応的思考、推論の努力量など）は確認していない。英語のまま書くのが安全。

## 6. Anthropic の「モデルの選び方」の公式ページ

### Takeaway
公式の Choosing the right model は、効率優先（Haiku 5.5 から始める）と能力優先（Opus 5.5 から始める）の2つの開始方法と、評価セットによる検証を勧めている。

### Cited Findings
- 上記 2 の Cited Findings に引用済み（Option 1 / Option 2、選択表、評価の勧め、モデルの組み合わせ）。 — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- 評価の手順（原文）: 「Create benchmark tests specific to your use case ... Test with your actual prompts and data ... Compare performance across models for: Accuracy of responses, Response quality, Handling of edge cases ... Weigh performance and cost tradeoffs.」 — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)
- Pricing ページの費用最適化: 「Start with Claude Opus 5.5 for most workloads. Then, try a lower effort level, Claude Sonnet 5.5, or Claude Haiku 5.5, and compare cost per completed task.」 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- 別ページ「Optimizing for cost and intelligence」が、executor / advisor と orchestrator / worker の2パターンを説明する（今回は取得していない）。 — [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)

### Inferences
- 公式の初期の選択は「Opus 5.5 を既定」で、Sonnet や Haiku は「コストと速度で下げる」、Fable は「Opus で足りないときに上げる」。依頼者の資料では、段階の表の次に「公式の選び方」を一言で示せる。

### Gaps
- claude.com の「Choosing the right Claude model」（claude.com/resources/tutorials/choosing-the-right-claude-model）は検索結果に出たが、今回は取得していない。内容が古い（Haiku / Sonnet / Opus の3段階）可能性がある。

## 7. 直近3か月（2026-09-16 以降）の動き

### Takeaway
直近3か月に、Opus 5.5（9/22）、Sonnet 5.5（9/28）、Haiku 5.5（10/7）、Fable 5.2 と Mythos 5.2（11/9）が出た。Opus 5.5 と Fable 5.2 は前世代より安い。Sonnet 4.5 は 11/30 に廃止、Opus 4.5 は 2027-01-22 に廃止予定。

### Cited Findings
- 新モデル（公開日）: Opus 5.5 2026-09-22、Sonnet 5.5 2026-09-28、Haiku 5.5 2026-10-07、Fable 5.2 / Mythos 5.2 2026-11-09。 — 各モデルページ（上記）
- 値下げ: Opus 5.5 は Opus 5（$5/$25）より20%安い $4/$20（Opus 5.5 発表記事の要約）。Fable 5.2 は Fable 5.1（$10/$50）より安い $8/$40。 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)、[Opus 5.5 発表](https://www.anthropic.com/claude-opus-5-5)
- Sonnet 5 の導入価格 $2/$10 が標準価格になり、9/1 に予定していた $3/$15 への値上げは行わない。 — [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- 廃止（原文の表）: Sonnet 4.5 は 2026-09-30 に告知、2026-11-30 に廃止済み（Anthropic が運営するプラットフォーム）。Opus 4.5 は 2026-11-23 に告知、2027-01-22 に廃止予定、代替は `claude-opus-5-5`。Haiku 4.5 は「Active」で「Not sooner than October 15, 2026」（廃止予定日は未告知）。 — [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- 現行4モデルの廃止の早期の日付（「Not sooner than」）: Fable 5.2 は 2027-11-09、Opus 5.5 は 2027-09-22、Sonnet 5.5 は 2027-09-28、Haiku 5.5 は 2027-10-07。公式の約束: 「For publicly released models, Anthropic gives at least 60 days' notice before retirement.」 — [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- API の変更: `temperature`、`top_p`、`top_k` は API バージョン `2026-10-21` で削除された（400 エラー）。 — [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)
- Fable の初出は 2026-06-09（半年以内）。Fable 5 は Opus 4.8 へ「queries on cybersecurity, chemistry, and biology are routed」とする報道がある（二次情報。検索結果の要約。公式の Refusals and fallback ページは取得していない）。 — [MacRumors（二次情報）](https://www.macrumors.com/2026/06/09/anthropic-fable-5/)

### Inferences
- 半年より古い出典はない（取得した公式ページはすべて取得日 2026-12-16 の現行版）。Opus 4.5 や Haiku 4.5 に触れるなら、廃止予定を添える必要がある。

### Gaps
- 各モデルの発表記事（anthropic.com/claude-sonnet-5-5、/claude-haiku-5-5）は取得していない。モデルページの記述で足りるため。必要なら取得する。
- `anthropic.com/news/claude-fable-5` は 404。正しい URL は Fable 5 のモデルページが示す `https://www.anthropic.com/news/claude-fable-5-mythos-5`（取得していない）。

## 8. 依頼者の主張の裏付けと反証

### Takeaway
「Anthropic は4段階でモデルを出し、用途を公式に示している」は、裏付けられる。ただし、段階の数は固定ではない（旧世代は3段階、Fable の追加で4段階）。Mythos は第5の段階ではなく、Fable と同じモデルの限定提供版。

### Cited Findings
- 裏付け: Models overview が4モデルを並べ、段階ごとに説明と用途を載せている（上記 1、2）。
- 反証・注意（1）: 段階の数は変わってきた。All models 表には、Opus / Sonnet / Haiku の3段階だった世代（Opus 4.x、Sonnet 4.x、Haiku 4.5）が残り、Fable は 2026-06-09 に追加された。Models API の `line` について「Anthropic might add more lines」。 — [Models overview](https://platform.claude.com/docs/en/models/overview)、[Fable 5](https://platform.claude.com/docs/en/models/fable-5/overview)
- 反証・注意（2）: 現行の4モデルのバージョン番号が揃っていない（Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5）。段階ごとに更新の時期が違う。 — [Models overview](https://platform.claude.com/docs/en/models/overview)
- 反証・注意（3）: Mythos は一般の API では使えない（検証済みの組織のみ）。 — [Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview)
- 反証・注意（4）: 用途の記述は「Typical uses」「Examples」で、利用を限定する規定ではない。Choosing a model は「Most workloads start with Claude Opus 5.5」と述べ、段階ごとの用途は出発点の目安として示している。 — [Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model)

### Gaps
- 「各社が4段階」の他社（OpenAI など）は本ノートの範囲外。
