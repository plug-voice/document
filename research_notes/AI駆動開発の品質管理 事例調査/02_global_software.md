# グローバルソフトウェア企業の AI 生成コードの品質管理（定量）

調査日: 2026-12-13。ツール呼び出し約15回。凡例: 【原文】= ページ本文を WebFetch で確認、【検索のみ】= 検索結果の要約・二次情報のみ。引用は原文の英語。WebFetch は要約モデル経由のため、引用は短い断片に限られる。

## 1. AI 生成コードの品質データを、基準値と比べて公表している企業

### Takeaway
基準値は「人が書いたコード」または「同じ期間」と「過去の期間（AI 導入前後）」の2種類。確認できた企業の指標は、PR の成功率（マージ率）、revert 率、1,000 マージあたりの revert 数。いずれも density（KLOC あたり）ではない。「基準を変えない」と明言した企業（Microsoft）と、基準を人に合わせて AI 側を比べる企業（Intercom）がある。依頼者が示した事例のうち、Atlassian・Meta は今回確認できず（Gaps）。

### Cited Findings

**Microsoft（dotnet/runtime）【原文】**
- 題名: "Ten Months with Copilot Coding Agent in dotnet/runtime"。著者 Stephen Toub（Microsoft）。2026-03-23。URL: https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/
- 成功率の定義と比較: 成功率は `merged / (merged + closed)`（オープン中は除外）。"CCA’s 67.9% success rate is also lower than the 87.1% for Microsoft human PRs."（878 件中 535 件マージとの報告は二次情報の検索結果。【検索のみ】）
- revert: "Of the 535 merged CCA PRs, 3 were reverted (0.6%)." 人の revert 率 0.8% との比較は今回の WebFetch 要約では原文を確認できていない（依頼者の既知情報。要原文確認）。
- 比較の限界: "CCA PRs and human PRs are fundamentally different populations facing different selection pressures." / 差は "not statistically meaningful" だが "the data shows no red flags."
- 基準を変えない: "Our standards have not and will not change." / "no performance PR merges without empirical evidence, regardless of who contributes the PR."
- 対策: 成功率が改善した要因は準備（指示ファイル）。"preparation matters more than the model." "Measure value, not just merge rate."（閉じた PR も価値があるとして、成功率だけで評価しない）。
- 最新性: 2026-03 の公表で6か月より古い。ただし新しい訂正は確認していない。

**Intercom【原文】**
- 題名: "AI is approving our pull requests: Here’s how we made it safe"。著者 Kesha Mykhailov、Niamh Young。2026-04-21。URL: https://intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe
- "AI-authored backend code had a revert rate of 0.53%, compared to 5.39% for human-authored." / フロントエンド: "0.22% versus 2.00%."
- 基準値は "human-authored, human-approved code"。revert の定義、期間、サンプル数は記事に記載なし。逸脱時の対応も記載なし。"We don't expect that to hold at zero forever."
- 注意: 0.53% は AI が承認する仕組みの下で出荷されたコードの値。承認の仕組みは範囲外なので、品質データ（revert 率）だけを使う。
- 6か月より古い（2026-04）。新しい追跡データは未確認。

**Anthropic【検索のみ（一次の原文は未確認）】**
- 二次情報（remio.ai ほか）: 1,000 マージあたりの merged revert が 6月の 4.9 から 10月の 1.6 に低下。レビュー振り返りの日付 2026-12-08。12か月分の incident、公開 issue、revert、是正の変更、canary の失敗を調べたとされる。同期間にマージ数は7倍超。https://www.remio.ai/post/anthropic-pr-review-shifts-toward-risk-based-checks （WebFetch では本文が取れず、検索要約のみ）
- 補足（二次の分析）: 率×量で revert の件数は約65件から約160件に増えた、という派生の推計。Anthropic の数値ではない。
- 別の二次情報: Claude Code チームは 6月〜9月にマージ PR が2倍超、revert された割合は40%超減少。https://fourweekmba.com/ai-claude-writes-90-of-claude-code-as-reverts-fall-over-40/ 【検索のみ】
- 「uptime」の数値は今回のどの検索結果にもなかった。claude.com の原文 URL は未特定。要確認。

