# Meta と Google の AI 駆動開発での品質判定・品質指標の変化（原文での深掘り）

調査日: 2026年12月13日。前回ノート `04_bigtech_cases.md` の【検索要約のみ】を原文で確かめ、2026年の新しい一次情報を探した。
凡例: 【原文確認】= ページまたは PDF の本文を取得して確認。【検索要約のみ】= 検索結果の要約でしか見ていない。引用は原語のまま。
全体の所見（先に）:
- Meta は、2026年6月に公開された論文（RADAR）で、AI によるコード増加でレビューが詰まったため、「変更ごとのリスクスコア（DRS）」でレビューを人からほぼ自動に振り分けた、と書いている。「規模あたりの密度」ではなく「変更ごとのリスクの百分位」で判定する、最も具体的な事例。2025年8月の DRS の記事の後に、論文が2本（FSE 2026、ASE の PACMSE）出ている。
- Meta は、レビューの効果を「時間（close までの時間、レビュー所要時間）」「承認率」「リバート」「障害（PI、SEV）」で測っている。レビュー密度・指摘率・試験密度・誤り検出率は使っていない。
- Google には、AI 生成の割合（75%）の発表と、「レビューがボトルネックになった」という Google Cloud の記事はあるが、ゾーン分析に相当する品質判定の変更を数値で述べた一次情報は見つからなかった。
- DORA は、指標を4つから5つに増やした（2025年に変更、2026年1月5日更新のページで確認）。AI の導入でスループットは上がるが、不安定さも増える、が一貫した主張。
- ゾーン分析、レビュー密度、試験密度の破綻を名指しで述べた一次情報は、Meta、Google、DORA のいずれにもない（探した範囲を最後に記す）。

## Meta の Diff Risk Score（DRS）と、2025年8月以降の続報

### Takeaway
DRS の記事（2025年8月6日）には精度の数値がないが、論文（FSE 2026 の journal-first、元は ACM TOSEM、2025年8月14日公開）に、ゲートの割合、出荷数の増加、障害の減少の数値がある。さらに2026年6月の RADAR の論文が、DRS を「レビューを人に回すかどうかの判定」に使う流れを示している。

