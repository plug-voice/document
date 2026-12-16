# OpenAI のモデルのラインナップ（2026年12月16日時点）

取得日はすべて 2026-12-16。取得は WebFetch（ページを小さいモデルで要約する仕組み）で行ったため、引用は要約を通している。「原文のまま」とは保証できない。資料に書く前に、ブラウザで原文を確認すること。

## Key question 1: 現行モデル、段階の数、名前（Astra / Sol / Terra / Luna は公式か）

### Takeaway
公式のモデル一覧（developers.openai.com）は、Astra、Sol、Terra、Luna の4段階を現行の推奨モデルとして載せている。依頼者の「4段階」と綴りは公式と合う。

### Cited Findings
- platform.openai.com/docs/models は 301 で https://developers.openai.com/api/docs/models に転送される — [OpenAI Models](https://developers.openai.com/api/docs/models)
- 推奨モデルの表の段階名は Astra、Sol、Terra、Luna の4つ。ページは「If you're not sure where to start, use GPT-6.3 Astra」と案内（要約経由）。ほかの段階は載っていない — [OpenAI Models](https://developers.openai.com/api/docs/models)
- 現行のモデル ID（段階ごとに世代の数字が違う）: `gpt-6.3-astra`、`gpt-6.2-sol`、`gpt-6.1-terra`、`gpt-6-luna` — [OpenAI Models](https://developers.openai.com/api/docs/models)、[Pricing](https://developers.openai.com/api/docs/pricing)
- 名前の仕組み: 数字が世代、Sol / Terra / Luna が段階。GPT-5.6 のプレビューの発表に「Sol, our flagship model; Terra, a balanced model for everyday work; and Luna, a fast and affordable model」とある（検索結果の要約。発表ページ本体は未取得）— [Previewing GPT-5.6 Sol](https://openai.com/index/previewing-gpt-5-6-sol/)
- GPT-5.6 の時点では Sol が最上位、Terra が中間、Luna が最小の3段階。GPT-6 で最上位に Astra が加わり4段階になった（上の2点からの読み取り。Astra の追加を明言した原文は未確認）
- ChatGPT のプラン一覧には「GPT-5.6 Sol Pro」の名前もある。API の推奨モデルの表には出ない — [OpenAI pricing（ChatGPT のプラン）](https://openai.com/api/pricing)
- 特殊用途のモデルは別枠: GPT-6 Cyber、GPT-6 Rosalind（承認された組織のみ）、画像、音声、Realtime、文字起こし — [OpenAI Models](https://developers.openai.com/api/docs/models)
- 英語での綴りは Astra、Sol、Terra、Luna。AWS Quick の「GPT Sol」などの名前は、同じ公式名の一部である（二次情報との整合）

### Inferences
- 「4段階」は公式の表と合う。ただし、各段階の世代の数字がそろっていない（6.3、6.2、6.1、6）。資料では「GPT-6 系」と書き、モデル ID は表で示すのがよい。
- 世代の数字は短期間で変わる（下の Key question 8）。資料には取得日を書くべき。

### Gaps
- Astra の追加が「4段階への拡張」だと述べた公式の原文は確認していない。
- 日本の著者による日本語の呼び名（アストラ、ソル等の表記）は未調査。

## Key question 2: 各段階の公式の用途

### Takeaway
OpenAI は、段階ごとに用途を1文で説明している。Astra は最難関の作業、Sol は日常の作業と大規模なエージェント、Terra は視覚的な推論とコンピューター操作、Luna は大量の限定的な作業。

### Cited Findings
- Astra: 「Our flagship model for your hardest projects」— [OpenAI Models](https://developers.openai.com/api/docs/models)
- Sol: 「Our go-to model for everyday work, from coding to powering agents at scale.」— [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- Terra: 「A fast, efficient model for visual reasoning, precise computer use, and clear, natural writing.」— [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- Luna: 「Our most efficient model for focused, high-volume tasks.」— [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)
- GPT-6 の発表（日付は本文に書かれていない。ページ内の注記は 2026-09-29 から 2026-12-11）: 「GPT‑6 Astra continues to be our best model across the board.」。Sol は難しい業務向けで、使用上限が高く低コスト。Luna は最低コストで、専門業務とコーディングが前世代より向上（要約）— [Introducing GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna)
- 変更履歴の用途の記述: 「Use GPT-6.2 Astra for demanding reasoning and coding tasks, or GPT-6.2 Sol for everyday coding and agent workflows.」（2026-11-17）、GPT-6.3 Astra は「complex coding, visual design, and research」（2026-12-11）— [API changelog](https://developers.openai.com/api/docs/changelog)

### Inferences
- 4段階とも、用途が公式ページに文で書かれている。「各社が用途を公式に発表している」は OpenAI について裏付けられた。

### Gaps
- GPT-6.1 Sol、GPT-6.2 Astra など、現行ではない世代の個別ページは未取得。

## Key question 3: API の単価

### Takeaway
標準（Standard）の単価は、Astra が入力 $8 / 出力 $40、Sol が $2 / $10、Terra が $1 / $5、Luna が $0.10 / $0.50（100万トークンあたり）。入力が 272K トークンを超える長いコンテキストと Fast（旧 Priority）で単価が上がり、Batch と Flex で下がる。

### Cited Findings
標準、短いコンテキスト（入力 272K トークン以下）。100万トークンあたりのドル — [Pricing](https://developers.openai.com/api/docs/pricing)

| モデル | 入力 | キャッシュ済み入力 | 出力 |
|---|---|---|---|
| GPT-6.3 Astra | 8.00 | 0.40 | 40.00 |
| GPT-6.2 Sol | 2.00 | 0.10 | 10.00 |
| GPT-6.1 Terra | 1.00 | 0.05 | 5.00 |
| GPT-6 Luna | 0.10 | 0.01 | 0.50 |

- 個別ページの確認: Astra は入力 $8、キャッシュ済み $0.40、キャッシュ書き込み $10（30分保持）、出力 $40 — [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)。Sol は $2、$0.10、書き込み $2.50、$10 — [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)。Terra は $1、$0.05、書き込み $1.25、$5 — [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)。Luna は $0.10、$0.01、書き込み $0.125、$0.50 — [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)
- 長いコンテキスト（入力 272K 超。リクエスト全体に適用）: Astra 入力 $16 / 出力 $60、Sol $4 / $15、Terra $2 / $7.50、Luna $0.20 / $0.75 — [Pricing](https://developers.openai.com/api/docs/pricing)
- Fast（2026-07-30 に Priority から改称）: 標準の2倍。Astra $16 / $80、Sol $4 / $20、Terra $2 / $10、Luna $0.20 / $1.00 — [Pricing](https://developers.openai.com/api/docs/pricing)
- Batch: 標準の50%。Astra $4 / $20、Sol $1 / $5、Terra $0.50 / $2.50、Luna $0.05 / $0.25 — [Pricing](https://developers.openai.com/api/docs/pricing)
- Flex: 掲載は GPT-6.1 Sol、Terra、Luna のみ。Astra と GPT-6.2 Sol は Flex 非対応 — [Pricing](https://developers.openai.com/api/docs/pricing)
- バックグラウンド処理: 2時間窓で標準より30%安く、8時間窓で40%安い（2026-11-17）— [Pricing](https://developers.openai.com/api/docs/pricing)、[API changelog](https://developers.openai.com/api/docs/changelog)
- Ultrafast（GPT-6.2 Astra $24 / $120、GPT-6.2 Sol $6 / $30）。販促価格は 2027-02-28 まで、3月1日以降は標準の6倍 — [Pricing](https://developers.openai.com/api/docs/pricing)
- 価格の変更: GPT-6 Sol と Luna は、GPT-5.6 の販促価格から入出力とも50%安い（Sol $4/$20 → $2/$10、Luna $0.20/$1.20 → $0.10/$0.50）— [Introducing GPT-6 Sol and Luna](https://openai.com/index/introducing-gpt-6-sol-and-luna)
- 変更履歴に、GPT-6.2 と 6.3 の価格変更の記載はない — [API changelog](https://developers.openai.com/api/docs/changelog)

### Inferences
- 段階間の価格差は大きい。出力で Astra は Luna の80倍（$40 ÷ $0.50）。計算による。
- openai.com/api/pricing は ChatGPT のプランの一覧で、API の単価は載っていない。API の単価は developers.openai.com の pricing が正本。

### Gaps
- Pricing ページの表は要約経由。数値は個別ページと一致したが、Fast、Batch、長いコンテキストの数値は原文で再確認が必要。

## Key question 4: コンテキストウィンドウと最大出力

### Takeaway
4段階とも、コンテキストウィンドウは 1,050,000 トークン、最大入力は 922,000、最大出力は 128,000。

### Cited Findings
- 4段階とも context 1.05M、max output 128K — [OpenAI Models](https://developers.openai.com/api/docs/models)
- Astra: 1,050,000 / 最大入力 922,000 / 最大出力 128,000、知識のカットオフ 2026-05-18 — [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
- Sol: 同じサイズ。カットオフ 2026-06-01 — [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- Terra: 同じサイズ。カットオフ 2026-06-01 — [GPT-6.1 Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)
- Luna: 同じサイズ。カットオフ 2026-05-18 — [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)
- 4段階とも入力は画像とテキスト、出力はテキスト。ツールは関数呼び出し、Web 検索、ファイル検索、コンピューター操作 — [OpenAI Models](https://developers.openai.com/api/docs/models)

### Inferences
- コンテキストの大きさは段階の差にならない。差は性能と単価。

### Gaps
- なし。

## Key question 5: 推論の深さを調整する機能

### Takeaway
公式の名前は `reasoning.effort`。値は none、minimal、low、medium、high、xhigh、max で、モデルごとに使える値と既定値が違う。

### Cited Findings
- 「The `reasoning.effort` parameter guides the model on how much to think when performing a task.」低い設定は速度とトークン消費の少なさを優先し、高い設定は品質を優先する — [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)
- Astra は low〜max、Terra と Luna は none〜max（既定 medium）。GPT-6.2 Sol と 6.2 Astra は none を拒否 — [OpenAI Models](https://developers.openai.com/api/docs/models)、[Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)
- 何ラウンドも試行する作業は、固定の effort でなく Responses API の persistent reasoning を勧める — [Model selection](https://developers.openai.com/api/docs/guides/model-selection)
- 「Defaults are also model-dependent rather than universal.」— [Reasoning guide](https://developers.openai.com/api/docs/guides/reasoning)

### Inferences
- 段階（モデルの選択）と reasoning effort（同じモデル内の深さ）は別の軸。

### Gaps
- 公式の日本語の呼び名は確認していない。

## Key question 6: コーディング向け（Codex 系）

### Takeaway
Codex 系の API モデルは gpt-5.3-codex だけが残り、2027-04-01 に廃止予定。後継は gpt-6.2-sol。GPT-6 の段階にコーディング専用の別系統はない。

### Cited Findings
- Pricing ページの Codex モデルは gpt-5.3-codex のみ（標準 入力 $1.75 / キャッシュ $0.175 / 出力 $14）— [Pricing](https://developers.openai.com/api/docs/pricing)
- gpt-5.3-codex は 2026-10-01 に廃止を通知、2027-04-01 に停止、推奨の置き換えは gpt-6.2-sol — [Deprecations](https://developers.openai.com/api/docs/deprecations)
- gpt-5.1-codex と gpt-5.2-codex は 2026-07-23 に停止済み（置き換えの記載なし）— [Deprecations](https://developers.openai.com/api/docs/deprecations)
- 2026年9月〜12月の変更履歴に Codex モデルの追加はない — [API changelog](https://developers.openai.com/api/docs/changelog)
- Astra、Sol はコーディングを用途に挙げている（Key question 2）
- 製品としての Codex（ChatGPT / Codex のアプリ）は、GPT-6 Astra とともに更新されたと報じられている（二次情報）— [9to5Mac](https://9to5mac.com/2026/09/04/openai-releasing-major-upgrade-to-chatgpt-and-codex-with-gpt-6-astra-details-here/)

### Inferences
- 資料では、コーディングも Astra / Sol の用途として扱い、「Codex モデル」を段階として並べない。

### Gaps
- Codex 製品が使うモデルの公式の記述は未取得。

## Key question 7: OpenAI のモデルの選び方（公式）

### Takeaway
OpenAI は「ほとんどの API の作業は GPT-6.2 Sol の medium effort から始める」と述べ、難しい作業は Astra、画像の解釈は Terra、小さく繰り返す作業は Luna を勧める。

### Cited Findings
- 「For most API workflows, start with GPT-6.2 Sol at medium reasoning effort.」— [Model selection](https://developers.openai.com/api/docs/guides/model-selection)
- Astra はサービスをまたぐバグの追跡など複雑な作業、Terra はグラフやスクリーンショットの解釈、Luna は小さく繰り返す作業 — [Model selection](https://developers.openai.com/api/docs/guides/model-selection)
- 考慮する4つの要素: ワークフローの実行頻度、結果が必要な速さ、出力の使い方、品質の重要度 — [Model selection](https://developers.openai.com/api/docs/guides/model-selection)
- 「keep the lightest setting that meets your quality bar」。同じ入力でモデルと設定を比べる — [Model selection](https://developers.openai.com/api/docs/guides/model-selection)
- モデル一覧のページは「迷ったら GPT-6.3 Astra」と案内し、選び方のページは Sol を既定にしている（2つのページで出発点が違う）— [OpenAI Models](https://developers.openai.com/api/docs/models)、[Model selection](https://developers.openai.com/api/docs/guides/model-selection)

### Inferences
- 「最上位から始めるか、中間から始めるか」は公式の中でも割れている。資料では両方を書くか、選び方のページを主にするのがよい。

### Gaps
- 引用は要約経由。

## Key question 8: 直近3か月（2026-09-16 以降）と、廃止予定

### Takeaway
2026-09-16 以降に、GPT-6.1 Sol、GPT-6.1 Terra、GPT-6.2 Astra / Sol、GPT-6.3 Astra が出た。GPT-5 系は順次廃止される。

### Cited Findings
- 2026-09-03 GPT-6 Astra（9月16日より前）、09-22 GPT-6 Sol と GPT-6 Luna（9月16日より前ではないが、直近3か月の起点の直後ではなく6日後。範囲内）、09-29 GPT-6.1 Sol、10-26 GPT-6.1 Terra、10-30 GPT-6 Rosalind、11-05 GPT-6 Cyber、11-17 GPT-6.2 Astra と GPT-6.2 Sol、12-11 GPT-6.3 Astra — [API changelog](https://developers.openai.com/api/docs/changelog)
- GPT-6 Astra の公開は 2026-09-03（Axios ほか複数の報道が一致。API の識別子は gpt-6-astra）。二次情報 — [Axios](https://www.axios.com/2026/09/03/openai-astra-gpt-6-agi-brockman)
- 2026-07-30 に Priority を Fast に改称 — [Pricing](https://developers.openai.com/api/docs/pricing)
- 2026-10-20 に12時間のプロンプトキャッシュ（書き込みは入力の2.5倍）— [API changelog](https://developers.openai.com/api/docs/changelog)
- 廃止（通知日 → 停止日 → 置き換え）— [Deprecations](https://developers.openai.com/api/docs/deprecations)
  - gpt-5、gpt-5-pro: 2026-06-11 → 2026-12-11 → gpt-6.2-sol（gpt-5-pro は reasoning.mode: pro）
  - gpt-5-mini → gpt-6.1-terra、gpt-5-nano → gpt-6-luna（同日程）
  - gpt-5.3-codex、gpt-5.4-nano、gpt-5.1: 2026-10-01 → 2027-04-01
  - 停止日の 2026-12-11 は取得日（12-16）より前。gpt-5 系の一部はすでに停止済みのはず（ページ上の停止済みの表示は未確認）

### Inferences
- 約2〜4週ごとに新しい版が出ている。資料の表のモデル ID は取得日付きにし、段階名を主に書くのがよい。

### Gaps
- GPT-6 Astra、Sol、Luna、Terra の発表記事の公表日は、公式の発表記事の本文では確認していない。日付は変更履歴による。
- GPT-5.6 のプレビューの公表日（2026年6月とされる）は発表記事を取得していない。

## 依頼者の主張への反証

- 「4段階」: 公式の表は4段階で合う。反証になる点は、(1) ChatGPT のプラン一覧に Sol Pro がある、(2) 特殊用途のモデル（Cyber、Rosalind）が別にある、(3) 段階ごとに世代の数字が違う。
- 「各社が用途を公式に発表」: OpenAI は段階ごとに1文の説明を出している。裏付けられた。
- 反証の注意: 今回の取得に使った WebFetch は要約を返すので、公式の記述の抜けを見落としている可能性がある。