**Greptile（ベンダーの自社データ）【原文】**
- https://www.greptile.com/agent-leaderboard（2026年4月更新、月次）。単位は 1,000 マージ PR あたりの revert 数、基準は "human baseline for the same merge window"。"Lower is better."
- 値: Codex 1.19、Claude 1.80、人 2.72（n=674,880）、Cursor BG 3.41、Devin 3.50。revert の定義、AI PR の識別方法は記載なし。
- 同社の別記事（"rise of the overnight agents"）は AI と人の revert 率は「かなり似ている」と結論したと検索要約にある【検索のみ】。ベンダー（AI レビュー製品）なので割り引く。

**匿名の大規模企業の C++ 研究（Google 関係者の可能性。ただし社名の記載なし）【原文（arXiv 要約ページ）】**
- 題名 "Characterizing the Quality Profile of AI-Generated C++ in Production"。著者 Michael Tran, Fred Lewis, Kun Yang, Saksham Thakur, Aditya Kini, Aditya Patil, Milad Hashemi, Parthasarathy Ranganathan。2026-08-06 提出。https://arxiv.org/abs/2608.06640
- 期間 2025-04〜2026-04、AI 生成 C++ の 352 万件の変更を人が書いたコードと比較。結果: 結合・インターフェースの問題が多く、レビュー工数が増え、"5-8% increase in compute resource consumption"。分類に基づくフィードバックで静的解析の警告が 11.1% 減少。
- 解説記事（Intelligent Commit、2026-08-10）は「incident count と revert 率は問題なし」「ブロックするレビューコメントは AI の変更でほぼ2倍」と書く。LeadDev は 1.92 倍のブロックスレッド、1.39 倍のコメント数と書く。いずれも二次情報【検索のみ】。社名は伏せられており、「Google」とは確認できていない。
- 組み込み開発者向けの含意: C++ のコードで、品質指標が一様に悪化するのではなく、revert・incident は同等でレビュー負荷と資源消費だけが悪化した、という例。

**DX / DORA / ベンダー**
- DX "State of AI Impact in Engineering: Q3 Report"（PDF のメタデータ上、作成日 2026-10-13）。検索要約: "Change failure rate (CFR) and failed deployment recovery time stayed roughly flat." PDF の本文は取得できず【検索のみ】。URL: https://getdx.com/uploads/state-of-ai-impact-in-engineering-q3-report.pdf
- DX の Q2 2026 ベンチマークでは、変更失敗率は一様でなくばらつきが大きくなったとされる【検索のみ】: https://getdx.com/podcast/ai-in-engineering-q2-2026-benchmarks-research-readout/
- Larridin（ベンダー、2026-11）: 自社データで AI 支援コードの 30日 revert 率 0.45%、人のみ 18.01%（AI 支援 63.7%）。11〜100行の変更の rework 率は AI 4.2% 対 その他 2.0%。ベンダー自社テレメトリで検証不可【検索のみ】: https://larridin.com/blog/ai-code-quality-revert-rate

### Inferences
- 一次情報で「基準値と比較した数値」を原文確認できたのは Microsoft と Intercom と Greptile（ベンダー）だけ。いずれも「人が書いたコード」を基準にしており、AI 導入前の期間を基準にしたのは Anthropic（6月→10月の推移。二次情報）。
- 同じ「revert 率」でも、Microsoft（0.6% 対 0.8%）と Intercom（0.53% 対 5.39%）で人の基準値が大きく違う。定義が会社ごとに違うので、数値を横に比べない。
- 速度と品質を両方見る形が共通。AI の量が増える一方で率が下がる（Anthropic）、成功率は下がるが revert は同等（Microsoft）。

### Gaps
- Microsoft の人の revert 率 0.8% の原文引用は今回確認できていない。
- Anthropic の原文（claude.com）と uptime の数値は未確認。Atlassian の PR 受け入れ率、Meta の revert 率・PI/SEV は今回調べていない（調査の回数制限）。
- Google、Amazon、Shopify、GitHub、Salesforce、Stripe、Datadog、Coinbase、Booking.com、Netflix、Spotify、Uber、LinkedIn、Airbnb、Cloudflare、Block、Goldman Sachs、JPMorgan は未調査。

