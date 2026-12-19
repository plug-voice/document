# Spec Kit は活発だが、効果は未証明

調査日は2026年12月19日。GitHub Spec Kit は、GitHub が公開し、GitHub 社員とコミュニティが保守する MIT ライセンスのオープンソースのツールキットである。2025年8月21日に始まり、**最新リリースは v1.5.1（2026年12月15日）**、スターは**約15万4千**（12月4日時点）、対応エージェントは**43件**で、開発が止まる兆候はない（[README](https://github.com/github/spec-kit/blob/main/README.md)、[docs/overview/history.md](https://github.com/github/spec-kit/blob/main/docs/overview/history.md)、[newsletters/2026-November.md](https://github.com/github/spec-kit/blob/main/newsletters/2026-November.md)、[docs/index.md](https://github.com/github/spec-kit/blob/main/docs/index.md)）。流れは constitution → specify → clarify → plan → checklist → tasks → analyze → implement → converge の9コマンドで、必須なのは specify と、実質的には plan・tasks・implement の鎖である。GitHub Copilot では、**スキル（`.github/skills/speckit-*/SKILL.md`）が既定**で、`/speckit-specify` のように呼び、初期化は `specify init <名> --integration copilot` である。2025年9月の記事や Microsoft Learn の一部の説明（`--ai copilot`、`.github/prompts/`、`/speckit.specify`、自動のブランチ作成）は、最新版と合わない。評価は割れている。Thoughtworks は2026年4月に Assess（試す価値を評価する段階）とし、複数の個人の記事は「文書が多く、レビューの負担が大きく、小さな変更には過剰」と述べる。一方、**効果を示す独立した定量データは見つからず**、反証側の定量データも1件の観察研究と1件の個人実験にとどまる。**組み込み・C 言語での Spec Kit の事例は、公式にも日本語の記事にも見つからなかった**。勉強会資料は、「何ができるか」を最新版の仕様で示し、「効果は未検証で、中規模の新機能に向く」と書くのが、調査結果に最も忠実である。

なお本調査は、原文を取得して確認した事実と、検索結果や WebFetch の要約だけの事実を区別している。各節の末尾と最後の表に、未確認の項目を示す。GitHub の API は 403 で使えず、リリースノートの本文とスター数のライブの値は確認できなかった。

## 公式の定義は3つあり、「実験」の位置づけが残る

README は Spec Kit を「AI コーディングエージェントに、構造化されたプロセス、再利用できるテンプレート、記録される成果物を与えるオープンソースのツールキット」と説明する（原文は "an open source toolkit that gives AI coding agents structured processes, reusable templates, and documented outcomes"）。仕様駆動開発（SDD）の定義は、README では "Define what to build and why, then turn the specification into a plan, tasks, and working code." の1文である ([README](https://github.com/github/spec-kit/blob/main/README.md))。公式ドキュメントの「How to understand Spec-Driven Development」は、"specifications become executable"（仕様が実行可能になる）という思想を述べ、中身を、意図駆動、豊かな仕様の作成、一発ではなく多段階の洗練、高度な AI モデルへの依存、の4つにまとめる ([docs/how-to/sdd.md](https://github.com/github/spec-kit/blob/main/docs/how-to/sdd.md))。方法論の文書 `spec-driven.md` は、"Specifications don't serve code—code serves specifications." と最も強く言い切る ([spec-driven.md](https://github.com/github/spec-kit/blob/main/spec-driven.md))。**GitHub が単一の文で与えた「公式の定義」は見つからなかった**。資料で1つ引くなら、手順を表す README の1文が最短で、思想を表す `how-to/sdd.md` の1文が最も伝わる。

2025年9月2日の GitHub Blog は、Specify（何を、なぜ作るか）、Plan、Tasks、Implement の4段階で紹介し、Copilot、Claude Code、Gemini CLI で動くと述べた ([GitHub Blog](https://blog.github.com/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/)。WebFetch の要約で、引用符内のみ原文)。同月の Microsoft Developer Blog は "GitHub Spec Kit is an experiment" と書く ([Microsoft Developer Blog](https://developer.microsoft.com/blog/spec-driven-development-spec-kit/))。この「実験」の語は今も一部に残り、`how-to/sdd.md` に "Experimental Goals" の節がある。ただし README 本文には現在この節がなく、SUPPORT.md は "under active development and maintained by GitHub staff and the community" と述べるだけで、製品としての保証（SLA、価格）を示す記述は見つからなかった ([SUPPORT.md](https://github.com/github/spec-kit/blob/main/SUPPORT.md))。資料では「GitHub が公開するオープンソースのツールキット」と書くのが安全である。作成元の表記は、GitHub Blog が "our new open sourced toolkit"、2026年6月10日の Microsoft Developer Blog が "created by Microsoft"（WebFetch の要約）と食い違う ([Microsoft Developer Blog](https://developer.microsoft.com/blog/spec-driven-development-ai-native-engineering/))。リポジトリは GitHub の組織で、著作権表示は GitHub, Inc. である。

規模と更新の速さは、公式の記録から確認できる。タグは v1.0.0（2026年8月21日）から v1.5.1 まで進み、9月から12月は約3日に1回のペースでリリースされた ([CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md))。スターはメンテナーの月次記録で、2月末の約7.1万、8月初の124,655、10月29日の143,888、**12月4日の約153,800**（フォーク約13,800）と増えた ([newsletters/2026-November.md](https://github.com/github/spec-kit/blob/main/newsletters/2026-November.md))。公式ドキュメントのトップは "147K+ stars"、"320+ Contributors"、"186 Community extensions" を示すが、更新が遅れている ([docs/index.md](https://github.com/github/spec-kit/blob/main/docs/index.md))。リポジトリのページ（検索結果の要約）には 156.2k とあり、12月19日の値は**未確認**である。スターは関心の指標で、利用の実態を示さない。GitHub 公式の利用者数やダウンロード数も見つからず、Stack Overflow Developer Survey 2026 に SDD や Spec Kit の項目を確認できなかった（本文は未確認）。

対応エージェントは、公式ドキュメントのトップで "43 integration options — 41 coding-agent integrations, plus `generic` ... and `none`" とされる。GitHub Copilot（キー `copilot`）、Claude Code、Codex CLI、Gemini CLI、Cursor、Kiro CLI などが含まれる ([docs/integrations/index.md](https://github.com/github/spec-kit/blob/main/docs/integrations/index.md))。2025年9月は3つだったので、1年弱で大きく広がった。ロードマップは、公式の README とドキュメントに記述がない。確定している予定は、v1.5.1 の変更履歴にある「次のマイナーリリースで PowerShell 7 以上が必須になる」だけである ([CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md))。

## 9つのコマンドは、必須の鎖と任意の品質ゲートに分かれる

最新版のコマンドは9つである。公式の順序は `constitution → specify → clarify → plan → checklist → tasks → analyze → implement → converge` で、公式は "only `/speckit.specify` is strictly required before `/speckit.plan`" と述べる ([docs/reference/agentic-sdd.md](https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md))。clarify、checklist、analyze は任意の品質ゲートである。ただし tasks のコマンド定義は `plan.md` と `spec.md` を必須入力にするので、実質の必須の鎖は specify → plan → tasks → implement である ([templates/commands/tasks.md](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md))。Quick Start は、小さな機能向けの短い経路（specify → plan → tasks → implement → converge）と、本番向けの完全な経路を示し、constitution は両方の前にプロジェクトごとに1回実行するとする ([docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md))。

| コマンド | 役割 | 区分 |
| --- | --- | --- |
| constitution | プロジェクトの原則を `.specify/memory/constitution.md` に作成・更新する | プロジェクトごとに1回 |
| specify | 自然言語の説明から `spec.md` を作成する。何を・なぜ作るかに集中し、技術スタックは書かない | 必須 |
| clarify | 最大5問の質問をし、回答を `spec.md` に追記する（旧名 `/quizme`） | 任意 |
| plan | `plan.md` と、`research.md`、`data-model.md`、`contracts/`、`quickstart.md` を作成する | 必須 |
| checklist | 要件の品質を確認する `checklists/<名前>.md` を作成する（「要件の単体テスト」） | 任意 |
| tasks | `tasks.md` を作成する。Setup、Foundational、ユーザーストーリーごと、Polish の順 | 必須 |
| analyze | `spec.md`・`plan.md`・`tasks.md` の矛盾と抜けを報告する。**読み取り専用**。constitution との矛盾は常に CRITICAL | 任意 |
| implement | `tasks.md` を依存順に実行する。未チェックのチェックリストがあると続行を尋ねる | 必須 |
| converge | 実装を仕様・計画・タスクと照合し、不足を `tasks.md` に追記する（append-only）。2026年6月に追加 | 実装の後 |

出典は [docs/reference/agentic-sdd.md](https://github.com/github/spec-kit/blob/main/docs/reference/agentic-sdd.md) と [templates/commands/](https://github.com/github/spec-kit/tree/main/templates/commands) の各定義（原文確認済み）である。作成されるファイルは、機能ごとのフォルダ `specs/<番号>-<短い名前>/` に集まる。spec.md の見出しは、User Scenarios & Testing（優先度 P1〜P3 のユーザーストーリー、Given/When/Then）、Edge Cases、Requirements（FR-001〜）、Success Criteria（SC-001〜）、Assumptions である ([templates/spec-template.md](https://github.com/github/spec-kit/blob/main/templates/spec-template.md))。曖昧な点は `[NEEDS CLARIFICATION]` として最大3つ残り、質問で解消される。plan.md は Technical Context と Constitution Check（ゲート）を持つ ([templates/plan-template.md](https://github.com/github/spec-kit/blob/main/templates/plan-template.md))。`contracts/` は外部に公開するインターフェースの契約で、内部だけのプロジェクトでは省略する。公式の例は API、CLI、ライブラリの公開 API、パーサーの文法などで、**C のヘッダや通信仕様を書く例は原文にない**。

`specify init` の実測（main の 1.5.2.dev0、2026年12月19日）では、作成されるのは `.specify/`（constitution、テンプレート5つ、スクリプト、ワークフロー定義）と `.github/skills/speckit-*/SKILL.md`（9つ）だけで、`specs/` も `.git/` も作られない。`specs/` は `/speckit-specify` が作る。現在の機能は Git のブランチではなく `.specify/feature.json` で決まり、Git の初期化とブランチ作成は、opt-in の git 拡張（`specify extension add git`）の役割になった ([docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)、[extensions/git/extension.yml](https://github.com/github/spec-kit/blob/main/extensions/git/extension.yml))。生成物の中身は、テンプレートとコマンド定義の原文から記録したもので、エージェントを実行して得た実例のファイルは取得していない。

人の確認は、**仕組みとして強制されるものが少ない**。公式は "Invoke each `/speckit-*` skill separately ... and review the result before moving to the next step." と運用で求める ([docs/quickstart.md](https://github.com/github/spec-kit/blob/main/docs/quickstart.md))。コマンドの定義で止まるのは、specify の質問への回答、clarify の質問、implement 前のチェックリストの未確認の3つである。承認のゲート（approve / reject）があるのは、workflow 機能（`specify workflow run speckit`）の spec の後と plan の後の2か所だけで、tasks の後と implement の前にはない ([docs/workflows/overview.md](https://github.com/github/spec-kit/blob/main/docs/workflows/overview.md))。ゲートの verdict を入力で渡す自動承認もできる。したがって「AI がほぼ自律で進め、人は節目で承認する」運用とは異なり、基本は人が1コマンドずつ実行する運用である。

拡張の仕組みは、拡張（コマンドや連携を足す）、プリセット（テンプレートと用語を差し替える）、プロジェクト内の上書き（`.specify/templates/overrides/`）、ワークフロー、バンドルの5つで、選び方の表が公式にある ([docs/how-to/customization.md](https://github.com/github/spec-kit/blob/main/docs/how-to/customization.md))。コミュニティの拡張は、公式サイトで "Over 130 community extensions ... from 70+ authors"、ニュースレターでは205と、数え方が異なる。公式は "A catalog listing is not an audit or endorsement." と明記している ([Community overview](https://github.github.io/spec-kit/community/overview.html))。組み込み向けに C 言語の Technical Context や MISRA C の遵守を constitution やプリセットに書く案は考えられるが、公式の例は確認しておらず、推測である。

### 古い記事と最新版で違う点

2025年9月の記事の手順をそのまま使うと、最新版で動かない。確認した差を表にまとめる。いずれも [CHANGELOG.md](https://github.com/github/spec-kit/blob/main/CHANGELOG.md) と現行の docs の原文による。

| 項目 | 古い記事の説明 | 最新版（2026年12月） | 変わった時期 |
| --- | --- | --- | --- |
| 初期化のオプション | `specify init --ai copilot` | `specify init <名> --integration copilot`。1.5.1 では `--ai` は `No such option`（実機確認） | 2026年4〜5月ごろに deprecate |
| Copilot 向けの配置 | `.github/prompts/*.prompt.md` と `.github/agents/*.agent.md` | `.github/skills/speckit-<コマンド>/SKILL.md`。旧形式は `--integration-options="--commands"` のときだけ | 0.16.0（2026年8月5日）で既定に |
| 呼び出しの表記 | `/speckit.specify`（ドット） | Copilot の既定は `/speckit-specify`（ハイフン）。docs はドット表記を参照用に使う | 0.16.0 |
| ブランチの作成 | `/speckit.specify` で自動的に `001-xxx` が作られる。init が Git を初期化する | 自動では作られない。必要なら git 拡張を入れる。機能は `.specify/feature.json` で特定 | 0.10.0（2026年6月9日） |
| Git 環境変数 | Git なしでは `SPECIFY_FEATURE` を設定する（Microsoft Learn） | `feature.json` に記録。`SPECIFY_FEATURE_DIRECTORY` で上書き | 2026年6月以降 |
| constitution の反映 | constitution の変更がテンプレートに反映される | テンプレートを書き換えない。plan・tasks・analyze が実行時に読む | 2026年 #3790 |
| 実装の後の確認 | なし（implement で終わる） | `/speckit-converge` で照合し、不足を tasks に追記する。Converged まで繰り返す | 0.11.2（2026年6月18日） |
| タスクの Issue 化 | コアの `/speckit.taskstoissues` | コアから削除。任意の `github` 拡張の `speckit.github.taskstoissues` | 1.3.0（2026年11月3日）で削除 |
| Windows の PowerShell | 記載なし | 5.1 は非推奨。次のマイナーで PowerShell 7 以上が必須。`--script py` もある | 1.5.0〜1.5.1（2026年12月） |
| 対応エージェント | Copilot、Claude Code、Gemini CLI の3つ | 43件 | 2026年10月に43件 |

ブランチの自動作成の記述は DevelopersIO（2025年9月30日）にもあり ([DevelopersIO](https://dev.classmethod.jp/articles/spec-driven-development-with-github-spec-kit/))、2026年6月より前の記事には当てはまらない。0.10.0 より前の挙動を旧版で再現して確かめてはいない（CHANGELOG の記述による）。constitution を実行せずに specify を実行した場合の動作も未確認である。

## Copilot では、スキルとして VS Code と Copilot CLI の両方で呼ぶ

最新の手順は、`uv tool install specify-cli`（PyPI。Python 3.11 以上と uv または pipx が必要）で CLI を入れ、`specify init my-project --integration copilot` で初期化する、である ([README](https://github.com/github/spec-kit/blob/main/README.md)、[docs/installation.md](https://github.com/github/spec-kit/blob/main/docs/installation.md))。既存のリポジトリでは `specify init --here --force --integration copilot` で、アプリのコードは書き換えず、`.specify/` とスキルが追加される。PyPI からの導入には Git が不要で、社内の PyPI ミラーとオフラインの導入手順（`docs/install/air-gapped.md`）もある。プロキシの設定を述べた公式の記述は見つからなかった。specify-cli 1.5.1 の実機確認では、`.github/skills/speckit-*/SKILL.md` の9つが作られ、`.vscode/settings.json`、`.github/prompts/`、`.github/agents/` は作られなかった（`--commands` を付けると、これらが作られる）。この確認は、`pip install specify-cli` で 1.5.1 を入れて行ったもので、Copilot にサインインしていないため、**Chat ビューと Copilot CLI で実際にスキルが動く様子は確認していない**。

呼び出しは、公式ドキュメントが「Invoke them in the agent's chat as `/speckit-specify`... These are agent skills, not terminal commands.」と述べる ([docs/integrations/copilot.md](https://github.com/github/spec-kit/blob/main/docs/integrations/copilot.md))。ターミナルのコマンドではなく、チャットで実行する点は、読む人が最初につまずきやすい。Copilot CLI も公式に対応し、スキルの置き場所として `.github/skills` を読む ([GitHub Docs: Adding agent skills for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills))。VS Code もワークスペースの `.github/skills/` を検出するので ([VS Code Docs: Agent Skills reference](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference))、**同じスキルのファイルを両方で共有できると読める**。ただし、Spec Kit の公式ドキュメントに「共有できる」と書いた箇所はなく、推測である。Spec Kit 側に、Agent モードの指定や VS Code の最低版の条件の記述は見つからなかった。

旧形式（`*.prompt.md`）への移行は、VS Code の動きと符合する。VS Code Docs は、Local ハーネスを2027年2月に削除する予定で、Copilot ハーネスは `*.prompt.md` を読み込まない、プロンプトファイルはスキルに変換する、と述べる ([VS Code Docs: Migrate customizations](https://code.visualstudio.com/docs/agent-customization/migrate-customizations)。ページの日付表示は 2026年12月15日)。Spec Kit は2026年8月に既定をスキルへ変えた。ただし CHANGELOG の1行からは、VS Code の旧機能化が理由だったかは読み取れず、PR の議論も読んでいない。**`--commands` で作った `.prompt.md` は新しいハーネスで使えない可能性が高い**（推測）。

Copilot 固有の留意点は3つある。スキルは既定でモデルも自動で読み込めるため、`--integration-options="--no-model-invocation"` で手動実行のみにできる（ただし完全なブロックではない）。workflow 機能で Copilot CLI を自動実行すると、既定で `--yolo` が付き、ツールやパスの承認なしに動く（`SPECKIT_COPILOT_ALLOW_ALL_TOOLS=0` で止める）。Windows では PowerShell 7 以上が要る ([docs/integrations/copilot.md](https://github.com/github/spec-kit/blob/main/docs/integrations/copilot.md))。Issue 連携は `github` 拡張の `taskstoissues`（Git と GitHub MCP サーバーが必要）で、Copilot の cloud agent に割り当てる公式の手順は見つからなかった。モデルの選択、トークンの消費、コストを述べた公式の記述も見つからなかった。

Microsoft Learn の中級モジュール「Implement spec-driven development using the GitHub Spec Kit」（13ユニット、ブラウンフィールド、VS Code と Copilot）は、2026年10月28日に更新されたが、ユニット3（更新日2026年7月3日）は `specify init --ai copilot` と `.github/prompts/` を説明している ([Learn ユニット3](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/3-examine-github-spec-kit))。**社内勉強会でこのモジュールを紹介するなら、手順は最新版の公式ドキュメントに読み替える必要がある**。GitHub Docs と VS Code Docs には、Spec Kit の記述は見つからなかった。

VS Code の標準の Plan エージェント（`/plan`）との関係は、公式が述べていない。Plan エージェントは、コードの変更前に計画を作成し、レビューして承認する機能である ([VS Code Docs: Planning](https://code.visualstudio.com/docs/agents/planning))。Spec Kit は、仕様・計画・タスクをファイルとして作成し、リポジトリで管理する点が異なる、と考えられるが、これは推測で、公式の比較は見つかっていない。Plan エージェントが計画をファイルに保存するかも未確認である。

## 評価は割れ、効果を示す独立した定量データはない

否定的な評価は、実際に使った技術者の個人の記事に目立つ。Birgitta Böckeler（Thoughtworks）は2025年10月、Spec Kit について "created a LOT of markdown files for me to review"、中規模の機能に "felt like overkill"、既存のクラスの重複を作成して "the agent ultimately ignored the notes" と書き、Spec Kit を spec-first にとどまると位置づけた ([Understanding Spec-Driven-Development](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html))。Colin Eberhardt（Scott Logic）は2025年11月26日、同じ機能を実装して、Spec Kit ではエージェントの時間が33.5分、レビューが約3.5時間、Markdown が2,577行（コード689行）かかり、通常の進め方（エージェント約8分、コードレビュー15分）の**約10倍遅い**と報告し、"I don't consider it a viable process" と結論した ([Scott Logic](https://blog.scottlogic.com/2025/11/26/putting-spec-kit-through-its-paces-radical-idea-or-reinvented-waterfall.html)。WebFetch の要約で、表の数値は原文での再確認が必要)。Matthew Wilson（Instil）は2026年6月19日、コストが plan mode の「several multiples」で、"Plan mode does the job." と書いた。ただし、公開 API や ADR のように長く残る仕様は、コストに見合いうると認める ([Instil](https://instil.co/blog/spec-driven-development-is-dead-long-live-plan-mode))。日本でも、ログラスの Masaki が2025年10月8日、新規事業チームで試し、「開発スピードの向上は感じられませんでした」「ドキュメントのレビューにかけた時間とコードの品質の向上が見合っていない」と書き、plan の段階だけで5つ以上の文書ができ、整合の確認に1〜2時間かかったと述べた ([Zenn](https://zenn.dev/loglass/articles/0bbe0d693594f1))。「ウォーターフォールへの逆戻り」という批判は、Eberhardt の題名と本文にある。ただし反論として、エージェントでは仕様の修正と再生成が安いという主張が二次情報にあるが、原文は確認していない。

肯定的な報告は、限られた場面に集中する。Thoughtworks Technology Radar Vol.35（2026年4月15日）は Spec Kit を Assess とし、複数のチームがブラウンフィールドで試行し、constitution がエージェントをアーキテクチャの境界内に留める助けになり、**経験のあるエンジニアほど価値が大きい**一方、冗長な Markdown の出力、指示の肥大化とコンテキストの劣化があると述べる ([Radar: GitHub Spec Kit](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit)。要約。現行の版には載っていない)。ログラスは、生成コードの品質が上がり、各段階で文書を直すとエッジケースが見つかると述べた。「小さな変更には重い」は、Böckeler、Eberhardt、GitHub Discussion #1784、研究（下記）が独立に一致する。

研究は少ない。Brenn Hill は ESEM 2026 で、119の公開リポジトリの88,052件のプルリクエストを分析し、仕様に当たる成果物（大半は Issue への参照）がある場合も、欠陥の混入に差がない（-0.6pp、p=0.133）と報告した。ただし SDD ツールの出力をコミットしたリポジトリは標本に含まれず、"SDD tool adoption itself remains untested" と限界を認めている ([LIPIcs ESEM 2026](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84))。Agarwal らは、実務者21人のインタビューと73,030リポジトリの仕様ファイルの分析から、SDD は主に新機能で選択的に使われ、エージェントの挙動は信頼できるようになるが、計画とレビューのコストが上がると報告した ([arXiv 2608.25202](https://arxiv.org/abs/2608.25202)。abstract のみ確認)。**Spec Kit そのものの生産性や手戻りを測った研究は見つからなかった**。Microsoft Developer Blog（2026年6月10日）は、ブラウンフィールドの案件で新しい資産の種類の追加が2〜3週間から数日になったと述べるが、1件の記述で、条件と測定方法は未確認である。直近3か月（2026年9〜12月）の個人の使用記は確認できず、2025年11月や2026年6月の批判が、1.0 以降の版で今も成り立つかは未確認である。公式の改善としては、2026年6月以降にバグ修正とアイデア評価の入口を足し、README が "independent entry points, not mandatory phases" と述べるが、レビュー負担の軽減を示す一次情報は見つからなかった。

仕様駆動開発の水準の整理として、Böckeler は spec-first（仕様を先に書く）、spec-anchored（完了後も仕様を保つ）、spec-as-source（仕様が主な成果物で、人はコードを触らない）の3つに分け、Spec Kit を spec-first のみと見る ([Böckeler](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html))。ただし公式の `persisting-specs` は、完了後の `specs/` の扱いを、flow-forward、flow-back、living spec、constitution-only の4つのモデルから選ぶチームの取り決めとし、"None is the default" と述べる ([Persisting Specifications](https://github.github.io/spec-kit/how-to/persisting-specs.html))。

ほかのツールとの違いは、段階と成果物で整理できる（Kiro 以外は README の要約のみで、各ツールの1.0 以降の履歴は未確認）。

| ツール | 段階 | 成果物 | 特徴 |
| --- | --- | --- | --- |
| Spec Kit | constitution、specify、plan、tasks、implement、converge ほか | `spec.md`、`plan.md`、`tasks.md` など複数 | 段階が最も多い。エージェント非依存（43件） ([README](https://github.com/github/spec-kit/blob/main/README.md)) |
| Kiro（AWS） | Requirements → Design → Tasks | `requirements.md`、`design.md`、`tasks.md` の3ファイル | Böckeler はレビューしやすいと評価 ([Kiro Docs](https://kiro.dev/docs/specs/)) |
| OpenSpec | explore、propose、apply、archive | 変更ごとの `openspec/changes/<名>/`。archive で仕様を更新 | 軽さが売り。README は Spec Kit を "Thorough but heavyweight" とする（競合の記述） ([OpenSpec](https://github.com/Fission-AI/OpenSpec)) |
| BMAD-METHOD | 役割ごとのエージェント。Fast Lane と Full Depth | `_bmad-output/` | アジャイルの役割を AI に割り当てる ([BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)) |
| Tessl | 仕様の配布が中心 | Spec Registry（オープンベータ） | Framework の現状は確認できなかった ([Tessl](https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry/)。検索結果の要約) |

エージェント標準の計画機能（plan mode）との違いは、「plan mode で十分」（Wilson）と、「plan mode は how だけで、what と評価基準がない」という反論があるものの、後者は二次情報の個人のブログの要約のみで、制御された比較はない。Claude Code、Codex、Cursor の計画機能の公式ドキュメントは確認していない。各社が Spec Kit との違いを公式に説明した記述は見つからなかった。

## 実務の適用：既存コードには公式の手順があるが、組み込みの事例はない

既存コードベースへの導入には、公式ガイドがある。要点は、レビューできるブランチで `specify init --here --force --integration <キー>` を実行し、"It does not rewrite your application or infer specifications for existing behavior." と明示し、最初の機能として「既存システム全体の文書化」を勧めず、範囲の限られた1つの変更から始める、である ([How to adopt Spec Kit in an existing project](https://github.github.io/spec-kit/how-to/existing-projects.html)。ページの日付表示なし)。constitution には、すでに成り立っている原則だけを書き、"Do not invent standards merely to fill the constitution template." とする。**既存コードを仕様に変換する公式の機能はない**。コミュニティの拡張 Brownfield Bootstrap（個人1名の保守、スター76、GitHub と無関係と表示）が `scan`、`migrate` を提供するが、公式は拡張を監査していない ([Brownfield Bootstrap](https://speckit-community.github.io/extensions/brownfield))。公式の brownfield の walkthrough は3件（C# の約30万行、Java の約42万行、NASA の Go・React）で、すべて公式ドキュメントの運営者のリポジトリにある ([Community walkthroughs](https://github.github.io/spec-kit/community/walkthroughs.html))。**C / C++ の例はない**。旧来のウォーターフォールの要求仕様書、基本設計書、詳細設計書と、`spec.md`・`plan.md`・`tasks.md` を対応づけた記事も見つからなかった。日本語の記事は、spec を「何を作るか」、plan を「どうやって作るか」と説明する（DevelopersIO、Zenn）。

組み込み・C 言語は、**Spec Kit を使った事例が公式、英語、日本語のどれにも見つからなかった**。「Spec Kit 組み込み ファームウェア C言語」の日本語検索も該当なしだった。仕様駆動開発一般の組み込み向けの記事は、検索結果の要約で、Espressif の ESP-IDF ワークショップ（ハードウェアインターフェースが明確なので向く、という趣旨）と、Design News の Jacob Beningo の記事（Spec Kit を例に挙げる）がある。いずれも原文は未確認で、日付も不明である。データシート、レジスタ仕様、実機依存のテストを Spec Kit が扱うかも、公式ガイドに記述がなかった。つまり、読む人の部門に当てはめる根拠は「公式の brownfield ガイド」と「Thoughtworks が主に brownfield で試行した」ことだけで、組み込み特有の実績はない。

チーム運用は、公式が `specs/` の扱いを取り決めに委ねる。Microsoft Learn の教材は、1機能1ブランチ、spec をコミットしてレビューしてから plan、tasks に進む、プルリクエストで spec の受け入れ基準・plan との整合・constitution への適合を確認する、要件変更は spec を先に更新してコード変更と別のコミットにする、constitution の維持担当者を決める、と述べる ([Scale spec-driven development for team collaboration](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/10-scale-spec-driven-development-team-collaboration)。更新日2026年7月3日。製品の教材であり、事例ではない)。公式の evolving-specs は、"Core has no dedicated command that automatically reconciles differences among `spec.md`, `plan.md`, and `tasks.md`." と述べ、要件の変更は spec を直して plan と tasks を再生成する ([docs/how-to/evolving-specs.md](https://github.com/github/spec-kit/blob/main/docs/how-to/evolving-specs.md))。複数人の並行開発での spec のコンフリクトの扱いは、確認できなかった。

日本での利用は、記事が**2025年9〜10月に集中**し、直近3か月の日本語の事例、発表資料、書籍は確認できなかった。確認した記事は、DevelopersIO（2025年9月30日。Spec Kit 0.0.54、小さな Flask の API、過剰な実装になりやすく、応答時間の基準など未解決の項目に人の判断が要る）、Zenn の長澤（2025年9月5日。`--here` で導入でき、同名ファイルの上書きに注意）、Zenn のほっぺ（2025年9月24日。日本語の成果物が文字化けし、各コマンドに「文字化けを検証し、修正する」を足して解決）、ログラス（前述）である ([DevelopersIO](https://dev.classmethod.jp/articles/spec-driven-development-with-github-spec-kit/)、[長澤](https://zenn.dev/crafkaz/articles/0de7d05119659f)、[ほっぺ](https://zenn.dev/seo/articles/b66b99f2560b0f))。文字化けは0.0.x 時代の報告で、最新版で再現するかは未確認である。日本語で spec を書かせる公式の設定は見つからず、公式サイトは言語のローカライズのプリセットがあると述べるが、日本語のものは確認していない。

日本語での呼び方は定まっていない。「仕様駆動開発」は、DevelopersIO、ログラス、サーバーワークスなどの題名で使われ定着しているが、Zenn（長澤）は「仕様書駆動」と書く。spec は「仕様」「仕様書」「機能仕様書」、plan は「実装計画」または「どうやって作るか」、tasks は「タスク」「実装タスク一覧」である。constitution は訳語が定まらず、DevelopersIO は「構成」または「憲法」と書き、ログラスとほっぺは英語のまま扱う。clarify の日本語の呼び方は、確認した記事に出てこなかった。「プロジェクト原則」の用例も見つからなかった。この語は、勉強会で constitution をどう呼ぶか（英語のまま、または「憲法」）を、資料の作成側で決める必要があることを示す。

## 資料に向けた示唆

この調査から、勉強会の資料に関わる判断を4つに整理できる。第1に、Spec Kit は「GitHub が公開し、活発に更新される実験的なオープンソース」であり、評価は「効果は未検証」と書くのが正確である。独立した定量データは、肯定にも否定にもない。第2に、手順は最新版の公式ドキュメントで書く必要がある。古い記事と Microsoft Learn のユニット3は `--ai`、`.github/prompts/`、`/speckit.*`、自動のブランチ作成を説明し、最新版と合わない。第3に、読む人の部門に近い根拠は、brownfield の公式ガイドと、「小さな変更には重く、中規模の新機能と既存コードへの追加に向く」という複数の独立した指摘である。組み込み・C の事例は見つからなかったので、「事例がない」ことを資料に書くか、書かないかを決める必要がある。第4に、Spec Kit の人の確認はコマンドごとの運用が基本で、強制のゲートは workflow 機能の2か所だけである。「AI 駆動開発（AI が自律、人が監督）」の例として示すときは、この点が定義と異なる。

### 確認の状況（資料に書く前に原文で確かめること）

| 項目 | 状況 |
| --- | --- |
| 2026年12月19日のスター数・フォーク数・コントリビューター数 | 未確認（API が 403。12月4日の約153,800と、検索の要約の156.2k がある） |
| GitHub Blog（2025年9月2日）、Microsoft Developer Blog（2026年6月10日）の引用 | WebFetch の要約のみ。原文の語順は未確認 |
| Eberhardt の表の数値、Thoughtworks Radar の引用、Agarwal らの本文 | 要約または abstract のみ |
| 1.5.1 のタグでの `specify init` の結果 | main（1.5.2.dev0）の実測。1.5.1 の PyPI 版でも Copilot の構成は同じ（実機確認） |
| Copilot の Chat ビューと Copilot CLI での実行 | 未実施（サインインできない）。スキルが `/` メニューに出ることは未確認 |
| EPAM、Peerlist、Asana、FIXER、Espressif、Design News、サーバーワークス、楽天、@IT | 検索結果の要約のみ。原文未確認（本報告では事実として使っていない） |
| 組み込み・C 言語、定量的な効果、2026年9〜12月の事例（日本語を含む） | 見つからなかった |
| Thoughtworks Radar の Vol.36 以降の位置づけ、Stack Overflow 2026 の SDD の項目 | 未確認 |
| `converge` の実際の動作、1.0 以降でのレビュー負担やトークン消費の改善 | 未確認 |
