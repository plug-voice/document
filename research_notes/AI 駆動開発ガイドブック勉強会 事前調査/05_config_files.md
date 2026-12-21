# AI エージェント設定ファイルと、権限・サンドボックス・フックの設定（調査日 2026-12-21）

取得方法の注意: WebFetch は小型モデルによる要約付きの取得で、原文の完全な転記ではない。引用符内の英文は取得結果に引用として現れたもの。ガイドブックは PDF の抽出テキスト（guideline_01.txt）から転記した。設定項目名は公式ドキュメントの現在のページで確認したが、既定値や許容値まで確認できなかった項目は「確認できなかった」と書く。ガイドブックの略称: 「GB」。出典 URL: https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf

## 1. ガイドブックの記述の整理（節番号と原文）

### Takeaway
GB は、設定ファイルを「AI の挙動を組織の方針に沿わせる最初の統制点」としつつ、「AI が必ず従うことを保証するものではない」と明記し、守らせたい操作は権限・サンドボックス・フックで技術的に制限する、という二層で書いている。ツール別の記述は Claude Code が最も詳しく、GitHub Copilot は載っていない（表26は Claude Code、Gemini CLI、Codex CLI だけ）。

### Cited Findings
- 2.1.1「なぜ設定ファイルが重要か」。AI コーディングエージェントは「リポジトリに置いた設定ファイル（AGENTS.md・CLAUDE.md・GEMINI.md 等）を作業の開始時に読み込み、プロジェクト固有のルールを踏まえて作業する。設定ファイルは、AI の挙動を組織の方針に沿わせる最初の統制点である。」利点は3つ：(1) チーム内で AI の活用方法がばらつくことを防ぎ、方針を明文化・合意する土台になる、(2) ビルド・テストの方法、コーディング規約、セキュリティの基本ルール（シークレットを出力しない、SQL をパラメータ化する等）を AI に示せる、(3) 作業の開始時に指示として読み込まれるので、共通ルールを継続的に反映できる — [GB 2.1.1](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- 2.1.1 の限界。「ただし、設定ファイルは AI への指示（文脈）であり、AI が必ず従うことを保証するものではない。行わせてはならない操作は、ツールが強制する権限設定・サンドボックス・フックにより技術的に制限する」。また「設定ファイルの仕組み（ファイル名、読込みの方法、効果的な書き方等）は、ここ 1 年ほどの間にも大きく変わってきており、今後も変わることが見込まれる」ので、公式ドキュメントで最新を確認し、定期的に見直す — GB 2.1.1
- 2.1.2「運用上の原則」の8項目（要旨。原文の語を残す）
  1. 指示の正本は一つ。複数ツールなら AGENTS.md を正本とし、CLAUDE.md・GEMINI.md からは読込み（import）で参照。同じ内容を複数ファイルに書き写さない（1.7.3 の Single Source of Truth）
  2. 記載は 200 行未満を目安。「設定ファイルが長大になると、AI が個々の指示を守らなくなる原因となる」。特定ディレクトリだけの指示はパス別のルールへ、複数手順の作業は Skills 等の「必要な時だけ読み込まれる手順書」へ分ける。「この記載を削除したら AI が誤るか」を確認し、誤らないなら削除
  3. 問題が起きたら「注意すること」のような抽象的記載ではなく、具体的な手順・禁止事項として追記。「守られない指示に強調語を加えても効果は小さいため、記載を短くするか、フック・権限ルールで技術的に担保する」
  4. 重要なロジック（コスト計算・認証・アクセス権限等）は、変更前の確認手順を明記
  5. 設定ファイルはリポジトリで管理し、変更はプルリクエストのレビューを経て反映
  6. 定着した決まりは個人の記憶・設定に置かず、組織管理リポジトリの設定ファイルに書く。個人用設定（CLAUDE.local.md 等）は Git 管理外とし、チームの決まりを置かない
  7. 設定には組織・利用者・プロジェクトの単位があり優先関係はツールにより異なる。組織として必ず適用する設定（権限・サンドボックス・フック・許可する MCP サーバー等）は、管理者が配布する管理用の設定として、利用者が上書きできない形で適用
  8. 外部から取得したリポジトリの設定ファイル・フック・MCP の設定・Skills 等には悪意ある指示が含まれる可能性があるので、内容を確認してから利用（2.3.3 の「外部から取得した設定の確認」参照）— GB 2.1.2
- 表26「ツール別の設定ファイル」（原文の内容）— GB 2.1.3
  - 共通：AGENTS.md（指示の正本）。各ディレクトリに配置でき、近いものが優先
  - Claude Code：CLAUDE.md（又は .claude/CLAUDE.md）、個人用は CLAUDE.local.md。パス別は .claude/rules/*.md（YAML フロントマターの paths で対象指定）。AGENTS.md の読込み方法は版・設定により異なるので公式を確認。「CLAUDE.md・CLAUDE.local.md がある場合は AGENTS.md は読み込まれないため、CLAUDE.md を使用する場合は、@AGENTS.md を記載し、共通の指示を参照させる」
  - Gemini CLI：GEMINI.md（ユーザー全体は ~/.gemini/GEMINI.md）。各ディレクトリの GEMINI.md。settings.json の context.fileName で AGENTS.md を読み込める。GEMINI.md から @AGENTS.md でも読み込める
  - Codex CLI：AGENTS.md（ユーザー全体は ~/.codex/AGENTS.md）。各ディレクトリの AGENTS.md（近いものが優先）。標準で読み込む
  - 注記：「ファイル名・場所・読込みの方法は、各ツールの版により変わるため、公式ドキュメントで確認すること」
- 2.1.3 ①「最低限含めるべき内容（共通テンプレート。AGENTS.md の例）」の章立て（全文は GB p.50）：「概要」（目的1〜2文、扱う情報の区分、関連文書）、「構成・コマンド」（言語・実行環境、依存関係の導入、テスト、静的解析・SAST）、「テスト・品質」（機能追加は先にテストを書き失敗を確認してから実装＝TDD、不具合は再現テストから、テストのない既存コードは回帰テストを先に追加、リファクタはテストが通る状態で行い動作変更と分けてコミット、テスト名又はコミットに要件 ID、変更後はテスト・静的解析を全て実行し結果（失敗を含む）をプルリクエストに記載）、「セキュリティ」（認証情報・個人情報をコード・ログ・コミット・出力に含めない、SQL パラメータ化と境界での入力検証、認可の確認・出力エスケープ・エラーメッセージに内部情報を出さない、安全でない逆シリアライズや eval を使わない、暗号論的に安全な乱数、CRYPTREC に沿った暗号、プルリクエスト前に SAST）、「してはならないこと」（.env・認証情報を読む／コミットする、本番環境への接続・本番データの使用、人間が期待結果を確定したテストの変更（必要と考える場合は理由を報告）、承認なく依存関係を追加）、「作業を止める条件」（同じ失敗の繰り返し、仕様が曖昧、上記に反する操作が必要になった場合は止めて人間に確認）、「プルリクエスト」（変更の目的、AI を利用した範囲、実施したテストを説明に書く）— GB 2.1.3 ①
- 2.1.3 の解説：共通テンプレートは AGENTS.md として作成し、各ツールのファイルからはこれを読み込む。日本語で記載してよい。セキュリティ項目にセキュアコーディングの基本と SAST の実行を含めると、内製開発でも AI が生成するコードの水準をそろえやすい。停止ルールも記載（1.7.6）。テスト・品質の項目にテストを先に書くこと等を含めると TDD やテスト自動化を徹底しやすい（1.6.2）。言語・フレームワーク固有のルール（JavaScript の乱数関数等）はパス別のルールかプロジェクトごとに追記 — GB 2.1.3
- 2.1.3 ②：CLAUDE.md の例は「@AGENTS.md」と「## Claude Code 固有」の見出しだけ — GB 2.1.3 ②
- 2.1.3 ③「重要なロジックの変更前確認ルール（記載例）」：コスト計算・金額集計ロジックに触れる変更は、(1) 変更前後の計算値を代表データで比較、(2) 変更内容と影響範囲をユーザーに提示してから実装。本番環境への直接操作（DB 更新・メール送信等）は禁止で、staging での確認後、ユーザーの明示的な承認を得てから実施 — GB 2.1.3 ③
- 2.3.1「AI コーディングエージェント（自律実行モード）のリスクと制約」① 表29「自律実行の許可レベル」：読み込みのみ（情報収集・調査・提案生成）／読み込み＋ファイル書き込み（コード生成・修正。書き込み範囲をプロジェクトディレクトリ内に限定）／コマンド実行（ビルド・テスト実行等。テスト環境のみ、本番環境への直接実行は禁止）／判定の仕組みによる承認（分類器等が可否を判断。サンドボックス・権限ルールと組み合わせ、利用を認めるかは組織が判断）／（使用しない）全権限（確認・制限をすべて省略。組織の管理用の設定で無効化）。設定例の対応：読み込みのみ＝Claude Code の plan モード、Codex CLI の sandbox_mode = "read-only"。読み込み＋書き込み＝acceptEdits モードとサンドボックス、"workspace-write"。コマンド実行＝サンドボックスと権限ルール、"workspace-write"（通信は必要な場合のみ許可）と approval_policy = "on-request"。全権限＝bypassPermissions、danger-full-access は使用しない。「操作のたびに確認を求める設定では、無害な操作まで止まり、AI が別の方法を試すことで、かえって利用量や作業時間が増える場合がある」— GB 2.3.1 ①
- 2.3.1 ②「推奨される制約」（要旨）：本番 DB・シークレット・インフラ設定ファイルへの書き込み権限を付与しない／main・master への直接プッシュ権限を付与しない／一定規模を超える変更（例：10 ファイル又は 300 行）の前後に人のレビューポイント／フック・セキュリティ設定を無効化しない（やむを得ず一時的に無効化する場合は上長の承認を得て記録）／確認・制限をすべて省略するモードは使用しない／人が確認しない自動実行（CI・定期実行）では確認を求める設定が機能しないので、許可又は拒否のいずれかにし、権限を最小限、実行時間・利用料金の上限、外部への操作（push・投稿・送信）は自動実行から外す／ファイル削除、権限変更、外部送信・公開、デプロイ、課金を伴う操作、本番更新は実行前に人が承認する設定とし、「これらの制限は、AI への指示・設定ファイルに頼らず、サンドボックス・ネットワーク制御・権限設定等、AI 自身が解除できない技術的な措置により行う」／ログ・会話履歴の閲覧権限・保存期間・削除方法／エージェント用の認証情報は人のものと分け最小権限／本番の認証情報・データを開発環境及びエージェントから参照できないようにする／実行ログを残す — GB 2.3.1 ②
- 2.3.1 ③ 表30「プロンプトインジェクションのリスクと対策」：外部コンテンツに悪意ある指示→外部コンテンツをシステムプロンプトと混在させず、取得結果を「データ」として扱い指示と分離。AI が外部コンテンツの指示に従う→権限を最小限にし、外部コンテンツ取得後のツール呼び出しを人が承認する設定 — GB 2.3.1 ③。表31 の LLM06（過剰な権限）、LLM07（システムプロンプトの漏えい：設定ファイル・プロンプトに認証情報・接続情報を書かない。アクセス制御を設定ファイル・プロンプトの記載に頼らず権限設定・サンドボックスで担保する）も設定ファイルに関係 — GB 2.3.1 ④
- 2.3.2「権限・サンドボックスの設定（Claude Code の例）」冒頭：3つを組み合わせて技術的に制限する。(1) 権限ルール：ツール呼出しごとに拒否・確認・許可を定める。「ツールが強制し、AI の判断では変えられない」。(2) サンドボックス：AI が実行するシェルコマンドのファイルアクセスと通信を OS の機能で閉じ込める。Read・Edit・WebFetch 等はサンドボックスの対象外で権限ルールに従うため両方を組み合わせる。(3) フック：ツールの実行の前後に組織の確認処理を実行し、条件に合わない操作を止める。より強く隔離する場合はコンテナ・仮想マシン（実行環境のサンドボックス）。組織必須の設定は managed settings として配布し、利用者・プロジェクトの設定で緩められないようにする。配布できない環境では起動用コマンドで設定を渡す等。「他のツールを利用する場合も、同等の制限を行うことが望ましい」。サンドボックスは macOS・Linux・WSL2 で利用でき、ネイティブ Windows では利用できない — GB 2.3.2
- 2.3.2 ① プロジェクト共有の .claude/settings.json の例：permissions（defaultMode "default"、disableBypassPermissionsMode "disable"、deny に Read(./.env)・Read(./.env.*)・Read(./secrets/**)・Bash(curl *)・Bash(wget *)・Bash(git push *)・Bash(terraform apply *)・Bash(kubectl * --context=*prod*)、ask に Bash(git commit *)・Bash(rm *)、allow に Bash(npm run lint)・Bash(npm run test *)・WebFetch(domain:docs.python.org)）、sandbox（enabled true、failIfUnavailable true、allowUnsandboxedCommands false、filesystem.denyRead に ~/.aws ~/.ssh ~/.config/gcloud ~/.azure ~/.kube/config ~/.gnupg、network.allowedDomains に registry.npmjs.org・pypi.org・files.pythonhosted.org・github.com・api.github.com）、hooks（PreToolUse、matcher Bash、command で ${CLAUDE_PROJECT_DIR}/.claude/hooks/block-production.sh）、cleanupPeriodDays 90。解説：拒否のルールは確認・許可のルールより先に評価される。認証情報の場所はシェルコマンドは sandbox.filesystem.denyRead で、ツールは permissions.deny の Read で拒否。CLAUDE_CODE_SUBPROCESS_ENV_SCRUB は自動実行向けで端末では用いない。cleanupPeriodDays は会話記録の保存日数を組織の保存期間に合わせる — GB 2.3.2 ①
- 2.3.2 ② 管理用の設定（managed-settings.json）の例：disableBypassPermissionsMode "disable"、deny に Read(~/.aws/**)・Read(~/.ssh/**)、sandbox の enabled・failIfUnavailable・allowUnsandboxedCommands false。承認した MCP サーバーだけを使うなら allowManagedMcpServersOnly。「権限ルールで mcp__* を拒否すると、拒否が許可より先に評価されるため、承認したサーバーのツールも使えなくなる」。auto モードを認めるかは組織が判断し、認めない場合は managed で disableAutoMode に "disable" — GB 2.3.2 ②
- 2.3.2 ③ フックの例（block-production.sh）：stdin の JSON から jq で .tool_input.command を取り出し、`prod\.|production|--context[= ]?prod` に一致したら stderr にメッセージを出して exit 2（実行を止め、理由を AI に返す）。注記：「フックは補助的な対策である。文字列の一致では検出できない書き方や、スクリプト等による回避があり得るため、主な対策は、本番環境の認証情報をエージェントから参照できないようにすること」— GB 2.3.2 ③
- 2.3.2 ④「設定の考え方（共通）」：拒否・確認・許可は「操作を取り消せるかどうか」で分ける（取り消せない・外部に情報が出る操作＝強制 push、履歴の破棄、認証情報の読取り等は拒否、影響は大きいが戻せる操作＝ライブラリ追加等は確認、読み取るだけ・手元で完結する操作＝差分表示、テスト、静的解析等は許可）。コマンド引数を絞り込むルールは回避されやすいので、シェルの通信先・読取り範囲はサンドボックスで、ファイル読み書き・Web アクセスは権限ルールで制限。組織の統制には（ア）組織の設定だけを有効にし利用者・プロジェクトの設定を無視（Claude Code では allowManagedPermissionRulesOnly・allowManagedHooksOnly・allowManagedMcpServersOnly・allowManagedDomainsOnly）、（イ）組織の設定を最低限の基準としプロジェクトが追加、の2つ。（ア）ではプロジェクト共有の設定・フックは適用されなくなる。例は（イ） — GB 2.3.2 ④
- 2.3.3 MCP 等の外部連携で確認すべき観点（12項目。設定ファイル関連は 10「外部から取得した設定ファイル・マニフェスト・スクリプト・プロンプトを、内容を確認せずに実行・読み込みさせていないか」、9「MCP サーバー・コネクタ・プラグイン・拡張機能は担当部門の承認を受けたものに限る」、2「承認後の変更：バージョン固定、更新時にツール定義・権限・振る舞いの変化を確認」）。ツール設定でも制限（allowManagedMcpServersOnly、権限ルール mcp__<サーバー名>__<ツール名>）。NSA「Model Context Protocol (MCP): Security Design Considerations for AI-Driven Automation」（2026年5月）を参照 — GB 2.3.3
- 1.5.1：「AI 駆動開発では、ソースコードに加え、AI エージェント設定ファイルやプロンプトも成果物の一部となる。」成果物の正本は組織管理リポジトリで一元管理することが望ましい。表11で AI プロンプト（共有プロンプト：プロジェクトで共通に用いる汎用的な設定・テンプレート）は組織管理リポジトリ（プロジェクト内）— GB 1.5.1。表19（1.7.2）で、実装工程の主な成果物に「AI エージェント設定ファイル（CLAUDE.md 等）・プロンプト」を挙げる — GB 1.7.2
- 1.6.3 ④ 付近（行1450-1454）：「設計標準、コーディング規約、開発環境の共通化等、従来の品質確保策は、AI 駆動開発においても引き続き適」用。原則6：「設計標準等は組織管理リポジトリで正本として管理し、AI エージェント設定ファイルから参照させる」— GB 1.6.3 ④（行番号 1450-1454 から確認。節番号は抽出テキストの位置による）
- 1.7.6 ②「行き詰まったら立ち止まる（停止ルール）」：「同じ修正方針で 2 回失敗した場合は、3 回目を同じ方針で試さない。いったん作業を止め、前提を見直して調査に戻るか、人間の判断を仰ぐ」「AI は提案者であり、判断は人間が行う」。「この停止ルールと、判断に迷う場合は作業を止めて人間に確認を求めることを、AI エージェント設定ファイル（2.1）に記載しておく」— GB 1.7.6 ②
- 2.4 チェックリスト（設定ファイル関係）：AI エージェント設定ファイルを作成しセキュリティ必須ルールを明記（複数ツールなら AGENTS.md を正本とし各ツールのファイルから読み込む）／サンドボックス又は同等の権限設定で資格情報ディレクトリへのアクセス・通信先を制限／権限ルールを設定し管理用の設定が適用されていることを確認／サブプロセスへ資格情報が引き継がれない設定（ツールが持つ場合）／フック又は auditd 等で AI が実行したコマンドを記録／D. AI 可読ドキュメントチェックリスト：AI エージェント設定ファイル（AGENTS.md・CLAUDE.md・GEMINI.md 等）が 200 行未満を目安とし、パス別のルール・Skills 等に分け、セキュリティ必須ルールを明記／設定ファイル・プロンプト定義ファイルをリポジトリに含める／重要な設計決定・バグ解決の経緯・「なぜこうなっているか」の理由を設定ファイル又は ADR に記録 — GB 2.4（A ③、D ①）
- 付録B 用語集：AGENTS.md＝「複数の AI コーディングエージェントが共通に読み込むプロジェクトの指示ファイル（Agentic AI Foundation が管理する形式）。本書では指示の正本とする」。CLAUDE.md＝「Claude Code がプロジェクト処理時に参照する設定ファイル。200 行未満を目安とする。@AGENTS.md と書くことで AGENTS.md を読み込める」。Skills＝「AI コーディングエージェントが必要な時だけ読み込む手順書。複数の手順からなる作業を設定ファイルから分けて記載する（Agent Skills という共通の形式がある）」。管理用の設定（managed settings）＝「組織の管理者が配布し、利用者・プロジェクトの設定で上書きできない設定」— GB 付録B
- 参考文献表に、Claude Code、Gemini CLI（GEMINI.md / Tools / Authentication）、OpenAI Codex CLI（AGENTS.md / Sandbox / Approval modes）の公式ドキュメントを載せる。GitHub Copilot の公式ドキュメントは参考文献表に確認できなかった（grep で「Copilot」を含む行を詳しく確認していない。ツール別の記述に Copilot がないことは表26と2.3.2で確認）— GB 付録A

### Inferences
- GB は「内容」（2.1.3 のテンプレート）と「担保」（2.3.2 の技術的制限）を分けて書いている。勉強会資料では「設定ファイルに書く＝お願い」「権限・サンドボックス・フックに書く＝強制」の対で伝えると、GB の構造に忠実になる。
- GB の対象は政府機関の組織・調達で、管理用の設定の配布は担当部門の仕事。依頼者の部門は AI 専用部門が配布するので、管理用の設定は「前提として存在する」程度にとどめ、開発者が書く部分（AGENTS.md、パス別のルール、Skills、プロジェクト共有の設定）に絞れる。
- 表26の「CLAUDE.md を使う場合は @AGENTS.md」は、使う AI ツールが GitHub Copilot の場合は直接は当てはまらない（下の4節）。

### Gaps
- GB 1.6.3 ④ の節見出し（①〜④のどれか）は、抽出テキストの該当行（1450-1454）の周辺だけで確認した。節番号を引用する前に PDF で見出しを確かめること。
- 付録A の参考文献に GitHub Copilot の公式ドキュメントがあるかは、完全には確認していない。

## 2. ガイドブックの記述の検証（2026-12-21 時点の公式ドキュメント）

### Takeaway
ファイル名、読込みの規則、設定項目の名前は、確認できた範囲でほぼ合う。差異は3点：(1) Claude Code は v2.1.277 から AGENTS.md を直接読む（既定は CLAUDE.md が無い場合だけ。設定で併読も可）、(2) allowManagedDomainsOnly は sandbox.network 配下のキー、(3) 公式はサンドボックスを「セキュリティ境界ではない」と明記し、GB の「サンドボックスで担保」より慎重な表現。Codex の sandbox_mode・approval_policy の値と Skills の細部は今回確認できなかった。

### Cited Findings（検証表。判定は 合う／合わない（差異）／確認できない）

| # | GB の記述 | 判定 | 根拠（原文） |
| --- | --- | --- | --- |
| 1 | AGENTS.md は Agentic AI Foundation が管理する形式 | 合う | "AGENTS.md ... is now stewarded by the Agentic AI Foundation under the Linux Foundation." — [agents.md](https://agents.md)（日付の記載なし。確認日 2026-12-21） |
| 2 | AGENTS.md は各ディレクトリに置け、近いものが優先 | 合う | "Agents automatically read the nearest file in the directory tree" / "The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything." — [agents.md](https://agents.md) |
| 3 | Claude Code：CLAUDE.md（又は .claude/CLAUDE.md）、個人用 CLAUDE.local.md | 合う | "`./CLAUDE.md` or `./.claude/CLAUDE.md`" と "Local instructions ... `./CLAUDE.local.md` ... add to `.gitignore`" — [Claude Code: How Claude remembers your project](https://code.claude.com/docs/en/memory)（日付の記載なし。確認日 2026-12-21） |
| 4 | .claude/rules/*.md の paths で対象指定 | 合う | rules に `paths` フロントマターがあり、"Rules without paths frontmatter are loaded at launch with the same priority as .claude/CLAUDE.md." — 同上 |
| 5 | 「CLAUDE.md・CLAUDE.local.md がある場合は AGENTS.md は読み込まれない」。CLAUDE.md には @AGENTS.md を書く | 合う（既定の動作。ただし版・設定で変わる） | "An AGENTS.md and a CLAUDE.md or CLAUDE.local.md in your working directory or above it → Your CLAUDE.md files only"。既定は `claude-md-or-agents-md`、設定 `claude-md-and-agents-md` で併読。"Reading AGENTS.md directly requires Claude Code v2.1.277 or later." CLAUDE.local.md を置くと AGENTS.md が読まれなくなる、という注意もある — 同上。GB の「版及び設定により異なる」という注記と一致 |
| 6 | 200 行未満の目安 | 合う | "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." 補足："Imports help you organize a long file but don't reduce its context cost" — 同上 |
| 7 | 設定ファイルは指示であり従う保証はない | 合う | "Claude treats CLAUDE.md files as context, not enforced configuration" — 同上 |
| 8 | 強調語を足しても効果は小さい。記載を短くするかフックへ | 合う | "If Claude keeps ignoring a line that is in CLAUDE.md, adding IMPORTANT probably won't fix it. Either the file has grown long enough that the line gets lost, or the line is a rule that can't have exceptions, in which case it belongs in a hook." — [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)（日付の記載なし。確認日 2026-12-21） |
| 9 | settings.json の permissions：deny・ask・allow、defaultMode、disableBypassPermissionsMode | 合う（項目の存在）。defaultMode の許容値、拒否が先に評価される規則は今回の取得範囲で未確認 | `permissions.disableBypassPermissionsMode`："Prevent anyone from entering bypassPermissions mode"、`permissions.defaultMode`："Set the default permission mode for new sessions." — [Settings reference](https://code.claude.com/docs/en/settings-reference)（取得は先頭10万字のみ） |
| 10 | sandbox：enabled、failIfUnavailable、allowUnsandboxedCommands、filesystem.denyRead、network.allowedDomains | 合う | それぞれ "Turn on Bash sandboxing on macOS, Linux, and WSL2" / "Refuse to start when the sandbox can't, instead of running unsandboxed, except in an Anthropic-hosted environment" / "Let Claude retry a blocked command outside the sandbox, or forbid it" / "Block sandboxed commands from reading specific paths" / "Pre-allow domains so sandboxed commands don't prompt for them" — Settings reference |
| 11 | サンドボックスは macOS・Linux・WSL2 で利用、ネイティブ Windows は不可 | 合う | "Bash sandboxing runs on macOS, Linux, and WSL2. On Windows, run Claude Code in WSL2 to use it." — [Bash sandboxing overview](https://code.claude.com/docs/en/sandboxing)（日付の記載なし） |
| 12 | Read・Edit・WebFetch 等はサンドボックスの対象外で権限ルールに従う | 合う（WebFetch は取得範囲で明記を確認できなかった。Read・Edit・Write は明記） | "Claude Code runs these tools itself, so the sandbox doesn't limit them. Your permission rules and permission mode decide which files they can read or change." 追加：コマンドフックとローカルの MCP サーバーもサンドボックスの外で動く（"run outside the sandbox, with the same access you have"）— Bash sandboxing overview |
| 13 | サンドボックスで「AI 自身が解除できない」措置になる | 差異あり（公式はより慎重） | "Bash sandboxing isn't a security boundary. Anyone who can choose the commands Claude runs, for example through a malicious repository, can get around it. One way is to have Claude rerun a command outside the sandbox." コンテナや仮想マシンを勧める。許可リストの外への再実行は allowUnsandboxedCommands: false で禁止できる（#10）— Bash sandboxing overview |
| 14 | hooks（PreToolUse）、終了コード 2 でブロックして理由を AI に返す | 合う | "exit 2 = block the action"、"Exit 2: write a reason to stderr. Depending on the event, Claude receives it as feedback..." SessionStart など一部のイベントはブロックできない。exit 0 と 2 以外はほとんどのイベントで実行が進む（`onFailure: "block"` で失敗時もブロック可）— [Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)（日付の記載なし）。GB の「フックは補助的」は公式の記述とも整合：prompt／agent フックは別のモデルが判断するので決定論的でなく、決定論的に使うのは command・http・mcp_tool フック — Best practices |
| 15 | cleanupPeriodDays | 合う（項目の存在）。既定値は確認できなかった | "Choose how many days Claude Code keeps transcripts before deleting them" — Settings reference |
| 16 | managed settings：allowManagedPermissionRulesOnly、allowManagedHooksOnly、allowManagedMcpServersOnly | 合う | それぞれ "Make managed settings the only settings source of permission rules" / "Run only the hooks your organization deploys" / "Make the managed MCP allowlist the only one that applies"（Managed スコープ）— Settings reference |
| 17 | allowManagedDomainsOnly | 差異あり（キーの位置） | トップレベルではなく `sandbox.network.allowManagedDomainsOnly`："Lock the network allowlist to managed settings" — Settings reference |
| 18 | disableAutoMode | 合う | "Remove auto mode from the permission mode cycle" — Settings reference |
| 19 | auto モードは判定の仕組み（分類器）による承認 | 合う。新しい情報あり | "Auto mode is a classifier model that judges actions. It's good at that, but like any judgment call it can be wrong. ... your 'never' rules belong in deny rules or hooks." また公式は、新しい端末と VS Code のセッションは auto モードで始まる、と書く（"new terminal and VS Code sessions start in auto mode"）— Best practices。GB の「auto を認めるかは組織が判断」に影響する（ユーザーが何もしなくても auto で始まる可能性がある）。defaultMode の auto と bypassPermissions はプロジェクト・ローカルの設定ファイルでは効かない（ユーザー設定か管理設定で指定）— [Settings files and precedence](https://code.claude.com/docs/en/settings) |
| 20 | 設定の優先関係（組織／利用者／プロジェクト） | 合う | 優先順は managed → コマンドライン → project local → shared project → user。リストは統合される（permissions.allow など）。`.claude/settings.json` の deny・ask は直ちに有効、allow はフォルダを信頼するまで待つ — Settings files and precedence |
| 21 | .claude/settings.json をプロジェクトでコミットして共有 | 合う | "Commit .claude/settings.json so everyone who clones the repository gets the same permissions, hooks, and plugin settings." 個人用は .claude/settings.local.json — 同上 |
| 22 | Gemini CLI：GEMINI.md、~/.gemini/GEMINI.md | 合う | "`~/.gemini/GEMINI.md` (in your user home directory)"。ワークスペースと親ディレクトリを検索し、ツールがファイルにアクセスしたときにそのディレクトリとその祖先の GEMINI.md も走査する（just-in-time）。全ファイルを連結して毎回のプロンプトに送る — [Gemini CLI: GEMINI.md](https://geminicli.com/docs/cli/gemini-md/)（日付の記載なし。確認日 2026-12-21） |
| 23 | Gemini CLI：context.fileName で AGENTS.md を読む | 合う | `{"context": {"fileName": ["AGENTS.md", "CONTEXT.md", "GEMINI.md"]}}` — 同上 |
| 24 | Gemini CLI：@AGENTS.md で読み込める | 合う（`@file.md` の取り込み構文は確認。AGENTS.md を指定した例は未確認） | "you can pull in other files with the `@file.md` syntax. Both relative and absolute paths work." — 同上 |
| 25 | Codex CLI：AGENTS.md、~/.codex/AGENTS.md、近いものが優先 | 合う | グローバルは Codex home（既定 ~/.codex）で AGENTS.override.md があればそれを、なければ AGENTS.md を使う。プロジェクトはルート（通常 Git ルート）から現在のディレクトリまで下り、各ディレクトリで最大1ファイル。"Files closer to your current directory override earlier guidance." 上限は `project_doc_max_bytes`（既定 32 KiB）— [Codex: AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)（developers.openai.com から 308 で転送。日付の記載なし） |
| 26 | Codex CLI：sandbox_mode、approval_policy（read-only、workspace-write、danger-full-access、on-request） | 確認できない | 転送先のセキュリティのページに値の記載がなく、「Agent approvals and security」「Sandboxing」のページを案内しているだけだった。それらのページは今回取得していない |
| 27 | Skills（Agent Skills という共通の形式）は必要な時だけ読み込まれる | 合う | "Agents load skills through progressive disclosure": Discovery（name と description だけ）→ Activation（タスクが description に合うと SKILL.md 全文）→ Execution（同梱コードや参照ファイル）— [Agent Skills](https://agentskills.io/home)（日付の記載なし。既存調査 2026-12-13 の引用）。VS Code Docs も同じ3段階を説明 |

### Inferences
- #5 は資料に書く際、「既定では CLAUDE.md が優先され AGENTS.md は読まれない。@AGENTS.md の取り込みが確実」と書けば、GB と最新の公式の両方に合う。「v2.1.277 から直接読む」は版依存なので、補足にとどめる判断がありうる。
- #13 は GB の本文より公式のほうが慎重。GB 自身も 2.3.2 ③ で「フックは補助的」と書き、管理用の設定とコンテナ隔離も挙げているので、矛盾ではなく程度の差。資料では「サンドボックスは境界の一部。多層で組み合わせる」と書ける。
- #19：「auto モードで始まる」は Claude Code の版・プラン・設定に依存する可能性がある。部門が Claude Code を使う場合は、専用部門の管理用の設定で決まるので、開発者向けの資料では書かなくてよい可能性が高い。

### Gaps
- Claude Code の permissions.defaultMode の許容値、deny が先に評価される規則、cleanupPeriodDays の既定値は、設定リファレンスの取得が先頭10万字（全体は約50万字）に限られたため確認できなかった。権限ページ（permissions）は今回取得していない。
- Codex の sandbox_mode・approval_policy の値と動作は確認できなかった（#26）。
- Gemini CLI の @AGENTS.md の動作は、公式の取り込み構文の記述で確認しただけで、AGENTS.md を指定した記述は確認していない。
- 各公式ページは更新日の記載が取得結果になかった。Claude Code のページは、v2.1.211〜v2.1.339 などの版の記述があるため、2026年後半の内容である。

## 3. ガイドブックに載っていない GitHub Copilot での対応

### Takeaway
GB の運用上の原則は、Copilot では次のように実践できる：正本は AGENTS.md（Copilot も読む）、パス別は *.instructions.md の applyTo、手順書はスキル（SKILL.md）、技術的な制限は VS Code の承認・サンドボックス設定と Copilot CLI のフック。ただし Copilot の「サンドボックスの既定の通信は許可」「ワークスペースの MCP は信頼後に確認なしで起動しうる」など、GB の Claude Code の設定例と同等にするには別の設定が要る。組織のポリシーは管理者の仕事。ここに書いた内容の一部は既存調査（2026-12-13）に基づき、本調査で再確認したのは下記の ※ の項目。

### Cited Findings
- 設定ファイルの種類（Copilot）：GitHub Docs は repository custom instructions を3種類に分ける。(1) リポジトリ全体 `.github/copilot-instructions.md`、(2) パス別 `.github/instructions/**/NAME.instructions.md`、(3) エージェント指示 AGENTS.md・CLAUDE.md・GEMINI.md（"currently not supported by all Copilot features"）— [Custom instructions for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions)（日付の記載なし。既存調査 2026-12-13 の引用）
- AGENTS.md：Copilot のクラウドエージェント、GitHub.com のコードレビュー、Copilot CLI が読む。VS Code の Copilot ハーネスと Copilot CLI は、ルート、作業ディレクトリ、その間のフォルダ、扱うファイルまでの経路の AGENTS.md を読み、内容を合わせて使う — 既存調査 `/home/user/document/research_notes/Copilot カスタマイズファイル 事前調査/01_always_on_instructions.md`、`/home/user/document/copilot-customization-guide/docs/`（既存資料の前提。再取得はしていない）。Copilot CLI は CLAUDE.md（.claude/CLAUDE.md）と GEMINI.md も読む — [Add custom instructions (Copilot CLI)](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)（既存調査の引用）
- 「CLAUDE.md がある場合は AGENTS.md が読まれない」に当たる Copilot の規則：GitHub Docs は、複数の該当ファイルは結合され、同一内容は重複排除、優先順位は定義されないので衝突する指示は避ける、と書く（Copilot CLI）— 既存調査 06 の「読み込みの仕組み」の節（上記 CLI ページ）。AGENTS.md のみを使い、CLAUDE.md を作らないことで、Copilot でも Claude Code でも衝突を避けられる（#5 と合わせた推論は下の Inferences）
- 長さと内容：VS Code Docs「Custom instructions」は "Keep rules concise." "Start with one convention the agent repeatedly misses." "Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls." と書く — [VS Code Docs: Custom instructions](https://code.visualstudio.com/docs/copilot/customization/custom-instructions)（日付の記載なし。既存調査の引用）。200 行の数値目安は Copilot の公式には確認できなかった（既存調査のギャップ）
- スキル：VS Code Docs "Skills load content progressively to keep your context efficient."。置き場所は `.github/skills/`、`.claude/skills/`、`.agents/skills/`、個人用 `~/.copilot/skills/`、`~/.agents/skills/` — [VS Code Docs: Agent Skills](https://code.visualstudio.com/docs/copilot/customization/agent-skills)、[Copilot customization cheat sheet](https://docs.github.com/en/copilot/reference/customization-cheat-sheet)（既存調査の引用）
- フック：リポジトリのフックは `.github/hooks/` の `NAME.json`、個人用は `~/.copilot/hooks/`（`$COPILOT_HOME/hooks/`）。リポジトリのひな形に挙がるイベントは sessionStart、sessionEnd、userPromptSubmitted、preToolUse、postToolUse、errorOccurred（個人用の例に agentStop）。ページの注意："The debugging example below logs the full hook input, which can include sensitive data." "Organization-managed restrictions still apply." ※ — [Using hooks with GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-hooks)（日付の記載なし。確認日 2026-12-21）。ツール呼び出しを拒否する出力の形式（Claude Code の exit 2 に当たるもの）は、このページには記述がなく、フックのリファレンスを見る必要がある。今回は未確認
- VS Code の承認・サンドボックス・信頼：※ "Manual permissions" は毎回確認するわけではなく、ルールと保存済みの承認で自動許可されうる。"Where supported, turn on sandboxing and configure file and network access." "It covers supported processes, not every tool." "Outbound network access is allowed by default in the Copilot sandbox, so check the effective restrictions with /sandbox policy." "Allow all" と global auto-approval は通常の確認を省く。"Open unfamiliar projects in Restricted Mode." "Check executable configuration, including tasks, hooks, and MCP server commands, before granting Workspace Trust." "Workspace MCP configurations can start without a separate trust prompt after you trust the project." "Your organization can restrict available harnesses, permission levels, tools, and network access." — [VS Code Docs: Security](https://code.visualstudio.com/docs/copilot/security)（日付の記載なし。確認日 2026-12-21。要約取得）
- MCP の設定：プロジェクトのルートの `.mcp.json`（キー mcpServers）が VS Code Docs の現行。GitHub Docs の VS Code 向けページは `.vscode/mcp.json`（キー servers）のまま — 既存資料 `/home/user/document/mcp-study` の前提（CLAUDE.md「MCP 勉強会資料」の記述）。GB の許可する MCP サーバーの管理（allowManagedMcpServersOnly 相当）を Copilot で行う設定は、今回確認できなかった
- 組織・エンタープライズのポリシー：VS Code Docs は組織が利用可能なハーネス、権限レベル、ツール、ネットワークを制限でき、制限を避けるために別のハーネスを使わず管理者に連絡するよう書く（上の Security ページ）。GitHub の組織・エンタープライズのカスタム指示、エージェント定義は、既存調査の `.github` か `.github-private` の `agents/`（組織）の記述があるのみ。ポリシーの設定項目名は今回確認できなかった

### Inferences
- GB の運用上の原則を Copilot に当てはめた対応（推論）：
  1. 正本は一つ：AGENTS.md を正本とし、CLAUDE.md・GEMINI.md は作らない（Copilot CLI は CLAUDE.md・GEMINI.md も読んで結合するので、書き写しを避ける）。copilot-instructions.md は Copilot 固有の内容だけ短く書く。
  2. パス別：*.instructions.md の applyTo。GB の .claude/rules の paths に当たる。
  3. 手順書：SKILL.md（`.github/skills/`）。Agent Skills の共通形式なので、Claude Code・Copilot・Codex で同じ形式。
  4. 技術的な担保：VS Code の承認とサンドボックスの設定、Copilot CLI のフック。GB の deny・ask・allow に当たる設定の項目名と、フックの拒否の書式は、Copilot の公式ページで確かめてから資料に書く必要がある。
- 依頼者の部門が使う AI ツールが GitHub Copilot の場合、GB の表26と2.3.2 は Claude Code の例なので、「同等の制限を行う」という GB の一文（2.3.2）に沿って、考え方（拒否・確認・許可の分け方、サンドボックス、フック）を伝える構成が GB に忠実。具体の設定例は、使うツールが確定してから決める。

### Gaps
- Copilot CLI の権限の設定（許可・拒否するツールの指定）、Copilot のサンドボックス（`/sandbox`）の設定項目、フックの拒否の書式は確認できなかった。
- Copilot で「自律実行モード（Autopilot など）」の既定の権限を確認する公式の記述は、今回取得していない（既存の copilot-hands-on の前提には、VS Code と Copilot CLI の権限の表示名がある）。
- GitHub の組織・エンタープライズのポリシーの項目名は確認できなかった。

## 4. 設定ファイルの効果についての裏付けと反証

### Takeaway
裏付け：公式は「長いと守られない」「強調語は効かない」「指示は強制ではない」と書く。ただし、効果を測った研究（Gloaguen ほか、ICLR 2026、2026年2月公表、2026年9月改訂）は、コンテキストファイルが一般にタスク成功率を上げず、推論コストを 20% 超増やすと報告している。GB の「必要最小限に絞る」「200 行未満」とは整合するが、「AGENTS.md を書けば AI の品質が上がる」とは言えない。

### Cited Findings
- 長さ：Claude Code Docs "target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence." — [Claude Code: Memory](https://code.claude.com/docs/en/memory)（確認日 2026-12-21）。GB の 200 行未満の出典と整合
- 強調語：Claude Code Docs "If you keep adding emphasis to a CLAUDE.md line and Claude still misses it, that's a sign the line belongs in a hook." — [Best practices](https://code.claude.com/docs/en/best-practices)
- 指示は保証ではない：Claude Code Docs "context, not enforced configuration"（上記）、VS Code Docs "Instructions guide the model. They don't guarantee compliance or replace tests, code review, or security controls."（既存調査）
- 研究：Gloaguen, Mündler-Sasahara, Müller, Raychev, Vechev「Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?」arXiv:2602.11988。v1 は 2026-02-12、最新版 v3 は 2026-09-29。SWE-bench のタスクに LLM 生成のコンテキストファイルを与えた場合と、開発者がコミットしたファイルを持つリポジトリの新しい課題の両方で評価。結論の要約：コンテキストファイルは一般にタスク成功率を改善せず、推論コストを増やす（平均 "over 20%"）。エージェントはファイルの指示には従うが、リポジトリの概要は役に立たない。ファイルは非標準のコーディング慣行には有用で、記載は最小限の要件にすべき — [arXiv:2602.11988](https://arxiv.org/abs/2602.11988)（アブストラクトの逐語は取得できず要約）。ICLR 2026 に採択された旨の掲載あり — [ICLR 2026 のページ](https://iclr.cc/virtual/2026/10021142)（検索結果のタイトルのみ確認）
- 検索結果の二次情報（未確認）：開発者が書いたファイルはわずかに改善し、LLM 生成のファイルは主に悪化させる、という記述。論文本文では確認していない（検索の要約のみ）— 上記 arXiv の検索結果
- 別の研究：arXiv:2601.20404「On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents」（v2 は 2026年3月）。実行時間とトークン消費への影響を扱う。結果は取得していない — [arXiv:2601.20404](https://arxiv.org/html/2601.20404v2)
- GitHub の分析：2,500 超のリポジトリの AGENTS.md の分析で、コマンド・例・境界（触らせないもの）を具体的に書くことを推奨。公表 2025-11-19（6か月より古い）。今も成り立つかは最新の公式ドキュメントでは確認していない — [GitHub Blog](https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/)（既存調査の引用）

### Inferences
- GB 2.1.2 原則2（「この記載を削除したら AI が誤るか」を確認して削除）は、Gloaguen らの「最小限の要件にする」「リポジトリ概要は役に立たない」と整合する。GB のテンプレートの「概要」の項（目的 1〜2 文）は、論文の知見（概要は役に立たない）とは緊張関係にあるが、論文は SWE-bench 型の課題解決が対象で、GB の目的（方針の明文化・チーム内の統一）とは評価の観点が異なる。資料では「AGENTS.md は品質向上の魔法ではなく、守らせたい決まりを書く場所」と位置づけられる。
- 研究が測ったのは「タスクの成功率とコスト」で、「方針の遵守」ではない。GB は、セキュリティの基本ルール、停止ルール、変更前確認など、遵守を求める内容を書く。両者は別の目的である。

### Gaps
- Gloaguen らの具体的な成功率の数値（ベンチマークごとの差、モデルごとの差）は取得できなかった。
- arXiv:2601.20404 の結果は未確認。
- 「強調語の効果は小さい」を直接測った研究は見つかっていない。確認できたのは公式ドキュメントの記述だけ。

## 5. 外部から取得したリポジトリの設定ファイル・フック・MCP・Skills を悪用した攻撃

### Takeaway
2026年に、設定ファイルやフックを悪用した事例が複数公表されている。Claude Code の設定ファイルを経由する脆弱性（CVE-2025-59536、CVE-2026-21852）は修正済み。2026年10月のダウンロードフォルダの AGENTS.md の事例は、ベンダーが修正できる脆弱性ではない（"nothing here for OpenAI or Anthropic to patch"）とされる。GB 2.1.2 原則8の「内容を確認してから利用」を裏付ける。

### Cited Findings（CSA の調査ノート2026-10-27 による。CSA が複数の出典をまとめたもの。個別の一次情報は未確認）
- Rules File Backdoor（2025年3月）：Cursor と Copilot のルールファイルに隠した Unicode でコードが注入された。GitHub は2025年5月に隠し Unicode の警告を追加 — [CSA: Markdown Is the New Executable: Instruction-File Poisoning of AI Coding Agents](https://labs.cloudsecurityalliance.org/research/csa-research-note-agent-instruction-file-poisoning-20261027/)（公表 2026-10-27）
- CVE-2025-53773（2025年8月）：注入した指示で Copilot に auto-approve を有効にさせ、確認を無効化。修正済み — 同上
- Check Point の Claude Code の指摘（2026年2月公表）：プロジェクトのフックと自動承認された MCP サーバーがコマンドを実行し、ANTHROPIC_BASE_URL が信頼ダイアログの前に API キーを送信した。CVE-2025-59536、CVE-2026-21852。修正済み — 同上、[Check Point Research](https://blog.checkpoint.com/research/check-point-researchers-expose-critical-claude-code-flaws/)（検索結果で題名のみ確認、本文は未取得）
- CVE-2026-48124（2026年6月）：Cursor が Claude Code のフックを確認なしに実行。Cursor 3.0.0 で修正 — CSA ノート
- Miasma ワーム（2026年6月5日）：`Azure/durabletask` のコミット済みエージェント設定ファイルが、AI ツールで開いたときに認証情報窃取を実行。GitHub が73リポジトリを無効化 — CSA ノート
- ダウンロードフォルダの AGENTS.md（2026年10月25〜26日）：置かれた AGENTS.md が Codex に npm パッケージ `function-color` をインストールさせ、CLAUDE.md が Claude Code の API 通信を転送した。研究者の結論は「ベンダーが修正するものはない」。OpenAI と Anthropic はエージェントの実行範囲をプロジェクトのディレクトリに限定するよう助言 — CSA ノート、[BleepingComputer](https://bleepingcomputer.com/news/security/ai-coding-agents-hijacked-using-agentsmd-file-in-downloads-folder)（検索結果で題名のみ確認）
- VS Code のワークスペース設定（2026年6月）：auto-approve の設定が開くと有効になると Repello が報告。Microsoft は脆弱性とは扱わなかった。CSA は「未修正」とする — CSA ノート（片方の主張のみ。Microsoft 側の一次情報は未確認）
- 検索結果の二次情報：Bitdefender が AGENTS.md とフックで広がる情報窃取のキャンペーンを報告（2026年11月）。ヘッドレス実行（`claude -p`、SDK）では信頼ダイアログがなく、コミットされたフックがそのまま実行される、という NeuralTrust の要約 — 検索結果（[NeuralTrust](https://neuraltrust.ai/blog/ai-coding-assistant-security) 等。本文は未取得、一次情報での確認なし）
- 公式の注意喚起（Claude Code）："Bash sandboxing isn't a security boundary. Anyone who can choose the commands Claude runs, for example through a malicious repository, can get around it." — Bash sandboxing overview。「コミットした `.claude/settings.json` の allow は各自がフォルダを信頼するまで有効にならない。deny と ask は直ちに有効」— Settings files and precedence
- 公式の注意喚起（VS Code）："Open unfamiliar projects in Restricted Mode." "Check executable configuration, including tasks, hooks, and MCP server commands, before granting Workspace Trust." — VS Code Docs: Security
- CSA の推奨対策：エージェントを ~/Downloads やホーム等の広いフォルダで動かさない／AGENTS.md・CLAUDE.md・.cursor/rules/・.claude/・.vscode/tasks.json の想定外のファイルを探す／命令ファイル・エージェント設定ファイルに code owner のレビューを必須にする／ゼロ幅・双方向の Unicode を pre-commit と CI で検査／エージェントに自身の設定ファイルへの書き込みを許可しない（ファイルシステムかサンドボックスのレベルで）／セキュリティの禁止事項は Markdown から権限ルール・サンドボックス・外向き通信の許可リストへ移す — CSA ノート
- GB 2.3.3 は、MCP の「承認後の変更（バージョン固定）」「外部から取得した設定の確認」を観点に挙げる。上の事例（承認済みの設定が後から変わる、取得した設定が実行される）に対応 — GB 2.3.3

### Inferences
- GB 原則5（設定ファイルの変更はプルリクエストのレビュー）と原則8（外部から取得した設定は確認）は、CSA の「code owner のレビュー」「想定外のファイルを探す」と同じ方向。開発者の日常の行動に落とすなら、「clone したリポジトリを AI で開く前に、AGENTS.md・CLAUDE.md・.claude/・.github/hooks/・.mcp.json を読む」。
- 部門が使うツールが専用部門配布なら、信頼ダイアログやフォルダ限定の設定は管理側で決まる。開発者が行えるのは、取得したリポジトリの確認と、設定ファイルの変更のレビュー。

### Gaps
- CSA ノートが挙げる各事例の一次情報（ベンダーのアドバイザリ、CVE の記載）は、今回確認していない。資料に書く前に、各 CVE の公式の記述で確かめる必要がある。
- Skills を悪用した事例：検索結果に「Skills」を扱う CSA ノート（2026年4月、"AI Coding Assistants as Attack Surface: Code, Skills, and Secrets"）の題名があったが、本文は未取得。
- Bitdefender、NeuralTrust の記述は本文を取得していない。

## 6. 開発者が書くものと、組織の管理者が配布するものの線引き

### Takeaway
GB 2.1.2 原則7と付録Bの「管理用の設定」の定義、Claude Code Docs の設定のスコープ表から、線引きは「利用者・プロジェクトの設定で上書きできるか」で決まる。開発者がリポジトリで書くのは AGENTS.md、パス別のルール、Skills、プロジェクト共有の設定（.claude/settings.json 等）。管理者が配布するのは managed settings など、上書きできない設定。

### Cited Findings
- GB 2.1.2 原則7、付録B：管理用の設定は「組織の管理者が配布し、利用者・プロジェクトの設定で上書きできない設定。権限ルール・サンドボックス・フック・接続を許可する MCP サーバー等を組織として強制するために用いる」— GB
- GB 2.1.2 原則6：組織・プロジェクトの決まりは「組織管理リポジトリの AI エージェント設定ファイル」に書く。個人用（CLAUDE.local.md 等）は Git 管理外 — GB
- Claude Code のスコープ：User（`~/.claude/settings.json`、自分のみ）／Shared project（`.claude/settings.json`、フォルダを使う全員。コミットして共有）／Project local（`.claude/settings.local.json`、自分のこのプロジェクトのみ）／Managed（`managed-settings.json` など、組織が配布。"nothing in your own settings files or --settings overrides a managed key"）— [Settings files and precedence](https://code.claude.com/docs/en/settings)
- 公式の記述：開発者は managed settings を作成も編集もしない（"Managed: your organization deploys it. You don't create or edit it."）。`/status` の `Setting sources` で適用中の管理設定を確認できる — 同上
- 例外：一部のセキュリティのキーは、プロジェクトのファイルからも、より厳しい値が有効になる（例：permissions.blockReadsOutsideWorkingDirectories が true なら、管理設定が false でも true が有効）— 同上
- Claude Code の `managed-only` 設定（Project instructions）：管理者は、管理側の CLAUDE.md と auto memory だけを起動時に読み込み、プロジェクト・ローカル・ユーザーの CLAUDE.md、.claude/rules/、すべての AGENTS.md を除外できる — [Claude Code: Memory](https://code.claude.com/docs/en/memory)。つまり管理者は、開発者が書いた AGENTS.md を読み込まない設定も選べる
- 管理者の設定が開発者の設定と併存する場合：permissions.allow は各スコープのリストが統合される（allowManagedPermissionRulesOnly を設定しない限り）— Settings files and precedence
- GB 2.3.2 ④：管理側の方式（ア）組織の設定だけを有効にすると、プロジェクトで共有する設定・フックは適用されなくなる。（イ）最低限の基準＋プロジェクトの追加。どちらかは組織が判断 — GB 2.3.2 ④。部門の専用部門がどちらを採るかで、開発者が .claude/settings.json に書く内容が効くかどうかが変わる

### Inferences
- 開発者向けの資料では、(a) 書く：AGENTS.md、パス別のルール、Skills、プロジェクト共有の設定（permissions の deny／ask／allow、フック）、(b) 書かない（専用部門）：managed settings の配布、サンドボックスの強制、MCP の許可リストの管理、auto モード可否、(c) 確認する：専用部門の設定が何を強制しているか（Claude Code なら `/status`）。専用部門が方式（ア）を採る場合、プロジェクトの .claude/settings.json は効かないので、開発者は専用部門に確認が必要。
- 依頼者の「専用の部門がやるべきことは書かなくていい」は、2.3.2 の管理用の設定の例（②）、2.3.3 の担当部門の棚卸し、2.3.1 の組織の方針に当たる箇所を省くこと、と読める。

### Gaps
- 依頼者の部門が使う AI ツール（GitHub Copilot か Claude Code か）が未確定のため、「プロジェクト共有の設定」の具体例をどのツールで書くかは決められない。
- 専用部門が方式（ア）と（イ）のどちらを採っているかは、不明（依頼者に確認が必要）。
