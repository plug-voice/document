# AI 駆動開発での規模あたり品質指標と品質予測の実データ研究（2025年10月〜2026年12月）

調査日: 2026-12-14。検索 35 回、一次情報（arXiv の要旨ページ・全文 HTML、企業の公式ページ）13 件以上を開いて確認した。WebSearch の上限に達したため、検索は途中で打ち切った（打ち切り後に未実行の検索は末尾に記載）。arXiv の要旨ページは WebFetch 経由の要約で、原文の逐語引用が制限されている。逐語引用が取れたのは本文 HTML まで読めたものだけ。それ以外は「要旨の要約」と明記する。

## 論点1 規模（LOC）、重複、チャーン

### Takeaway
AI のコードが人より長いか短いかは、研究で結果が割れている。実リポジトリの大規模計測（Mao ら 2026）では LOC に有意差がなく、関数ペアの比較（Improta ら 2026）では AI のほうが約半分と短い。一方、企業の実測（Faros AI）では PR が大きくなり、チャーンが増えている。分母の LOC は AI で一定の傾向を持たない。分母が変わるため、密度の指標は分子の件数と並べて見る必要がある。

### Cited Findings
- Mao ら（2026年3月28日 v1、2026年7月1日 v3、査読状況は未確認）。AI の関与を示すコードコメントから特定した 19,816 ファイル・12,749 コミットを、同じリポジトリ・同じ言語の人のコードと規模をそろえて比べた。PLOC、SLOC、CLOC に有意差なし（BLOC は有意だが効果量は非常に小さい）。重複行は人 27.57% に対し AI 14.29%。AI の関与したコミットは触るファイル数が少なく、1コミットあたりの行チャーンが有意に低い。7日では差が小さいが、30日・90日では AI のコードのほうが修正回数・関与者・累積チャーンが多く、安定までの時間が有意に長い。著者は「統計的に有意でも実質的な差は小さい」と述べる。限界：自己申告の AI ヒントがあるコミットのみ、交絡が残る。 — [arXiv 2603.27130](https://arxiv.org/abs/2603.27130)（本文 HTML [v3](https://arxiv.org/html/2603.27130v3) で数値を確認済み。標本数は本文の記述）
- Improta, Liguori, Cotroneo（2026年9月11日、v2 9月21日、査読中）。787,562 組の関数（人が書いた関数と、その docstring から AI が生成した実装）を Python、Java、C で比較。AI のコードは「構造が圧縮され、様式が定型的」で、サイズと分岐が人のコードの約半分。サイズを制御すると複雑度の指標の識別力は小さい。 — [arXiv 2609.12708](https://arxiv.org/abs/2609.12708)（要旨のみ確認。指摘件数を KLOC で正規化しているかは未確認）
- Huang ら（MSR 2026、2026年1月29日）。AI エージェントが作成した PR は、コードの再利用の機会を逃し、人のコードより冗長。レビュー担当者の感情は AI の PR に対して中立か肯定的で、冗長さを見逃している。数値は要旨にない（未確認）。 — [arXiv 2601.21276](https://arxiv.org/abs/2601.21276)
- Marchezan ら（2026年10月16日）。長く続く Java と Python の OSS 50 件を、LLM 以前、LLM 支援、エージェントの3つの時期で比較。品質（SonarQube）は「概ね安定」、エージェントの時期は code smell 密度が有意に低い。LOC などの成長率は、エージェントの時期は構造の成長が低め。コードが似通う証拠は一貫していない。数値は要旨にない（未確認）。 — [arXiv 2610.24093](https://arxiv.org/abs/2610.24093)
- Faros AI「The Acceleration Whiplash」（2026年第2四半期、公表日の記載なし、ベンダーの自社公表）。22,000 人の開発者・4,000 チームの2年間の実測。AI 利用が高い期間と低い期間の比較で、PR のサイズ +51%、コードのチャーン +861%（図の値。見出しは 10 倍）。 — [Faros AI](https://www.faros.ai/research/ai-acceleration-whiplash)。反対の見方として、別の集計では増加幅が小さい（Cortex の 2026 年ベンチマークでは PR あたりの障害が 23.5% 増。二次情報のため未確認）
- GitClear「The Maintainability Gap」（2026年、公表日の記載なし、ベンダーの自社公表）。2023〜2026 年の 6.23 億件の変更。重複ブロック（5行以上の連続した重複）が 100 万変更行あたり 40.3（2023 年）から 73.0（2026 年累計）へ 81% 増。移動（リファクタリングの指標）は 21%（2022 年）から 3.8%（2026 年累計）。コピー＆ペーストは 9.4%（2022 年）から 15.7%（2026 年上半期）。2週間チャーンは 15% 増。ページには AI 作成の判定方法の記載がなく、AI の影響かどうかは判断できない。 — [GitClear](http://www.gitclear.com/the_ai_code_quality_maintainability_gap)
- 反対の見方：Mao らの重複行は AI のほうが少ない（上記）。GitClear は AI 利用と重複の増加の相関で、因果ではない（検索結果の第三者による批判。一次情報では未確認）。

### Inferences
- 同じ「重複」でも、GitClear（時系列で増加）と Mao ら（同じリポジトリの人のコードより少ない）で向きが逆。比べる相手（過去の自組織か、同時期の人か）で結論が変わる。ゾーン分析のように過去の実績と比べる場合は、前者の見方に近い。
- LOC を分母にした密度は、AI のコードが短ければ密度が上がり、冗長なら密度が下がる。一方向に偏らないので、補正の方向を決められない。

### Gaps
- 同じ機能を AI と人が実装したときの行数を、産業のプロジェクトで比べた研究は見つからなかった（上記は関数単位の生成実験か、OSS の観察）。
- 組み込み（C、C++）に絞った行数の研究は、Tran ら（論点2）以外に見つからなかった。

## 論点2 欠陥密度・障害・欠陥の種類

### Takeaway
結果は割れている。AI のコードのほうが欠陥が多いとする報告（CodeRabbit、Xia & Miller、Faros）と、差が小さい、または少ないとする報告（Mao らの CodeQL 警告は AI のほうが少ない、Marchezan らは品質が安定）の両方がある。Copilot 相当のツールを導入した自動車メーカーの実データ（PACIS 2026）では、欠陥密度は有意に下がらず、欠陥が出たときの重大度は上がった。KLOC あたりのリリース後欠陥を AI と人で直接比べた産業の研究は見つからなかった。

### Cited Findings
- 欠陥密度（産業の実データ）。Zhang ら（PACIS 2026）。大手の中国の自動車メーカーの開発ログで、Copilot 相当のツール導入前後を差の差で比較。欠陥密度は「有意な低下と関連しない」。欠陥が出たときの重大度は高い。Q&A・チャットの利用は欠陥密度と重大度が高く、コード補完の利用は欠陥密度が低いが重大度は高い。標本数と期間は、ページに記載がなく未確認。 — [PACIS 2026](https://aisel.aisnet.org/pacis2026/general_topic/general_topic/2/)
- マージ後の修正（OSS）。Xia & Miller（2026年7月10日）。182 リポジトリで、エージェントのコード行は人のコード行より 49% 高い率で是正保守を受ける（ハザード比 1.49、95% 信頼区間 1.05〜2.12）。180 日までにバグ修正コミットで変更された割合は、エージェント 4.0%、人 2.7%。全体の保守率に有意差なし（ハザード比 1.11、p=0.45）。Semgrep のセキュリティ指摘の率比 1.14、高重大度 1.51。変更行あたりの率で、KLOC あたりの値は出していない。限界：人のコードに AI の支援が混ざっている可能性がある。観察期間は 2025年5月〜2026年5月。本文に 46% と 49% の食い違いがある。 — [arXiv 2607.09902](https://arxiv.org/abs/2607.09902)（本文 HTML で数値を確認済み）
- 静的解析の指摘（OSS）。Mao らの CodeQL 警告は 1 KLOC あたり AI 10.04 件、人 13.56 件で、AI のほうが少ない。高リスク警告は同等（0.514 対 0.52）。バグ件数ではなく CodeQL の警告件数。 — [arXiv 2603.27130](https://arxiv.org/html/2603.27130v3)
- 技術的負債（OSS）。Liu ら（2026年3月30日、v3 10月13日）。AI アシスタント 5 種が作成した検証済み 302.6k コミット、6,299 リポジトリ。484,366 件の指摘のうち 89.3% が code smell。各アシスタントのコミットの 7.5%〜14.8% が指摘を 1 件以上導入し、追跡した指摘の 22.7% が最新の版でも残る。人との比較はない。 — [arXiv 2603.28592](https://arxiv.org/abs/2603.28592)
- マージ後の品質（OSS）。Cynthia ら（MSR 2026、2026年1月27日）。AIDev の Python のバグ修正 PR 1,210 件（エージェント 5 種）を SonarQube で分析。エージェント間の指摘件数の差は、チャーンで正規化するとほぼ消える（大きい PR ほど件数が多いだけ）。code smell が最多で、バグは少ないが重大なものが多い。 — [arXiv 2601.20109](https://arxiv.org/abs/2601.20109)
- 産業の C++。Tran ら（Google の研究者と推定される著者群。論文は企業名を「世界規模の製品を持つ大手企業」としか書いていない。2026年8月6日）。3.52 百万件の変更（2025年4月〜2026年4月）。AI 生成の C++ は、インターフェースと結合の負担、コピーとメモリ割り当て、明示的なループが多い。レビューの労力が増え、計算資源の消費が 5〜8% 増える。分類に基づく指示で静的解析の警告が 11.1% 減る。 — [arXiv 2608.06640](https://arxiv.org/abs/2608.06640)（要旨のみ確認）
- ベンダーの比較（査読なし）。CodeRabbit（2025年12月17日、半年より古い）。470 件の OSS の PR（AI 共著 320、人 150。人の判定は AI の痕跡がないものを人と仮定）。1 PR あたりの指摘は AI 10.83 件、人 6.45 件（約 1.7 倍）。ロジックと正確性は約 75% 多く、高重大度は 1.4〜1.7 倍。AI のほうが少ない区分はなかったと記載。 — [CodeRabbit](https://www.coderabbit.ai/blog/state-of-AI-vs-human-code-generation-report)
- 本番障害（アンケート）。New Relic「2026 State of AI Coding Report」（2026年6月10日、Hanover Research 実施）を @IT が紹介（2026年7月28日）。米国の管理職・上級技術者約 200 人。94% が AI 生成コードを人のコードより高品質と評価し、82% が過去6か月に AI 生成コード関連の障害を経験したと回答。自己申告で販売元の委託調査。 — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2607/28/news058.html)（一次報告の原文は未確認）
- 欠陥の種類。Improta ら（2026年9月）は、人のコードには成熟したコードベースに典型的な指摘、AI のコードには繰り返しの定型的な指摘が多いと述べる。セキュリティは、Python と Java では AI が多く重大、C ではメモリ安全の高重大度が AI のほうが少ない。 — [arXiv 2609.12708](https://arxiv.org/abs/2609.12708)。バグの調査論文は、機能と安定性のバグの報告が最多で、多くがモデルのハルシネーションに起因すると述べる（Gao ら、v2 2026年11月16日。ODC への対応表は要旨ページでは確認できていない） — [arXiv 2512.05239](https://arxiv.org/abs/2512.05239)。背景として、Cotroneo ら（2025年8月、対象期間外）が 50 万件超の Python と Java のコードを ODC で比べ、AI は単純で繰り返しが多く未使用の構文が多い、人は構造が複雑でアルゴリズムの欠陥が多いと報告 — [arXiv 2508.21634](https://arxiv.org/abs/2508.21634)（要旨の要約のみ確認）

### Inferences
- 欠陥の「件数」は、静的解析の警告（Mao）、レビューの指摘（CodeRabbit）、マージ後の修正（Xia & Miller）、障害（Faros、New Relic）と、測り方で結論が逆になる。ゾーン分析のバグ密度は試験で検出した欠陥の件数なので、直接対応する研究は PACIS 2026 のみ。
- 重大度の上昇（PACIS、Xia & Miller の高重大度）は、件数だけの密度で見落とされる可能性がある。

### Gaps
- KLOC あたりのリリース後欠陥を、AI のコードと人のコードで産業のプロジェクトごとに比べた査読済みの研究は、見つからなかった。
- ODC の分類で AI と人の欠陥の種類を比べた 2026 年の産業の研究は見つからなかった（Improta ら 2026 は静的解析の指摘を ODC の考え方で分類したもの）。

## 論点3 テスト密度

### Takeaway
AI が作成したテストは、件数や網羅率が高くても欠陥検出力が低い、という実データがある（TestSuiteBench）。一方、エージェントのテストは境界値の網羅が人の約2倍という結果もあり、質は一様でない。件数や網羅率を十分性の指標にする根拠を弱める研究は複数あるが、「水増し」を直接数えた研究は見つからなかった。

### Cited Findings
- Egashira ら（2026年10月9日）TestSuiteBench。仕様と参照実装を持つ OSS アプリケーション 165 件、1 件あたり平均 74 個の変異体。先端のコーディングエージェントが仕様から作成したテストスイートのミューテーションスコアは 60% 未満。生成したテストの 88% は参照実装で合格するが、参照スイートより小さく、入力の組み合わせが漏れる。著者は「エージェントは検証できないソフトウェアを作れる」と述べる。 — [arXiv 2610.13065](https://arxiv.org/abs/2610.13065)（要旨のみ確認）
- Jhanglani ら（2026年7月13日）。AIDev の 204,673 件のテスト成果物（人 24,941 ファイル、エージェント 179,732 ファイル）。強いアサーションの割合は人 88.1%、エージェント 85.37%。境界値の網羅（境界チェックの種類）は 0.62 対 0.32 でエージェントが約2倍。flaky になりやすさは 0.41 対 0.30。ミューテーションスコアは測っていない。 — [arXiv 2607.12068](https://arxiv.org/abs/2607.12068)
- Zhao ら（2026年7月24日、再現性研究）。LLM が作成したテストスイートで、カバレッジとミューテーションスコアが有効性（実際の欠陥検出）と相関するかを、先行研究 2 件（Inozemtseva ら、Papadakis ら）と比べて再検証。結果は先行研究と「大きく異なる」。バグのないコードでの回帰の場面では指標がモデルの比較に使えるが、バグのあるコードのバグ検出では信頼できない。テストスイートの大きさが主な交絡因子であるという証拠は少ない。 — [arXiv 2607.22880](https://arxiv.org/abs/2607.22880)（要旨のみ確認。相関係数は未確認）
- 背景（半年より古い）：Wang ら MutGen（arXiv 2506.02954、2026年2月 v6）に、カバレッジ 100% でミューテーションスコア 4% のスイートがあったとの記述（検索結果の要約。原文未確認） — [arXiv 2506.02954](https://arxiv.org/abs/2506.02954)
- 件数の水増し：実データで数えた研究は見つからなかった。開発者向けブログの事例（テスト件数だけが増え本番のバグを見逃す）は一次情報ではなく、採用しない。

### Inferences
- 試験密度（試験項目数の規模あたり）の分子が「件数」なら、AI がテストを大量に作ると基準値の上限を超えやすい。一方、検出力は別に測らないと十分性を判断できない（Zhao らの結果は、網羅率や変異スコアも条件次第であることを示す）。これは推測。

### Gaps
- 人が設計した試験項目（ゾーン分析の試験項目数）と、AI が作成したテストコードの件数は別の物。研究は後者のみ。
- ESEM 2026 の Kiele らの論文（LIPIcs ESEM.2026.49）は PDF が読めず未確認。

## 論点4 レビュー（指摘件数、採用率、誤検出、労力）

### Takeaway
AI レビューの指摘の採用率は、Atlassian の1年の実測で 38.70%（人のコメントは 44.45%）。AI 生成コードに対する人のレビューは、1件あたりの時間が増え、インラインのコメントが減る（Yu ら 2026）。指摘件数はレビューの量と質を表さなくなっている。

### Cited Findings
- Atlassian（ICSE 2026 SEIP、2026年1月3日）。LLM のレビュー担当（RovoDev Code Reviewer）が 1 年間に 54,000 件超のコメントを生成。コメントが後続のコミットでのコード変更につながった率（コード解決率）は 38.70%、人のコメントは 44.45%（相対で約 12.9% 低い）。PR の所要時間の中央値 −30.8%、人のコメント −35.6%。フィルタ後も、人のコメントと一致しないコメントが約 40%。限界：Claude Sonnet 3.5 と Atlassian の社内に限る、LLM 評価者の検証は 47 件。リポジトリ数は本文で 1,900 超と 2,000 超の記述が混在。 — [arXiv 2601.01129](https://arxiv.org/html/2601.01129v2)（本文で数値を確認済み）。別の産業の研究（Beko、arXiv 2412.18531、2024年）は、自動コメントの 73.8% が解決され、PR の完了までの時間が長くなったと報告（検索結果の要約、定義が異なり比較不可、対象期間外）
- Yu ら（KDD 2026 ワークショップ、2026年6月21日）。AIDev の 400 人の繰り返しレビュー担当者、11,429 件のレビュー、7か月。1人のレビュー担当者の初期と後期で、承認率が 30.1% から 36.8% に上昇。レビューの所要時間は約 3.5 倍に増え、インラインのコメント量は 22% 減。PR の大きさ（中央値）は変わらない。人の PR の承認率は同じ期間に下がり、AI のエージェントに固有の現象と著者は述べる。 — [arXiv 2606.22721](https://arxiv.org/abs/2606.22721)
- Duma ら（EASE 2026、2026年5月4日）。AIDev で、AI が作成した PR の大半はレビューを受けない。レビューされる場合も AI エージェントが中心。人の PR は人のみのレビューが多い。数値は要旨にない（未確認）。 — [arXiv 2605.02273](https://arxiv.org/abs/2605.02273)
- Meta の RADAR（2026年5月28日、v2 6月12日）。53.5 万件超の差分。低リスクの差分を自動レビューし、レビューの待ち時間の中央値が 35% 減。取り消し率は非 RADAR の約 3 分の 1、本番障害の率は約 50 分の 1。ただしこれは低リスクの差分を選んだ上での比較で、マージ判定の話。論点の対象外に近いので参考扱い。 — [arXiv 2605.30208](https://arxiv.org/abs/2605.30208)
- Faros AI：PR のレビュー時間の中央値が 5 倍（+441%）。ベンダー公表、レビュー時間の絶対値は未記載。 — [Faros AI](https://www.faros.ai/research/ai-acceleration-whiplash)
- 日本のアンケート：キッカケクリエイションが 2026年4月に、レビュー担当のエンジニア 322 人を調査し、AI 生成コードのレビューで負担が増えたと感じる人が約9割（@IT の記事 2026年6月16日による。一次の調査は未確認） — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2606/16/news041.html)（記事本文は開いていない。検索結果の要約のみ。未確認）
- 1 時間あたりの指摘件数（defects found per hour）や、レビュー工数あたりの指摘密度を、AI 生成コードと人のコードで比べた研究は見つからなかった。

### Inferences
- レビュー工数密度（規模あたりレビュー工数）の分母は、AI が作成した大量の変更ではレビューされない部分が増える（Duma ら）ため、基準値との比較が成り立ちにくい。推測。
- AI レビューの指摘は、レビュー工数と指摘件数の関係（レビュー指摘密度の前提）と別の性質を持つ（採用率が人より低く、約 40% が人のコメントと一致しない）。推測。

### Gaps
- 日本語の学術論文（情報処理学会、SQiP）で、AI 生成コードのレビュー指摘密度を実データで調べたものは、検索で見つからなかった。

## 論点5 品質予測モデル（欠陥予測、基準値、信頼度成長曲線）

### Takeaway
過去の実績から決めた基準値や、欠陥予測モデル、信頼度成長曲線を AI 生成コードにそのまま使えるかを、直接調べた研究は見つからなかった。関連する研究は、欠陥の分布が AI と人で違うことと、AI 時代の指標の再定義を実務者が論じたものにとどまる。

### Cited Findings
- 直接の研究は見つからなかった。検索結果の範囲では、「人のコードで学習した欠陥予測モデルを AI 生成コードに適用した」研究と、「AI 生成コードに信頼度成長曲線を当てはめた」研究はなかった（検索 3 回、一覧参照）。
- Huynh（2026年11月29日、STVR 投稿中）は SRGM の妥当性の監査法を提案するが、AI 生成コードは扱わない。合成データ中心で、AI とは無関係。 — [arXiv 2611.39425](https://arxiv.org/abs/2611.39425)
- 近い論点：AI と人で欠陥の分布が違う（論点2。Improta ら、Mao らは言語ごとの差も報告）。これは分布が変わりうることを示す間接的な事実で、予測モデルの当てはまりを調べた結果ではない。
- 指標の再定義を論じた実務者の資料（一次の学術研究ではない）。CodeRabbit のガイドは、欠陥密度を変更行あたりで報告し、人・AI 支援・エージェントの区分で比べるよう勧める。agentpatterns.ai は、AI の導入後に密度が下がって見えるのは分母が増えただけの場合があり、分子と分母の生の値を並べて報告するよう勧め、151 の Java リポジトリで code smell の件数は横ばいのまま LOC が約 12.8% 増えた研究を挙げる（元の論文は未確認）。DORA（2026年1月5日更新）は変更失敗率などの不安定性の指標を挙げる。 — [CodeRabbit ガイド](https://www.coderabbit.ai/guides/code-quality-metrics-agentic-development)、[agentpatterns.ai](https://agentpatterns.ai/patterns/anti-patterns/density-normalized-quality-metric/)（いずれもベンダーまたは個人の解説で、検索結果の要約のみ。未確認）
- 国内：NTT データの記事が、生成 AI の成果物にバグ検出密度などの従来の指標がそのまま使えるかを問いとして挙げている（検索結果の要約のみ。記事の原文は未確認） — [NTT データ](https://www.nttdata.com/jp/ja/trends/data-insight/2025/1016)。IPA の SQuBOK は AI の品質を扱うが、対象は AI システム（訓練データ、モデル）で、AI が生成した成果物の指標ではない（検索結果の要約のみ）。Gartner（2026年7月）は、既存の指標に AI の有効性などを足すよう述べる（有料のため要旨のみ）。

### Inferences
- 「過去の実績から決めた基準値を AI 生成物に使う妥当性」を直接調べた研究が見つからないこと自体が、依頼者の議論の前提になる。推測：論点1〜4の結果から、分子（件数）、分母（規模）、レビュー量の3つとも AI で変わりうるので、過去の基準値との比較の妥当性は、実績を AI の利用状況ごとに取り直さないと確かめられない。

### Gaps
- 欠陥予測モデルの concept drift を AI 生成コードで調べた研究（見つからなかった）。
- 信頼度成長曲線を AI 生成コードの試験で当てはめた研究（見つからなかった）。
- AI 時代のメトリクスを再定義した査読付きの論文、サーベイ（見つからなかった。2026年の arXiv の調査論文 2512.05239 は欠陥の分類で、メトリクスの再定義ではない）。

## 結果が割れている論点
- 欠陥：AI が多い（CodeRabbit 1.7 倍、Xia & Miller の是正保守 +49%、Faros の PR あたりの障害 +242.7%）対 少ない・同程度（Mao らの CodeQL 警告 10.04 対 13.56 件/KLOC、Marchezan らの code smell 密度、PACIS で密度に有意差なし）。測り方（警告、指摘、修正、障害）と比較の相手が違うので、同じ尺度では比べられない。
- 規模：同程度（Mao）、約半分（Improta）、PR が +51%（Faros）。
- 重複：増加（GitClear）対 AI のほうが少ない（Mao の重複行 14.29% 対 27.57%）。

## 実行した検索の一覧（35 回）
英語：AI-generated code defect density empirical study 2026／defects per KLOC AI-generated code vs human industrial study／post-release defects AI-assisted development empirical 2026／AI generated code lines of code bloat verbosity empirical／code clones duplication AI coding assistants 2026 study／code churn AI assisted development GitClear 2026／LLM generated tests mutation score fault detection 2026 empirical／AI generated unit tests coverage high but weak assertions study／LLM generated tests redundancy test count inflation／AI code review comments false positive acceptance rate industrial 2026／review effort AI-generated code human review time empirical／defect prediction models AI-generated code concept drift／software reliability growth model AI-generated code／software quality metrics AI era rethinking defect density lines of code position paper 2026／software measurement generative AI validity threats size metrics／orthogonal defect classification AI-generated code defects types／bug taxonomy LLM generated code 2026／agentic coding pull requests defects empirical 2026／quality metrics for AI-native software engineering survey 2026／AI-generated code defect prediction cross-project distribution shift trained on human code／lines of code meaningless denominator AI coding agents defect density normalization／AI code review agent industrial deployment precision resolved comments rate study arXiv 2026／AI-assisted development defect escape rate bug reports per release controlled industrial case study 2026／CodeRabbit State of AI vs Human Code Generation report／Faros AI Productivity Paradox report 2026。
日本語：生成AI 生成コード 欠陥密度 実証／生成AI コード 行数 冗長 実証研究／生成AI テストコード ミューテーションスコア／生成AI 開発 メトリクス 再定義 論文／LLM 生成コード バグ 分類 ODC／SQiP 生成AI ソフトウェア品質 メトリクス 欠陥密度 レビュー密度 AI／情報処理学会 生成AI コードレビュー 指摘 実証 2026。
上限に達して実行できなかった検索：AI-generated code defect density baseline thresholds historical data validity（基準値の妥当性の直接調査の確認）、agent-generated tests mutation score AIDev。

## 開けなかった、または確認が不十分だった URL
- Springer EMSE s10664-026-10889-1（認証の転送で本文を読めず）。
- LIPIcs ESEM.2026.49 の PDF（本文が読み取れず）。
- arXiv 2608.06640、2609.12708、2610.13065、2607.12068、2607.22880、2606.22721、2605.02273、2601.21276、2610.24093、2603.28592 は要旨ページのみ（本文の数値は一部のみ）。
- PACIS 2026 の標本数、期間は記載なし。
- @IT 2026年6月16日の記事（キッカケクリエイションの調査）、NTT データの記事、agentpatterns.ai、CodeRabbit ガイド、Cortex ベンチマークの本文は未確認。
- 国内の学会論文（情報処理学会、SQiP の論文）は、検索では該当が見つからなかった。

## 論点ごとの最も強い根拠（要約）
| 論点 | 著者・組織 | 数値 | URL |
| --- | --- | --- | --- |
| 1 規模 | Mao ら（2026-03、v3 2026-07） | 19,816 ファイル・12,749 コミット。LOC に有意差なし。重複行 AI 14.29% 対 人 27.57% | https://arxiv.org/abs/2603.27130 |
| 1 規模（短い側） | Improta ら（2026-09） | 787,562 組の関数。AI のサイズと分岐は人の約半分 | https://arxiv.org/abs/2609.12708 |
| 2 欠陥密度（産業の実データ） | Zhang ら（PACIS 2026、自動車メーカーの社内ログ） | 欠陥密度は有意に下がらず、欠陥が出たときの重大度は上がる | https://aisel.aisnet.org/pacis2026/general_topic/general_topic/2/ |
| 2 欠陥（マージ後） | Xia & Miller（2026-07） | 182 リポジトリ。是正保守 +49%（HR 1.49）。全体の保守率は有意差なし | https://arxiv.org/abs/2607.09902 |
| 2 欠陥（反対側） | Mao ら | CodeQL 警告 AI 10.04 対 人 13.56 件/KLOC | https://arxiv.org/html/2603.27130v3 |
| 3 テスト | Egashira ら（2026-10） | 165 アプリケーション。エージェントのテストのミューテーションスコアは 60% 未満 | https://arxiv.org/abs/2610.13065 |
| 3 テスト（指標の妥当性） | Zhao ら（2026-07） | カバレッジ・変異スコアと有効性の相関は先行研究と大きく異なる | https://arxiv.org/abs/2607.22880 |
| 4 レビュー（AI の指摘） | Atlassian（ICSE 2026 SEIP） | 54,000 件超。解決率 AI 38.70% 対 人 44.45% | https://arxiv.org/html/2601.01129v2 |
| 4 レビュー（人の労力） | Yu ら（2026-06） | 11,429 件。所要時間 約 3.5 倍、インラインのコメント −22% | https://arxiv.org/abs/2606.22721 |
| 5 品質予測 | 該当研究なし | 基準値、欠陥予測、信頼度成長曲線を AI 生成コードで検証した研究は見つからなかった | （なし） |