## 2. DORA / DX の品質指標をガードレールにしている企業

### Takeaway
DORA の定義（変更失敗率と手戻り率の組）と DX の注意（失敗率が低くても手戻りが高いことがある）は確認できた。しかし、導入前の基準値、しきい値、悪化したときの行動を企業自身が述べた一次情報は見つかっていない。

### Cited Findings
- DX: "a low CFR can sometimes hide a high rework rate" という趣旨の注意。https://getdx.com/blog/what-is-change-failure-rate 【検索のみ】
- LeadDev: AI 導入率が高いチームは変更失敗率も高いが、AI 導入前にコントラクトテストと canary デプロイを導入していたチームは失敗率が下がる傾向（逸話的）。https://leaddev.com/?p=33259 【検索のみ】
- Honeycomb "30 70 PRs a day: how we managed not to wreck our systems"、"AI amplifies existing practices" は検索結果に出たが本文を読んでいない。https://www.honeycomb.io/blog/30-70-prs-day-how-we-managed-not-wreck-systems

### Inferences
- 「導入前の指標を基準にし、悪化したら AI の範囲を絞る」という運用を企業が書いた一次情報は、今回は取得できなかった。

### Gaps
- DX の顧客事例、DORA 2025 レポート、LinearB・Faros・Jellyfish の事例は未取得。Honeycomb の本文は未読。

## 3. density 系の指標（KLOC あたり）が使えなくなったと述べた企業

### Takeaway
企業自身が「KLOC あたりの欠陥数が使えなくなった」と述べた一次情報は見つかっていない。主張しているのはベンダーで、置き換えではなく補完（変更失敗率、ロールバック率、流出欠陥、新規コードの手戻り）を勧める。

### Cited Findings
- Augment（ベンダー）: エージェントの出力が多数を占めると、行あたり・コミットあたりの比率の分母がエージェントの出力になる。変更失敗率、ロールバック率、流出欠陥、新規コードの手戻りを推奨。https://www.augmentcode.com/guides/ai-code-quality-metrics 【検索のみ】
- CodeRabbit（ベンダー）: 欠陥密度は残し、リポジトリの履歴と比べ、重大度を見えるようにする。https://www.coderabbit.ai/guides/code-quality-metrics-agentic-development 【検索のみ】
- Sonar（ベンダー）: "output volume measures throughput, not code health"（趣旨）。https://www.sonarsource.com/resources/library/ai-code-quality-metrics/ 【検索のみ】

### Inferences
- 依頼者の部門の文脈では「密度を捨てた」事例はなく、分母（規模）が人の作業量を表さなくなる問題の指摘と、結果指標（revert、障害）への補完が実情に近い。

### Gaps
- 企業の一次情報は見つかっていない（「見つからなかった」ことも資料の判断材料になる）。

## 4. 反証（基準を変えない、または品質が人と同等）

### Cited Findings
- Microsoft: "Our standards have not and will not change."（上記。原文）
- Greptile: AI と人の revert 率は「かなり似ている」【検索のみ】。同社の April 2026 のリーダーボードでは、エージェントにより人の 2.72 を上回る（Cursor BG 3.41、Devin 3.50）ものと下回るものが混在【原文】。
- 匿名企業の C++ 研究: revert と incident は人と同等で、レビュー負荷と資源消費が悪化【二次情報】。
- 学術（arXiv 2603.15911、2026-03-16、v3 2026-10-30）: 人のレビュアーは AI 生成コードのレビューで 11.8% 多くのやり取りをする。AI の提案の採用率は人より低い。revert や incident の数値はない【原文】。https://arxiv.org/abs/2603.15911
- Carnegie Mellon の Cursor 研究は「導入と同時に起きた傾向」で因果は不明とされる【検索のみ】。

### Gaps
- 反証の一次情報は上記が中心で、大企業が「AI だから基準を緩めた/変えた」と述べた例は見つかっていない。
