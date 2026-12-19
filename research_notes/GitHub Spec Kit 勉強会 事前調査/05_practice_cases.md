# GitHub Spec Kit の実務での適用事例と運用の方法（既存コードベース、組み込み・C 言語、チーム運用、日本での利用）

調査日：2026年12月19日。凡例：【確認】＝ページの本文を取得して確かめた。【検索のみ】＝検索結果の要約だけで、原文は未取得（資料に書く前に原文を確かめること）。

## 1. 既存コードベース（brownfield）の公式ガイドと、リバースエンジニアリングの機能

### Takeaway
公式ドキュメントには既存プロジェクト向けのガイドがあり、「既存の振る舞いを推測して spec にしない。最初の spec は変更したい内容だけを書く」と述べている。既存コードの spec 化は公式の機能にはなく、コミュニティの拡張（Brownfield Bootstrap）にある。

### Cited Findings
- 公式ドキュメントに「Existing Projects」のガイドがある（公式サイトのトップで「Adopt Spec Kit safely in an established codebase.」と案内）。ページに公表日・更新日の表示はない。【確認】 — [How to adopt Spec Kit in an existing project](https://github.github.io/spec-kit/how-to/existing-projects.html)、[公式サイトのトップ](https://github.github.io/spec-kit/)
- ガイドの要点（取得ツールによる要約。逐語ではない。短い引用のみ原文）【確認】：既存プロジェクトでは、レビューできるブランチ上でその場で初期化する。初期化は「does not rewrite your application or infer specifications for existing behavior.」。コードベースは実装の文脈であり、spec の出どころではない。最初の機能として「document the entire existing system」を勧めない（その棚卸し自体が成果物の場合を除く）。最初の `spec.md` は意図した変更だけを扱い、既存の全振る舞いを扱わない。 — [How to adopt Spec Kit in an existing project](https://github.github.io/spec-kit/how-to/existing-projects.html)
- constitution について、同ガイドは「すでに成り立っている原則か、明示的に合意した原則だけを採用する」「README、アーキテクチャ決定、コントリビューションガイド、CI 設定を根拠にする」「Do not invent standards merely to fill the constitution template.」と述べる（要約＋短い引用）。AGENTS.md には触れていない。【確認】 — 同上
- 完了した機能の成果物をチームで残すかは、同ガイドから別ページ「Persisting Specifications」（`persisting-specs.html`）へ、後続の変更は「Evolving Specs」（`evolving-specs.html`）へ誘導している。【確認】 — 同上
- 旧 URL `github.github.com/spec-kit/guides/existing-projects.html` も検索結果に出るが、取得すると 404 だった。リンクは `github.github.io/spec-kit/how-to/existing-projects.html` にする。【確認】
- 公式サイトの構成（2026年12月19日時点）：Choose your process（Spec-Driven Development、Bug fixing、Idea assessment）、Existing Projects、Adapt Spec Kit to your process、Extensions、Presets、Workflows、Bundles、Catalogs、Enterprise / Air-Gapped など。【確認】 — [公式サイト](https://github.github.io/spec-kit/)
- リバースエンジニアリング：公式の機能としては見つかっていない。ガイドは、既存の振る舞いを推測して spec にすることをしないと述べている。【確認（上記ガイド）】
- コミュニティ拡張「Brownfield Bootstrap」v1.0.0：コマンド `/speckit.brownfield.scan`（読み取りのみ）、`bootstrap`（ファイルを変更。constitution、spec・plan・tasks のテンプレート、AGENTS.md を生成）、`validate`、`migrate`（既存の機能の spec を作成。`spec.md`、`plan.md`、`tasks.md` を `status: migrated` で生成）。メンテナは個人 1 名、MIT、スター 76。ページに「Community extension — Independently maintained. Use at your own discretion.」「not hosted, maintained, or affiliated with GitHub, Inc.」と表示。【確認】 — [Brownfield Bootstrap](https://speckit-community.github.io/extensions/brownfield)（コミュニティのカタログサイト。GitHub 公式のドメインではない）
- 公式サイトのコミュニティページ：「Over 130 community extensions are available from 70+ authors」「All community contributions are independently created and maintained by their respective authors.」「A catalog listing is not an audit or endorsement.」。プリセットは「overriding templates, commands, and terminology without changing any tooling」で、「Community presets range from language localizations to entirely different development methodologies.」。【確認】 — [Community overview](https://github.github.io/spec-kit/community/overview.html)
- 公式のコミュニティ walkthrough は7件、うち brownfield は3件（ASP.NET CMS 約307,000行の C#・Razor ほか、Jakarta EE ランタイム Piranha 約420,000行・180 Maven モジュール、NASA の Hermes ground support system の Go・React）。いずれも事前の spec・constitution なしから機能追加。すべて公式ドキュメントの運営者（mnriem）のリポジトリ。【確認】 — [Community walkthroughs](https://github.github.io/spec-kit/community/walkthroughs.html)
- 個人の記事（Zenn、長澤、2025年9月5日）：小規模な個人 Web アプリへの機能追加で、`--here` で既存プロジェクトに導入できる。同名のファイルを上書きするおそれがあり、事前にバックアップか Git のコミットが必要。plan は既存のコードに合っていた。小規模でテストしただけで、大規模は未検証と著者が述べている。個人の体験記。【確認】 — [小規模な既存プロジェクトでSpec Kitを使用し仕様書駆動してみる](https://zenn.dev/crafkaz/articles/0de7d05119659f)

### Inferences
- 「既存の C のコードベースを spec にする」公式の手順はない。読む人の部門に当てはめるなら、「既存コードはそのまま文脈に置き、追加・変更する機能の spec から始める」が公式の推奨に沿う。
- 公式の brownfield の実例（walkthrough）は .NET、Java、Go で、C / C++ はない。

### Gaps
- 公式ガイドの全文（逐語）は取得ツールの制約で取れていない。資料に引用するときは、ブラウザで原文を確かめる。
- ガイドの公表日・更新日は不明。
- `persisting-specs.html` と `evolving-specs.html` のうち、Evolving Specs は未取得。

## 2. 業務のプロジェクトでの事例

### Takeaway
業務での使用報告は見つかったが、ほとんどが個人または1チームの感想で、「小さな作業には重い」「レビューの負担が残る」という指摘が多い。直近3か月（2026年9〜12月）の事例は、今回の調査では確かめられなかった。

### Cited Findings
- Loglass（Zenn、Masaki、株式会社ログラスのテックブログ、2025年10月8日）：新規事業チームで specify → plan → tasks → implement を試行。うまくいった点：生成コードの品質が上がりレビューと修正の費用が減った、tasks の後は AI が少ない監督で進められる、各段階で AI と文書を直すとエッジケースが見つかる。うまくいかなかった点：plan の段階だけで5つ以上の文書ができ、整合の確認に1〜2時間かかった。原文「結論から言うと、現時点においては開発スピードの向上は感じられませんでした。」「ドキュメントのレビューにかけた時間とコードの品質の向上が見合っていないです。」。向くのは「実装の道筋がほぼ明確だが調査が必要」な作業。企業のブログだが、著者個人の経験。【確認】 — [spec-kit の導入で開発スピードは上がるのか？](https://zenn.dev/loglass/articles/0bbe0d693594f1)
- Microsoft Learn の研修モジュール「Scale spec-driven development for team collaboration」（更新日 2026年7月3日）：1機能1ブランチ（spec・plan・tasks・実装を同じブランチに）、spec をコミットしてからレビューし、plan、tasks の順に進める、プルリクエストでは spec.md の受け入れ基準、plan との整合、constitution への適合を確認する、など。製品の公式の教材で、事例ではない。【確認】 — [Scale spec-driven development for team collaboration](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/10-scale-spec-driven-development-team-collaboration)
- Thoughtworks Technology Radar Vol.35（2026年4月15日、Assess）：複数のチームが、主に brownfield で試行している。constitution の概念、指示の肥大化とコンテキストの劣化、再利用できるスキルへの移行、spec → plan → tasks → コーディング → レビューの流れ、冗長な Markdown の出力、経験のあるエンジニアほど価値が大きい、と述べる（要約。逐語の引用は冒頭の1文のみ取得）。現行の版には載っていない（「NOT ON THE CURRENT EDITION」）。【確認（要約）】 — [GitHub Spec Kit | Thoughtworks Radar](https://www.thoughtworks.com/en-cl/radar/languages-and-frameworks/github-spec-kit)
- 【検索のみ】EPAM の brownfield の検証（ポータルへの機能追加）。「人の監督と事前の労力が必要で、完全な自動化はできない」「エージェントは既存の部品を再利用せず新しいコードを書きがち」という趣旨。原文は取得時に 403。 — [using spec kit for brownfield codebase](https://www.epam.com/insights/ai/blogs/using-spec-kit-for-brownfield-codebase)（要・原文確認、日付も不明）
- 【検索のみ】Peerlist / Hashnode の「Spec Kit on a Real Project: Implementation Experience in Large Legacy Code」（Sergey Laptick）。実際の1週間分のバックログで試し、曖昧さの洗い出しが最大の成果、2日以内の小さなタスクにはオーバーヘッドが大きい、外部 API の連携は手作業の修正が必要、という趣旨。 — [Peerlist](https://peerlist.io/slaptick/articles/spec-kit-on-a-real-project-implementation-experience-in-larg)（要・原文確認）
- 【検索のみ】FIXER（Zenn の連載、part 1・2）：出力を作る工程（Specify〜Implement）は全体の4割で、残り6割は人の確認・修正・レビューという整理。 — 検索結果に URL は出たが、どのページか未特定（要・再検索）
- 【検索のみ】Asana のブログ「Spec-driven development: The Good Parts - and what we learned after three months」：自社の `/spec-driven` ワークフロー（Spec Kit そのものではない）で、7人のエンジニアのプルリクエストが週あたり38%増。一部のエンジニアは Spec Kit や OpenSpec を試したが、通常のワークフローにはならなかった、という趣旨。 — [Asana](https://asana.com/inside-asana/spec-driven-development)（要・原文確認）

### Inferences
- 事例の評価は、「曖昧さを実装の前に洗い出せる」（肯定）と「文書のレビューに時間がかかる、小さな作業には重い」（否定）に分かれる。
- 肯定側の報告は、道筋がある程度見えている中規模の機能追加が対象。

### Gaps
- 2026年9〜12月に公表された実務の事例は、確認できていない。見つかった一次情報は、2025年9〜10月（Zenn、DevelopersIO、Loglass）と2026年4月（Thoughtworks）、2026年7月（Microsoft Learn）が中心。半年より古い記事（2025年のもの）の手順は、バージョン 0.0.x 時代のもので、最新版でも通用するかは未確認。DevelopersIO の記事は Spec Kit 0.0.54 の使用と記載があり、現行のコマンド体系（公式サイトのトップには Workflows、Bundles などがある）とは違う可能性が高い。
- EPAM、Peerlist、Asana、FIXER は原文未確認。

## 3. 組み込み・C 言語

### Takeaway
組み込み・ファームウェア・C / C++ で Spec Kit を使った事例は、見つからなかった。仕様駆動開発一般の組み込み向けの記事は2件ある（検索結果のみ）。

### Cited Findings
- 公式の walkthrough（7件）に、組み込み・C / C++ はない（.NET、Java、Go、React）。【確認】 — [Community walkthroughs](https://github.github.io/spec-kit/community/walkthroughs.html)
- 【検索のみ】Espressif の ESP-IDF ワークショップ（lecture 2）：仕様駆動開発は、GPIO、I2C、SPI、UART などのハードウェアインターフェースが明確なので組み込みに向く、必要な API・規約・ハードウェアの制約を spec に書くことを勧める、という趣旨。Spec Kit の使用かどうかは未確認。 — [lecture 2](https://developer.espressif.com/workshops/ai-agent-coding-for-esp-idf/lecture-2/)（要・原文確認）
- 【検索のみ】Design News「A Practical Guide to Spec-Driven Development with AI」（Jacob Beningo）：組み込みで、spec を書く → コードを生成する → spec に照らして検証する、の繰り返し。Spec Kit を例に挙げる。 — [Design News](https://www.designnews.com/embedded-systems/a-practical-guide-to-spec-driven-development-with-ai)（要・原文確認。日付も未確認）
- 【検索のみ】arXiv 2602.00180「Spec-Driven Development」：API、エンタープライズ、組み込みのケーススタディと、spec の厳密さの段階（spec-first、spec-as-source など）。 — [arXiv](https://arxiv.org/abs/2602.00180)（要・原文確認）
- 日本語で「Spec Kit 組み込み ファームウェア C言語」を検索しても、該当する事例はなかった。

### Inferences
- 組み込み特有の論点（データシート、レジスタ仕様、実機に依存するテスト）を Spec Kit の公式ガイドが扱っている証拠は、今回は見つかっていない。

### Gaps
- Spec Kit を C / C++ のプロジェクトで使った一次情報は、見つからなかった。
- ハードウェアインザループのテストと Spec Kit の関係は、見つからなかった。

## 4. 従来の設計書と spec.md・plan.md・tasks.md の対応

### Takeaway
対応を明示して論じた記事は、今回の調査では見つかっていない。日本語の記事は、spec を「何を作るか」、plan を「どうやって作るか」と説明している。

### Cited Findings
- DevelopersIO（quiver、2025年9月30日）：`/specify`＝「なにを作るか(WHAT)」、`/plan`＝「どうやって作るか(HOW)」、`/tasks`＝「タスク分割(TODO)」、`/implement`＝「実装(DO)」。【確認】 — [GitHub製のSpec Kitで仕様駆動開発に入門してみた](https://dev.classmethod.jp/articles/spec-driven-development-with-github-spec-kit/)
- Zenn（長澤、2025年9月5日）：`spec.md`＝機能仕様書、`tasks.md`＝実装タスク一覧、plan＝「何を作るか」を「どうやって作るか」に変換。【確認】 — [小規模な既存プロジェクトで…](https://zenn.dev/crafkaz/articles/0de7d05119659f)
- Loglass の記事は、仕様と計画の境界が曖昧になるという声が出た、という趣旨は検索結果の要約にあったが、別の Zenn 記事（trskd）のものか不明。【検索のみ】

### Gaps
- 要求仕様書、基本設計書、詳細設計書、V 字モデルと対応させた記事は、見つからなかった。

## 5. チーム運用（Git、プルリクエスト、完了後の specs/、並行開発）

### Takeaway
公式は「完了後の specs/ の扱いは、チームの取り決めで、既定はない」と述べ、4つのモデルを示している。プルリクエストと並行開発の運用は、Microsoft Learn の教材に具体的な記述がある。

### Cited Findings
- 完了後の specs/ の扱い：公式の Persisting Specifications は4つのモデルを比較する。【確認】 — [Persisting Specifications](https://github.github.io/spec-kit/how-to/persisting-specs.html)
    - flow-forward：「Use flow-forward when each feature directory should remain a historical record.」完了した成果物は変更せず、新しい要件は新しい機能のディレクトリに書く。
    - flow-back：「Use flow-back when `spec.md`, `plan.md`, `tasks.md`, and the implementation are all allowed to inform each other.」リスクは「silent divergence」。
    - living spec：「Use living spec when `spec.md` is the contract and the other artifacts are derived from it.」
    - constitution-only：「Use constitution-only when the constitution should be the only long-lived document」。機能の成果物は外部にアーカイブするか破棄する。
    - 「None is the default, and none is required by Spec Kit.」「The model is a team convention, not a CLI setting.」選んだ取り決めは、constitution か新人向けの資料に書く。
- ブランチとレビュー：Microsoft Learn（更新日 2026年7月3日）は、機能ごとにブランチを作り、spec、plan、tasks をコミットしながら進め、プルリクエストで spec の受け入れ基準・plan との整合・constitution への適合を確認するとしている。要件が変わったときは spec.md を先に更新し、plan・tasks を直して、コード変更と別のコミットにする。constitution の維持担当者を決める、組織全体の constitution とチームごとの constitution の階層、spec を別のリポジトリにまとめる方式も記載。【確認】 — [Scale spec-driven development for team collaboration](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/10-scale-spec-driven-development-team-collaboration)
- DevelopersIO は、`/specify` の実行ごとに Git のブランチが作成され、プルリクエストの単位として扱えると述べる。【確認】 — [DevelopersIO](https://dev.classmethod.jp/articles/spec-driven-development-with-github-spec-kit/)
- 【検索のみ】公式ドキュメントの「How Spec Kit Develops Spec Kit: An Agentic SDLC」（メンテナーが提案された修正とテストの証拠をマージ前にレビュー）。 — [guides/agentic-sdlc](https://github.github.com/spec-kit/guides/agentic-sdlc.html)

### Inferences
- 組み込みの部門では、flow-forward か living spec のどちらかを選び、取り決めを constitution に書くことが、公式に沿った進め方。

### Gaps
- 複数人の並行開発での spec のコンフリクトの扱いは、公式の記述を確認できていない（公式 Discussions は未調査）。
- Evolving Specs のページ、公式 Discussions、issue は未調査。

## 6. constitution の実例と、AGENTS.md との関係

### Takeaway
公式の brownfield ガイドは、すでに成り立っている原則だけを書くと述べる。実例は Microsoft Learn の教材にあるが、REST、Azure など Web 系のもので、組み込みの実例は見つかっていない。

### Cited Findings
- Microsoft Learn の教材の例（教材用の架空の例）：技術標準、セキュリティ、性能（「API endpoints must respond within 200 ms for 95th percentile」）、プロセス（プルリクエストのレビューは2人以上）。維持担当者を決め、変更は合意して行い、コードと同じくバージョン管理する。 — [Microsoft Learn](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/10-scale-spec-driven-development-team-collaboration)【確認】
- DevelopersIO は、constitution を `CLAUDE.md` や `AGENTS.md` に相当するプロジェクトメモリと説明し、`.specify/memory/constitution.md` に保存されるとする（個人の説明であり、公式の記述ではない）。 — [DevelopersIO](https://dev.classmethod.jp/articles/spec-driven-development-with-github-spec-kit/)【確認】
- Brownfield Bootstrap は、constitution と AGENTS.md の両方を生成する（コミュニティ拡張）。 — [Brownfield Bootstrap](https://speckit-community.github.io/extensions/brownfield)【確認】

### Gaps
- 既存の AGENTS.md やカスタム指示との関係を説明した公式の記述は、見つかっていない（brownfield ガイドは AGENTS.md に触れていない）。公式リポジトリの docs と Discussions は未調査。
- 公開されている実際のプロジェクトの constitution は、今回は収集していない。

## 7. 日本での利用（記事、日本語での利用方法）

### Takeaway
日本語の記事は2025年9〜10月に集中していて、入門・試行の記事が中心。直近3か月の日本語の事例、書籍、発表資料は、今回の検索では確かめられていない。日本語で成果物を作るときは、文字化けの報告がある。

### Cited Findings（確認したもの）
| 題名 | 著者・所属 | 公表日 | 要点 | URL |
| --- | --- | --- | --- | --- |
| GitHub製のSpec Kitで仕様駆動開発に入門してみた | quiver（DevelopersIO、クラスメソッド） | 2025年9月30日 | 小さな Flask の API で試行。Spec Kit 0.0.54、Copilot、GPT-5。過剰な実装になりやすく、プロンプトの調整を繰り返した。spec に未解決の項目（応答時間の基準など）が残り、人の判断が必要。tasks は `/implement` の前に確認を勧める | https://dev.classmethod.jp/articles/spec-driven-development-with-github-spec-kit/ |
| 小規模な既存プロジェクトでSpec Kitを使用し仕様書駆動してみる | 長澤（Zenn、個人） | 2025年9月5日 | `--here` で既存プロジェクトに導入。上書きに注意 | https://zenn.dev/crafkaz/articles/0de7d05119659f |
| spec-kitの成果物を確実に日本語で作成する | ほっぺ（Zenn、個人） | 2025年9月24日 | 「UTF-8 の日本語で」と指示する方法も、テンプレートを日本語化する方法も、成果物が文字化けした。各コマンドのプロンプトに「成果物作成後に、文字化けしているかを検証する」「文字化けしている場合は、修正する」を足して解決 | https://zenn.dev/seo/articles/b66b99f2560b0f |
| spec-kit の導入で開発スピードは上がるのか？ | Masaki（ログラス） | 2025年10月8日 | 第2節を参照 | https://zenn.dev/loglass/articles/0bbe0d693594f1 |

- 【検索のみ】上記以外に、検索結果に出た日本語の記事：ascii.jp（`/elem/000/004/394/4394816/`、`/4427374/`、`/4427352/`）、@IT の Deep Insider Brief（2025年9月9日付の URL。https://atmarkit.itmedia.co.jp/ait/articles/2509/09/news014.html）、サーバーワークス（https://blog.serverworks.co.jp/github-spec-kit-guide）、楽天（https://zenn.dev/rakuten_tech/articles/try-github-spec-kit）、Zenn の複数の記事（75py、r4ynode、beagle、trskd、engine0606）、weel.co.jp、issoh.co.jp。本文は未取得。
- 書籍（技術評論社、翔泳社、オライリー・ジャパン）：Spec Kit を扱う書籍は、今回の検索では見つかっていない。

### Gaps
- 日本語の事例で、2026年9〜12月のものは確認できていない。
- 日本語で spec を書かせる公式の設定は見つかっていない。公式のプリセットに「language localizations」（言語のローカライズ）があるとコミュニティのページにあるが、日本語のプリセットの有無は未確認。

## 8. 日本語での呼び方

### Takeaway
日本語の呼び方は、記事によって揺れている。spec は「仕様」「仕様書」、plan は「実装計画」「どうやって作るか」、tasks は「タスク」、「仕様駆動開発」は定着している。constitution の訳語は定まっておらず、英語のままか「憲法」。clarify は、今回確認した記事では日本語の呼び方が見つからなかった。

### Cited Findings（記事ごとの用例）
- DevelopersIO（quiver）：constitution＝「構成」または「憲法」（プロジェクトメモリ）。spec＝「仕様」、WHAT「なにを作るか」。plan＝HOW「どうやって作るか」。tasks＝「タスク分割」。clarify は記載なし（「NEEDS CLARIFICATION」の項目のみ）。【確認】
- Zenn（長澤）：spec＝「構造化された仕様書」「機能仕様書」、tasks＝「実装タスク一覧」。constitution、clarify は記載なし。【確認】
- Loglass：「仕様駆動開発」、spec＝「仕様」、plan＝「実装計画」、tasks＝「タスク」。constitution は日本語の訳語なし（`/constitution` コマンドとして記載）。【確認】
- ほっぺ（Zenn）：constitution、spec、plan、tasks はすべて英語のファイル名のまま。訳語は書いていない。【確認】
- 【検索のみ】別の Zenn 記事で、constitution を「憲法」（`constitution.md`）と呼び、`/plan` で原則への適合を確認する「Constitution Check」がある、という趣旨。URL 未特定。
- 「Spec-Driven Development」は、日本語の記事の題名で「仕様駆動開発」（DevelopersIO、Loglass、サーバーワークス、@IT）が使われている。ただし Zenn（長澤）の題名は「仕様書駆動」。【確認（題名）】

### Gaps
- 「プロジェクト原則」という呼び方の用例は見つからなかった。
- clarify の日本語の呼び方は、確認した記事にはなかった。

## 9. 拡張（extensions）、プリセット、公式のカタログ

### Takeaway
公式サイトに拡張・プリセットのカタログと、組織が独自のカタログを持つ仕組みがある。コミュニティの拡張は130以上で、公式は監査も推奨もしないと明記している。実務でよく使われているものを示す一次情報は、見つからなかった。

### Cited Findings
- 「Over 130 community extensions are available from 70+ authors」。拡張は「Add capabilities, commands, and hooks」。プリセットは「Customize templates, commands, and scripts」。組織は独自のカタログを持ち、チームが見つけて推奨できるものを管理できる。公式サイトのトップで、コミュニティの拡張の例として Quality Gates と Architecture Guard が挙がっている。【確認】 — [公式サイト](https://github.github.io/spec-kit/)、[Community overview](https://github.github.io/spec-kit/community/overview.html)
- 公式の walkthrough に、カスタムのプリセット（海賊の口調）とカスタムの拡張（AIDE）の例がある。【確認】 — [Community walkthroughs](https://github.github.io/spec-kit/community/walkthroughs.html)

### Gaps
- 拡張ごとの利用数、実務での採用状況は確認できていない（カタログサイトのスター数のみ。Brownfield Bootstrap は76）。
- カタログ本体（`extensions.html`、`presets.html`）は未取得。

## 全体の確認事項（「Spec Kit は、既存のコードベースを持つ組み込み開発の現場でも使える」という主張）

- 裏付け：公式の brownfield ガイドがある。Thoughtworks が主に brownfield での試行を報告している。brownfield の公式 walkthrough が3件ある。仕様駆動開発が組み込みに向くという趣旨の記事が2件ある（検索のみ）。
- 反証・留保：組み込み・C / C++ で Spec Kit を使った事例は見つからなかった。公式の brownfield の実例は、.NET、Java、Go。業務での報告（Loglass、EPAM、Peerlist）は「小さな作業には重い」「文書のレビューに時間がかかる」と述べる。
- 直近3か月（2026年9〜12月）の事例は、確認できていない。
