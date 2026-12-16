# Google Gemini とそのほかのベンダー（2026年12月16日時点）

調査日: 2026-12-16。WebFetch で取得した公式ページの記述のみを根拠とする。WebFetch は小型モデルによる要約を介しているため、引用は「要約経由の原文断片」であり、資料に書く前に原文を再確認すること。

## Q1. 現行の Gemini とその段階

### Takeaway
Google の現行の主力は Gemini 4 の3モデル（Carbon、Neon、Hydrogen。いずれも2026年11月に GA）。Google の公式ページ自体は「4段階」とは述べておらず、Gemini 4 は3段階。別に下位の Flash-Lite（3.5）が低コスト向けに残る。名前が「元素」で段階を表す点は、依頼者の挙げた Astra/Sol/Terra/Luna と同じ型だが、Google 自身は段階の呼び名（tier）を定義していない。

### Cited Findings
- 公式のモデル一覧（ai.google.dev/gemini-api/docs/models は 301 で aistudio.google.com/docs/models へ転送）。ページは「Carbon」「Neon」「Hydrogen」を並べるが、正式な段階の体系はなく、公開日も記載がない。ラベルは New / Stable / Preview のみ。 — [Gemini models](https://aistudio.google.com/docs/models)
- gemini-4-carbon: "Our strongest reasoning model, built for complex software engineering"。入力 1M / 出力 64K（表記は "64K/1M"）。 — [同上](https://aistudio.google.com/docs/models)
- gemini-4-neon: "Frontier-level intelligence with fast end-to-end task completion"。入力 1M / 出力 64K。 — [同上](https://aistudio.google.com/docs/models)
- gemini-4-hydrogen: "Brings cutting-edge intelligence to everyone, with speed and efficiency for everyday coding"。入力 1M / 出力 64K。 — [同上](https://aistudio.google.com/docs/models)
- 下位: gemini-3.5-flash-lite（Stable）"Our fastest, most cost-effective 3.5 model for high-throughput execution."、gemini-3.8-flash（Stable）"Our previous-generation Flash model for software engineering"、gemini-3.6-flash（Stable）。gemini-3.1-pro-preview は一覧にあるが説明なし。 — [同上](https://aistudio.google.com/docs/models)
- 公開日（changelog）: Gemini 4 Argon GA 2026-10-13、Carbon GA 2026-11-10、Hydrogen GA 2026-11-12、Neon GA 2026-11-18。Argon は 2026-12-15 から gemini-4-carbon へ自動ルーティング（実質、Carbon に統合）。 — [Changelog](https://aistudio.google.com/docs/changelog)
- 選び方の公式ガイド（Choosing a model）: "They differ in how many thinking tokens they spend per turn, how fast they respond, and what they cost." — [Choosing a model](https://aistudio.google.com/docs/choosing-a-model)
  - Hydrogen: "Fast and cost-efficient for everyday coding and agentic workflows."（対話型 Web アプリ、日常のコード編集、文書パイプライン、並列サブエージェントを提案）
  - Neon: "Built for complex, interactive software engineering, dense knowledge work, and science workflows."（複数ファイルのリファクタリング、リポジトリ全体のデバッグ、開発者が応答を待つ分析）
  - Carbon: "Built for long-horizon asynchronous work and deep verification."（数時間のバックグラウンド実行、ディープリサーチ、形式証明、セキュリティ監査）
  - Gemini 3.5 Flash-Lite: "Our fastest, lowest-cost general model for high-volume tasks."（翻訳、要約、JSON 抽出、1秒未満の遅延）
- 補足（Google DeepMind のモデルページ）: Neon は11月、Hydrogen は11月、Carbon は10月に発表（11月に "now available"）。個別の用途の説明は同ページになく、ベンチマーク表のみ。Neon は Claude Opus 5.5 と GPT-6.2 Sol、Hydrogen は Claude Sonnet 5.5 と GPT-6.1 Terra、Carbon は Gemini 4 Argon、GPT-6 Astra、Opus 5.5、Fable 5.1 と比較されている。 — [Gemini models (DeepMind)](https://deepmind.google/models/gemini/)
- 二次情報: Argon の発表は2026-09-30（Axios ほか）。blog.google に "Gemini 4 Argon: our next era of frontier intelligence" の記事がある。Carbon/Neon/Hydrogen の独立した報道は WebSearch では見つからず、Neon を報じたのは emergent.sh の1件のみ（2026-11-19、未裏付け）。 — [Axios](https://axios.com/2026/09/30/google-gemini-4)、[blog.google](https://blog.google/intl/en-mena/company-news/technology/gemini-4-argon-our-next-era-of-frontier-intelligence/)

### Inferences
- 「各社4段階」は Google には当てはまらない。Gemini 4 は3段階（Carbon > Neon > Hydrogen）で、その下に別世代の Flash-Lite がある。Flash-Lite を含めれば4つ並べることもできるが、Google がそう公式に述べてはいない（推測）。
- GitHub Docs は Carbon を Powerful、Neon と Hydrogen を Versatile と分類（Q4 参照）。Google の3段階と GitHub の3分類は一致しない。

### Gaps
- Carbon/Neon/Hydrogen の blog.google の発表記事（公式の「何向けか」の文）は取得できなかった。用途の根拠は Choosing a model ガイドと pricing ページの説明文。
- 各モデルの正確な公開日は changelog の GA 日のみ。モデルページ自体に日付はない。

## Q2. 単価とコンテキストウィンドウ

### Takeaway
Gemini 4 は Hydrogen $1.50/$7.50、Neon $3.00/$15.00、Carbon $4.00/$20.00（100万トークンあたり、入力/出力）。Carbon と Hydrogen の差は約2.7倍。コンテキストは3モデルとも入力 1M。

### Cited Findings
- Gemini 4 Carbon: 入力 $4.00 / 出力 $20.00。説明 "Our most capable reasoning model, built for complex software engineering, deep mathematical and scientific problem solving" — [Pricing](https://aistudio.google.com/docs/pricing)（ai.google.dev/gemini-api/docs/pricing は 301 転送）
- Gemini 4 Neon: $3.00 / $15.00。"Brings frontier-level intelligence with fast end-to-end task completion across complex software engineering" — [同上](https://aistudio.google.com/docs/pricing)
- Gemini 4 Hydrogen: $1.50 / $7.50。"Brings cutting-edge intelligence to everyone, with speed and efficiency for everyday coding and agentic workflows" — [同上](https://aistudio.google.com/docs/pricing)
- Gemini 3.5 Flash-Lite: $0.30 / $2.50。"A cost-efficient model, optimized for high-volume agentic tasks, translation, and simple data processing." — [同上](https://aistudio.google.com/docs/pricing)
- Gemini 3.8 Flash: 2026年中は $0.75 / $3.75、2027年から $1.50 / $7.50（時限の値引き）。Gemini 3.1 Pro Preview: $2.00/$12.00（200K 以下）、$4.00/$18.00（超）。 — [同上](https://aistudio.google.com/docs/pricing)
- Carbon の導入価格は 2026-11-30 まで。2026-12-01 から標準が $4.00/$20.00。 — [Changelog](https://aistudio.google.com/docs/changelog)
- 2027-01-12 から Gemini 4 全モデルのキャッシュ書き込みは基本入力単価の1.25倍（2026-12-11 の告知）。 — [Changelog](https://aistudio.google.com/docs/changelog)
- コンテキスト: Carbon / Neon / Hydrogen は入力 1M トークン。出力上限は "64K/1M" と表記され、どちらが上限かは要約からは判別できなかった。 — [Models](https://aistudio.google.com/docs/models)
- 段階間の倍率（出典の数値から算出）: Carbon/Hydrogen = 入力 約2.7倍、出力 約2.7倍。Carbon/Flash-Lite 3.5 = 入力 約13倍、出力 8倍。

### Inferences
- 価格表のページは先頭 100,000 字までしか読めておらず、末尾 13,034 字は未読（Gemini Embedding 1 以降）。Gemini 4 の行は読めている。

### Gaps
- 出力上限 "64K/1M" の意味（確かめられなかった）。
- 3モデルに長いプロンプト用の別料金があるかは、取得した要約に記載がなく確かめられなかった。

## Q3. GitHub Copilot のモデル選択に含まれるベンダー（2026-12-16）

### Takeaway
Copilot の対応モデルは OpenAI、Anthropic、Google のほか、xAI（Grok 4.5、4.7）、Moonshot AI（Kimi K3、K3.1 Pro）、Microsoft（MAI Code 系）を含む。Meta、Mistral、Amazon Nova は一覧にない。ただし xAI は Copilot の対応が限定的（下記）。

### Cited Findings
- 対応モデル30件、すべて GA。OpenAI 12、Anthropic 9、Google 3、Microsoft 3、Moonshot AI 2、xAI 2。 — [Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
- Gemini 4 Hydrogen は GitHub.com / Copilot CLI / VS Code のすべてで Included。Gemini 4 Carbon は GitHub.com が Not included、CLI と VS Code が Included。Gemini 4 Neon は表の全セルが Included（列見出しは取得できず、列の対応は未確認）。 — [同上](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
- Grok 4.5 / 4.7 は、先頭の1セルが Not included、残り6セルが Included（列見出しが取得できず、どのクライアントかは確認できなかった）。最小 IDE バージョンは Visual Studio 17.14.19 のみ記載、VS Code は TBD。 — [同上](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
- Kimi K3: VS Code v1.131 以上、K3.1 Pro: VS Code v1.148 以上。表は "This information is tentative and subject to change as model support rolls out." — [同上](https://docs.github.com/en/copilot/reference/ai-models/supported-models)
- 課金は "The cost of an interaction depends on two things: the model and the number of tokens consumed." 超過分は GitHub AI Credits で請求（1 credit = $0.01）。単価は100万トークンあたり。分類ラベル Lightweight / Versatile / Powerful を使うが定義はない。 — [Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
- Copilot 経由の単価（入力/出力、100万トークンあたり）:
  - Google: Carbon Powerful $4.00/$20.00、Neon Versatile $3.00/$15.00、Hydrogen Versatile $1.50/$7.50（Google 直と同額）
  - xAI: Grok 4.5 / 4.7 Versatile $2.00/$6.00（200K 超は $4.00/$12.00）
  - Moonshot: Kimi K3 Powerful $3.00/$15.00、K3.1 Pro Powerful $2.00/$10.00
  - Microsoft: MAI Code 2 Powerful $0.50/$2.50（2027-05-17 まで割引）、MAI Code 2 Flash Lightweight $0.05/$0.25、MAI-Code-1.1-Flash Lightweight $0.20/$1.20
  — [同上](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
- 参考（他社の Copilot 上の単価。別の調査担当と重複する可能性あり）: Anthropic は Haiku 5.5 $0.10/$0.50（Lightweight）、Sonnet 5.5 $2.00/$10.00（Versatile）、Opus 5.5 $4.00/$20.00、Fable 5.2 $8.00/$40.00、Fable 5.1 $10.00/$50.00（いずれも Powerful）。OpenAI は GPT-6 Luna $0.10/$0.50（Lightweight）、GPT-6.1 Terra $1.00/$5.00（Versatile）、GPT-6.2 Sol $2.00/$10.00、GPT-6.2/6.3 Astra $8.00/$40.00（いずれも Powerful）。 — [同上](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
- 一覧に見当たらないもの: Meta Llama、Mistral、Amazon Nova、国内ベンダー（取得した部分に出ていない。ただし supported-models ページは 374,038 字のうち 300,000 字までしか読んでいない）。

### Inferences
- Copilot の利用者にとって載せる価値があるのは、Google（3モデルすべて CLI と VS Code で Included）。xAI、Moonshot、Microsoft は選択肢にあるが、クライアントの対応が一部限定的または暫定のため、「各社の LLM」の主役にするより、一言触れる程度が妥当（推測）。
- Meta、Mistral、Amazon Nova、国内ベンダーは、Copilot の選択肢にないため、開発者が Copilot で選ぶ範囲では載せる根拠が弱い（一覧の末尾未読のため断定はしない）。

### Gaps
- supported-models の 300,000 字以降（脚注など）は未読。
- 列見出しが取得できず、Included/Not included がどのクライアントかを一部確認できなかった（Carbon と Hydrogen は WebFetch が列名を付けて報告した分のみ確実）。

## Q4. 「性能・価格の段階」の構図は業界全体で成り立つか

### Takeaway
成り立つが、呼び名も段階数も各社でばらばら。Google は3段階（Carbon/Neon/Hydrogen）＋下位 Flash-Lite、GitHub は3分類（Lightweight/Versatile/Powerful）。「4段階」は共通ではない。Google は構図を自社の言葉で明言している。

### Cited Findings
- Google: "They differ in how many thinking tokens they spend per turn, how fast they respond, and what they cost."（思考トークン、速さ、価格で異なる）。 — [Choosing a model](https://aistudio.google.com/docs/choosing-a-model)
- GitHub の分類は3つ。Powerful は Carbon、Kimi、Opus、Fable、GPT の Sol/Astra など。Versatile は Neon、Hydrogen、Sonnet、GPT-6.1 Terra、Grok。Lightweight は Haiku 5.5、GPT-6 Luna、MAI Flash。 — [Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)
- 反証: 同じ Powerful の中でも単価は大きく違い（GPT-6 Sol 入力 $2.00 に対し GPT-6 Astra 入力 $10.00。Kimi K3.1 Pro 入力 $2.00 に対し Fable 5.1 入力 $10.00）、「Powerful だから高い」とは限らない。また Moonshot、Microsoft は Powerful でも単価が低い（MAI Code 2 は入力 $0.50）。同じ。
- 反証2: Google の Hydrogen の単価（入力 $1.50）は GitHub 上で Anthropic の Sonnet 5.5（$2.00）、OpenAI の GPT-6.1 Terra（$1.00）と同じ Versatile で、会社をまたいだ段階の対応は GitHub の分類が与えている。Google 自身の呼び方にはない。
- xAI: Grok 4.7 は "SpaceXSI's frontier model for coding, agentic tasks, and knowledge work."、コンテキスト 500,000、入力 $2.00 / 出力 $6.00（200K 以上は $4.00/$12.00）。段階は単一モデル（段階の体系なし）。 — [Grok 4.7](https://docs.grok.com/docs/models/grok-4.7)（docs.x.ai から 301 転送。同ページのブランド名が SpaceXSI で、xAI からの社名変更とみられる。確かめていない）
- 二次情報: Grok 4.7 の価格は TechRepublic など複数の二次情報が $2/$6 で一致。OpenRouter 等の再販価格は異なる。 — [WebSearch 結果](https://www.techrepublic.com/article/news-spacexai-grok-4-7-pricing-token-use/)

### Inferences
- 資料では、段階を「各社に共通の4つ」としてではなく、「各社が速さ・価格・性能で複数のモデルに分けている」と書くのが正確。Anthropic（Fable/Opus/Sonnet/Haiku）の4段階と OpenAI（Astra/Sol/Terra/Luna）の4段階を軸にし、Google は3段階＋Flash-Lite と補足するのが妥当（推測）。
- 段階間の倍率: Google の最上位と中位はおよそ 2.7倍（Carbon/Hydrogen）、最上位と Flash-Lite は入力 13倍・出力 8倍。Copilot 上では OpenAI の GPT-6 Astra と GPT-6 Luna の入力が 100 倍（$10.00 対 $0.10）。

### Gaps
- Meta、Mistral、Amazon Nova、国内ベンダーの公式モデル一覧と価格は調べていない（Copilot の選択肢にないため、予算内で優先度を下げた）。

## Q5. 直近3か月（2026-09-16 以降）の新モデルと価格の変更（Google）

### Takeaway
主力が Gemini 3.x から Gemini 4 に入れ替わった。Carbon、Hydrogen、Neon が11月に GA、Argon は10月に GA した後、12月15日に Carbon へ統合された。

### Cited Findings
- 2026-10-13 Gemini 4 Argon GA、2026-11-10 Carbon GA、11-12 Hydrogen GA、11-18 Neon GA、12-02 Gemini 4 Live と Live Translate、12-08 Nano Banana 3 GA、12-10 Gemini Transcribe 1、12-15 Lyria 4 GA。 — [Changelog](https://aistudio.google.com/docs/changelog)
- 2026-12-01 Carbon と Argon の標準単価 $4.00/$20.00（導入価格の終了）。2026-11-02 に gemini-2.5-pro と gemini-2.5-flash を12月1日付で非推奨と告知し、2.5 Pro は 3.8 Flash へ、2.5 Flash は 3.5 Flash-Lite へルーティング。2026-12-15 Argon は Carbon へルーティング。 — [Changelog](https://aistudio.google.com/docs/changelog)
- 2026-10-08 gemini-3.7-flash は 3.8 Flash に、3.5-flash は 3.6 Flash に置き換え。 — [Changelog](https://aistudio.google.com/docs/changelog)
- 2027-01-12 からキャッシュ書き込みは基本入力単価の1.25倍（12-11 告知）。 — [Changelog](https://aistudio.google.com/docs/changelog)
- Copilot 側: Gemini 4 の3モデルが対応（Carbon は GitHub.com 以外）。MAI Code 2 は 2027-05-17 まで割引。 — [Models and pricing for GitHub Copilot](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)

### Inferences
- 半年より古い出典は使っていない。2.5 世代の情報は非推奨の事実の確認のみ。

### Gaps
- Argon の単価の扱い（導入価格が Carbon と同額の $4.00/$20.00 になった点は changelog に基づく。WebSearch の二次情報は導入価格 $2/$10 と述べており、時期が違うだけで矛盾はないとみられるが、確かめていない）。
