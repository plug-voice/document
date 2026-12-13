# 大手テック以外のソフトウェア企業・AI ネイティブ企業の事例と、AI 時代の測定の枠組み

調査日: 2026-12-13。調査は約17回の検索・取得で打ち切った（上限の目安に達したため）。未調査の項目は各節の Gaps と末尾に書いた。
注意: 「原文」は WebFetch が返した抜粋であり、ページ全文の目視ではない。資料に使う前に、依頼者のルールどおり原文を自分で確認すること。

## 事例ごとの記録（Uber、Atlassian、Cursor、Airbnb、Anthropic、Shopify）

### Takeaway
事例として1章を書ける具体性があるのは Uber（uReview）、Cursor（Bugbot）、Atlassian（Rovo Dev）の3社。いずれも「コード量」ではなく、AI の指摘が実際に修正されたか（addressed / resolution rate）で AI レビューを評価している。ただし、3社とも「ゾーン分析（レビュー密度など）をやめた」とは書いていない。測るものを変えた事例ではあるが、従来指標が破綻したという記述は見つかっていない。Airbnb は検証ゲート（Jest、lint、tsc）の自動化の事例。Shopify と Anthropic は、品質判定の仕組みに関する一次情報を取れていない。

### Cited Findings

#### Uber（AI コードレビュー uReview）
- 公表日 2025-08-12（半年より古い。2026年の更新は未確認）。題名「uReview: Scalable, Trustworthy GenAI for Code Review at Uber」。"uReview today analyzes over 90% of the weekly ~65,000 diffs (equivalent of pull requests) landed at Uber." — [Uber Blog](https://www.uber.com/blog/ureview/)
- 課題は偽陽性。"The main challenge of AI code review is false positives from two sources:"（LLM の幻覚と、正しいが重要でない指摘）。"Developers quickly lose confidence in a tool that generates low-quality or irrelevant suggestions." — 同上
- 本番の指標（Uber 自身の集計。組織の発表）: "Engineers who interact with the tool mark 75% of its comments as useful."（有用率。「ツールに反応した技術者」のうちの割合）、"we see on average 65% of comments being addressed in the same changeset."、人のコメントは "only 51% of human-written comments are considered as bugs by the author and addressed in the same changeset." — 同上
- 「addressed」の定義: 最終コミットで5回再実行し、"A comment is considered addressed if none of the re-runs reproduce a semantically similar comment." — 同上
- 仕組み（図にできる流れ）: コメント生成 → 別のプロンプトが品質を採点し信頼度を付ける → しきい値（"per assistant, per language, and comment category"）で除外 → 投稿。評価用に人が注釈した benchmark で precision・recall・F1 を測る（値は記事に書かれていない）。"OpenAI® o4-mini-high as the review grader." — 同上
- 記事は、従来の品質指標が問題になったとは述べていない（取得結果に該当なし）。

#### Cursor（AI レビュー Bugbot）
- 2026-01-15「Building Bugbot」。"It uses AI to determine, at PR merge time, which bugs were actually resolved by the author in the final code."（resolution rate）。40の大きな実験で "from 52% to over 70%"。オフライン評価は BugBench: "a curated benchmark of real code diffs with human annotated bugs." "Resolution rate directly answers whether Bugbot is finding real issues that engineers fix." — [Cursor Blog](https://cursor.com/blog/building-bugbot)
- 2026年4月の投稿で 78.13%（50,310 PR）、Greptile 63.49%、CodeRabbit 48.96% と比較したという報告 — 検索結果の要約のみ。Cursor の原文は未確認。ベンダー自身の比較で利害がある。
- 「precision ではなく resolution rate」を選んだ理由は、原文に記述がない。

#### Atlassian（Rovo Dev）
- 2026-05-31「Reimagining software development around an AI-native SDLC」。指標は "draw on the DX AI Measurement Framework"。Speed（PR Throughput）、Efficiency（Developer Hours Saved）、Quality（Change Failure Rate）、Satisfaction。"We found that Rovo Dev drives a 19% increase in merged PRs per repo."、"Surveyed developers ... reported saving 2-4 hours per week on coding and review tasks."（アンケート） — [Atlassian Blog](https://www.atlassian.com/blog/ai-at-work/ai-native-sdlc-paying-off-per-developer-per-week)
- 品質は未測定。"Quality and satisfaction are next on our list. They take longer to measure properly, but they're just as important." "quality and satisfaction look stable for Rovo Dev users"（数値なし）。— 同上
- "initial productivity gains are lost to rework in review, refactoring, testing, and maintenance"（低品質な AI 出力の場合）。— 同上
- コードレビューの効果（検索結果の要約のみ。原文未確認）: PR サイクルタイム 30.8% 減（ICSE'26 採択と記載）、最初のレビューコメントまでの待ち 平均18時間（PR サイクルタイムの26%）。[How we cut PR cycle time with AI code reviews](https://www.atlassian.com/blog/rovo/how-we-cut-pr-cycle-time-with-ai-code-reviews)

#### Airbnb（AI によるテスト移行）
- 2025-04-01（半年より古い）。Enzyme から React Testing Library へ約3.5K ファイル。手作業の見積もり "1.5 years of engineering time"、実績 "just 6 weeks"。ファイルごとに Jest、lint、tsc の検証ゲートを通し、失敗したら誤りを入れたプロンプトで LLM に再試行させる（多くは10回以内）。初回の一括実行で "75% of our target files in just four hours"、4日の調整で 97%、残り 3% は人が約1週間で完了。— [Airbnb Tech Blog](https://airbnb.tech/?p=366)
- 品質指標の変更ではなく、自動の検証ゲートを判定に使う事例。ウォーターフォールの読む人には「機械的に判定できる検証を、AI の修正ループの終了条件にする」例として使える。

#### Anthropic（AI ネイティブ企業）
- 2026年1月、広報が Fortune に "company-wide the figure is between 70% and 90%"（AI が書くコードの割合）と述べたと報じられた。Claude Code 自身のコードは約90%。— 検索結果の要約（二次情報）。原文未確認。
- 2026年5月に「80%超」とする報道は二次情報のみ。レビューが律速になったとの論評もあるが、Anthropic の原文は見つかっていない。
- 2025年12月の社内調査（132人）の存在は検索結果で確認。品質判定の仕組みの記述は未取得。

#### Shopify
- 2025年4月の CEO 社内メモ（後に公開）: "Reflexive AI usage is now a baseline expectation at Shopify"、AI の利用を業績評価・ピアレビューの質問に加える、"Before asking for more Headcount and resources, teams must demonstrate why they cannot get what they want done using AI." — 検索結果の要約（二次情報）。[Shopify 採用ページ](https://www.shopify.com/careers/candidate-guide/ai-usage) に関連ページあり（本文は未確認）。
- 品質の測り方・判定の仕組みに関する一次情報は見つからなかった。「AI 利用を評価に入れる」は、Thoughtworks が Caution とする活動量指標の目標化に近い。事例として1章にするには不足。

### Inferences
- Uber、Cursor は、AI の指摘を「修正されたか」で測り、人のコメントとも同じ尺度で比べている。ゾーン分析のレビュー指摘率（指摘数 / 規模）に相当する値を、規模ではなく「修正された割合」に置き換えたとも読める。これは調査者の解釈で、各社がそう述べたわけではない。
- 依頼者の主張 (b)(c)(d) を直接裏付ける、各社の記述は見つからなかった。

### Gaps
- Stripe、Coinbase、Spotify、Netflix、LinkedIn、Booking.com、Dropbox、Duolingo、OpenAI、Cognition は未調査。時間と呼び出し回数の上限による。
- Uber 以外の、2026年9月以降の一次情報は取得できていない。Uber と Airbnb は半年より古く、2026年の続報は未確認。
- Shopify の品質判定、Anthropic の原文（70〜90%、80%超）は未確認。

## 測定の枠組み（DX、DORA、Thoughtworks、Faros ほか）

### Takeaway
複数の枠組みが、コード量や AI 生成率などの活動量を目標にすることを戒め、変更失敗率・手戻り率・最初の受け入れ率・リードタイムを見るよう勧めている。ただし、規模あたりのレビュー密度や試験密度を指標とする従来の方法そのものへの言及は、取得できた範囲にない。

### Cited Findings
- Thoughtworks Technology Radar「Coding throughput as a measure of productivity」: Caution。初版 2026-04-15、更新 2026-11-04。"they're poor proxies for real productivity gains."（AI 生成コードの割合、トークン消費を指す）、"Treating activity metrics as targets rather than signals risks falling prey to Goodhart's law." "We've seen developers generating AI busywork simply to hit these targets." 代わりに "first-pass acceptance rate — how often AI output can be used with minimal rework." を挙げ、"lower acceptance rates tend to increase change failure rates, while repeated iteration cycles extend lead time for changes"。数値の目標は書かれていない。— [Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/coding-throughput-as-a-measure-of-productivity)
- Radar の DORA 項目に5つ目の指標として rework rate が入ったとする要約あり（原文未確認）。— [Thoughtworks Radar techniques](https://thoughtworks.com/radar/techniques)
- DX「AI Measurement Framework」: 3つの次元 "utilization, impact, and cost"。"Metrics like code generation volume are particularly susceptible to gaming." "we strongly caution against top-down mandates or using metrics for individual performance evaluation." 影響の指標に PR throughput、Perceived Rate of Delivery、Developer Experience Index。公表日は記載なし（© 2026）。DX は開発者生産性ツールのベンダー（利害あり）。— [DX](https://getdx.com/ai-measurement-framework/)
- DX Core 4: speed、effectiveness、quality、business impact の4次元。DORA、SPACE、DevEx を統合したとされる。— [DX Docs](https://docs.getdx.com/dx-core-4/)
- DX「The quality paradox of AI-generated code」（更新 2026-09-02、2026年Q2のデータ、500社超）: "52.7% of code is AI-authored"、"Median PR size nearly doubled over the year"、"Change failure rate volatility widened in Q2, with many organizations now swinging plus or minus three percentage points against a 4% industry benchmark"、"change confidence fell 6.1%"、"code maintainability improved 3.8%"。"It's important not to turn correlation into causation here." — [DX](https://getdx.com/blog/the-quality-paradox-of-ai-generated-code/)
- Faros AI「AI Productivity Paradox Report 2025」（2025-07-23。10,000人超、1,255チーム。ベンダー調査）: AI を多く使うチームで "PR review time increases 91%"、"a 9% increase in bugs per developer"、"a 154% increase in average PR size"、"merge 98% more pull requests"、"we observed no significant correlation between AI adoption and improvements at the company level"。— [Faros AI](https://www.faros.ai/blog/ai-productivity-paradox-report-2025)
- Faros の2026年版（「Acceleration Whiplash」。22,000人、4,000チームと同ページに記載）の数値（バグ +54%、レビュー時間 +441.5% など）は、二次情報のみで、InfoWorld の要約（最大 +225%）と食い違う。使用不可。
- DORA「AI Capabilities Model」（2025年。7つの能力）。dora.dev の取得では "AI's primary role is as an amplifier, magnifying an organization's existing strengths and weaknesses." のみ確認。能力の一覧と数値は未確認。小さなバッチで作業することを能力の1つとし、AI が大きなコードを出すとレビューとテストが難しくなるためと説明する（検索結果の要約）。— [DORA](https://dora.dev/ai/capabilities-model)

### Inferences
- 3つの枠組み（Thoughtworks、DX、Faros）に共通するのは、規模・量の増加が前提になり、PR サイズとレビュー時間が膨らむことが問題とされている点。依頼者の主張 (b) の「規模あたりの指標が意味をなさない」を、直接述べる記述は見つかっていない。PR サイズが倍増する、という事実は規模の分母が不安定になる傍証にはなる。
- 反証寄り: DX は変更失敗率が概ね横ばいで、AI が品質を下げたとは言えないと注意している（上記の相関と因果の記述）。

### Gaps
- SPACE の一次情報、LinearB・Jellyfish・Swarmia の指標の提案（Jellyfish の記事が存在することだけ確認）は未取得。
- Martin Fowler のサイトで、AI 時代の指標に関する記述は、検索で見つからなかった。
- DORA 2025 レポートの原文（不安定性が増すという主要な結果など）は取得できなかった。
- 「ゾーン分析（指標の組み合わせによる工程移行の判定）が破綻している」(d)、「世界中の企業で起きている」(e) を直接示す一次情報は、今回の範囲で見つからなかった。探した範囲: 上記の事例と枠組みの検索のみ。

## 反証（AI 導入で品質が下がった、従来指標に戻した事例）

### Takeaway
今回の範囲で「従来指標に戻した」事例は見つからなかった。品質低下の傍証は Faros（バグ +9%、ベンダー調査）だけで、DX は横ばいと因果への注意を述べている。

### Cited Findings
- Faros 2025: 上記。個人の成果は増えるが、会社レベルでは改善と有意な相関なし。
- DX 2026年Q2: 変更失敗率の変動幅が拡大、変更への確信が低下。因果は断定されていない。

### Gaps
- METR などの独立研究、GitClear の手戻り率の研究、失敗した取り組みの事例は未調査。
