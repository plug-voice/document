# 文書の構造が AI の読み取りと作業の結果に影響するという主張の、根拠と反証

調査日: 2026-12-28。表記: 【公式】ベンダーの公式の指針、【研究】論文・技術報告、【事例】実務の報告、【意見】個人や組織の見解。
研究は、特に書かない限り査読の有無を確認していない arXiv のプレプリント。論文の本文は、PDF を取得して pdftotext で該当箇所を読んだ（全文の精読ではない）。引用は原語のまま。

全体の結論（詳細は各節）: 「構造化すれば AI の作業の品質が上がる」を一般論として裏付ける一次情報は見つからなかった。裏付けが比較的強いのは「曖昧さ・指示不足・矛盾・誤った記述は結果を悪くする」と「文脈は必要な分に絞る」の2つ。形式（Markdown、XML など）の違いは、新しいモデルほど小さいという結果と公式の記述がある。

## 1. 文書の形式と構造は、LLM の読み取りの正確さに影響するか

### Takeaway
ベンダーは、見出し・XML タグなどで区切ることを推奨している。研究では、形式の影響はモデルとタスクに依存し、上位のモデルほど小さい。「Markdown が最も正確」とは言えない。

### Cited Findings
公式の指針
- 【公式】Anthropic "Prompting best practices"（公表日の記載なし。2026-12-28 確認。現行モデル向けと明記）: "XML tags help Claude parse complex prompts unambiguously, especially when your prompt mixes instructions, context, examples, and variable inputs." 20k トークン以上の資料では、"Put long-form data at the top"、"Structure document content and metadata with XML tags"、"Queries at the end can improve response quality by up to 30 percent in tests, especially with complex, multidocument inputs."（数値の実験条件は非公開） — [Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- 【公式】Anthropic "Effective context engineering for AI agents"（2025-09-29。Prithvi Rajasekaran ほか）: "We recommend organizing prompts into distinct sections ... and using techniques like XML tagging or Markdown headers to delineate these sections, although the exact formatting of prompts is likely becoming less important as models become more capable." — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（取得時 anthropic.com/research/... へ転送）
- 【公式】Claude Code Docs（memory。日付なし、2026-12-28 確認）: "**Structure**: group related instructions under markdown headers and bullets. Organized sections are easier for Claude to follow than dense paragraphs."（指示ファイル CLAUDE.md について） — [Claude Code Docs](https://code.claude.com/docs/en/memory)
- 【公式】OpenAI "Prompt engineering"（日付なし、確認日 2026-12-28）: "Markdown headers and lists can be helpful to mark distinct sections of a prompt, and to communicate hierarchy to the model." "XML tags can help delineate where one piece of content (like a supporting document used for reference) begins and ends." — [OpenAI](https://developers.openai.com/api/docs/guides/prompt-engineering)
- 【公式】OpenAI "GPT-4.1 Prompting Guide"（2025年。対象は GPT-4.1 で古い）: 区切りは Markdown から始めることを推奨し、長いコンテキストの試験では "XML performed well"、"JSON performed particularly poorly."。同じ節で "The model is trained to robustly understand structure in a variety of formats." — [OpenAI Cookbook](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide)
- 【公式】Google "Prompt design strategies"（Gemini 3、4 の記述を含む現行版）: "**Use consistent structure:** Employ clear delimiters to separate different parts of your prompt. XML-style tags ... or Markdown headings are effective. Choose one format and use it consistently within a single prompt." "**Structure for long contexts:** When providing large amounts of context ... supply all the context first." — [Gemini API Docs](https://ai.google.dev/gemini-api/docs/prompting-strategies)（取得時 aistudio.google.com/docs/prompting-strategies へ転送）
- 【公式】Microsoft Learn "Prompt engineering techniques"（ms.date 2026-05-13）: "consider using Markdown or XML. The models have been trained on a large quantity web content in XML and Markdown, which might provide better results."（"might" の推測表現） 表については "GPT models can easily understand tabular formatted data." — [Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering)

研究（プロンプト・データの形式）
- 【研究・反証】McMillan "Structured Context Engineering for File-Native Agentic Systems"（v1 2026-02-05、v2 02-12。単著、HxAI Australia）。SQL 生成、9,649 回、11 モデル（GPT-5.2、Gemini 2.5 Pro ほか Claude、オープンモデル）、YAML・Markdown・JSON・TOON を比較: "format does not significantly affect aggregate accuracy (chi-squared=2.45, p=0.484), though individual models, particularly open source, exhibit format-specific sensitivities." "model capability is the dominant factor, with a 21 percentage point accuracy gap between frontier and open source tiers that dwarfs any format or architecture effect." 限界: SQL 生成とデータベースのスキーマだけで、仕様書の文章ではない。単発実行 — [arXiv:2602.05447](https://arxiv.org/abs/2602.05447)
- 【研究・古いモデル】He ら（Microsoft、MIT）"Does Prompt Formatting Have Any Impact on LLM Performance?"（2024-11-15）。プレーンテキスト・Markdown・JSON・YAML を OpenAI の GPT モデルで比較: "GPT-3.5-turbo's performance varies by up to 40% in a code translation task depending on the prompt template, while larger models like GPT-4 are more robust to these variations." 今のモデルに当てはまるとは限らない — [arXiv:2411.10541](https://arxiv.org/abs/2411.10541)
- 【研究】Chen ら "A Benchmark on LLM-Based Power Flow Computation"（2026-05-18）。Claude Sonnet 4.5、Gemini 2.5 Pro、GPT-3.5 Turbo、4形式: Gemini 2.5 Pro は、単純な叙述文が最良で、JSON 構造のプロンプトは平均絶対誤差が 3.1 倍。Claude Sonnet 4.5 は形式間でほぼ一定。限界: 3母線の電力潮流計算という狭いタスク — [arXiv:2605.18642](https://arxiv.org/abs/2605.18642)
- 【研究・注意】Lee ら "The Format Tax"（2026-04-04）は、**出力**を JSON・XML・Markdown などに指定すると推論や作文の性能が下がる、という研究。"most recent closed-weight models show little to no format tax"。入力する文書の構造の話ではないので、混同しない — [arXiv:2604.03616](https://arxiv.org/abs/2604.03616)

研究（表）
- 【研究】Wang ら "A Closer Look into LLMs for Table Understanding"（2026-03-16）: 16 モデル（主に 32B 未満のオープンモデル）の内部の挙動の分析。表の形式は扱うが、大型の商用モデルは対象外（本文の限界の節） — [arXiv:2603.15402](https://arxiv.org/abs/2603.15402)。検索の要約では「Markdown と HTML の差は通常 1〜2% 以内」とあるが、本文の該当箇所は未確認
- 【研究】Kim ら "LTEM: LLM-Friendly Table-Enhanced Markdown"（2026-10-21、v2 10-24）: "the lightweight formats LLMs handle best (Markdown, CSV) cannot express these structures [結合セル、複数段の見出し], while expressive formats (HTML, LaTeX) impose excessive token cost and parsing complexity." 形式の順位は、合成データと実データで入れ替わる（"it is difficult to generalize the superiority of a particular serialization format from a single benchmark"） — [arXiv:2610.29188](https://arxiv.org/abs/2610.29188)

文章の構造（首尾一貫性）
- 【研究・反直観】Chroma "Context Rot"（2025-07-14。Kelly Hong、Anton Troynikov、Jeff Huber。18 モデル: Claude 4、GPT-4.1、Gemini 2.5、Qwen3 など）: 長い背景文の中の情報を探す試験で、"models perform worse when the haystack preserves a logical flow of ideas. Shuffling the haystack and removing local coherence consistently improves performance." 文書の見出し構成の実験ではなく、無関係な背景文の並びの実験。古いモデル — [Chroma](https://www.trychroma.com/research/context-rot)

### Inferences
- 「見出しや区切りで、指示・資料・例を分ける」は、4社の公式指針が一致して述べる。ただし根拠となる比較実験を公開しているものはなく、主にプロンプトの書き方の指針で、仕様書の構成の指針ではない。
- 「形式の選択よりモデルの能力の影響が大きい」は複数の出典（McMillan、He ら、Anthropic の記述）と整合する。
- Chroma の結果を「構造化は逆効果」の根拠にしてはならない。

### Gaps
- 文書の**見出し構成（章立ての固定）の有無**だけを変えて、LLM の読み取りや作業の結果を比べた対照実験は、見つからなかった。
- 文書 ID・版・責任者などの**メタデータ**の効果を測った研究は、見つからなかった。
- GitHub の公式指針で、長い参照資料の構造を述べた記述は確認できなかった。

## 2. 文書の分量と置き方は影響するか

### Takeaway
長いコンテキストで性能が下がることは、研究と公式指針の両方にある。最新の上位モデルでも、特定のタスクで低下が報告されている。「1ファイル何行」の実証的な根拠はなく、ある数値は公式の目安。

### Cited Findings
- 【研究・古いモデル】Liu ら "Lost in the Middle"（2023-07、v3 2023-11。TACL）: GPT-3.5-Turbo、Claude-1.3 などで、"performance is highest when relevant information occurs at the very beginning (primacy bias) or end of its input context (recency bias), and performance significantly degrades when models must access and use information in the middle". 今のモデルに当てはまるとは限らない — [arXiv:2307.03172](https://arxiv.org/abs/2307.03172)
- 【研究】Chroma（2025-07-14、上記）: "model performance degrades as input length increases, often in surprising and non-uniform ways." 理由は説明していない — [Chroma](https://www.trychroma.com/research/context-rot)
- 【研究・新しいモデル】Martin、Roger "Classifier Context Rot"（2026-05-12）: コーディングエージェントの記録を監視させる分類タスクで、"Opus 4.6, GPT 5.4, and Gemini 3.1 miss these actions 2× to 30× more often when they occur after 800K tokens of benign activity than when they occur on their own." 文書の読み取りではなく監視のタスク。非常に長い入力（500K トークン超） — [arXiv:2605.12366](https://arxiv.org/abs/2605.12366)
- 【公式】Anthropic（2025-09-29）: "context rot: as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases." "find the smallest possible set of high-signal tokens". 必要なときにファイルを読む "just in time" と "progressive disclosure" を説明し、"file sizes suggest complexity; naming conventions hint at purpose; timestamps can be a proxy for relevance." とする — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- 【公式】Claude Code Docs: "**Size**: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." 分割して @ で取り込んでも "don't reduce its context cost" — [memory](https://code.claude.com/docs/en/memory)。"every line in it takes a little of Claude's attention on *every* task" — [best practices](https://code.claude.com/docs/en/best-practices)
- 【公式】OpenAI Codex: AGENTS.md は合計が "project_doc_max_bytes (32 KiB by default)" に達すると読み込みを打ち切る。これは上限の仕様で、品質の目安ではない — [Codex: AGENTS.md](https://developers.openai.com/codex/guides/agents-md)（取得時 learn.chatgpt.com/docs/agent-configuration/agents-md へ転送）
- 【公式】GitHub Docs: 指示は "short, self-contained statements"、"Because the instructions are sent with every chat message, they should be broadly applicable to most requests" — [GitHub Docs](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)
- 【公式】OpenAI GPT-4.1 ガイド（古い）: "long context performance can degrade as more items are required to be retrieved" — [OpenAI Cookbook](https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide)
- 【研究・反証寄り】McMillan（上記）: 10,000 テーブルまで、領域ごとに分割したスキーマで高い探索精度を保った。一方 "file size does not predict runtime efficiency" — [arXiv:2602.05447](https://arxiv.org/abs/2602.05447)
- 【意見・組織】Thoughtworks Technology Radar "Agent instruction bloat"（Caution。2026-04-15 に掲載、2026-11-04 更新）: "The instructions become long, contradictory and stale" と述べ、強制できる指示はフックや検査に移し、新しいモデルごとに不要な指示を削ることを勧める。"Anthropic removed over 80% of Claude Code's system prompt for its latest models with no measurable loss"（Radar が伝える二次情報。Anthropic の原文は未確認） — [Radar](https://www.thoughtworks.com/radar/techniques/agent-instruction-bloat)

### Inferences
- 分割の単位について言えるのは「毎回読み込むファイルは短くする」「必要なときに読むファイルは、名前や場所で見つけられるようにする」まで。仕様書の1ファイルの行数の根拠にはならない（200行は CLAUDE.md の目安）。

### Gaps
- 仕様書・設計書の分割の単位（機能ごとか、1ファイル何行か）を、比較実験で示した研究は見つからなかった。
- 2026年の上位モデルで「lost in the middle」が文書の質問応答にどの程度残るかを直接測った研究は、確認できなかった。

## 3. リポジトリの指示ファイルは、エージェントの成功率やコストに影響するか

### Takeaway
2026年の研究は、成功率はほぼ変わらないという結果が中心。コストは、増えるという結果と、時間と出力トークンが減るという結果がある。指示には従うが、リポジトリの概要は役に立たなかった。

### Cited Findings
- 【研究・反証】Gloaguen、Mündler-Sasahara、Müller、Raychev、Vechev（ETH Zurich ほか）"Evaluating AGENTS.md"（v1 2026-02-12、v3 2026-09-29）— [arXiv:2602.11988](https://arxiv.org/abs/2602.11988)
  - 比較: コンテキストファイルなし、LLM 生成、開発者が作成。SWE-bench Lite 300 件と、開発者作成のファイルがある12リポジトリの138件（CTXbench）。4つのエージェント（Claude Code の Sonnet 4.5、Codex の GPT-5.2 と GPT-5.1 mini、Qwen Code）
  - "providing context files does not generally improve task success rates, while increasing inference cost by over 20% on average."
  - LLM 生成: 解決率が SWE-bench で 0.5%、CTXbench で 2% 低下（p = 87%、37%。有意でない）。コストは 20%、23% 増
  - 開発者作成: 平均 2.4% 改善（p = 21%。有意でない）。LLM 生成より有意に良い（p = 3.8%）。コストは最大 19% 増
  - "instructions in the context files are well followed by coding agents, repository overviews, although popular and recommended by model providers, are not helpful." "context files are useful for specifying non-standard coding practices"
  - 【裏付け側の結果】文書をすべて取り除いたリポジトリでは、LLM 生成ファイルが平均 2.7% 改善した（本文 Figure 12 の節）
  - 限界: "The current evaluation is focused on Python." 訓練データに少ない言語やツールチェーンでは違う可能性を、著者が挙げている（組み込みの C には、そのまま当てはめられない）
- 【研究・裏付け（効率）】Lulla ら "On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents"（v1 2026-01-28、v2 03-30。ICSE JAWs 2026 と本文のヘッダーにある）: 10 リポジトリ、124 PR、Codex（gpt-5.2-codex）のみ。AGENTS.md ありで、実行時間の中央値が 28.64% 減、出力トークンが 16.58% 減、"while maintaining a comparable task completion behavior"。正しさの完全な評価はしていない（"does not constitute a full correctness evaluation"）。課題文は、PR の差分から LLM が生成したもの — [arXiv:2601.20404](https://arxiv.org/abs/2601.20404)
- 【研究・反証】Khatri "Do Context Files Help Coding Agents?"（2026-07-28。単著、独立研究者）: Claude Code と Codex、3リポジトリ17タスク、288回。"Context strategy does not measurably move correctness on either agent (bounded to ≤10–15pp via equivalence testing)". 失敗の原因は "implementation skill"（機能の設計、パターンの選択）で、リポジトリの知識の不足ではない。限界: 小規模（"a 10pp effect is undetectable"）、Python の3リポジトリ — [arXiv:2607.27250](https://arxiv.org/abs/2607.27250)
- 【意見・組織】Thoughtworks Radar（2026-04）: "research suggests that hand-written versions are often more effective than LLM-generated ones." — [Radar](https://www.thoughtworks.com/radar/techniques/agent-instruction-bloat)
- 【公式】Claude Code Docs: 指示ファイルには、コードから分からないことだけを書く（テストや lint の正確なコマンド、誤解を招くコードの場所、リポジトリにない決定、2回直したこと） — [best practices](https://code.claude.com/docs/en/best-practices)

### Inferences
- Gloaguen と Lulla は指標（成功率と推論コスト／実行時間と出力トークン）も対象も違うので、直接の矛盾ではない。
- 「指示ファイルを置けば成功率が上がる」とは書けない。「書いた指示には従う。コードから分からない決まりを書くのに有用」までが安全。

### Gaps
- 仕様書・設計書（指示ファイルではない）を整備したリポジトリと、していないリポジトリを比べた研究は、この観点では見つからなかった。
- C/C++ や組み込みの開発を対象にした評価は見つからなかった。

## 4. 要件の書き方は、コード生成やテスト生成の正確さに影響するか

### Takeaway
曖昧な要件が生成コードの正確さを下げること、仕様を明示させると一部のテストや規則違反が改善することは、研究がある。一方、仕様の成果物があっても欠陥は減らないという大規模な観察研究と、仕様駆動開発のレビュー負担を指摘する評価がある。EARS の効果を測った研究は見つからなかった。

### Cited Findings
曖昧さ
- 【研究・裏付け】Yang ら "Clarity Is Not Assumed"（2026-04-23、v2 09-27。ASE '26）: 関数単位の 1,304 タスクに、語彙・構文・意味・漠然の4種の曖昧さを1か所ずつ入れた（Orchid）。"ambiguity consistently degrades the performance of all evaluated LLMs, with the most pronounced negative effects observed in highly advanced models." 例: GPT-4 は Orchid-BCB で 28 ポイント超の低下、Qwen-2.5-Coder は約8ポイント。モデルは GPT-4、DeepSeek-V3、Claude-3.5、CodeLlama、Qwen-2.5-Coder、DeepSeek-R1 で、**2023〜2025年の古いモデル**。限界: 関数単位のみで、不完全さや矛盾は対象外 — [arXiv:2604.21505](https://arxiv.org/abs/2604.21505)
- 【研究・裏付け】Fang ら（北京大学）"ClarifyCodeBench"（2026-07-01、v2 08-31）: GPT-5、Claude Sonnet 4.5、Gemini 2.5 Flash、DeepSeek-V3.2 など6モデル。"Strong code generation performance does not inherently translate to effective requirement clarification"、曖昧さが増えると確認の性能が急に下がる。限界: 競技プログラミング型の問題に人手で曖昧さを付けたもの — [arXiv:2607.00711](https://arxiv.org/abs/2607.00711)

仕様を明示する効果
- 【研究・裏付け】Tufano ら（Google）"Grounding AI Agents in Contracts"（2026-08-17。SpecOps '26）: エージェントに、テストの前に事前条件・事後条件・未定義の挙動を書き出させる。Google の本番の不具合で、不具合の検出率が 9.8 ポイント（p = 0.0352）、分岐カバレッジが 2.5 ポイント（p = 0.0034）改善。評価されたのは Gemini 3.0 Flash。仕様は**エージェントがコードから書き出す**もので、人が書く要件書の効果ではない — [arXiv:2608.17177](https://arxiv.org/abs/2608.17177)
- 【研究・裏付け（条件付き）】Dhuri "Specification Before Generation"（2026-09-20、v3 12-08。単著、事前登録は自己申告の日付）: 50 課題、5モデル（claude-sonnet-5、gpt-5.6-sol、gemini-3.1-pro、deepseek-v4-pro、qwen3.8-27b）。267語の「満たすべきこと」の前置きを付けると、そこに書いた規則の違反が 148 → 23。ただし、厳しい数え方では差が縮み（29 → 22 は有意でない条件もある）、セキュリティの仮説は不成立。v3 は前の版の誤りを訂正した版 — [arXiv:2609.23270](https://arxiv.org/abs/2609.23270)

仕様駆動開発の効果
- 【研究・反証】Hill "Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects"（ESEM 2026、査読付き会議、LIPIcs vol.394）: 119 リポジトリ、88,052 PR。"None of the five hypotheses are supported." 傾向スコアで揃えると、仕様のある PR とない PR の欠陥混入の差は −0.6 ポイント（p = 0.133）。仕様の品質の点数も欠陥を予測しない（p = 0.164）。"developers spec their hardest work." **重要な限界**: 対象の「仕様」は主に課題票への参照（処置の 97.5%）で、Spec Kit や Kiro の出力を含むリポジトリはない。著者は "should not be read as a measurement of SDD tool adoption" と述べる — [LIPIcs PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf)
- 【研究・実態】Agarwal、Singhal、Macvean、Vasilescu、Breaux（CMU、Google）"Spec-Driven Development as Prescribed and as Practiced"（2026-08-25、v5 11-16）: Reddit、実務者21人（ツール作成者8人を含む）、73,030 リポジトリの仕様ファイル。多くの参加者が、仕様でエージェントの作業が信頼できるようになったと述べた（ただしモデルの改善の効果と切り分けられない）。一方、計画とレビューのコストが増え、仕様と成果物の量が "outgrew human ability to review"。実装の詳細を書くほど仕様が古くなりやすい — [arXiv:2608.25202](https://arxiv.org/abs/2608.25202)
- 【研究・事例】Abdo、Brom "A Gated Spec-Driven Workflow"（2026-11-03）: 著者自身の7プロジェクト9機能の記録の分析。弱点は、自分の検査を自分で実行して判定する取りまとめ役だった。効果の比較実験ではない — [arXiv:2611.05094](https://arxiv.org/abs/2611.05094)
- 【意見・実践者の評価】Birgitta Böckeler（Thoughtworks）"Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl"（2025-10-15。**半年より古く、当時の版の評価**）: Spec Kit の生成する markdown は "repetitive ... very verbose and tedious to review"、"I'd rather review code than all these markdown files." Kiro は小さな不具合の修正には冗長。エージェントが、既存クラスの説明を新しい仕様と取り違えて重複を作成した例。大きな事前設計への懐疑 — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- 【意見・組織】Thoughtworks Radar "Spec-driven development"（Assess、2025-11。現行版には非掲載と表示） — [Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)。"GitHub Spec Kit"（Assess、2026-04-15。現行版には非掲載と表示）: 主に既存のシステムで試し、手戻りは "unclear intent, hidden assumptions and late discovery of constraints" から生じるとする。一方、指示の肥大と context rot、"overly verbose markdown outputs that increased cognitive load" を報告。経験のある技術者が最も価値を引き出す、とする — [Radar](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- 【公式】GitHub Docs: エージェントに渡す課題には、"A clear description of the problem"、"Complete acceptance criteria on what a good solution looks like"、"Directions about which files need to be changed" を含める — [GitHub Docs](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results)

定型の記法
- 【研究・対象外に近い】Gherkin の**生成**の研究（例: [arXiv:2607.01980](https://arxiv.org/html/2607.01980v1)、SEET 2026）はあるが、本文は未確認で、Gherkin で書くとコードが良くなるかの研究ではない。

### Inferences
- 根拠の強さは「曖昧さを除く」「受け入れ基準を書く」＞「仕様駆動開発という進め方全体」。後者の効果は実証されていない。
- 要件 ID やトレーサビリティがコード生成の正確さを上げる、という根拠は見つからなかった。ID は人とツールの追跡のため、と説明するのが安全。

### Gaps
- EARS、Given/When/Then の有無を対照比較して、コード生成やテスト生成の正確さを測った研究は、見つからなかった（2025年の Gherkin→テストコードの研究 arXiv:2506.06509 は本文未確認のため載せない）。
- 要件 ID の効果を測った研究は見つからなかった。
- 検索の要約にあった「EARS で手戻り 30〜40% 減」はベンダーの主張の孫引きで、原文を確認できないので使わない。

## 5. 未確定事項を明示すること、AI に推測させず質問させること

### Takeaway
指示が足りないとき、エージェントは確認せずに推測して実行する傾向がある（2026年の研究）。確認の役割を持たせる、権限の範囲を書く、といった対策で改善する例がある。「文書に未確定箇所を書く」ことの効果を直接測った研究は見つからなかった。

### Cited Findings
- 【研究・裏付け】Ji ら（香港科技大学ほか）"Coding Agents Are Guessing"（2026-07-02）: DevOps の 69 タスク群、2,208 の指示の変種。OpenCode、Claude Code、Codex（claude-haiku-4.5、Codex-5.1-mini、DeepSeek-v4 系）。"underspecification does not mainly make agents fail; it makes them guess. 55.8–67.8% of runs violate at least one boundary." 限界: 小型モデル中心、確認なしの自律実行、コンテナ上の抽象化（著者は下限の負荷試験と位置づける） — [arXiv:2607.02294](https://arxiv.org/abs/2607.02294)
- 【研究・裏付け】Edwards、Schuster（ウィーン大学）"Ask or Assume?"（2026-03-27、v2 09-07）: 情報を削った SWE-bench Verified。Claude Sonnet 4.5 で、不足の検出を分担する複数エージェント構成は解決率 69.40%、単一エージェントは 61.20〜61.60%、相談できない条件は 54.80%（本文）。利用者は LLM（GPT-5.1）の模擬で、実際の人では違う可能性 — [arXiv:2603.26233](https://arxiv.org/abs/2603.26233)
- 【研究】Yang ら（上記）: LLM は曖昧な要件に気づくことはできても、適合率が低く、箇所の特定と解消が苦手 — [arXiv:2604.21505](https://arxiv.org/abs/2604.21505)
- 【研究・二次引用】Abdo、Brom が紹介する Qu らの試行: 権限の範囲内・範囲外を書いた段落を指示から除くと、範囲外の操作が 0.0% → 17.1%（76組、Claude Code と GLM-4.6）。原論文は未確認 — [arXiv:2611.05094](https://arxiv.org/abs/2611.05094)
- 【公式】Claude Code Docs: 要望が固まっていないときは、AI に質問させる（"Ask Claude to interview you instead"）。仕様ができたら "start a fresh session to build from it" — [best practices](https://code.claude.com/docs/en/best-practices)
- 【公式】OpenAI "GPT-5 prompting guide"（2025年）: "poorly-constructed prompts containing contradictory or vague instructions can be more damaging to GPT-5 than to other models" — [OpenAI Cookbook](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)。同じ指針は、曖昧さは自分で解消して進むよう指示する例も載せる（"Resolve ambiguity proactively: choose the most probable interpretation"）。質問させるか推測させるかは、用途で指示を変える
- 【公式】Claude Code Docs（memory）: "if two instructions contradict each other, Claude may pick one arbitrarily." — [memory](https://code.claude.com/docs/en/memory)

### Inferences
- 文書に「未確定」と書くことは、AI が推測で埋めるのを防ぐための合理的な対策だが、効果を示す直接の根拠はない。「指示が不足すると推測する」という研究と組み合わせて「効果が実証された」と書かないこと。

### Gaps
- 仕様書内の未確定の印（Spec Kit の [NEEDS CLARIFICATION] など）の有無を比べた研究は見つからなかった。

## 6. 図の表現（テキストの図と画像）

### Takeaway
テキストの図（Mermaid）のほうが読み取りやすいという研究はあるが、主にオープンモデルで顕著で、商用モデルでは差が小さいか逆転する場合がある。テキストの図なら正しく読めるわけでもない。

### Cited Findings
- 【研究・裏付け（条件付き）】Wang ら "Code-Vision"（2025-02-17。**古いモデル**: GPT-4o、Claude 3.5 Sonnet、Gemini など）: フローチャートを画像で与える場合と Mermaid で与える場合を比較。"most models exhibit performance improvements. This suggests that the mermaid, being a more structured and textual representation, may be easier for MLLMs to interpret"。改善が大きいのはオープンモデル（"Open-source models show substantial improvements with mermaid inputs"）。全モデルで一様ではない — [arXiv:2502.11829](https://arxiv.org/abs/2502.11829)
- 【研究・反証寄り】Kulkarni ら "Enhancing Circuit Diagram Understanding via Near Sight Correction Using VLMs"（2026-12-21）: VLM は回路図から Mermaid を高い精度で生成できるが、"VLMs have the limitations in analyzing this connection information in mermaid codes while performing VQA task."。回路図という特殊な図 — [arXiv:2612.34335](https://arxiv.org/abs/2612.34335)
- 【公式】Google は、画像などの入力を "treat them as equal-class inputs" とし、指示で明示的に参照することを勧める。テキストの図を勧める記述ではない — [Gemini API Docs](https://ai.google.dev/gemini-api/docs/prompting-strategies)

### Inferences
- 「正本は Markdown」の前提では、Mermaid の利点は、差分を管理できること、AI が画像を開かなくても同じファイルで読めること（検索の対象にもなる）と説明するほうが安全で、「AI は画像の図を読めない」とは書けない。

### Gaps
- 2026年の上位モデルで、ソフトウェアの設計図（シーケンス図、状態遷移図）を画像とテキストで比較した研究は見つからなかった。PlantUML との比較も見つからなかった。
- 「図の内容を文章でも書く」ことを AI 向けに勧める公式指針は確認できなかった。

## 7. 日本語の文書に固有の話

### Takeaway
日本語の文書で、主語の省略などが LLM の読み取りに与える影響を測った研究は見つからなかった。日本の研究には、要求仕様書を構造化して LLM に渡すと、品質検査の指摘の精度が上がった例がある。

### Cited Findings
- 【研究・裏付け】水野・村瀬・不破・塚原・中江（デンソー、デンソー IT ラボラトリ、デンソークリエイト。著者の所属は冒頭の表記から）"Application of Large Language Models to Quality Inspection Based on a Software Requirements Specification Metamodel"（人工知能学会全国大会 2025、3Win5-61。本文は日本語、要旨は英語）: 実際の要求仕様書の人手の検査結果と比べ、GPT-4o（2024-10-21 版）で「LLM 単体」「LLM＋表レイアウト（Azure AI Document Intelligence）」「LLM＋KG（仕様書のメタモデルに基づくナレッジグラフ）」を比較。表1の再現率／適合率: 完全な場合分け 0.00/0.30 → 0.50/0.29 → 0.75/0.65、誤った記載場所 0.11/0.16 → 0.79/0.46 → 0.90/0.82、単一の要求 0.5/0.41 → 0.59/0.54 → 0.68/0.60、機能要求の不足（適合率のみ）0.51 → 0.78 → 0.88。限界: 検査（レビュー）のタスクでコード生成ではない。ルールは4つ。古いモデル。表は PDF のページ画像で確認（本文の日本語はテキスト抽出できなかった） — [J-STAGE](https://www.jstage.jst.go.jp/article/pjsai/JSAI2025/0/JSAI2025_3Win561/_pdf/-char/en)
- 【研究・未確認】ソフトウェア・シンポジウム2026「関連成果物を用いたLLM支援型要件定義書の完全性レビュー」（検索の要約のみで本文未確認） — [J-STAGE](https://www.jstage.jst.go.jp/article/ssproceedings/202606/0/202606_1/_article/-char/ja)
- 【意見・個人】日本語の主語などの省略が曖昧さの原因になるという解説記事はある（研究ではない） — [Zenn](https://zenn.dev/asuene/articles/f7c42f689e7670)（検索の要約のみ）

### Inferences
- デンソーの結果は「仕様書の要素（要求 ID、理由、未決定事項など）の型を決めて構造化すると、LLM が検査しやすくなる」例として使える。ただし、文書の見出しを整えた効果ではなく、メタモデルに基づくナレッジグラフ化の効果である。

### Gaps
- 日本語の主語の省略や曖昧表現と、LLM の読み取り精度の関係を測った研究は、見つからなかった。
- 日本語の文書の構造化に関するベンダーの公式指針は、確認できなかった。

## 8. 「人に読みやすい文書は AI にも読みやすい」という主張と反対の情報

### Takeaway
Anthropic は「同僚が迷う指示は AI も迷う」という趣旨の目安を示している。一方、AI に向く文書は人向けと違う、という意見もある。どちらも研究の結果ではない。

### Cited Findings
- 【公式・裏付け】Anthropic: "**Key test:** Show your prompt to a colleague with minimal context on the task and ask them to follow it. If they'd be confused, Claude will be too."（プロンプトについての目安） — [Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- 【公式・裏付け】Anthropic（2025-09-29）: 失敗の型の1つは、曖昧な指針や "falsely assumes shared context" — [Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- 【意見・反対】MongoDB の Dachary Carey の発言を GitBook が State of Docs Report 2026 から引用: "Good for humans is not good for agents. Tokens are expensive and context is a public good. Agents need the smallest possible unit of docs that will help them complete their task."（GitBook の記事での引用。報告書の原文は確認できなかった） — [GitBook](https://www.gitbook.com/blog/best-ai-documentation-tools)
- 【研究・関連】Chroma の「論理的な流れがある背景文のほうが成績が悪い」は、人の読みやすさと LLM の成績が一致しない例だが、条件が限られる（1節を参照） — [Chroma](https://www.trychroma.com/research/context-rot)

### Inferences
- 安全な言い方は「前提を知らない同僚が迷う書き方は、AI も迷いやすい（Anthropic の目安）。人向けの冗長な説明は、AI には読み込む量の負担になる」。

### Gaps
- 人の読みやすさと LLM の読み取り精度の相関を測った研究は、見つからなかった。

## 9. 構造化・テンプレート化の弊害、中身が誤っている場合

### Takeaway
弊害は3種類の一次情報がある：文書の量とレビューの負担、仕様とコードの食い違い、古い・誤った記述が AI を誤らせること。構造を整えても、中身が古ければ害になる。

### Cited Findings
誤った記述の害
- 【研究】Xia、Huang、Chen、Zheng（中山大学）"When Comments Mislead"（ASE 2026。要旨のみ確認）: 古いコメントは "can bias generated code toward historical implementations, producing outputs that remain globally plausible while failing in regions where the implementation has changed"。"challenge the common assumption that richer context is uniformly beneficial"。対象はコメントで、仕様書ではない — [ASE 2026](https://conf.researchr.org/details/ase-2026/ase-2026-research-track/29/When-Comments-Mislead-An-Empirical-Study-of-Outdated-Comments-in-LLM-Based-Code-Comp)（DOI 10.1145/3832783.3834359）

仕様とコードの食い違い
- 【研究】Mehboob、Noller "Spec Decay in OpenSpec"（2026-12-24）: 257 リポジトリ。Python と TypeScript で、後からテストを編集した 2,258 組の 10.1%、検査したシナリオ 981 件の 7.7% に、仕様との矛盾を LLM の判定が報告。手作業の確認から、報告の実際の正しさは 61%、53% と推定。Java のテストでは 0 件。矛盾の 69.8% は、仕様が直されないまま — [arXiv:2612.40537](https://arxiv.org/abs/2612.40537)
- 【研究】Agarwal ら: 実装の詳細を含む仕様は古くなりやすい（実装の詳細がある仕様の 75% にクラス名、関数名、ライブラリの版がある）。定期的な検査や E2E テストは食い違いを示せるが、どちらが誤りかは示せない — [arXiv:2608.25202](https://arxiv.org/abs/2608.25202)

量とレビューの負担
- 【研究】Agarwal ら: "SDD shifts token cost, time, and cognitive load from implementation to planning."、"a spec can become larger than the code" — [arXiv:2608.25202](https://arxiv.org/abs/2608.25202)
- 【意見】Böckeler（2025-10）: 冗長で重複した markdown のレビュー負担（4節） — [martinfowler.com](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- 【意見・組織】Radar: 指示の肥大（2節）、"overly verbose markdown outputs that increased cognitive load" — [Radar](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)

その他
- 【研究】Hill（ESEM 2026）: 仕様の品質の点数（ツールが勧める観点で採点）は、欠陥も手戻りも予測しなかった（p = 0.164、0.860）。対象は主に課題票（4節の限界） — [LIPIcs](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.84/LIPIcs.ESEM.2026.84.pdf)
- 【公式】強制が必要な決まりは、文書ではなくフックや権限で守らせる（"For a rule you don't want left to Claude's judgment, use a hook, a deny rule, or a managed setting."） — [Claude Code Docs](https://code.claude.com/docs/en/best-practices)

### Inferences
- 依頼者の3つの作業への対応（根拠の強さの整理。調査者の判断）:
  - 型を決める: 公式指針（見出しで区切る）と、デンソーの構造化の研究が間接の根拠。固定の章立ての効果を直接示す実験はない。型を埋めるための冗長な記述は弊害になる
  - 識別情報を付ける: AI の作業の品質を上げる根拠は見つからなかった。版と更新の管理は、古い記述の害を防ぐ手段として説明できるが、これは推論
  - 図と不明点を文字にする: Mermaid は条件付きの根拠（古いモデル中心）。不明点の明示は、指示不足で推測するという研究が間接の根拠
- 資料の主張は「構造化すると品質が上がる」ではなく、「AI は、書かれていないことを推測し、古い記述や矛盾に引きずられる。だから、必要なことを、曖昧さと矛盾なく、必要な分だけ読める形で書く」のほうが、確認できた事実と合う。

### Gaps
- テンプレートを埋めるための冗長な記述が、AI の成績を下げることを直接測った研究は見つからなかった。
- 「構造は整っているが中身が誤っている仕様書」を対照にした研究は見つからなかった（コメントの研究が最も近い）。
