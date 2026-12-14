# 米大手テック以外のソフトウェア企業の、変更の品質の測り方とマージ・出荷の判定（AI 駆動開発後）

調査日: 2026-12-13。ツール呼び出しは約15回で打ち切った。
注意: 「原文」は WebFetch（小型モデルによる要約を含む抜粋）の返答。引用は英語のまま。資料に使う前に、原文を目視で確認すること。確認できなかったものは【二次情報】【未確認】と明記した。

## 結論の要約（書き手向け）

- 「変更ごとのリスクで、人のレビューを省く変更を選ぶ」事例が、2026年4〜11月の一次情報で4社（Intercom、Dash0、Rewind、Anthropic の Claude Code チーム）ある。いずれも、判定の単位は1つのプルリクエスト。規模あたりの密度と基準値の比較は使っていない。
- 事後の結果指標（リバート率、インシデント）をガードレールにしているのは Anthropic と Intercom。Uber は、AI レビューを F1 とリバート率と MTTR で測るが、マージの判定規則は記事にない。
- 規模を判定の主軸にしない記述がある（Rewind: "a PR's risk has almost nothing to do with its line count"）。ただし、Rewind は約10,000行超を AI レビューに送らず、Dash0 は変更範囲を基準に含め、Vercel は100ファイル超を常に HIGH とする（二次情報）。規模は「リスクの1要素」として残る。
- 従来指標（規模あたりの密度と基準値）を「破綻した」と書いた企業は見つかっていない。「人のレビューが追いつかない」（Intercom、Dash0、Rewind、Anthropic）が、見直しの理由として一次情報に書かれている。
- 反証: Netflix は決定的な CI を維持し、自動マージしない（InfoQ、2026-11-23）。Rootly は、AI 承認を許すと見逃す実績データを自社で出し、「まだ有効にしない」と書く。Anthropic は、リバート・インシデントで承認を厳しくする安全装置がまだないと認めている。

## 問い1: AI 導入後に、品質指標とマージの判定をどう変えたか（企業ごと）

### Takeaway
4社（Intercom、Dash0、Rewind、Anthropic）で、(1) 問題、(2) 測る指標、(3) 判定（しきい値、決める主体、単位、調整）の3点が一次情報でそろう。Uber は (1)(2) の一部のみ、Netflix は (3) の一部のみ。

### Cited Findings

