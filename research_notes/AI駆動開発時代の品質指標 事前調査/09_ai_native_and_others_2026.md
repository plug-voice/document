# AI ネイティブ企業と各社ソフトウェア企業の、AI エージェント生成物の品質判定（2026年）

調査日: 2026-12-13。05_software_company_cases.md と重複する Uber の uReview 初報（2025-08）、Cursor、Atlassian、Airbnb の2025年の記事は再掲せず、差分だけを書く。
注意: 「原文」は WebFetch が返した抜粋（小型モデルによる要約を含む）であり、ページ全文の目視ではない。引用は WebFetch が返した英語のまま。資料に使う前に、依頼者のルールどおり原文を自分で確認すること。調査は約18回の呼び出しで打ち切った（目安の15回を超過）。取得できなかったページ（403）は【取得失敗】と明記した。

## OpenAI：エージェントが書くコードの検証

### Takeaway
1章にできる具体性がある（一次情報を取得済み）。人がコードを書かない開発で、判定を「機械的に強制する制約（カスタム lint、構造テスト）」と「エージェント同士のレビュー」に置き換え、マージの関門を最小にした。従来の「人のレビューとテストの関門」が「反作用になった」と書いている。ただし、品質指標（密度や指摘率）の記述はない。

### Cited Findings
- 題名 "Harness engineering: leveraging Codex in an agent-first world"、公表日 2026-02-11、著者 Ryan Lopopolo（OpenAI の組織発表）。約5か月で約1,500件のプルリクエストをマージ、1人あたり1日平均3.5件。約100万行。手書きの約1/10の時間という、チームの見積もり。"no manually-written code." — [OpenAI](https://openai.com/index/harness-engineering/)
- 検証: "These constraints are enforced mechanically via custom linters (Codex-generated, of course!) and structural tests." "Because the lints are custom, we write the error messages to inject remediation instructions into agent context." — 同上
- レビュー: "Over time, we've pushed almost all review effort towards being handled agent-to-agent." "Humans may review pull requests, but aren't required to." — 同上
- 従来の規範の問題: "many conventional engineering norms became counterproductive." マージの関門は最小で、"Test flakes are often addressed with follow-up runs rather than blocking progress indefinitely."（低スループットなら無責任だが、この環境に合うと著者が述べている）。"our bottleneck became human QA capacity." — 同上
- 品質の維持: 毎週金曜（週の20%）に「AI slop」の掃除をしていたが、定期実行のバックグラウンドエージェント（"golden principles" からの逸脱の検出、ドキュメントの陳腐化の検出）に置き換えた。リファクタリングのプルリクエストの多くは1分未満でレビューでき、自動マージする。 — 同上
- 一部のコードには高い基準: 並行処理の補助コードは "100% test coverage"。 — 同上

### Inferences
- 「何を測る代わりに何を測るか」の観点では、規模あたりの密度ではなく、機械が判定できる制約（lint、構造テスト、アプリの実行確認）の合否と、定期的な逸脱の検出に置き換えた例。ゾーン分析の破綻を直接述べてはいない（調査者の解釈）。
- 日本の組み込みの読者には、フレークテストを止めずに再実行する方針や人のレビューが任意という点は、そのまま移せない。1章にするときは「この環境だから成り立つ」という著者の限定も書く必要がある。

### Gaps
- 記事に、エージェントが作るプルリクエストの割合や、欠陥の数値はない。2026年9月以降の OpenAI の続報は検索していない。

## Anthropic：Code Review と社内の使い方

### Takeaway
1章にできる（公式記事の本文を取得済み）。コード量が増えてレビューが律速になり、複数エージェントのレビューで「実質的なコメントが付くプルリクエストの割合」を指標にした。規模別の指摘数と誤指摘率も公表している。

### Cited Findings
- 題名 "Bringing Code Review to Claude Code"、公表日 2026-03-09（半年より古い。後述の続報で成り立ちを確認）。"Code review has become a bottleneck, and we hear the same from customers every week." コード出力は "per engineer grew 200% in the last year"（Anthropic 社内の数値）。 — [Claude Blog](https://claude.com/blog/code-review)
- 仕組み: プルリクエストごとに複数のエージェントが並列でバグを探し、検証して誤検出を除き、重大度で順位付けする。平均約20分。 — 同上
- 社内の指標（Anthropic 自身の集計）: "Before, 16% of PRs got substantive review comments. Now 54% do." 1,000行超の変更では84%に指摘（平均7.5件）、50行未満では31%（平均0.5件）。"less than 1% of findings are marked incorrect." — 同上
- 続報（二次情報。【検索要約のみ】）: 2026-10-15 に Claude Code チームのブログ "How the Claude Code team does code review"（Addy Osmani ほか）があると報じられた。2026年6〜9月でマージされたプルリクエストが2倍超、リバートの割合は40%超低下、Claude が Claude Code のコードの約90%を書くという。短い CLAUDE.md、コードオーナーが書く REVIEW.md、レビューの回数に上限を置く、が手順として挙がる。数値は Anthropic 自身のもの（FourWeekMBA の要約）。原文の URL は特定できていない。 — [FourWeekMBA](https://fourweekmba.com/ai-claude-writes-90-of-claude-code-as-reverts-fall-over-40/)（二次）。The New Stack の記事は 403 で【取得失敗】: https://thenewstack.io/anthropic-claude-code-verification/

### Inferences
- 「規模あたりの指摘数」を見ているが、分母は規模（行数）で、規模が大きいほど指摘が増える（31% → 84%）ことを自ら示している。ゾーン分析のレビュー指摘率が規模で歪む可能性の傍証になりうる（調査者の解釈）。
- リバート率は、工程の判定ではなく、結果を見る指標。

### Gaps
- 2026年10月の Anthropic 原文（リバート率、プルリクエスト数の数値）は未確認。anthropic.com/engineering の記事は未取得。

## Cognition（Devin）

### Takeaway
1章にするには具体性が足りない。マージ率という受け入れ率を指標にしているが、同じ記事が「品質は自動では検証できないので人のレビューが必要」と書いている。

### Cited Findings
- 題名 "Devin's 2025 Performance Review: Learnings From 18 Months of Agents At Work"、公表日 2025-11-14（半年より古い）。"67% of its PRs are now merged vs 34% last year"。"Human review is still necessary, because code quality is not straightforwardly verifiable." テスト生成は、人が手順書を書き、Devin がテストを書き、"code owners will check to see if all logic has been tested."。母集団と期間の定義は取得結果になし。 — [Cognition](https://cognition.com/blog/devin-annual-performance-review-2025)
- 外部の研究（arXiv 2602.08915、AIDev データ）は、Devin のマージ率を61.6%（2,252件）とし、受け入れ率だけを品質の代理にすると保守のコストを見落とす可能性があると注意している。【検索要約のみ】 — [arXiv](https://arxiv.org/html/2602.08915)

### Gaps
- Cognition の社内の品質指標の記述、2026年の新しい記事は見つからなかった。Factory、Replit は未調査。

## Stripe

### Takeaway
1章にできる（公式ブログの本文を取得済み）。判定を「決定的な処理（lint、CI）」と「エージェントの再試行1回」と「人のレビュー」に分け、反復の上限を置く。ただし、品質の指標や従来指標の変更は書かれていない。

### Cited Findings
- 題名 "Minions: Stripe's one-shot, end-to-end coding agents—Part 2"、公表日 2026-02-19、著者 Alistair Gray。毎週1,300件超のマージ。"human-reviewed, but containing no human-written code."（Stripe の組織発表。Part 1 は1,000件超）。テストは300万件超。 — [Stripe Dev](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)
- 判定の流れ: 決定的ノード（lint の実行、push）はエージェントを使わない。CI の自動修正を適用し、修正できない失敗はエージェントに1回だけ修正させる。"After the second push and CI run, the branch goes to a human."（上限の理由は、CI がトークン・計算・時間を消費し、回数を増やしても効果が逓減するため）。本番データのない QA 環境で実行し、影響範囲を限定する。 — 同上
- 人は全プルリクエストをマージ前にレビューする。却下率やレビューで見つかった問題の数値は記述なし。 — 同上

### Inferences
- 「工程移行の判定」に近いのは、「CI 2回で通らなければ人へ」という自動のゲートと上限。

### Gaps
- 2026年9月以降の続報は未調査。

## Uber（2026年の続報）

### Takeaway
1章にできる（一次情報を取得済み）。2026年8月の記事で、AI レビューと管理対象のエージェントの品質を、F1 とリバート率、MTTR で測っている。従来指標が破綻したという記述はない。

### Cited Findings
- 題名 "Running a Software Factory Efficiently at Uber Scale"、公表日 2026-08-27、著者 Uday Kiran Medisetty（Uber の VP）。"More than 70% of pull requests are attributed to local or cloud agents."（Uber の組織発表）。 — [Uber Blog](https://www.uber.com/blog/efficient-software-factory/)
- uReview の評価: 実際のプルリクエストと既知のバグから作った benchmark（easy / medium / hard）。"We score precision, recall, and F1 against those bugs, plus cost per review, latency, timeouts, and noise." モデルを替えて "switching models improved our F1 while dramatically reducing cost/PR." — 同上
- 管理対象のエージェントの品質の信号は "revert rate, F1, MTTR"。 — 同上
- 規模: 週のエージェント利用者が2〜8月で7倍、リクエストが9.4倍。 — 同上
- 取得結果に、リスクスコア、従来のレビューの問題の記述はなかった。
- 二次情報【検索要約のみ】: Pragmatic Engineer のポッドキャスト要約（2026年10月）は、Minion が本番のプルリクエストの約15%を作り、人がすべてのマージを承認し、Code Inbox がリスクスコアと影響範囲を集約すると述べる。 — [Pragmatic Engineer の要約（dealroom.co 経由）](https://dealroom.co/news/talk-MDUYSMJmi8A-inside-ubers-software-factory-how-a-decade-of-developer-infrastructure-b/)。本文未確認。
- uReview の初報（2025-08-12）の数値は 05 に記載済み。2026年に uReview 専用の続報は見つからなかった。

### Inferences
- 70%超が属性としてエージェントで、人のレビューのかたちが変わっている。リスクスコアの話が確認できれば、「リスクに基づく判定」の事例になる。要原文確認。

### Gaps
- Pragmatic Engineer の原文、Uber の Code Inbox の公式記述は未取得。

## Spotify

### Takeaway
1章にできる（公式ブログの本文を取得済み。ただし2025年12月で、半年より古い）。「CI は通るが機能が誤っている」変更が最も深刻と書き、検証器と LLM の審査役で判定する。

### Cited Findings
- 題名 "Background Coding Agents: Predictable Results Through Strong Feedback Loops (Honk, Part 3)"、公表日 2025-12-09、著者 Max Charas、Marc Bruggmann。検証器はエージェントに見えず、変更した部品に応じて起動する。検証を通らなければプルリクエストを作らない。 — [Spotify Engineering](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3)
- 問題: CI を通っても機能が誤っている変更が最も深刻で、"these changes are hard to spot in reviews."。原因はテストカバレッジの低さ、指示の範囲外の変更、など。 — 同上
- LLM の審査役: 差分を元の指示と照合する。"the most common trigger is the agent going outside the instructions outlined in the prompt."（フレークテストの無効化など）。内部の集計で、審査役が約4分の1のセッションを却下し、却下後に約半数が修正される。審査役の正式な評価はまだない。 — 同上
- 2026年の数値（月650件超、10日で1,000件）は二次情報のみ【検索要約のみ】。Spotify の2026年の一次記事は未確認。

### Gaps
- 2026年9月以降の Spotify の一次情報は取得できなかった。

## Coinbase

### Takeaway
1章にするには一次情報が足りない。経営者の発言として AI の書くコードの割合が急増し、レビューが追いついていないと報じられたが、公式ブログの本文は取得に失敗した。

### Cited Findings
- 2026-07-14 の報道（二次）: 同社のプラットフォーム責任者 Rob Witoff（個人の推定）が、コードの "probably somewhere between 95% and 100%" が LLM で書かれる、2月の推定は40%と述べた。暗号の中核は人が1行ずつ確認し、テスト・脆弱性の確認・数学的検証への AI の利用は "a much more manual part"。割合の測り方の定義はない。 — [Cointelegraph](https://cointelegraph.com/news/over-95-of-coinbases-code-is-now-written-with-ai)
- 【検索要約のみ】CEO の Brian Armstrong が、エージェントのプルリクエストの多くに大きな修正が必要で "heavy tax on the team to review and modify" と述べたとの報道。「AI が書いたコードの割合」の指標を、トークン使用量に替えたとの記述もある。原文は未確認。Coinbase の公式ブログ（https://www.coinbase.com/blog/building-enterprise-AI-agents-at-Coinbase）は 403 で【取得失敗】。

### Gaps
- 公式の一次情報を読めていない。事例の1章としては、現時点で不足。

## Airbnb（2026年の続報）

### Takeaway
2026年のエンジニアリングブログの続報は見つからなかった。CTO の発言のみ。

### Cited Findings
- 【検索要約のみ】Latent Space のインタビューで、CTO の Ahmad Al-Dahle が、コードの60%が AI によって書かれると述べたという。非同期エージェントの試験も始めたという。自己申告で、独立の検証はない。 — [Latent Space](https://latent.space/p/airbnb)。本文未確認。
- 2025年のテスト移行の記事は 05 に記載済み。検索の要約は、検証をエージェントの外で実行し、失敗したら再試行して上限で止める流れだったと述べる（確認済みの記述は 05 を参照）。

### Gaps
- 2026年の airbnb.tech の記事は見つからなかった。

## 批判と、代わりの指標

### Takeaway
指標の批判は 05（Thoughtworks、DX）にある。今回追加できたのは、Coinbase が割合の指標を替えたという報道（未確認）と、研究の注意だけ。

### Cited Findings
- 【検索要約のみ】Harvard のワーキングペーパー（Chen と Stratton。標本の説明は情報源で食い違う）は、コーディングエージェントの導入後、1人あたりのコード行数が約30%、プルリクエストが約23%増えた一方、解決した課題の数に有意な変化はないという。レビューからマージまでの時間が増えたとの記述もある（数値は情報源で異なる）。原論文は未確認。 — [AgentConn の要約](https://agentconn.com/blog/10x-prs-1x-reviewers-code-quality-bottleneck-gate-2026/)（二次）
- 【検索要約のみ】MSR 2026 の研究は、マージされたエージェントのプルリクエストにも、人のものより高い率でコードスメルや保守性の問題があるという。 — 出典は上記の検索結果の要約。原論文は未確認。
- LeadDev の調査（2026-11、377人）は、45%がレビューの容量を最大の足かせと答えた。【検索要約のみ】 — [LeadDev](https://leaddev.com/wp-content/uploads/2026/11/FINALL-AI-Code-Review-Report-2026.pdf)

## 反証

### Takeaway
今回の範囲で、AI 導入で品質が下がった、取り組みを止めた、従来指標に戻した、という企業の一次情報は見つからなかった。探した範囲: 上記の企業の公式ブログと、2回の広い検索。ゾーン分析（規模あたりの密度の組み合わせでの工程移行の判定）が破綻したという一次情報は、05 と今回を通して見つからなかった。

### Cited Findings
- 逆の傾向を示す一次情報はある。Anthropic は誤指摘が1%未満、リバートが減ったとする（二次、前述）。Spotify は「CI を通る誤り」を最も深刻と書く。いずれも自社の数値で、利害がある。
- Cognition は、品質は自動で検証できないとして人のレビューを残している。OpenAI も、品質の維持のために毎週20%の掃除が必要だったと書く。

## 全体の評価（1社1章の候補）

- 十分な具体性: OpenAI（機械的な制約とエージェント同士のレビュー）、Anthropic（Code Review と、実質的なコメントの割合）、Stripe（決定的な検証と上限つきの再試行）、Uber（F1、リバート率、MTTR）。Spotify は一次情報はあるが2025年12月。
- 不足: Cognition、Coinbase、Airbnb（2026年）。Shopify、Netflix、LinkedIn、Dropbox、Factory、Replit は、今回は一次情報を取得できなかった（Shopify、Netflix、LinkedIn、Dropbox は検索で該当記事が出なかった）。
- どの事例も、規模あたりの密度ではなく、機械で判定できる検証、指摘が修正されたか、リバートなどの結果を見る方向に移っている。ただし「ゾーン分析をやめた」とは書いていない。
