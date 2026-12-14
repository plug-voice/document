# 米国大手テック（Meta、Anthropic、Amazon/AWS、Google、Microsoft/GitHub、OpenAI）の品質指標と go/no-go 判定の変化

調査日: 2026年12月13日。凡例: 【原文確認】= 今回、ページ本文を取得して確認。【前回確認】= 前回ノート（`research_notes/AI駆動開発時代の品質指標 事前調査/07_meta_google_deepdive.md`、`08_aws_microsoft_deepdive.md`）で原文確認済み。今回は再取得していない。【二次】= 報道・要約のみ。引用は原語のまま。
注意: 今回は取得に失敗したページがある（claude.com の URL 推測、aboutamazon.com、GeekWire、TechRepublic は 403/404）。Anthropic の記事は claude.dev の原文を取得できた。

## 1. 各社が「前の品質指標・承認の仕組みが合わなくなった」と述べているか（問題）

### Takeaway
「規模あたりの密度と基準値」が合わなくなったと名指しで述べた一次情報は、どの社にもない。ただし Anthropic、Meta、DORA（Google）は、「変更の量が急増し、人のレビュー・承認が追いつかない」ことを、承認の仕組みを変えた理由として原文で述べている。Amazon は逆方向（承認を厳しくする）の事例。

### Cited Findings
- 【原文確認】Anthropic（Mohamed Hegazy、Engineering）、2026年12月8日。PR は「doubling roughly every 45 days」。2026年6月1日〜11月15日（23週）で週あたりのマージ数は12倍超。対応が二つに割れた: 「started stamping changes for each other」（Slack で互いに承認を依頼）と、「held the line on review」（レビューを維持し、数週間分の滞留）。Harvard の調査（655社）で、コーディングエージェントが PR 数を増やす一方、承認までの時間が増えた。そのうち79%が AI コードレビューを導入済み。 — [claude.dev, Our PRs doubled every 45 days. Here's how code review kept up.](https://claude.dev/blog/our-prs-doubled-every-45-days/)（自社の事例。対象は Claude Code と Claude アプリのリポジトリで、Anthropic 全体ではない。ベンダー自社の報告）
- 【前回確認】Meta、RADAR 論文（arXiv:2605.30208、2026年6月12日）。「Risk-aware layered automation can materially reduce review bottlenecks created by AI-driven code growth」。人が着地させた diff あたりの LOC は前年比 +105.9%、開発者あたりの diff 数 +51%。「the percentage of diffs reviewed within 24 hours is dropping」。 — [arXiv](https://arxiv.org/html/2605.30208)
- 【前回確認】DORA（Google Cloud）、The ROI of AI-assisted Software Development（v.2026.1）。「AI-assisted coding can increase the volume and velocity of code generation, overwhelming existing deployment pipelines and manual review gates.」 — [DORA ROI](https://dora.dev/ai/roi/report)
- 【前回確認】Google Cloud の Lee Boonstra（個人の記事）、2026年4月28日。「the bottleneck for shipping software shifted from writing code to reviewing and integrating it.」 — [Google Cloud Blog](https://cloud.google.com/transform/when-ai-writes-the-code-who-reviews-it-cto-google-cloud)
- 【二次】Amazon: FT の報道（2026年3月）によると、社内資料は「trend of incidents」と「high blast radius」を「Gen-AI assisted changes」と結び付けた。SVP Dave Treadwell のメールに「the availability of the site and related infrastructure has not been good recently」。 — [TechRadar（FT の報道を要約、2026年3月11日更新）](https://www.techradar.com/pro/amazon-is-making-even-senior-engineers-get-code-signed-off-following-multiple-recent-outages)

### Inferences
- 一次情報で言えるのは「量が増えて、人のレビューと承認の仕組みが詰まった」まで。「規模あたり密度の基準値が破綻した」は、どの社も書いていない。資料では、前提が崩れる理由を事実から導く形にする必要がある。
- Anthropic の「Slack で互いに承認を依頼」は、人のレビューを維持できなくなると形だけの承認になる、という実例。レビュー量を指標にする方式の弱点（量を満たすことが目的化する）を示す。ただし Anthropic 自身は指標の弱点としては書いていない。

### Gaps
- 規模あたり密度、基準値、ゾーン分析、工程移行の判定が合わなくなったと述べた原文: 全社で見つからない。

## 2. Anthropic：レビューコメントに代わる結果ベースの基準と、承認の判定

### Takeaway
Anthropic は、評価の基準を「レビューコメント」から「過去12か月の結果（障害、リバート、fix-forward、公開 issue、canary の失敗）」に変え、変更ごとに誰が承認するかを決定的な仕組み（Claude Approvals）で決めている。品質指標は「1,000 件あたりのリバート数」。

### Cited Findings（すべて【原文確認】[claude.dev 原文](https://claude.dev/blog/our-prs-doubled-every-45-days/)、2026年12月8日）
- レビューコメントを評価の基準にしなかった理由: 「can be subjective」「not consistent or exhaustive」（取得した要約による。正確な原文の語は要確認）。
- 評価に使った結果（過去12か月）: ユーザーに影響した障害（原因の変更まで遡る）、GitHub で話題になった公開 issue、リバート（すべて）、退行を直す fix-forward、Claude Code CLI の canary から stable への昇格の失敗（止めた変更を調べる）。
- Code Review の評価: この結果ベースの評価セットで最適化し、9月末までに「close to 80% of the real incidents in our eval」を検出。この数値は Anthropic の内部評価セットでの値。
- 承認の仕組み: Claude Approvals（beta）。「A deterministic system that runs a set of checks on every change and determines who must approve it」（承認者は人、Code Review、ほかの信号のいずれか）。再承認は、PR の意図や形が十分に変わったときだけ。
- 判定の単位と階層: 変更（PR）ごと。リスクが低く信号がすべて緑 → 人1人（通常は Claude に指示した作成者）。リスクが高い → 人2人。課金、ユーザーデータ、セキュリティ、ログイン、認証情報、コンプライアンスが必要な経路 → 常に人が承認。ポリシーで許される場合は人のレビューなし。
- リスクの判定方式: 多軸の決定木（ファイルのリスク、一般的なリスク分析、変更内容、サイズ）は再現率は良いが適合率が低く「too strict」で不採用。採用は単純な分類器（製品の説明、リスク領域、修正コストが高い箇所をモデルに与え、人の追加確認が要るかを判定）。分類器は保留データで調整し、前年の PR で事前に検証した。
- 結果（2026年11月初め）: 「96% of our changes … went in with one human or fewer, and about a third went in with no human review at all, where policy allows.」「one human or fewer」は作成者と最終 commit の承認者を数えている。
- しきい値の調整: 低リスクの領域を許可しても「a monitor … goes off whenever our target metrics go off the rails」。想定より危険な変更があれば設計を見直す（例: CLI の起動経路を最小の部品に絞った）。毎日の outer loop で、レビュー結果を確認し、基準値に対して評価を実行し、分類器を更新する。基準値を外れたら調査する。ポリシーは階層化（既定、フォルダ・チームごとの上書き、リスク・設計・「break glass」（障害対応）のカスタム分類器、セキュリティチームの脆弱性修正の迅速化）。
- 品質指標: マージされたリバート数 / マージされた変更 1,000 件（fix-forward は数えない）。6月 4.9（13,362件）、7月 3.6（13,098件）、8月 2.5（30,527件）、9月 1.6（58,235件）、10月 1.6（100,788件）。「by about two thirds」減り、着地した変更は「more than seven times as many」。
- 稼働率（直近3か月）: Chat API 99.76% → 99.988%、Claude Code API 99.82% → 99.985%。claude.ai の承認待ち中央値 5時間 → 2時間、マージから本番まで 11 → 4時間。
- 注意（原文の注記）: Approvals と PR Steward は beta。7月27日の週は欠損または補間。リバート率の低下は、対照比較ではなく outer loop によるものとして書かれている（「着地を増やしても信頼性の作業の妨げにならなかった」）。
- 補足の二次情報: [Anthropic（claude.com）Code Review の発表](https://claude.com/blog/code-review)は、検索要約によると、実質的なコメントが付く PR が16% → 54%（2026年3月ごろ。今回は原文未取得）。Approvals は以前に発表済みで、12月の記事は評価方法と運用結果の報告。 — 二次: [tproger](https://tproger.ru/news/anthropic-vtroe-snizila-dolyu-otkatov-poka-pr-udvaivalis-kazhdye)、[ToolNavs](https://toolnavs.com/article/4117-anthropics-prs-double-every-45-days-and-a-third-now-merge-with-no-human-review)（ToolNavs は URL を示さず、原文との照合が必要）

### Inferences
- 読む人の言葉への対応: 規模あたりの「レビュー密度・指摘率」に代わるのは、「結果（障害・リバート）でレビューの有効性を評価する」と「変更ごとのリスクで承認者の数を決める」の2つ。基準値は、過去のプロジェクトの実績ではなく、前年の変更の結果と、毎日更新する分類器の評価。
- 1,000 件あたりのリバート数は規模（KLOC）ではなく変更の件数で正規化している。変更を単位とする点が、ゾーン分析（規模あたり）と異なる。ただし変更の大きさは異なるので、件数あたりの率にも限界がある（原文は触れていない）。
- 自社の事例で、リバート率の低下が承認の仕組みの結果と言える対照比較はない。

### Gaps
- 目標とするリバート率などの数値しきい値（原文に「target metrics」とあるが値は書かれていない）。
- 分類器の適合率・再現率の値。
- claude.dev 原文の画像（Fig A〜C）の内容。

## 3. Meta：Diff Risk Score、RADAR、リバート・SEV での判定と調整

### Takeaway
Meta は、変更ごとの DRS（リスクの百分位）で、人のレビューを省ける変更を選ぶ（RADAR）。レビューの効果はリバート率と PI（本番障害）で測る。【前回確認】で、2026年9〜12月の新しい一次情報は見つかっていない。

### Cited Findings（【前回確認】。今回の再取得はしていない）
- DRS: 「predicts the likelihood of a code change causing a production incident, also known as a SEV」、Llama を fine-tune。2025年8月6日。しきい値と精度は記事に書かれていない。 — [Meta Engineering](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/)
- コードフリーズ（FSE 2026 journal-first、ACM TOSEM 2025年8月14日）: ゲートする変更の割合を先に決め、その枠内で再現率を最大にする。2023年冬は、「only 16% of diffs were gated」「a 42% increase in the number of landed diffs」「a 52% decrease in the number of SEVs compared to last year」。前年との比較で対照実験ではない。ゲートされた変更は、開発者が理由（landing rationale）を書けば着地できる。 — [論文 PDF](https://mockus.us/papers/UnfreezeMeta.pdf)
- RADAR（arXiv:2605.30208 v2、2026年6月12日）: しきい値は、許可リストにある RACER 手順書が P50、許可リストにない bot が P20、人が書いた diff の既定が P5（DRS の百分位）。LLM レビューは確信度 8/10 以上で、リスクの兆候が1つでもあれば不適格。bot の diff は設定可能な遅延の間、人が却下できる。人の diff は通れば「no human review is required」。DRS を p25 から p50 に緩めて承認率 60.31%。RADAR レビュー 535,290 件、着地 331,720 件。リバート率は非 RADAR の約 1/3、PI は約 1/50（数式の表記が崩れて取得。PDF で要確認）。測る指標: close までの時間、レビュー所要時間、承認率、検証の通過率、リバート、PI、スループット。 — [arXiv](https://arxiv.org/html/2605.30208)
- JiTTesting（2026年10月29日）: リスクの高い diff を夜間に対象にし、人が実際に対応した割合（真陽性率 60%）で評価。 — [Meta Engineering](https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/)（テストの生成方法は範囲外のため詳細は書かない）

### Inferences
- しきい値は固定値ではなく、承認率（どれだけ人のレビューを省くか）と、リバート・PI の結果を見て緩める運用（p25 → p50）。結果の指標で、しきい値を調整している。
- 人が書いた diff も対象。AI が書いたコードだけの話ではない。

### Gaps
- DRS の適合率・再現率。RADAR のリバート率・PI 率の正確な値と、「over 330%」の定義。
- 2026年9〜12月の DRS・RADAR の新しい一次情報（見つからなかった）。

## 4. Amazon/AWS：AI 支援の変更の承認ルールの変更

### Takeaway
2026年3月、Amazon が「AI 支援の変更を上級エンジニアが承認する」ルールを導入したという報道がある。ただし、一次情報（メモの全文、Amazon の公式文書）は取得できておらず、ルールの範囲を Amazon が否定する報道もある。数値の指標は公表されていない。

### Cited Findings
- 【二次】FT の報道を引く TechRadar（2026年3月11日更新）: Amazon は障害と信頼性の「deep dive」会議（TWiST、通常は任意だがこの回は必須だったと報じられた）を開いた。6時間の小売サイトの障害（誤ったコードのデプロイが原因と報じられた）。「Amazon is reportedly requiring senior engineers to approve AI-assisted code changes before deployment, as a near-term step to prevent further incidents.」メモの全文は引用されていない。Amazon の広報は、この会議を通常の運用の確認で「continual improvement」が焦点と述べた。 — [TechRadar](https://www.techradar.com/pro/amazon-is-making-even-senior-engineers-get-code-signed-off-following-multiple-recent-outages)
- 【二次】American Banker（2026年3月11日）: 「Amazon will require senior engineers to sign off on AI-assisted code changes made by junior and mid-level engineers.」コンサルタントが「safeguards aren't yet fully established」とメモを引用し、1週間に4件の重大な障害と述べた（コンサルタントの発言）。記事に Amazon の反論は含まれない。 — [American Banker](https://www.americanbanker.com/news/amazons-vibe-coding-went-awry-there-are-lessons-for-bankers)
- 【二次・要確認】検索要約によると、American Banker の別の箇所で Amazon が「It is not accurate that junior and mid-level engineers require senior engineers to sign off any AI-assisted changes」と述べたとされる。今回取得した記事の本文には見つからず、原文を確認できていない。
- 【二次】2025年12月の AWS の障害について、Amazon は「misconfigured access controls」が原因で AI の自律性の問題ではないと FT の報道を訂正した（aboutamazon.com の記事。URL は取得できず）。AWS は「mandatory peer review」と研修を含む「numerous safeguards」を導入したと報じられた。 — [GeekWire（検索要約のみ。403 で本文は未取得）](https://www.geekwire.com/2026/amazon-pushes-back-on-financial-times-report-blaming-ai-coding-tools-for-aws-outages/)、[The Stack](https://www.thestack.technology/aws-adds-safeguards-denies-ai-agent-caused-outage/)

### Inferences
- 「上級エンジニアの承認」は、指標のしきい値ではなく、承認者の資格による統制。判定の単位は変更ごと（デプロイ前）。結果（障害）を受けた事後の対応で、指標の再設計ではない。
- 範囲を会社が否定しているため、資料で「Amazon は〜と定めた」と断定しない。「報じられた」と書く。

### Gaps
- Amazon 自身の一次情報（メモ原文、aboutamazon.com の記事）。取得に失敗した。
- 障害のデータ（件数、影響）の公式な数値。
- その後（2026年4月〜12月）のルールの見直しや、指標: 見つからなかった。

## 5. Google：AI 生成の変更の品質判定

### Takeaway
Google の公式発表には、AI 生成の割合（75%）や移行の速さはあるが、品質判定の指標としきい値を述べた一次情報は見つからなかった。DORA（Google Cloud が運営）が結果指標（変更失敗率、手戻り率）を示している。

### Cited Findings（【前回確認】）
- Sundar Pichai、2026年4月22日: 「75% of all new code at Google is now AI-generated and approved by engineers, up from 50% last fall.」 — [blog.google](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/)（採用の指標で、品質の指標ではない）
- DORA の指標は5つ: スループット（Change lead time、Deployment frequency、Failed deployment recovery time）と不安定さ（Change fail rate、Deployment rework rate）。Change fail rate は本番の障害を伴うデプロイの割合の指標。 — [DORA](https://dora.dev/guides/dora-metrics/)（2026年1月5日更新）
- DORA 2025年報告（2025年9月）: 「AI adoption now improves software delivery throughput ... However, it still increases delivery instability.」（約5,000人の自己申告の調査）。 — [PDF](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)
- DORA、2026年3月10日: 出力（コード量）より影響を測る趣旨。下流の指標としてコードレビューの所要時間、failed deployment recovery time、deployment rework rate、本番の障害。 — [DORA](https://dora.dev/insights/balancing-ai-tensions/)（正確な語は未確認）
- Google Cloud の記事（2026年4月28日、個人の記事）: すべての PR に AI が「risk assessment」を付ける、「Conditional LGTM」。しきい値や指標の数値はない。社内運用か助言かも不明。 — [Google Cloud Blog](https://cloud.google.com/transform/when-ai-writes-the-code-who-reviews-it-cto-google-cloud)

### Inferences
- DORA は、工程の途中の密度ではなく、出荷後の結果（変更失敗率、手戻り率）で測る。ゾーン分析（工程移行の判定）とは測る場所が違う。DORA はゲートのしきい値を定めていない（性能の水準の分類）。

### Gaps
- Google 社内の変更の準備状況（readiness）の基準を述べた一次情報。2026年9〜12月の Google・DORA の新しい発表。

## 6. Microsoft と GitHub：エージェントが作成した PR の指標

### Takeaway
Microsoft（dotnet/runtime）は、エージェント PR を「マージ率」「リバート率」で測りつつ、承認の基準は「変えない」と明言している。GitHub は製品の指標（マージ数、マージまでの時間）を提供しているが、品質判定の基準を変えた記述は見つからなかった。

### Cited Findings
- 【原文確認】Stephen Toub（Microsoft の Distinguished Engineer）、"Ten months with CCA in dotnet/runtime"、2026年3月23日（データは3月22日まで）。Copilot coding agent（CCA）の PR 878 件、マージ 535 件。成功率（マージ / (マージ + クローズ)）: CCA 67.9%、Microsoft の人 87.1%、コミュニティ 79.7%、bot 85.9%。月ごとの CCA の成功率は2025年5月 41.7%。リバート: CCA のマージ 535 件中 3 件（0.6%）、CCA 以外 4,251 件中 33 件（0.8%）で、著者は差は統計的に意味がなく、検出方法がリバートを過小に数える可能性があると書く。「Our standards have not and will not change.」新しい基準は性能の PR だけ: 「no performance PR merges without empirical evidence, regardless of who contributes the PR.」Copilot Code Review がすべての PR を自動でレビューする。 — [.NET Blog](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)（Microsoft 社員による自社リポジトリの報告。後半16,805字は未読）
- 【二次要約】GitHub の changelog: 2026年2月に Copilot の usage metrics API に PR のスループットとマージまでの時間、coding agent が作成してマージされた PR の数を追加。2026年4月にレビューされた PR のマージ指標を追加。いずれも製品の利用指標で、品質の判定基準ではない。 — [GitHub changelog 2026-04-08](https://github.blog/changelog/2026-04-08-copilot-reviewed-pull-request-merge-metrics-now-in-the-usage-metrics-api)、[2026-02-19](https://github.blog/changelog/2026-02-19-pull-request-throughput-and-time-to-merge-available-in-copilot-usage-metrics-api/)（検索結果の要約のみ）
- 【前回確認】Microsoft の論文の人のレビュー 89%→68% などの数値は、arXiv:2607.01418 の本文に見つからなかった。使わない（前回ノートの所見）。

### Inferences
- Microsoft の dotnet/runtime は、反証の事例。承認の基準を変えず、結果（マージ率、リバート率）で測って評価している。リバート率の差が小さいことから、既存の基準を維持している。

### Gaps
- GitHub 自身の品質判定の基準（社内の PR の承認、リリース判定）。Octoverse 2026 の「エージェントの PR のマージ率90%」は二次（fourweekmba）のみで、一次未確認のため使わない。
- Microsoft 社内全体の基準。

## 7. OpenAI

### Takeaway
OpenAI が品質指標または go/no-go 基準を述べた一次情報は、今回の調査では見つからなかった（前回の RADAR 型の比較でも、OpenAI の記事は2026年2月の実例の数値のみ）。

### Cited Findings
- 今回は調査していない（検索の優先を Anthropic、Amazon、Microsoft に置いた）。

### Gaps
- OpenAI の品質指標、承認基準: 未調査。次の調査で、openai.com の engineering の記事を検索する必要がある。

## 8. 反証：同じ指標・承認を変えていない事例

### Takeaway
Microsoft の dotnet/runtime が最も明確（「Our standards have not and will not change.」）。Meta の DRS も、人の diff の既定を P5 に置いて、人のレビューを残す。Anthropic も、課金・セキュリティなどでは、常に人の承認を残している。

### Cited Findings
- Microsoft: 上の第6節。 — [.NET Blog](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)
- Anthropic: 「Always human: billing, user data, security, login, credentials」。 — [claude.dev](https://claude.dev/blog/our-prs-doubled-every-45-days/)
- DORA: 指標は変更失敗率などの従来の結果指標に手戻り率を足したもの。AI 専用の指標ではない。 — [DORA](https://dora.dev/guides/dora-metrics/)
- 【前回確認】DORA 2026年3月: lines of code accepted は、採用の指標としては有用とも書く。 — [DORA](https://dora.dev/insights/balancing-ai-tensions/)

### Inferences
- 各社とも、工程内の規模あたり密度ではなく、結果（リバート、障害）を使う点は共通する。ただし「ゾーン分析をやめた」のではなく、そもそも使っていなかった可能性が高い（Meta・Anthropic は、規模あたりの密度を以前使っていたという記述がない）。資料では、「各社は密度の基準値を捨てた」とは書けない。「各社は結果の指標と変更ごとのリスクで判定している」と書ける。

### Gaps
- 各社が以前、規模あたりの密度を使っていたかどうか: 原文なし。

## 9. 引き継ぎ（後工程・受け手への定量的な提示）の観点での再整理

追加の方針（依頼者）: ゾーン分析の目的は、前工程の成果物が問題なく後工程に引き継げることを、後工程の担当者に定量的に示すこと。以下は、上の調査で集めた事実を、この観点で並べ直したもの。新しい取得はしていない（追加の検索は未実施）。

### Takeaway
受け手に示す証拠として、結果の数値を明示している事例は Anthropic（1,000件あたりのリバート数、稼働率）と Meta（リバート率、PI 率）。どちらも、変更の提供側が自社の運用結果を示すもので、後工程の担当者向けの提示資料ではない。後工程・別チームへの「引き継ぎ可否」を定量で示す仕組みとして書かれた事例は、見つからなかった。

### Cited Findings
- 受け手＝本線（mainline）への着地、承認者: Anthropic は、変更ごとに「誰が承認するか」を、リスクと信号（緑かどうか）で決める。承認者に示す証拠は、信号（チェック結果）と Code Review の指摘。受け手が納得するための指標は、結果の「merged reverts per 1,000 merged changes」（4.9 → 1.6）。 — [claude.dev](https://claude.dev/blog/our-prs-doubled-every-45-days/)（【原文確認】）
- 受け手＝本線への着地（人の承認の省略）: Meta は、DRS の百分位（P5/P20/P50）と、LLM レビューの確信度（8/10 以上）、CI の状態、60日の問題なしの履歴（RACER 手順書）を条件に、人のレビューなしで着地させる。受け手（コードの所有者）は、bot の diff を設定可能な遅延の間に却下できる。事後の証拠は、リバート率（非 RADAR の約 1/3）と PI（約 1/50）。 — [arXiv](https://arxiv.org/html/2605.30208)（【前回確認】）
- 受け手＝本番（出荷）: Meta のコードフリーズ解除では、ゲートされた変更は、開発者が着地の理由を書けば出荷できる。つまり「問題ない」ことを示す責任は提出者にある。ゲートの効果は、ゲートの割合（16%）と SEV の減少（52%、前年比）で示す。 — [論文 PDF](https://mockus.us/papers/UnfreezeMeta.pdf)（【前回確認】）
- 受け手＝上級エンジニア（Amazon）: 引き継ぎの証拠は数値ではなく、上級エンジニアの承認（報道による。範囲は Amazon が否定）。 — 第4節の出典
- 受け手＝メンテナー（Microsoft dotnet/runtime）: エージェントの PR をメンテナーが受ける。示す指標は、マージ率（成功率）67.9% とリバート率 0.6%。性能の PR だけ「empirical evidence」を要求。 — [.NET Blog](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/)（【原文確認】）
- 受け手＝運用・利用者（DORA）: 変更失敗率、手戻り率、復旧時間で、引き継いだ後の結果を示す。 — [DORA](https://dora.dev/guides/dora-metrics/)

### Inferences
- ゾーン分析は「工程の終わりに、量の指標を基準値と比べて、受け手に示す」。各社は「変更ごとに、リスクと検査結果で受け手（承認者）の数を決め、引き継いだ後の結果（リバート・障害）で、その判定が正しかったかを確かめる」形に移っている。受け手に示す証拠が、事前の量の指標から、事後の結果の指標に比重が移った、と読める（各社がそう述べたわけではなく、筆者の推論）。
- 工程単位（フェーズの移行）の引き継ぎを定量で示した事例は、今回の米国大手の範囲にはない。AWS の AI-DLC は人の検証と承認で進めるが、数値の基準はない（前回ノート 08）。

### Gaps
- 「後工程の担当者に、AI の成果物が問題ないことを定量で示す」ことを目的に述べた原文: 見つからなかった。追加の検索（QA への引き渡し、リリース判定の基準、sign-off の資料）は、時間の制約で未実施。
- Anthropic の Approvals が、承認者（受け手）に何の証拠を表示するかの詳細（claude.dev の図の内容）。