### Cited Findings
- 【原文確認】DRS は「predicts the likelihood of a code change causing a production incident, also known as a SEV」、「Built on a fine-tuned Llama LLM」。入力は「evaluates code changes and metadata to produce a risk score and highlight potentially risky code snippets」。公表日は「POSTED ON AUGUST 6, 2025」（組織としての Meta の発表）。しきい値、誰が判断するか、精度（適合率・再現率）は記事に書かれていない。AI が書いたコードの話ではなく、記事に「AI generated code」への直接の言及はない（「we want to use AI agents to proactively generate risk-mitigating changes」が最も近い）。 — [Meta Engineering, The state of the research](https://engineering.fb.com/2025/08/06/developer-tools/diff-risk-score-drs-ai-risk-aware-software-development-meta/)
- 【原文確認】コードフリーズ: 「DRS has helped us eliminate major code freezes」。2024年のパートナーイベントで「we landed 10,000+ code changes (that previously could not have landed during a freeze)」。 — 同上
- 【原文確認】論文（Mockus ら22人、全員 Meta。ACM TOSEM とみられる DOI 10.1145/3722216、Received 23 April 2024、Accepted 17 December 2024、Published 14 August 2025。FSE 2026 の journal-first で2026年7月9日にモントリオールで発表）。 — [論文 PDF](https://mockus.us/papers/UnfreezeMeta.pdf)、[FSE 2026 の発表ページ](https://conf.researchr.org/details/fse-2026/fse-2026-journal-first/7/Leveraging-Risk-Models-to-Improve-Productivity-for-Effective-Code-Un-Freeze-at-Scale)
    - 評価の軸: 「the performance of the various approaches to code un-freeze is evaluated based on the fraction of flagged/gated changes to measure overhead and the fraction of all outage-causing changes contained within the set of flagged set of changes to measure the ability of the code un-freeze to delay (or prevent) outages」（ゲートした変更の割合と、障害を起こす変更のうちゲートに含まれた割合）。
    - 判定の仕組み: 「the code-freeze process can be easily controlled by deciding what fraction of diffs should be gated. The role of the prediction models is then simply to maximize recall (fraction of SEV-causing diffs) given that specified level of gating.」（ゲートする割合を先に決め、その枠内で再現率を最大にする。しきい値ではなく割合で運用）。
    - 「We found that taking into account the risk posed by modifying individual files and the properties of the change we could un-freeze 2 and 2.5 times more changes correspondingly.」（ファイル単位より変更単位のモデルで、より多くの変更を凍結解除できた）。
    - 2023年冬のフリーズ（DiffModel を初めて本番で使用）: 「only 16% of diffs were gated, 5.7% were allowed to land after the developer provided landing rationale」「a 42% increase in the number of landed diffs」「a 52% decrease in the number of SEVs compared to last year」「reduced the operating cost related to dealing with SEVs by 47%」。前年の冬との比較で、対照実験ではない。
    - 2023年7月（FileModel）: 「26% of diffs were gated, 8.8% of all diffs (or 33% of gated diffs) were allowed to land after the developer provided landing rationale」、「no major SEVs were introduced」。
    - ゲートされた変更は、開発者が理由（landing rationale）を書けば出荷できる。判断するのは開発者（理由を書く）で、モデルは絞り込みだけ。
- 【原文確認】RADAR 論文（Meta、2026年）。題名 "Automating Low-Risk Code Review at Meta: RADAR, Risk Calibration, and Review Efficiency"。著者 Chris Adams ら30人超（最後に Audris Mockus、Peter Rigby、Nachiappan Nagappan）。arXiv:2605.30208 v2（2026年6月12日）。PACMSE Vol.1（ASE）。 — [arXiv HTML](https://arxiv.org/html/2605.30208)
    - 背景（要旨）: 「AI-assisted coding tools have altered software production.」「Risk-aware layered automation can materially reduce review bottlenecks created by AI-driven code growth」。
    - 数値（Meta の論文）: 「lines of code per human-landed diff rose 105.9% year over year」、「per-developer diff volume rose 51%」、増加の80%超がエージェント AI（検索結果の要約での引用。本文の該当文は未確認）。
    - 流れ（2.7〜2.9 節）: diff を人か bot かで分類し、bot はさらに決定的なコード変換、AI 生成のコード変換、RACER の手順書に分ける → 適格性の関門（作成者の役割、対象外の範囲、CI の状態、禁止リスト。手順書は60日の問題なしの履歴、1日の上限）→ 静的な規則（オープンソースのコード、SOX の対象コード、追加のレビューが必須のものは対象外）→ DRS のしきい値 → LLM レビュー（ACR）→ 決定的な検証 → 着地。
    - しきい値: 「allowlisted RACER runbooks use a P50 threshold」、許可リストにない bot は P20、人が書いた diff の既定は P5（DRS は百分位）。LLM レビューは確信度 8/10 以上で、リスクの兆候が1つでもあれば不適格。
    - 誰が判断するか: bot の diff は「Approved bot diffs land after a configurable delay, during which a human reviewer can still reject the diff.」。人の diff は「Diffs that pass receive RADAR Approval, meaning no human review is required—not even deferred.」（作成者は人のレビューを待つことも選べる）。
    - 結果: RADAR レビュー 535,290 件、着地 331,720 件、ピーク約 25,000 件/日。承認率は DRS を p25 から p50 に緩めて 60.31%（Table 5）。リバート率は非 RADAR の約 1/3、PI（本番の障害）は約 1/50（数式の表記が崩れて取得したため、PDF で要確認。検索要約も同じ値）。PI は全件を手作業で確認し、人のレビューアーが検出できたものはなかったと脚注にある。レビュー時間は、close までの時間の中央値が「over 330%」短縮、レビュー所要時間の中央値が35%短縮（基準が定義されておらず、100%超の短縮は不自然なので、引用するなら原文の定義を要確認）。観察的な差分の差分の設計で、因果の推定ではない。
    - 測っている指標（Table 3）: close までの時間（中央値）、レビュー所要時間（中央値）、承認率、検証の通過率、リバート、PI、スループット、組織の網羅率。「review density」の語は論文にない。
    - 導入部に「the percentage of diffs reviewed within 24 hours is dropping」（人のレビューが追いつかなくなっている）。
    - 論文は、LOC や diff 数を悪い指標だと批判する文は書いていない（増加の指標として使っているだけ）。
- 【検索要約のみ・二次情報】InfoQ（2026年11月）は、オープンソースの PyTorch GreenLight が RADAR 型の方式を採用したと報じる。 — [InfoQ](https://infoq.com/news/2026/11/uber-agent-spend-steady)（原文未確認）

### Inferences
- 読む人（ゾーン分析を使ってきた開発者）にとっての変化: 「規模あたりのレビュー密度が基準値に達したかで、工程を移行する」から、「変更ごとの予測リスク（百分位）で、人のレビューを要する変更を選ぶ」への変化。測る単位が、規模あたりから変更ごとに変わった。
- 図にできる流れ: diff → 分類（人／bot）→ 適格性 → 規則 → DRS（P5／P20／P50）→ LLM レビュー（8/10 以上）→ 決定的検証 → 着地（人は後からでも却下可能）。通らなければ人のレビューに回る。1枚の図にできる。
- RADAR は「AI 駆動のコード増加で、レビューが追いつかない」ことが動機と論文自身が書く。依頼者の主張（規模あたりのレビュー量の指標が、AI 駆動開発で成り立たなくなる）の間接的な裏付けになる。ただし、「密度の基準値が破綻した」とは書いていない。レビュー量の基準を満たすのではなく、「レビューしなくてよい変更」を見分ける方向にシフトしている。
- Meta の指標は、人間の変更も対象にしている（人の diff の既定は P5）。AI が書いたコードだけの話ではない。

### Gaps
- DRS 自体の精度（適合率、再現率の数値）。FSE 論文は再現率を最大化するとしているが、再現率の値は今回抜き出していない。
- RADAR 論文のリバート率・PI 率の正確な値（数式崩れ）、「330%」の定義。
- Meta の公式ブログ（engineering.fb.com）での RADAR の発表は見つからなかった。
- 2026年9〜12月の DRS 関連の新しい一次情報は、見つからなかった（RADAR は2026年6月、JiT テストは10月）。

## Meta の2026年の発表：AI が書くコードの割合、AI によるテスト生成

### Takeaway
2026年10月29日の Meta の記事は、LLM が変更ごとにテストを生成して不具合を見つける Just-in-Time テスト（JiTTests）を説明し、評価に「人が実際に対応した割合」「重大な障害の減少」を使っている。AI が書くコードの割合は、Meta の一次情報では見つからなかった。

### Cited Findings
- 【原文確認】Meta Engineering, "Catching bugs before they land: JiTTesting's human-on-the-loop approach at full scale"、2026年10月29日。 — [Meta Engineering](https://engineering.fb.com/2026/10/29/security/catching-bugs-before-they-land-jittestings-human-on-the-loop-approach-at-full-scale/)
    - 「a novel testing approach where we leverage LLMs to catch bugs on the fly」。変更ごとにテストを自動生成し、その変更にバグがあれば失敗するように作る。「traditional testing can't keep pace」。
    - 流れ: 前日に提出された diff のうち、DRS に似た仕組みで「risky」と判定したものを夜間に対象にする → 2つの方式でテストを生成（dodgy diff: diff を変異体とみなして親との挙動の違いを見分けるテスト。intent-aware: LLM が変更の意図とリスクを推測し、バグを表す変異体を作って、それぞれを検出するテストを生成）→ 複数の LLM による判定（LLM-as-Judge）で偽陽性かを分類 → 規則ベースの判定（RubFake）→ 人（エンジニア）への連絡を判断（human-on-the-loop）。
    - 「strong catches」（真陽性）と「weak catches」（偽陽性の可能性）を区別。
    - 数値（Meta の発表）: 589人のエンジニアが対応（連絡の64%）、エンジニアが報告した真陽性率は60%、2026年上半期に74件の重大なプライバシー SEV を diff の段階で検出、プライバシー SEV の発生は20%減。
    - human-on-the-loop: 人が毎回確認する human-in-the-loop に対し、人は基準を決め、結果を集計で確認する。
    - AI が書くコードの割合は書かれていない。カバレッジの話もない。
- 【検索要約のみ】ACH（FSE 2025 Industry、arXiv 2501.12862）の数値は、前回ノートのまま（今回原文は未確認）。2026年の ACH／TestGen-LLM の新しい数値は見つからなかった。

### Inferences
- 「試験密度（規模あたりのテスト数）」ではなく、「変更ごとにバグを見つけるテストを生成し、人が実際に対応した割合（真陽性率）と、重大な障害の減少」で測る。試験誤り検出率（試験が誤りを見つけた割合）に最も近い指標は、真陽性率 60% だが、定義は異なる（見つけた指摘のうち、エンジニアが実際の問題と認めた割合）。
- JiT テストは、リスクの高い変更を選ぶ点で DRS と共通する。「変更ごとのリスクで、検証の資源を配分する」という考え方が、レビューとテストの両方にある。

### Gaps
- Meta が書くコード全体のうち AI 生成の割合: 一次情報なし。
- JiT テストの具体的な再現率（見逃し率）。

## Google：AI 生成の割合の発表と、レビューのボトルネック

### Takeaway
Pichai の発言は blog.google の原文で確認できた（2026年4月22日）。Google 社内の品質判定の仕組みを数値で述べた一次情報は見つからず、Google Cloud の CTO オフィスの記事が、レビューが新しいボトルネックになったと述べている。

### Cited Findings
- 【原文確認】Sundar Pichai（Google と Alphabet の CEO）、"Sundar Pichai shares news from Google Cloud Next 2026"、2026年4月22日。「Today, 75% of all new code at Google is now AI-generated and approved by engineers, up from 50% last fall.」「a particularly complex code migration done by agents and engineers working together was completed six times faster」（1年前にエンジニアだけで行った場合との比較。「up from 50% last fall」「six times faster than was possible a year ago」は検索要約の表現で、ページから取得した文には「completed six times faster」まで）。 — [blog.google](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/)
- 【検索要約のみ・二次情報】過去の値は、2024年10月に「more than a quarter of all new code」、2025年秋に50%（the-decoder など）。決算説明会の書き起こしは今回確認できていない。 — [TechSpot](https://www.techspot.com/news/112152-google-ai-now-generates-75-new-code-up.html)
- 【原文確認】Google Cloud の Lee Boonstra（Office of the CTO のソフトウェアエンジニア、個人の記事）、"When AI writes the code, who reviews it?"、2026年4月28日。 — [Google Cloud Blog](https://cloud.google.com/transform/when-ai-writes-the-code-who-reviews-it-cto-google-cloud)
    - 「the bottleneck for shipping software shifted from writing code to reviewing and integrating it.」「AI eliminated the code production bottleneck, and the constraint moved downstream to the humans who have to review, test, and integrate all that output.」「When development accelerates, the bug-to-code ratio remains constant.」
    - 対策: 「Every PR now includes an AI-generated snapshot of what changes, potential breakage points, and a risk assessment. This helps human reviewers focus on what truly matters」（AI がプルリクエストごとに変更の要約、壊れやすい箇所、リスク評価を付ける。リスク評価の方法は書かれていない）。「Conditional Looks Good To Me (LGTM)」（テストの通過を条件にした承認）、「syntax linters, rules, skills, and mandatory AI-generated test coverage」。
    - 数値の指標はなく、事例（逸話）で書かれている。コード量や AI 生成の割合を指標にすることへの言及もない。この記事が Google 社内の運用か、Google Cloud の顧客への助言かは、原文からは明確でない（要確認）。
- 【検索要約のみ・二次情報】404 Media は、Google の社員が社内で「AI が作った変更はレビューしにくい」という趣旨のミームを共有していると報じ、Google の広報が応答した。 — [404 Media](https://www.404media.co/google-employees-internally-share-memes-about-how-its-ai-sucks/)（取得していない。使うなら要確認）

### Inferences
- Google が公表している数値の指標は「AI 生成の割合」と「移行の速さ」で、品質ではなく採用と速度の指標。割合の問題（割合は品質を示さない）に Pichai の記事は触れていない。
- 「何を測る代わりに何を測るか」としては、Google は「AI 生成の割合」を測る一方、品質は「承認する人（エンジニア）」「テストを通すこと（Conditional LGTM）」に置いている。ゾーン分析の代替になる指標の記述は見つからなかった。

### Gaps
- 決算説明会（abc.xyz）の書き起こし、2024年10月の「more than a quarter」の原文。
- Google 社内のコードレビューの品質判定を述べた論文（research.google）は、探した範囲では見つからなかった。

## DORA：指標の変更と AI の影響

### Takeaway
DORA は、ソフトウェア配信の指標を4つから5つにした（変更失敗率に加え、デプロイの手戻り率を追加）。2025年の報告は、AI の導入でスループットは上がるが、不安定さも増えると述べる。2026年（v.2026.1）の ROI の報告は、AI が書くコードの量が増えて、レビューと承認が詰まるとしている。

### Cited Findings
- 【原文確認】5つの指標。「Last updated: January 5, 2026」のページ。スループット: Change lead time、Deployment frequency、Failed deployment recovery time。不安定さ（Instability）: Change fail rate、Deployment rework rate。定義: 「The ratio of deployments that are unplanned but happen as a result of an incident in production.」（本番の障害が原因の、計画外のデプロイの割合）。 — [DORA, DORA's software delivery metrics](https://dora.dev/guides/dora-metrics/)
- 【原文確認】変更の公表: 「We have also officially evolved the four software delivery performance metrics into five metrics.」（2026年1月7日付けの投稿、変更は2025年）。 — [DORA, DORA 2025: Year in review](https://dora.dev/insights/dora-2025-year-in-review/)
- 【原文確認】State of AI-assisted Software Development（2025年9月公開、v.2025.2）。調査は2025年6月13日〜7月21日、約5,000人（4,867人）。「AI adoption now improves software delivery throughput, a key shift from last year. However, it still increases delivery instability. This suggests that while teams are adapting for speed, their underlying systems have not yet evolved to safely manage AI-accelerated development.」「90%」が AI を使い、「30%」がほとんど信頼しない、と報告。報告書自体も不安定さの要素に「Rework rate」を載せている（定義は上と同じ）。 — [2025 DORA 報告 PDF](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf)
- 【原文確認】AI Capabilities Model の7つの能力（報告書 p.50）: Clear and communicated AI stance、Healthy data ecosystems、AI-accessible internal data、Strong version control practices、Working in small batches、User-centric focus、Quality internal platforms。 — 同上（モデル単体のページ [dora.dev/ai/capabilities-model](https://dora.dev/ai/capabilities-model) は2025年11月25日更新で、能力名は載っていない）
- 【原文確認】The ROI of AI-assisted Software Development（v.2026.1。引用は2026年2月に取得とあり、DORA ページは2026年4月22日更新。InfoQ は2026年5月に報道）。 — [PDF](https://services.google.com/fh/files/misc/dora-roi-of-ai-assisted-software-development-2026.pdf)、[dora.dev](https://dora.dev/ai/roi/report)
    - 「The verification tax: Developers invest time reviewing generated code due to concerns about the trustworthiness of output and hallucinations. Furthermore, the tools increase the sheer volume of code produced, which expands the overall review burden required to meet internal security and architectural standards.」
    - 「Pipeline adaptation: As individual developers generate code faster, downstream processes like testing and change approval must scale to handle the increased volume」
    - 「AI-assisted coding can increase the volume and velocity of code generation, overwhelming existing deployment pipelines and manual review gates.」「To flatten this curve ... organizations must invest in their underlying engineering platforms, emphasizing strong version control practices and small batch sizes to catch errors before they reach the user.」
    - 2025年の報告で「Increased AI adoption was associated with an increase in code quality」とも記す（コード品質は自己申告）。
- 【原文確認】DORA, "Balancing AI tensions: Moving from AI adoption to effective SDLC use"、2026年3月10日。 — [DORA](https://dora.dev/insights/balancing-ai-tensions/)
    - 取得結果の要約: 「lines of code accepted may still be a worthwhile indicator of tool adoption and effectiveness」としつつ、AI はコード量を膨らませるので、出力ベースの狭い指標を生産性の指標として頼るのをやめるよう述べる（原文の正確な語は未取得。引用する前に原文で確認）。
    - 「Measure impact rather than output」。下流の指標として、コードレビューの所要時間、failed deployment recovery time、deployment rework rate、本番の障害を挙げ、Google の SEQ（speed, ease, quality）、SPACE などの枠組みに言及。
- 【検索要約のみ】Kodus（第三者の解説）の「DORA 2026: The ROI of AI in Software Development Runs Through Code Review」は、レビューの時間、PR の大きさ、レビュー後の手戻り率が見る信号と書く。DORA 自身の記述ではない。 — [Kodus](https://kodus.io/en/dora-accelerate-state-of-devops/)

### Inferences
- 読む人にとっての意味: DORA の指標は、レビューや試験の「工程内の密度」ではなく、結果（リードタイム、変更失敗率、手戻り率、復旧時間）を測る。工程移行の判定にゾーン分析を使う組み込み開発とは、測る場所が違う（DORA は出荷後の結果、ゾーン分析は工程の途中）。
- 指標が4つから5つになったのは、AI で変更量が増えた事情が理由とは DORA は書いていない（2025年の変更の理由は今回確認できていない）。AI と結び付けて書かない。
- 2026年の報告で、「review burden」「manual review gates が圧倒される」とあるのは、規模あたりのレビュー量を基準にする方式が、量の増加に耐えにくいという主張の裏付けになる。ただし DORA は密度の基準値には触れていない。

### Gaps
- 2026年9〜12月の DORA の新しい発表（2026年版の State of AI-assisted Software Development）: 探した範囲では見つからなかった。
- 指標が5つになった理由の原文。
- Balancing AI tensions の「lines of code」の正確な原文。

## 各社が、コード量や AI 生成の割合を指標にすることの問題に触れているか

### Takeaway
DORA（2026年3月）だけが、出力ベースの指標への依存をやめるよう述べていた。Meta と Google は、コード量の増加を事実として書くが、指標の問題は述べていない。

### Cited Findings
- 【原文確認（要約）】DORA: 「Measure impact rather than output」の趣旨。 — [DORA](https://dora.dev/insights/balancing-ai-tensions/)
- 【原文確認】Meta の RADAR 論文は、1 diff あたりの LOC の増加（105.9%）を、レビューのボトルネックの原因として書いているが、LOC を指標とする問題には触れていない。 — [arXiv](https://arxiv.org/html/2605.30208)
- 【原文確認】Google（Pichai）の75%の記事に、割合の限界の記述はない。 — [blog.google](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/cloud-next-2026-sundar-pichai/)

### Inferences
- 同時に、DORA が「lines of code accepted は採用の指標としては有用」とも書くので、「コード量の指標が無意味」とは言い切れない。

### Gaps
- Meta、Google が、AI 生成の割合を品質や生産性の指標にする問題に触れた一次情報は、探した範囲では見つからなかった。

## 依頼者の主張の裏付けと反証

### Takeaway
「規模あたりのレビュー・試験の指標とゾーン分析が破綻している」を直接述べた一次情報はない。「AI でコードの量が増え、人のレビューが追いつかない。変更ごとのリスクや結果の指標に判定を移している」は、Meta（RADAR、DRS）、DORA（ROI の報告）、Google Cloud（CTO オフィスの記事）で裏付けられる。

### Cited Findings
- 裏付け（量の増加でレビューが詰まる）: Meta は「review bottlenecks created by AI-driven code growth」、DORA は「overwhelming existing deployment pipelines and manual review gates」、Google Cloud は「the constraint moved downstream to the humans who have to review」。出典は各節のとおり。
- 裏付け（判定の単位が変わった）: Meta は、変更ごとのリスクの百分位（DRS）で、人のレビューが要る変更を選ぶ。2023年冬に、42% 多く出荷し、SEV は52%減（前年比、Meta の論文）。
- 裏付け（AI で品質が下がる側）: DORA は、AI の導入で不安定さが増える（調査は自己申告のアンケート）。
- 反証・限定: Meta の RADAR は、レビューを「やめる」のではなく、保守的な条件を満たす diff に限る（オープンソースと SOX の対象は除外）。論文は、人のレビュー全般を置き換える意図はないと書く（検索要約）。DORA は、コード品質は AI の導入で上がるという調査結果も報告している。
- 探した範囲: Meta（engineering.fb.com、arXiv、FSE 2026）、Google（blog.google、cloud.google.com）、DORA（dora.dev、報告書2点の PDF）。ゾーン分析、レビュー密度、試験密度の語での直接検索はしていない。

### Inferences
- 章にするなら、Meta は「判定の単位を、規模あたりの密度から、変更ごとのリスクに変えた」と1章にできる。図にできる流れ（RADAR）、数値（組織の発表と論文）、公表日（2025年8月、2026年6月、2026年10月）がそろう。
- Google は、品質判定の変更を数値で示せる一次情報が足りないので、1章にするのは難しい。Pichai の75%と、Google Cloud の記事は、動向（量が増え、レビューが詰まる）の根拠として使える。DORA は、Google の組織だが、「測る場所を、工程内の密度から、出荷後の結果に置く」事例として、別の章にできる。
- 依頼者の主張の「破綻」の語は、一次情報に出てこない。資料に書くなら「追いつかなくなった」「別の単位の判定を足した」と、原文に合わせる。

### Gaps
- ゾーン分析やレビュー密度を使うウォーターフォールの組織が、AI 駆動開発で基準を変えたことを述べた一次情報（日本の組み込み分野）は、別の調査担当の範囲。
- 2026年9〜12月の Meta、Google の新しい一次情報は、JiT テストの記事（2026年10月29日）だけ。
