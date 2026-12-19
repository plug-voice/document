# GitHub Spec Kit と仕様駆動開発への評価・批判・限界と、ほかのツールとの違い（2026年12月19日時点）

調査上の注意：ツール呼び出し回数の目安（15回）を超えたため、未確認の項目が残っている。確認できなかったものは各節の Gaps に書いた。WebFetch は小型モデルによる要約を介しているので、引用は「要約からの抜粋」であり、資料に使う前に原文で再確認すること（特に英語の逐語引用）。

## 1. 実際に使って評価した信頼できる記事・研究

### Takeaway
個人の評価は否定的なものが目立つ（Böckeler 2025年10月、Eberhardt 2025年11月、Wilson 2026年6月）。Thoughtworks Radar は Spec Kit を Assess（2026年4月）としている。定量的な研究は少なく、Spec Kit そのものの効果を測った研究は見つからなかった。

### Cited Findings
- Birgitta Böckeler（Thoughtworks。個人の署名記事）、2025年10月15日、Kiro・spec-kit・Tessl を試した。spec-kit について「created a LOT of markdown files for me to review」「very verbose and tedious to review」、中規模の機能に「felt like overkill for the size of the problem」、「the agent ultimately ignored the notes」（既存クラスの重複を作成）、「very skeptical that lots of up-front spec design is a good idea」、「spec-first only, not spec-anchored over time」と評価した。記事は、これらのツールは進化が速く、すでに変わっているかもしれないと断っている。 — [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- 同記事は Kiro を「like using a sledgehammer to crack a nut」（小さなバグ修正が 4 user stories、16 acceptance criteria になった）とし、一方で Kiro は成果物が3ファイルで「more intuitive to understand the mental model」とレビューしやすいと述べた。記事に「waterfall」の語は出てこない（上の「up-front spec design への懐疑」が近い）。 — 同上
- Colin Eberhardt（Scott Logic の CTO。個人のブログ）、2025年11月26日。趣味のアプリ KartLog の機能を Spec Kit（GitHub Copilot + Claude Sonnet 4.5）で再実装した。結果：エージェント時間 33.5分、レビュー時間 約3.5時間、Markdown 2,577行、コード 689行（14ファイル）。通常の進め方では、エージェント約8分、コード約1,000行、Markdown なし、コードレビュー15分、機能確認9分で、バグなし。結論：「I don't consider it a viable process, at least not in its purest form, as exemplified by Spec Kit.」「around ten times faster」（SDD なしのほうが）、「Spec Kit drags you right back into the past!」。 — [Putting Spec Kit Through Its Paces: Radical Idea or Reinvented Waterfall?](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html)（WebFetch の要約。表の数値は原文で再確認が必要）
- Matthew Wilson（Instil の Senior Architect。個人のブログ）、2026年6月19日。自分の spec-kit のプロジェクトで、コストが plan mode の同等の流れの「several multiples」。「SDD is a workflow built for a world with unlimited tokens.」「Plan mode does the job.」。ただし、公開 API や ADR のように長く残る仕様はコストに見合いうると述べた。 — [Spec-Driven Development vs Plan Mode](https://instil.co/blog/spec-driven-development-is-dead-long-live-plan-mode)
- GitHub Discussion #1784（NaikSoftware、2025年9月8日）：「SpecKit creates the illusion of work, generating a bunch of text」。返信は他のユーザーのもので、メンテナーの返信は見当たらない。返信の1人は「小さな変更には overkill、大きな変更には有用」と書いた。 — [Discussion #1784](https://github.com/github/spec-kit/discussions/1784)
- 学術（観察研究）：Brenn Hill（独立研究者）、ESEM 2026（2026年10月5日、LIPIcs vol.394）。119の公開リポジトリの88,052件のプルリクエストを分析。仕様に当たる成果物（大半は Issue・チケットへの参照）がある PR とない PR で、欠陥の混入に差がない（傾向スコアマッチ後 -0.6pp、p=0.133）。「No vendor has published empirical evidence for these claims」と述べる。限界：SDD ツールの出力をコミットしたリポジトリは標本に含まれず、「SDD tool adoption itself remains untested」。 — [Specification Artifacts in Open-Source Pull Request Workflows Do Not Reduce Defects](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84)
- 学術（インタビューと分析）：Agarwal ら、arXiv 2608.25202（2026年8月25日 v1、v5 は11月16日）。Reddit の議論の分析、実務者21人（うちツール開発者8人）のインタビュー、73,030リポジトリの仕様ファイル470,795件の分析。結果の要旨：SDD は主に新機能で選択的に使われる。エージェントの挙動は信頼できるようになるが、計画とレビューのコストが上がる。実装の詳細を書くと仕様が陳腐化しやすい。仕様とコードの確認は変更の完了時が中心。個人の利点は、委任する前に意図を明確にすることから得られうる。 — [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202)（abstract のみ確認）
- 学術（概念）：Piskala、arXiv 2602.00180（2026年1月30日）。spec-first / spec-anchored / spec-as-source の3水準と、SDD が価値を持つ場面の判断枠組みを示す。実験や測定はない。 — [Spec-Driven Development: From Code to Contract in the Age of AI Coding Assistants](https://arxiv.org/abs/2602.00180)

### Inferences
- 直近3か月（2026年9〜12月）に出た一次の評価として確認できたのは、Agarwal ら（v5、11月）と Hill（10月）のみ。個人の使用記は2025年11月と2026年6月のもの。Spec Kit は 0.x から 1.5.1 まで更新されており（第6節）、古い批判が今も成り立つかは未確認。

### Gaps
- InfoQ の記事は確認していない。
- Hill 以外の定量的研究（生産性、手戻り）は見つからなかった。Hill の SSRN 版（100,247 PR）と ESEM 版（88,052 PR）は数値が違う。引用するなら ESEM 版。
- Eberhardt の記事は2025年11月のもので、半年より古い。Spec Kit の現行バージョンで再現するかは未確認。

## 2. 指摘されている問題点と、その後の改善

### Takeaway
指摘は、Markdown の量とレビュー負担、小さな変更への過剰さ、up-front 設計への懐疑、トークンの消費、エージェントが仕様に従わないこと、に集中している。公式の README には、改善として確認できたのは「必須でない入口の追加」（バグ修正と構想の評価）だけで、レビュー負担が減ったことを示す一次情報は見つからなかった。

### Cited Findings
- レビュー負担・Markdown の量：Böckeler、Eberhardt（上記）。Thoughtworks Radar（2026年4月）も「verbose markdown outputs that increased cognitive load」（要約）。 — [Radar: GitHub Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- 小さな変更への過剰さ：Böckeler（Kiro で sledgehammer、spec-kit で overkill）、Discussion #1784。
- トークン／コスト：Wilson（上記）。同記事は、spec-kit の issue で Pro プランの利用者が1時間未満で上限に達したと報告している（issue 自体は未確認）。
- Radar（2026年4月）が挙げた問題：instruction bloat と context rot（プロジェクトの文脈が増えるほど。1チームは再利用する指針をスキルへ移した）、不要な防御的チェック。対処として、テンプレートの編集で出力を絞った。 — 同上 Radar
- Radar（2025年11月、技術としての SDD）：「workflows remain elaborate and opinionated」、生成された仕様ファイルはレビューしにくく、PRD や user stories の想定読者が不明なことがある、手作業で詳細なルールを書く方法は拡張しないことを再学習しているかもしれない（要約）。 — [Radar: spec driven development](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
- 「ウォーターフォールへの逆戻り」：Eberhardt が「Spec Kit drags you right back into the past!」と書いた。二次情報（codemyspec、Utsab Pant、Scrum.org、Hacker News のスレッド「Spec-Driven Development: The Waterfall Strikes Back」）に賛否の議論があるが、本調査では原文を確認していない。反論の要点（二次情報の要約）：ウォーターフォールの失敗は、フィードバックの高コストにあり、エージェントでは仕様の修正と再生成が安い。
- 仕様とコードの乖離：Agarwal ら（実装の詳細を書くと仕様が陳腐化しやすい。照合は変更の完了時が中心）。Spec Kit は、公式の README に `/speckit-converge` のコマンドがある（目的は未確認）。
- 改善の確認（Spec Kit の README、2026年12月）：バグ修正（`/speckit-bug-assess`、`/speckit-bug-fix`、`/speckit-bug-test`）と構想の評価（`/speckit-assess-*`）の入口が追加され、README は「These are independent entry points, not mandatory phases」と述べる。バグ修正の結果は verified / partial / failed の3段階。 — [github/spec-kit](https://github.com/github/spec-kit)
- GitHub の公式の見解（Den Delimarsky、GitHub の Principal PM。2025年9月2日）：Spec Kit を「our experiment」と呼ぶ。「The AI generates the artifacts; you ensure they're right.」と述べ、未解決の課題として、ワークフローの文章量を減らすこと、大量の Markdown の管理を挙げる。複雑なコードベースでの機能追加には「advanced context engineering practices」が必要としつつ、後の記事に回している。定量的な根拠は示していない。 — [Spec-driven development with AI](https://blog.github.com/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/)

### Inferences
- 「小さな変更には重い」は複数の独立した出典（Böckeler、Eberhardt、Discussion、Agarwal の「選択的に使う」）が一致しており、勉強会で述べる根拠として強い。
- GitHub 自身は、向かない場面を明示した記述を見せていない（README には「when not to use」の記述なし）。

### Gaps
- 1.0.0 以降で、レビュー負担やトークンの消費が改善したかは確認していない。
- Spec Kit のリポジトリの issue（トークン上限、改善の議論）は未確認。

## 3. 効果があったと報告されている場面

### Takeaway
肯定的な報告は、新機能・大きな機能・ブラウンフィールドでの制約の明示・専門家が使う場合に限られる。定量的に効果を示した、独立した研究は見つからなかった。

### Cited Findings
- Thoughtworks Radar（2026年4月）：複数のチームがブラウンフィールドで試行。constitution はエージェントをアーキテクチャの境界内に留める助けになる。spec → plan → tasks → coding → review の流れで問題を早く発見できた。「Experienced engineers with strong architectural practices got the most value」（要約）。 — [Radar: GitHub Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- Agarwal ら：SDD は主に新機能で使われ、エージェントの挙動が信頼できるようになる。 — [arXiv 2608.25202](https://arxiv.org/abs/2608.25202)
- GitHub（Delimarsky、2025年9月）：新規、既存システムへの機能追加（「where spec-driven development is most powerful」）、レガシーの刷新を挙げる。ただし根拠は示さない。 — GitHub Blog（上記）
- Discussion #1784 の返信：重要な変更には有用。
- 定量データ：Hill（ESEM 2026）は、仕様に当たる成果物による欠陥の減少を示さなかった（ただし SDD ツールの出力は対象外）。二次情報（DEV Community など）が Uvik の50チケットのベンチマークなどを挙げたが、原文は未確認で、制御された研究ではないと二次情報自身が述べる。

### Inferences
- 「Spec Kit で品質・効率が上がる」を支える独立した定量データはない。反証側の定量データ（Eberhardt の1件、Hill の観察研究）も、一般化できる規模ではない。

### Gaps
- 生産性・手戻りを測った Spec Kit そのものの研究は見つからなかった。

## 4. Thoughtworks Technology Radar の位置づけ

### Takeaway
GitHub Spec Kit は Assess（2026年4月15日公表、Volume 35）。技術としての spec-driven development も Assess（2025年11月5日）。どちらも現行の版には載っておらず、最新の版の位置づけは確認できなかった。

### Cited Findings
- GitHub Spec Kit：Assess、2026年4月。現行の版には載っていない。 — [Radar](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)
- spec driven development：Assess、2025年11月（Volume 33 の表記と思われるが、ページは Volume 35 の PDF を参照。版は未確認）。「an emerging approach」、定義は変化中。Thoughtworks 社内にも独自の版がある。 — [Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)

### Gaps
- 2026年10月以降の新しい版（Volume 36 以降）に Spec Kit や SDD の項目があるかは未確認。

## 5. 「仕様駆動開発」の定義の違い

### Takeaway
Böckeler の3水準（spec-first、spec-anchored、spec-as-source）が、よく引用される区別。Spec Kit は、Böckeler の見立てでは spec-first のみ。

### Cited Findings
- spec-first：「A well thought-out spec is written first」（タスクを導く）。spec-anchored：「The spec is kept even after the task is complete」（保守に使う）。spec-as-source：仕様が主な成果物で、「the human never touches the code」。 — [Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)
- Kiro は「mostly spec-first」、spec-kit は spec-first のみ、Tessl は spec-anchored を明示的に目指し、spec-as-source も探索（2025年9月当時は非公開ベータ）。 — 同上
- Piskala も同じ3水準を使う。 — [arXiv 2602.00180](https://arxiv.org/abs/2602.00180)
- Radar の定義：「generally begins with a structured functional specification, which is then broken down into smaller pieces, solutions, and tasks」（要約）。 — [Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)
- 二次情報の InfoWorld は、spec-as-source を実装しているツールはないとの疑いを述べる（原文は未確認）。

### Gaps
- 話し手ごとの定義の違いを網羅的には調べていない。

## 6. ほかのツールとの違い

### Takeaway
段階と成果物は次のとおり。Spec Kit は最も段階が多く、Kiro は3ファイルで軽く、OpenSpec は変更ごとのフォルダと archive で軽さを売りにし、BMAD は役割ごとのエージェントで、Tessl は仕様の配布が中心（Framework の最新の状態は未確認）。

### Cited Findings
- Spec Kit：コマンドは `/speckit-constitution`、`specify`、`plan`、`tasks`、`implement`、`converge`、バグ修正3つ、構想の評価5つ。バグ修正は `.specify/bugs/<slug>/`、評価は `.specify/assessments/<slug>/`（`decision.md` を含む）に書く。前提は Python 3.11+、uv、対応エージェント。GitHub のスター 156.2k。最新のリリースは 1.5.1（12月15日。年は表示なしだが、2026年12月と思われる）。1.5.0 で Windows PowerShell 5.1 を非推奨にし、次の minor で PowerShell 7 以上を必須にする。 — [github/spec-kit](https://github.com/github/spec-kit)、[Releases](https://github.com/github/spec-kit/releases)
  - 注意：2025年9月の GitHub Blog は、Copilot、Claude Code、Gemini CLI で動くと述べた。現在の README は対応エージェントの数を示さず、integrations の索引へのリンクのみ。
- Kiro（AWS）：Requirements（バグでは Bug Analysis）→ Design → Tasks。ファイルは `requirements.md`、`bugfix.md`、`design.md`、`tasks.md`。IDE、CLI、Web、Mobile で使える（Correctness のプロパティベーステストは IDE のみ）。 — [Kiro Docs: Specs](https://kiro.dev/docs/specs/)
- OpenSpec（Fission-AI）：既定は `/openspec-explore`（任意）、`propose`、`apply-change`、`archive-change`。変更ごとに `openspec/changes/<name>/` に `proposal.md`、`specs/`、`design.md`、`tasks.md`。archive で `openspec/changes/archive/` へ移し、仕様を更新する。30以上の AI アシスタントに対応（skills 経由）。README は Spec Kit を「Thorough but heavyweight. Rigid phase gates, lots of Markdown, Python setup.」とし、自身を「fluid not rigid」「iterative not waterfall」「easy not complex」とする（競合による記述なので、中立ではない）。Node.js 22.20.0 以上。2.0 への移行ガイドがある。 — [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)
- BMAD-METHOD：v7（旧 v6.12 は残る）。役割ごとのエージェント（Mary＝明確化、John・Sally・Winston＝計画と設計、Sofia＝分割、Amelia＝実装と検証）。小さな変更の Fast Lane と Full Depth の2系統。出力は `_bmad-output/`。Claude Code、Codex、Cursor、Copilot CLI などに対応。「Agile Ai Driven Development」と自称。 — [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)（README の要約のみ）
- Tessl：2025年9月23日に Spec Registry（オープンベータ）と Framework（クローズドベータ）を公開。二次情報では、2026年6月時点でも Framework はクローズドベータ。Registry は skills 中心に展開（3,000 以上の skills、2026年3月に Snyk と提携）。Framework の最新の状態と spec-as-source の公式の状況は確認できなかった。 — [Tessl の発表](https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry/)（本文は未取得。検索結果の要約）

### Gaps
- Kiro：名称変更や提供終了の有無、対応するモデル・エージェントの現状は、specs のページ以外は未確認。
- BMAD の4段階の名称、Tessl の現状は未確認。
- 各ツールの1.0 以降のバージョン履歴は未確認。

## 7. 各 AI エージェントの標準の計画機能との違い

### Takeaway
「plan mode で十分」という主張はある（Wilson）が、一方で「plan mode は how だけで、what と評価基準がない」という反論もある。いずれも個人のブログで、制御された比較ではない。

### Cited Findings
- VS Code の Plan エージェント：プロジェクトを調査し、確認の質問をし、コードの変更前に計画（実装手順、関連ファイル、検証手順）を作成する。`/plan` で呼び出し。Review Plan のカードで承認（Implement Plan など）。ページは SDD にも Spec Kit にも触れていない。 — [VS Code Docs: Planning](https://code.visualstudio.com/docs/copilot/agents/planning)
- Wilson（2026年6月）：「Plan mode does the job.」。長く残る仕様は例外。 — [Instil](https://instil.co/blog/spec-driven-development-is-dead-long-live-plan-mode)
- 二次情報（Kevin Welter、AgentVera のブログ。検索結果の要約のみ）：Claude Code と Codex の plan mode は計画の段階のみ。仕様と受け入れ基準を別に書く必要がある。小さなバグは仕様のほうが修正より長い。

### Gaps
- Claude Code、Codex、Cursor の公式ドキュメントの計画機能は未確認。
- 各社が Spec Kit との違いを公式に説明した記述は見つからなかった。

## 8. 直近の調査での利用率

### Takeaway
Stack Overflow Developer Survey 2026 に、仕様駆動開発や Spec Kit の利用率は見つからなかった。

### Cited Findings
- Stack Overflow 2026 の結果は2026年10月6日に公開（回答30,000件超）。検索では SDD の項目を確認できなかった。 — [Stack Overflow Blog](https://stackoverflow.blog/2026/10/06/the-results-of-the-2026-developer-survey-are-here/)
- Agarwal らは、SpecMine（73,030リポジトリに仕様ファイル470,795件）を構築した。ただし利用率の統計としては、ツール別の内訳を未確認。

### Gaps
- Octoverse 2026、JetBrains の調査は未確認。Stack Overflow の本文とデータセットも未確認（「見つからなかった」ではなく「未確認」）。