#### Anthropic（Claude Code チーム）— 3点そろう
- 題名 "How the Claude Code team does code review"、2026-10-15、著者 Addy Osmani、Morgan Westlee Lunt、Qing Wang（組織の発表）。— [Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/)（WebFetch で取得）
- (1) 問題: 2026-03-09 の記事で "Code review has become a bottleneck, and we hear the same from customers every week." コード出力は1人あたり1年で200%増。実質的なコメントが付くプルリクエストは16%から54%。— [Claude Blog](https://claude.com/blog/code-review)
- (2) 指標: "human approvals per PR (median and 95th percentile), human comments, and how long a PR waits on a person." ガードレールは "Revert and incident rates are the guardrail: if they rise, we haven't saved human time, we've only moved it." 目標は "most pull requests... merge with at most one human in the loop."（同上）
- (2) 結果の数値（Anthropic 自身の集計）: 6月から9月に、マージされたプルリクエストが2倍超、リバートされた割合が40%超低下。— 同記事の要約に基づく。数値は [explainx.ai](https://explainx.ai/blog/claude-code-team-code-review-process-ai-reviewer-risk-tiers-reverts-down-40-percent-2026) の転載（二次）で確認。別の要約は、Claude Code とアプリ全体で、1,000件のマージあたりのリバートが6月の4.9から10月の1.6に低下と報じる（二次情報。対象範囲が異なり、直接比較できない）。
- (3) 判定: 変更ごとに、分類器がリスク（Low、Medium、High）を決める。Low は "docs, copy, internal-only features, additive changes behind a flag"、人の承認は "None required once automated review and security checks are green"。Medium は "One person"、High は "Two people"。"the change, not the author, sets the tier"（取得結果の表の説明）。— 同上
- (3) 例外: "Some paths always need a person, anything owners have listed as sensitive and any CI workflow file." "An agent's approval never counts as a person's, either." 軽い経路は "authors on the repo's trusted list" のみ。— 同上
- (3) 上限: "After three rounds, the reviewer asks the author to step back and reconsider the approach." リポジトリごとにレビューの深さを Quick、Standard、Deep から選ぶ。リスク分類器やコメントの検証票数の数値しきい値は記事にない。— 同上
- (3) 調整: レビュー担当エージェントは過去のインシデントを評価セットにして採点し直す（二次の要約）。原文の引用は "Score went up? keep it; if not, drop it next change."、"start strict and loosen with evidence"（採用の助言）。— 同上
- 安全装置の不足を自ら認める: "We don't yet have circuit breakers that tighten approval when those numbers move; engineers here want them before more code moves to zero-human merges." — 同上

#### Intercom — 3点そろう
- 題名 "AI is approving our pull requests: Here's how we made it safe"、2026-04-21、著者 Kesha Mykhailov、Niamh Young（組織の自社報告）。— [Intercom Blog](https://www.intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe)
- (1) 問題: 人のレビューが AI 生成コードの量に追いつかない（"impedance mismatch"）。キューは速度を落とすか、形だけの承認を生む。人の承認も過去の障害を起こしたと、著者は述べる。
- (2) 指標: 2つの主要コードベースで93%超のプルリクエストがエージェント主導。19%超は人のレビュアーなしで自動承認。リバート率は、バックエンド 0.53%（AI 作成）対 5.39%（人）、フロントエンド 0.22% 対 2.00%。ブレークする変更によるダウンタイムは35%減（デプロイは2倍）。パイロット100件超で、AI 承認のリバートは0件。
- (3) 判定: 単位は1つのプルリクエスト。大きい、複雑、広い変更は承認せず、分割を求める。数値のしきい値は記事にない。どのエンジニアも、いつでも人のレビューを要求できる。出荷した人が本番の監視とロールバックの責任を持つ。AI の承認は承認のレビューを投稿するだけで、マージは既存の CI とブランチ保護が決める。
- (3) 調整: エンジニアが「役に立ったか」を返し、指針を改善する（"a flywheel"）。">50% AI-approved PRs" を目標に挙げるが、成果を重視すると述べる。
- 注意: "don't expect that to hold at zero forever."（パイロットのリバート0件）。比較する人の作成分と AI 作成分は、変更の性質が異なる可能性がある（調査者の注。記事は交絡に触れていない）。

#### Dash0 — 3点そろう（直近3か月）
- 題名は取得できず（URL: moving-fast-with-ai-without-losing-control）、公表日 2026-11-17、著者 Judith Redi（組織の自社報告）。— [Dash0](https://www.dash0.com/blog/moving-fast-with-ai-without-losing-control)
- (1) 問題: すべてのプルリクエストが1つの人のレビュー待ちに並ぶ。典型的な週に56%が待機、遅い25%は最初のレビューまで約1日。形だけの承認が起き、"a review nobody reads doesn't catch anything."
- (2) 指標（モノレポで6週間の AutoMerge）: 1日のマージ +133%、最初のレビューまでの待ち（遅い25%）-60%、マージまでの中央値 -49%、バグの起票（週）-56%、マージしたプルリクエストあたりのバグ -81%、インシデントは安定。判定の精度: 誤承認1%未満、不要な保留61%、正しい承認33%、正しい保留5%。人のレビューを省いたマージは46%。
- (3) 判定: 4つの基準を採点する。作成者の実績、影響範囲（blast radius）、レビューの証拠、変更の範囲。一部は決定的な計算で、残りは AI が採点する。重み付きの合計がしきい値（初期値75、調整可能）を超えること。基準ごとに下限があり、下回れば合計に関わらず人へ回す（例: 作成者の実績の下限35）。保護された経路は常に人。
- (3) 役割分担: エージェントのみ（低リスクで方針に合う変更）、エージェントが支援し人が決める（インシデント、影響範囲の大きい変更）、人のみ（アーキテクチャ、仕様）。単位は1つのプルリクエストで、人と AI が作成したものに同じ方針を適用する。判定の理由はプルリクエストに書く。
- (3) 調整: 変更を仮説として記録し、失敗したら戻す。数週間のドライラン（本番のマージに影響しない）で人の判断と比べ、判定ごとのフィードバックで基準、重み、下限を調整した。自動承認が既定になったのは9月中旬。"Humans were in control of the approval policy the whole time."

#### Rewind — 3点そろう（半年以内。6月）
- 題名 "Review is the bottleneck now: How we let AI approve pull requests (safely)"、2026-06-01、著者 Dave North（Rewind の技術運用の責任者。自社報告）。— [Rewind](https://rewind.com/blog/ai-approve-pull-requests-safely/)
- (1) 問題: "human attention is the one input that doesn't scale with better models."
- (2) 指標（初期、方向性の値と著者が説明）: 自動承認が約40%、人が bot の判断に同意した割合は約99%、bot が承認したプルリクエストに起因するリバート・インシデントは0件、1件あたり約0.73ドル。
- (3) 判定: リスクは、差分の規模ではなく指摘で格付けする。"a PR's risk has almost nothing to do with its line count." 影響範囲が大きいレビュアーの指摘が1つでもあれば HIGH。認証、認可、秘密情報、暗号、ガバナンスの経路は自動承認しない。約10,000行超は AI レビューに送らない（人の注意の限界で、リスクの信号ではないと説明）。判定の結果は APPROVE、REQUEST_CHANGES、NEEDS_HUMAN。AI の指摘から判定する部分は、単体テスト済みの決定的なエンジン。方針ファイルは CODEOWNERS で保護し、リポジトリごとに人が監査する。
- (3) しきい値: シャドーモードから本番へ移す条件は、人との一致90%。自動承認の目標帯は30〜40%。
- (3) 調整: エンジニアの反応（👍👎🤔）を週次でまとめ、当番のマネージャーかテックリードが変更を決める。変更はプルリクエストにして人がレビューする。"The bot never edits its own prompts or policy." 抑制ルールは90日で失効する。"If the data ever stops clearing the gates, the rollout stops."

#### Uber — (1)(2) の一部のみ。(3) は記事にない
- 題名 "Running a Software Factory Efficiently at Uber Scale"、2026-08-27、著者 Uday Kiran Medisetty（VP、Distinguished Engineer）。— [Uber Blog](https://www.uber.com/blog/efficient-software-factory/)（WebFetch で取得。旧メモの URL と同じ）
- 規模: "More than 70% of pull requests are attributed to local or cloud agents."（検索結果の要約。原文引用は事前調査のメモにもあり）。
- 指標: 管理対象のエージェントの指標に "Quality signal (revert rate, F1, MTTR)" がある。モデル移行後も品質が保たれるかを見る（"whether quality holds through model migrations"）。AI レビューの uReview は "We score precision, recall, and F1 against those bugs, plus cost per review, latency, timeouts, and noise." ベンチマークは "real pull requests with known bugs" を easy、medium、hard に分ける。
- 判定: 取得結果に、しきい値、マージ・デプロイの規則、判定の主体、リスクスコアの記述はなかった。人の関与は "with human reviews/escalations" の記述のみ。調整は、モデルを替えて F1 とコストで選ぶ（"Move to whatever is Pareto optimal, and keep moving."）。
- 従来の指標が合わなくなった、という記述は取得結果にない。
- 旧メモの二次情報（Pragmatic Engineer のポッドキャスト要約）の "Code Inbox" とリスクスコア、「Minion が約15%」は、今回の検索で確認できなかった【未確認】。
- uReview の初報（2025-08-12。半年より古い）: 指摘の65%が同じ変更内で修正された（addressed）、人のコメントは51%。— [Uber Blog](https://www.uber.com/blog/ureview/)。2026年の続報は見つからず、数値が今も成り立つかは未確認。

#### Netflix — (3) の一部のみ
- 題名 "Netflix at QConSF 2026: Retrofitting the SDLC for AI Coding Agents"（InfoQ の記事）、2026-11-23、登壇者 Mark Khuzam（Commerce チーム）。— [InfoQ](https://infoq.com/news/2026/11/netflix-sdlc-ai-coding-agents)
- 指標: 中核サービスで2026年に Sev 1 のインシデントなし（報告）、プルリクエスト数は前年比32%増、開発者 NPS は -3 から +25。
- 判定: 形式的な階層、数値のしきい値、判定の主体は記事にない。決定的な CI（ビルド、テスト、スクリーンショット比較、マージキュー、カナリア）は維持。レビューエージェントは、検証済みの阻害要因だけを指摘する。自動マージはせず、コードは技術者が所有する。"Tier 0 services"（会員3億人超）の基準は定義されていない。
- 調査で自社の品質指標を再定義した記述はなく、従来の仕組みを維持したまま、エージェント向けに文書を整えた事例。

#### Vercel — 【二次情報。原文の本文を取得できず（404）】
- 検索結果の要約: 題名 "58% of PRs in our largest monorepo merge without human review"、2026-04-06（半年より古い）、著者 John Phamous ほか。平均マージ時間は29時間から10.9時間。100ファイル以上の変更は常に HIGH、CODEOWNERS の保護経路は常に人。LOW は Vercel Agent が自動承認。— [Vercel](https://vercel.com/blog/58-percent-of-prs-in-our-largest-monorepo-merge-without-human-review)。本文の確認と、リバートなどの品質指標の有無は未確認。

#### Shopify、Stripe、Spotify、Coinbase、Atlassian、Cursor、Airbnb
- Stripe（2026-02-19。半年より古い）: CI を2回通らなければ人へ回し、全プルリクエストを人がレビューする。品質指標の記述なし。— [Stripe Dev](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents-part-2)（旧メモの取得結果。今回は再確認していない）
- Shopify: 品質指標と判定の一次情報は見つからなかった。検索では、CTO の発言（品質向上と待ち時間のトレードオフ）と、第三者ベンダーの数値（出典不明）のみ。
- Coinbase: 公式ブログ（building-enterprise-AI-agents-at-Coinbase）は旧メモで403。Coinbase Wallet の事例は、Arize Observe 2026 の講演の記事（ベンダーのブログ）で、低リスクの変更をエージェントのレビューで進めるとある。品質指標は書かれていない【二次情報】。— [Arize](https://arize.com/blog/how-coinbase-wallet-built-an-agent-first-product-development-lifecycle/)
- Atlassian（2026-05-31。半年より古い）: 品質（変更失敗率）は "next on our list" で未測定。— [Atlassian Blog](https://www.atlassian.com/blog/ai-at-work/ai-native-sdlc-paying-off-per-developer-per-week)。新しい記事は今回確認していない。
- Spotify、Cursor、Airbnb: 2025年12月〜2026年1月の旧メモのとおり。今回は新しい一次情報を見つけられていない。

### Inferences
- 規模あたりの密度を基準値と比べる従来の判定から、「変更ごとのリスク格付け（変更の性質、影響範囲、作成者の実績、レビューの証拠）→ 人の要否」へ移す形が、4社で共通する（調査者の解釈）。
- 基準値の調整は、過去の実績との比較ではなく、ドライランでの人との一致率（Rewind 90%、Dash0 の誤承認1%未満）と、リバート・インシデントのガードレールで行う。ゾーン分析の「基準値を過去の実績から決める」との違いとして使える。
- 「人の承認が基準」という前提の見直しの理由は、品質ではなく、人の注意の不足（Intercom、Dash0、Rewind、Anthropic）。

### Gaps
- Stripe、Shopify、Spotify、Coinbase、Airbnb、Atlassian、Cursor の2026年9月以降の一次情報は見つからなかった。Vercel の原文は取得できず。
- Uber のマージ判定の規則は一次情報に記述がない。
- 各社の数値は、すべて自社報告で、第三者の検証はない。

## 問い2: 反証（従来の指標・承認を維持、または新指標が信頼できない）

### Takeaway
従来指標の維持を明言した企業は見つからなかった。ただし、新しい仕組みの限界を自ら述べる一次情報はある。

### Cited Findings
- Anthropic: リバート・インシデントで承認を厳しくする安全装置は未整備。"We don't yet have circuit breakers that tighten approval when those numbers move"。人の承認が必要な変更（Medium、High）が残る。— [Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/)
- Rootly（インシデント管理のベンダー。自社リポジトリの自社報告）: 2026-11-17、題名 "When should AI be allowed to approve a pull request?"、著者 Quentin Rousseau。2026-08-01〜11-05 の3,661件で、約90.5%が人のレビューのコメントなしで承認された。一方、緩い規則（スコア4または5）なら人が異議を出した19件が対象になり、AI は3件の実質的な問題を見逃した。作成者とレビュアーのリスク評価の一致は約77%（1,865件）。結論は "Shadow mode has not started"（まだ有効にしない）。提案する規則は、risk:low、スコア5、機密性の高い経路に触れない、の全てを満たすこと。— [Rootly](https://rootly.com/blog/when-should-ai-be-allowed-to-approve-a-pull-request)
- Intercom: パイロットのリバート0件は "don't expect that to hold at zero forever."。最大の障害の多くは製品コードの変更によるものではなく、プルリクエストのレビューでは防げないとも書く。— [Intercom Blog](https://www.intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe)
- Netflix: 自動マージせず、決定的な CI を維持。— [InfoQ](https://infoq.com/news/2026/11/netflix-sdlc-ai-coding-agents)
- Cognition（2025-11-14。半年より古い）: "Human review is still necessary, because code quality is not straightforwardly verifiable."（旧メモ）。
- 二次情報（検索結果の要約）: 2026年の研究で、エージェント作成のプルリクエスト33,596件のうち61.38%に、記録されたレビューがない。別の研究では、エージェントが導入したコードが人のコードの約2倍の割合で削除された。出典の原文は未確認。
- DX（更新 2026-09-02。ベンダー）: 変更失敗率は業界の基準4%に対し±3ポイントに変動幅が拡大、"It's important not to turn correlation into causation here."（旧メモ）。

### Inferences
- 反証の中心は「従来の指標に戻す」ではなく、「新しい判定の安全性は実績が短く、検証が不十分」。規模あたりの指標を維持する主張は、見つからなかった。

### Gaps
- 規模あたりのレビュー量・指摘数の基準値を、AI 時代にも使い続けているという事例は見つからなかった。

## 問い3: 人のレビューを省く変更を、どのデータで選ぶか（まとめ）

### Takeaway
データは、変更の性質（経路、機能の種類）、影響範囲、作成者の実績、AI レビューの結果、の組み合わせ。

### Cited Findings
- Anthropic: 変更の種類（文書、文言、フラグ付きの追加）、保護経路、信頼できる作成者の一覧 — 上記。
- Dash0: 作成者の実績、影響範囲、レビューの証拠、変更の範囲の4基準と、基準ごとの下限、合計75（初期）— 上記。
- Rewind: AI の指摘から決定的に算出するリスク、機密経路、約10,000行超の除外 — 上記。
- Rootly（案）: risk:low、レビュースコア5、機密経路なし — 上記。
- Intercom: 大きい、複雑、広い変更は承認せず分割を求める — 上記。

### Inferences
- 規模は、判定の主軸ではなく、除外や上限として残る（Rewind、Intercom、Vercel の二次情報）。

### Gaps
- 各企業が具体的な数値のしきい値（Anthropic の分類器など）を公開していない部分は、原文でも確認できない。

## 出典の一覧（公表日）

| 出典 | 公表日 | 区分 |
| --- | --- | --- |
| Uber, Running a Software Factory Efficiently at Uber Scale | 2026-08-27 | 組織の発表 |
| Anthropic, How the Claude Code team does code review | 2026-10-15 | 組織の発表 |
| Dash0, Moving fast with AI, without losing control | 2026-11-17 | 組織の自社報告 |
| Rootly, When should AI be allowed to approve a pull request? | 2026-11-17 | ベンダーの自社報告 |
| InfoQ, Netflix at QConSF 2026 | 2026-11-23 | 報道（講演の要約） |
| Intercom, AI is approving our pull requests | 2026-04-21 | 組織の自社報告 |
| Rewind, Review is the bottleneck now | 2026-06-01 | 組織の自社報告 |
| Vercel, 58% of PRs ... | 2026-04-06 | 二次情報のみ |

## 追記（依頼者の目的の補足を受けた再整理）: 後工程の担当者に、引き継げることを定量的に示す観点

補足: ゾーン分析の目的は、前工程の成果物が問題なく後工程に引き継げることを、後工程の担当者に定量的に示すこと。以下は、既存の事例を「引き継ぎ先に何を示すか」で読み直したもの。新たな検索は行っていない。

### Takeaway
受け手（後工程の担当者）に定量の根拠を示す事例は、今回の範囲では、マージ先（メインライン）の受け手に向けたものが中心。QA、リリース、次の工程への引き継ぎの事例は見つかっていない。

### Cited Findings（受け手に示す根拠の観点）
- Dash0: 受け手はマージ先（人のレビュアーと本番）。プルリクエストごとに、4基準の点数、合計、基準ごとの下限、判定の理由（プルリクエストに書く）を示す。方針自体の信頼性は、ドライランでの人との一致（誤承認1%未満）で受け手側（人）に示した。— [Dash0](https://www.dash0.com/blog/moving-fast-with-ai-without-losing-control)
- Rewind: 受け手はマージ。判定（APPROVE、REQUEST_CHANGES、NEEDS_HUMAN）をプルリクエストに記録する（"Every PR the bot touches is recorded."）。bot の信頼性は、人との一致約99%、bot 承認によるリバート・インシデント0件で示す。— [Rewind](https://rewind.com/blog/ai-approve-pull-requests-safely/)
- Anthropic: 受け手は、人の承認者とメインライン。変更のリスク階層と「自動レビューとセキュリティ検査が通った」ことが引き継ぎの根拠。事後の結果（リバート率、インシデント率）で、引き継ぎが妥当だったかを確認する。— [Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/)
- Intercom: 受け手は本番。承認の後の結果（リバート率、ダウンタイム）で、AI 承認の妥当性を示し、監査人（Schellman）が SOC 2 などの要件を満たすか確認した。— [Intercom Blog](https://www.intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe)
- Uber: 受け手は示されていない。品質の信号（リバート率、F1、MTTR）は、運用側が管理対象エージェントを評価する指標。— [Uber Blog](https://www.uber.com/blog/efficient-software-factory/)
- Netflix: 受け手は本番（Tier 0 サービス）。決定的な CI とカナリアで示し、自動マージはしない。— [InfoQ](https://infoq.com/news/2026/11/netflix-sdlc-ai-coding-agents)

### Inferences
- ゾーン分析との対比: 従来は、過去の実績の基準値との比較を、後工程の担当者への根拠にしていた。AI 時代の事例では、根拠が「変更ごとの判定の記録（点数、理由）」と「判定の方針の信頼性（人との一致率、事後のリバート率）」の2層になっている（調査者の解釈）。
- 後工程が人のレビュアーや QA の部門ではなく、同じパイプラインの次の関門になっている事例が多い。

### Gaps
- QA、リリース、フェーズ移行の引き継ぎで、定量の根拠を受け手に示す企業の事例は、今回見つからなかった。
- 受け手が人のチームで、AI 生成物の根拠をどう受け取るか（受け手の側の評価）の記述は見つからなかった。
