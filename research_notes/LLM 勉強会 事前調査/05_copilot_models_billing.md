# GitHub Copilot で選べるモデルと課金の仕組み（2026年12月16日時点）

確認日はすべて2026年12月16日。WebFetch（小型モデルによる要約つき）で取得したため、「原文の引用」は要約ツールが返した引用であり、資料に使う前に原文のページで再確認すること。

## 1. Supported AI models に載っているモデル（ベンダー、提供状況、使える場所）

### Takeaway
2026年12月16日時点の一覧は、OpenAI、Anthropic、Google、Microsoft、Moonshot AI、xAI の6ベンダー、31モデルで、すべて GA。課金の表では画像生成モデル GPT Image 2.5 Flare だけが Public preview。依頼者が挙げた4段階の名前（Fable、Opus、Sonnet、Haiku と、Astra、Sol、Terra、Luna）は、そのまま Copilot のモデル名として載っている。

### Cited Findings
- 表の列は「Model name | Provider | Release status」。取得した範囲では全モデルが GA で、preview のモデルはなかった — [Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)（日本語版: [GitHub Copilotでサポートされている AI モデル](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)。ページの存在と題名だけ確認、本文の日本語表記は未確認）。公表日は不明（確認日 2026-12-16）
- OpenAI（12）: GPT-5.3-Codex、GPT-5.4 nano、GPT-5.6 Luna、GPT-5.6 Sol、GPT-6 Astra、GPT-6 Luna、GPT-6 Sol、GPT-6.1 Sol、GPT-6.1 Terra、GPT-6.2 Astra、GPT-6.2 Sol、GPT-6.3 Astra — 同上
- Anthropic（9）: Claude Fable 5.1、Claude Fable 5.2、Claude Haiku 4.5、Claude Haiku 5.5、Claude Opus 4.8、Claude Opus 5.5、Claude Sonnet 4.6、Claude Sonnet 5、Claude Sonnet 5.5 — 同上。なお料金表には Claude Sonnet 4 も載っている（[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)）が、Supported models の取得範囲の表にはなかった。不一致の理由は確かめられなかった
- Google（3）: Gemini 4 Carbon、Hydrogen、Neon。Microsoft（3）: MAI-Code-1.1-Flash、MAI Code 2、MAI Code 2 Flash。Moonshot AI（2）: Kimi K3、Kimi K3.1 Pro。xAI（2）: Grok 4.5、Grok 4.7 — 同上
- 「Auto/Fusion に含まれる」列が Yes のモデル: GPT-5.6 Luna、GPT-5.6 Sol、GPT-6 Astra、GPT-6 Luna、GPT-6 Sol、GPT-6.1 Sol、GPT-6.1 Terra、GPT-6.2 Astra、GPT-6.2 Sol、GPT-6.3 Astra、Claude Opus 5.5、Claude Sonnet 5、Claude Sonnet 5.5、MAI-Code-1.1-Flash、MAI Code 2、MAI Code 2 Flash — 同上
- 使える場所の表の列は「GitHub.com、Copilot CLI、Visual Studio Code、Visual Studio、Eclipse、Xcode、JetBrains IDEs」。確認できた行: Claude Haiku 5.5、Opus 5.5、Fable 5.2、Sonnet 5.5 は全列 Included。Claude Sonnet 4.6 は GitHub.com、Copilot CLI、VS Code、Visual Studio が Included で、Eclipse、Xcode、JetBrains が Not included — 同上
- 4段階の対応（料金表の「Category」列）: Anthropic は Fable 5.1/5.2、Opus 4.8/5.5 が Powerful、Sonnet が Versatile、Haiku 5.5 が Lightweight（Haiku 4.5 は Versatile）。OpenAI は Astra、Sol、GPT-5.3-Codex が Powerful、Terra が Versatile、Luna と GPT-5.4 nano が Lightweight — [How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

### Inferences
- Fable が Anthropic の最上位、Astra が OpenAI の最上位に当たるのは、料金（Fable 5.2 は入力 $8、Astra 6.3 は $8）と Category「Powerful」からの推測。公式が「4段階」と明言した記述は確かめていない
- 名前に Opus（Anthropic の旧最上位）も残っているので、Anthropic の段階は「Fable > Opus > Sonnet > Haiku」の4つではなく、世代違いのモデルが混在している。資料には「世代が混在する」と注意が要る

### Gaps
- 全モデルの使える場所（特に OpenAI、Google、xAI 等の行）は、取得が途中で切れて確かめられなかった（ページ全体が約37万字）
- 公表日は不明

## 2. 課金の単位と単価（トークン従量か、premium request の倍率か）

### Takeaway
2026年6月1日から、Copilot の課金は premium request（倍率）からトークン従量（GitHub AI Credits、1 credit = $0.01）に変わった。依頼者の「LLM ごとにトークンあたりの単価がある」は、現行の公式ページで裏付けられる。premium request の倍率は、旧方式（年額プランの旧課金）にだけ残る。

### Cited Findings
- 「Each token is priced by model, and the total converts to AI credits at 1 AI credit = $0.01 USD」。入力、出力、キャッシュのトークンが対象 — [How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)（要約ツールの言い換えを含む。原文の逐語は未確認）。日本語版の URL は未確認
- 切り替えの発表（2026年4月27日、GitHub Changelog）: 「Starting June 1, premium request units (PRUs) will be replaced by GitHub AI Credits. Credits will be consumed based on token usage, including input, output, and cached tokens, according to the published API rates for each model.」— [GitHub Copilot is moving to usage-based billing](https://github.blog/changelog/2026/04/27/github-copilot-is-moving-to-usage-based-billing/)（検索結果の要約から。ページ自体は 301 で blog.github.com に転送され、転送先は 404 だったので、原文の取得は失敗）。日本語版: [GitHub CopilotのUsage-Based Billing移行について](https://github.blog/jp/2026-04-28-github-copilot-is-moving-to-usage-based-billing/)（検索結果のみ、未取得）
- 2026年6月1日の発表: 「As of June 1, all Copilot plans bill based on GitHub AI Credits consumed.」— [Updates to GitHub Copilot billing and plans](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/)（blog.github.com 経由で取得、公表日 2026-06-01）
- コード補完と Next Edit Suggestions は AI クレジットを消費せず、有料プランで無制限 — 料金ページと検索結果の要約による（[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)）
- 旧課金の倍率: 「Annual Pro and Pro+ subscribers on legacy request-based billing have different model multipliers, documented on a separate page.」— 同上。その別ページは未取得

### 現行の単価表（USD / 100万トークン、「How model pricing works」から。公表日は不明、確認日 2026-12-16）

OpenAI（Threshold は入力トークン数。超えると Long context の単価）

| Model | Category | Threshold | Input | Cached input | Cache write | Output |
|---|---|---|---:|---:|---:|---:|
| GPT-5.3-Codex | Powerful | — | 1.75 | 0.175 | N/A | 14.00 |
| GPT-5.4 nano | Lightweight | — | 0.20 | 0.02 | N/A | 1.25 |
| GPT-5.6 Luna | Lightweight | ≤200K / >200K | 0.20 / 0.40 | 0.02 / 0.04 | 0.25 / 0.50 | 1.20 / 1.80 |
| GPT-5.6 Sol | Powerful | ≤272K / >272K | 4.00 / 8.00 | 0.40 / 0.80 | 5.00 / 10.00 | 20.00 / 30.00 |
| GPT-6 Astra | Powerful | ≤272K / >272K | 10.00 / 20.00 | 1.00 / 2.00 | 12.50 / 25.00 | 50.00 / 75.00 |
| GPT-6 Luna | Lightweight | ≤272K / >272K | 0.10 / 0.20 | 0.01 / 0.02 | 0.125 / 0.25 | 0.50 / 0.75 |
| GPT-6 Sol | Powerful | ≤272K / >272K | 2.00 / 4.00 | 0.20 / 0.40 | 2.50 / 5.00 | 10.00 / 15.00 |
| GPT-6.1 Sol | Powerful | ≤272K / >272K | 2.00 / 4.00 | 0.10 / 0.20 | 2.50 / 5.00 | 10.00 / 15.00 |
| GPT-6.1 Terra | Versatile | ≤272K / >272K | 1.00 / 2.00 | 0.05 / 0.10 | 1.25 / 2.50 | 5.00 / 7.50 |
| GPT-6.2 Astra | Powerful | ≤272K / >272K | 8.00 / 16.00 | 0.40 / 0.80 | 10.00 / 20.00 | 40.00 / 60.00 |
| GPT-6.2 Sol | Powerful | ≤272K / >272K | 2.00 / 4.00 | 0.10 / 0.20 | 2.50 / 5.00 | 10.00 / 15.00 |
| GPT-6.3 Astra | Powerful | ≤272K / >272K | 8.00 / 16.00 | 0.40 / 0.80 | 10.00 / 20.00 | 40.00 / 60.00 |

Anthropic

| Model | Category | Threshold | Input | Cached input | Cache write | Output |
|---|---|---|---:|---:|---:|---:|
| Claude Haiku 4.5 | Versatile | — | 1.00 | 0.10 | 1.25 | 5.00 |
| Claude Haiku 5.5 | Lightweight | ≤100K / >100K | 0.10 / 0.50 | 0.01 / 0.05 | 0.125 / 0.625 | 0.50 / 2.50 |
| Claude Sonnet 4 | Versatile | — | 3.00 | 0.30 | 3.75 | 15.00 |
| Claude Sonnet 4.6 | Versatile | — | 3.00 | 0.30 | 3.75 | 15.00 |
| Claude Opus 4.8 | Powerful | — | 5.00 | 0.50 | 6.25 | 25.00 |
| Claude Opus 5.5 | Powerful | — | 4.00 | 0.20 | 5.00 | 20.00 |
| Claude Sonnet 5 | Versatile | — | 2.00 | 0.20 | 2.50 | 10.00 |
| Claude Sonnet 5.5 | Versatile | — | 2.00 | 0.10 | 2.50 | 10.00 |
| Claude Fable 5.1 | Powerful | — | 10.00 | 0.25 | 12.50 | 50.00 |
| Claude Fable 5.2 | Powerful | — | 8.00 | 0.20 | 10.00 | 40.00 |

その他（Input / Cached input / Output）: Gemini 4 Carbon（Powerful）4.00 / 0.20 / 20.00、Gemini 4 Hydrogen（Versatile）1.50 / 0.075 / 7.50、Gemini 4 Neon（Versatile）3.00 / 0.15 / 15.00。MAI-Code-1.1-Flash 0.20 / 0.02 / 1.20。MAI Code 2（promo、2027年5月17日まで）0.50 / 0.025 / 2.50（その後 1.00 / 0.05 / 5.00）。MAI Code 2 Flash（promo、同日まで）0.05 / 0.005 / 0.25（その後 0.10 / 0.01 / 0.50）。Grok 4.5 と 4.7（Versatile）は ≤200K で 2.00 / 0.50 / 6.00、>200K で 4.00 / 1.00 / 12.00。Kimi K3（Powerful）3.00 / 0.30 / 15.00、Kimi K3.1 Pro（Powerful）2.00 / 0.20 / 10.00。

- 料金ページのページ内注記: GPT-5.6 Sol、GPT-5.6 Luna、GPT-6、GPT-6.1、GPT-6.2、GPT-6.3 には cache write の料金があり、それ以前の OpenAI モデルにはない — 同ページ
- ベンダーの API 料金ではなく、Copilot のページの単価。Anthropic や OpenAI 自身の API の価格との一致は、このノートでは確かめていない（別の調査の担当）

### 反証（依頼者の主張に対して）
- 反証になる記述は、現行ページには見つからなかった。「倍率」は旧方式（〜2026年5月）の語で、現行の主な課金の単位ではない。旧方式の公式な倍率表は取得していないので、旧方式の内容は確かめていない
- 補足: トークン単価はモデルごとに公表されているが、利用者に請求される単位は AI クレジット（$0.01）。コード補完は対象外
- 料金ページは単価を「estimates」と述べるという記述が検索結果の要約にあった（コードレビューの見積もりについての記述の可能性。原文で未確認）

### Inferences
- Copilot の価格は、モデルごとのトークン単価（入力、キャッシュ入力、キャッシュ書き込み、出力）と、入力が閾値を超えたときの Long context の高い単価で決まる。「長い会話ほど高い」は、閾値超えの単価から言える

### Gaps
- 2026年5月以前の premium request の倍率表（旧課金）は取得していない。旧方式は資料に書かないなら不要
- 日本語版の料金ページの URL と題名は未確認
- 4月27日の Changelog 原文は取得に失敗した（転送先が 404）。検索結果の要約だけで裏付けている

## 3. プランごとの利用枠と超過時

### Takeaway
個人プランは Free、Pro（$10）、Pro+（$39）、Max（$100）。含まれる AI クレジットは月ごとで、使い切ったら追加予算（USD）を設定して超過分を課金できる。Business と Enterprise は、利用者ごとの枠をまとめた共有の枠になる。

### Cited Findings
- 個人プランの表（原文引用）: 「Copilot Pro | $10 USD | 1,000 | 500 | 1,500」「Copilot Pro+ | $39 USD | 3,900 | 3,100 | 7,000」「Copilot Max | $100 USD | 10,000 | 10,000 | 20,000」（列は 月額、Base credits、Flex allotment、Total monthly AI credits）。Base を先に使い、次に Flex が自動で適用される。未使用は毎月初に失効 — [Usage-based billing for individuals](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals)
- Free: 「Copilot Free has a monthly AI credit allowance and access to models only through auto model selection.」コード補完は月2,000回。Copilot Student は補完が無制限（要約による言い換え）— 同上。Free の AI クレジット数は取得できなかった
- 超過時: 「If you use everything included in your plan, you can purchase more and keep working.」追加予算は USD で設定し、「a $10 budget covers 1,000 AI credits」。予算を $0 にして「Stop usage when budget limit is reached」を有効にすると、超過を止められる — 同上、および [How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
- Business と Enterprise: 「A user's included AI credits are pooled at the billing entity level.」Business は 1,900 クレジット/ユーザー/月、Enterprise は 3,900。毎月1日 00:00:00 UTC にリセット、繰り越しなし。予算を超えて止まった場合の扱いと、追加支払いは管理者の設定による — [Usage-based billing for organizations and enterprises](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises)
- 管理者が超過課金を止めるには、「an administrator must explicitly disable the AI credits paid usage policy」— 同上
- Business と Enterprise の月額は $19 と $39 のまま（検索結果の要約による）。2026年6月〜8月は促進期間として 3,000 / 7,000 クレジットだった（検索結果の要約による、9月1日に標準へ戻る）— [Updates to GitHub Copilot billing and plans](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/) と検索結果。上記の組織向けページには促進期間の記述はなかった
- 組織の利用者が枠を使い切ったとき、制限の画面から管理者に追加予算を依頼できる機能が 2026年9月16日に GA — [Copilot budget increase requests are generally available](https://github.blog/changelog/2026-09-16-copilot-budget-increase-requests-are-generally-available/)（検索結果の題名と要約のみ。本文は未取得）
- Max プランと flex allotment の導入記事 — [GitHub Copilot individual plans: Introducing flex allotments in Pro and Pro+, and a new Max plan](https://github.blog/news-insights/company-news/GitHub-copilot-individual-plans-introducing-flex-allotments-in-pro-and-pro-and-a-new-max-plan/)（検索結果のみ、未取得、公表日不明）

### Inferences
- 読む人の「会社の契約」は Business か Enterprise と思われ、枠は組織全体で共有され、使い切ったときは管理者の予算の設定で挙動が変わる。契約のプランは依頼者に確認が要る

### Gaps
- Free の AI クレジット数
- 2026年9月以降の Business と Enterprise の標準枠が、現在も 1,900 と 3,900 かは、組織向けページ（取得日 12月16日）の記述が根拠。促進期間の終了を明示した原文は取得できなかった

## 4. モデルの選び方（GitHub の公式の説明）

### Takeaway
GitHub は、モデル名ではなく作業で選ぶよう説明し、迷ったら汎用の GPT-6.1 Terra から始めるとしている。作業の種類ごとの推奨表がある。

### Cited Findings
- 「The model you choose affects the quality and relevance of responses by Copilot Chat and Copilot inline suggestions.」「This guide helps you pick the best model based on your task, not just model names.」「If you're not sure which model to use, start with a general-purpose option like GPT-6.1 Terra,」「then adjust based on your needs.」— [AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison)（公表日は不明、確認日 2026-12-16。日本語版は未確認）
- 一般的なコーディングと文章: GPT-5.3-Codex（「Delivers higher-quality code on complex engineering tasks like features, tests, debugging, refactors, and reviews」）、GPT-6.1 Terra（「Balanced all-round choice for everyday agentic coding and terminal work.」）— 同上
- 単純な作業や繰り返し: GPT-5.6 Luna（「Lightweight, cost-efficient option for smaller, faster tasks.」）、Claude Haiku 5.5（「Balances fast responses with quality output. Ideal for small tasks and lightweight code explanations.」）— 同上
- 深い推論とデバッグ: GPT-5.6 Sol（「Best for complex reasoning over large codebases and demanding, long-running agentic work.」）、Claude Sonnet 4.6（「Reliable completions and smarter reasoning under pressure.」）— 同上
- 画像や図を扱う作業: GPT-5.6 Luna（マルチモーダル入力に対応）— 同上
- 料金ページの Category は、Lightweight、Versatile、Powerful の3つ — [How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

### Gaps
- AI model comparison の表は、取得ツールの制限で全行を逐語で取得できなかった。Fable、Opus、Sonnet 5.x に関する推奨の記述は取得できていない。推奨が「最新の世代」を指していない例（Sonnet 4.6）があり、ページが古い可能性があるが、確かめていない

## 5. モデルの切り替えの操作と推論の深さ

### Takeaway
VS Code は、チャット入力欄のモデルピッカーで切り替え、推論モデルは名前の横の矢印から thinking effort を選べる。Copilot CLI は `/model` で切り替え、モデル、推論の深さ（reasoning effort）、コンテキストウィンドウを選べると読める。

### Cited Findings
- VS Code: 「Use the language model picker in the chat input field to change the model for chat conversations and code editing.」ピッカーの「Manage Language Models」で表示するモデルを管理 — [Language models in VS Code](https://code.visualstudio.com/docs/copilot/customization/language-models)（公表日は不明）
- VS Code: 「Some models support configurable thinking effort, context size, and other parameters.」モデル名の横の矢印から effort の水準を選ぶ。GPT-4.1 などの非推論モデルには表示されない。thinking effort を高くすると AI クレジットの消費が増える — 同上
- VS Code の Language Models エディタに、モデルごとの context size と billing details が表示される — 同上
- Copilot CLI: `/model` — 「Select the AI model you want to use, or choose Auto」。説明に、`--session` は「the model, reasoning effort, or context window for the current session only」を変えるとある。ほかに `--global`、`--repo`、`--local` がある — [Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)（ページは約49万字で、取得の2区間目から。ほかの区間は未確認）
- Copilot CLI: `/context` は「Show the context window token usage and visualization.」、`/compact` は「Summarize the conversation history to reduce context window usage.」— 同上。さらに、履歴の自動圧縮が、トークンの上限に近づくとバックグラウンドで始まる（静的なコンテキストが上限の約75%以上なら、使用量が約90%に近づくまで待つ）— [Copilot CLI の使い方](https://docs.github.com/en/copilot/how-tos/use-copilot-agents/use-copilot-cli)（要約による）。ページ上は `/usage` でモデルごとのトークン使用量の内訳が見られるとの要約があったが、コマンド一覧では確認できなかった

### Gaps
- Copilot CLI の `--model` フラグと、reasoning effort を指定する設定の名前は確認できなかった（コマンド一覧の取得範囲に記述なし。ページの未取得の区間にある可能性がある）
- 日本語版 URL は未確認

## 6. Auto（自動のモデル選択）

### Takeaway
Auto は、タスクの複雑さとモデルの稼働状況で、リクエストごとに1つのモデルを選ぶ。有料プランでは、Copilot Chat で Auto を使うとモデルの費用が10%引きになり、課金は Auto が選んだモデルの単価で行われる。

### Cited Findings
- VS Code: Auto は「Automatically selects a single model per request based on task complexity and availability.」— [Language models in VS Code](https://code.visualstudio.com/docs/copilot/customization/language-models)
- 「Auto model selection with task optimization combines two systems to provide high quality results and better reliability.」稼働状況の監視と、タスクの複雑さの評価の2つ。切り替えは「natural cache boundaries and large drifts in conversation complexity」でだけ起こる — [About auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)（要約。ページの正確な題名と日付は未確認）
- 3つの階層: Efficiency（費用優先）、Balance、Intelligence（品質優先）— 同上
- 選択の範囲: 「chooses from supported models, subject to your policies and subscription type.」プラン外のモデル、管理者が禁止したモデルは対象外 — 同上
- 課金: 「a 10% discount on model costs while using auto model selection in Copilot Chat.」「Usage is billed based on the model Auto selects, regardless of tier.」— 同上、および [Usage-based billing for individuals](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals)。Copilot クラウドエージェントにも同じ10%引き
- Free プランは Auto だけでモデルを使える — [Usage-based billing for individuals](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals)
- 一部の画面では、ピッカーに「Auto」ではなく「Copilot Fusion」と表示される。Supported models の表にも「Auto/Fusion」の列がある — 同上、および [Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models)。Fusion と Auto の違いは確かめられなかった
- 組織向けの課金ページには Auto の割引の記述がなかった — [Usage-based billing for organizations and enterprises](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises)。Business、Enterprise で割引があるかは確かめられなかった（個人向けページは「paid plan users」と書く）

### Gaps
- Business、Enterprise での Auto の10%割引の有無
- Copilot CLI での Auto の挙動（`/model` で Auto を選べることだけ確認）

## 7. コンテキストウィンドウのサイズ

### Takeaway
Copilot のコンテキストは、モデルの選択に応じて「既定のサイズ」と「拡張（100万トークン）」の2つから選べる。100万トークンは VS Code と Copilot CLI だけで、対応するモデルは一部。モデル本来のサイズと Copilot の上限が同じかどうかは、公式の記述が見つからなかった。

### Cited Findings
- 「When you select a supported model, you can choose between the default context size or the extended (1 million token) context.」「The 1 million token context window is available in Visual Studio Code and Copilot CLI only.」— [Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
- 「Choosing a larger context window or higher reasoning will impact AI credits consumption; more tokens will be consumed, so more credits will be used.」「we recommend that you use the regular context window and regular reasoning by default, selecting the larger context window and higher reasoning for more complex tasks only.」— 同上
- 1M コンテキストと configurable reasoning の両方に対応するのは、Claude Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5、GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra、GPT-6 Luna、GPT-5.6 Luna — 同上（extended capabilities の表）
- 料金の閾値（Long context）は、入力が 100K（Haiku 5.5）、200K（GPT-5.6 Luna、Grok）、272K（GPT-5.6 Sol 以降の OpenAI）を超えると単価が上がる — [How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)。この閾値は課金の境界であり、Copilot の既定の上限ではない

### Inferences
- Copilot の既定のコンテキストサイズの具体的な値は、公式ページでは見つからなかった。VS Code の Language Models エディタは各モデルの context size を表示するので、資料にその値を書くなら、画面で確かめるのが確実

### Gaps
- 各モデルの Copilot での既定のコンテキストサイズ（トークン数）
- Copilot 側の上限とモデル本来のサイズの関係

## 8. 組織の管理者によるモデルの制限

### Takeaway
できる。組織または Enterprise の管理者が、Copilot の設定の Models ページで、モデルごとに有効と無効を切り替えられる。

### Cited Findings
- 「As an enterprise or organization owner, you can enable or disable access to AI models for members with a Copilot Enterprise or Copilot Business seat.」— [Configuring access to AI models in GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models)（検索結果の要約）
- 組織の設定（Settings > Copilot > Models）で、各モデルを Enabled（「The model is available to members of your organization.」）か Disabled（「The model is not available to members of your organization.」）にできる。「Default availability for released models」の方針で、未設定のモデルの既定を決める — [Managing the availability of models in an organization](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-default-models)
- Enterprise から組織への委任ができる。Enterprise のモデル単位のルール（targeted model rules）は 2027年1月12日に終了する予定（検索結果の要約）— [Managing availability of models in your enterprise](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-availability-of-default-models)（未取得）
- VS Code では、Business と Enterprise の利用者は、管理者が `Editor Preview Features` を有効にしないと一部のモデルが使えない。組織は既定のモデルを設定でき、ピッカーに「Org default」と表示される — [Language models in VS Code](https://code.visualstudio.com/docs/copilot/customization/language-models)
- Auto の選択範囲は、管理者の方針で禁止されたモデルを除外する — [About auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection)
- コンテキストサイズを組織で制限する方法は、見つからなかった（検索結果の要約。記述がない、という確認で、できないという確認ではない）

### Gaps
- 管理者向けページは日本語版の URL を確認していない
- 「Editor Preview Features」が現在も必要かは、VS Code Docs の記述のまま（公表日不明）

## 全体の注意（資料を書く人へ）
- 取得は小型モデルによる要約つきで、引用は逐語でない可能性がある。資料に引用するモデル名と単価は、元のページを開いて確かめること
- 脚注の公表日は、GitHub Docs のページには日付がないため「確認日 2026-12-16」と書くほかない。公表日がわかるのは、Changelog の 2026-04-27（取得失敗）、2026-06-01、2026-09-16 の記事
- 4段階の対応（Fable/Opus/Sonnet/Haiku、Astra/Sol/Terra/Luna）は、Copilot の Category（Powerful、Versatile、Lightweight の3つ）と一致しない。Copilot の公式は3段階の分類
