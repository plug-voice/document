# AI の作業の範囲（AI が担う領域と人間が担う領域、自律実行の許可の範囲）

調査日：2026年12月21日。ガイドブックは「AI 駆動開発実践ガイドブック」（DS-930、2026年12月17日 初版）。以下「GB」と書く。GB の引用は、PDF から抽出したテキスト（`/tmp/claude-0/s/218420158959/scratchpad/work/guideline_01.txt`）の原文による。URL は PDF: https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf

注意：WebFetch は小型モデルによる要約なので、「原文の引用」とした箇所も要約を通っている。資料に書く前に、ページを直接開いて原文を確認すること。確認できなかったものは Gaps に書いた。

## Q1. ガイドブックは、AI が担う領域と人間が担う領域をどう分けているか

### Takeaway
GB は「作業の実行は AI、確認・判断・責任は人間」と分ける。AI の生成物は全件が人間の確認対象で、確認の方法は選べる（全件を精読しなくてよい）。人間が自ら確認すべき事項は事前に定める。例示にない作業は、PM が影響とリスクで判断する。

### Cited Findings

**AI 駆動開発の定義（1.2.1）**
- 定義：「本書において「AI 駆動開発」とは、…作業の実行の多くを AI（主に AI コーディングエージェント）に担わせ、人間がその成果を確認・判断しながら進める開発の進め方をいう。」 — [GB 1.2.1](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- 「任せきりにするのではなく、AI が生成したコードや提案は必ず検証し（AI によるレビュー・テスト等の検証の仕組みを用いる場合を含む。）、その結果を基に人間が責任をもって採用・修正・却下を判断する必要がある。人間が自ら確認すべき事項は「1.6.3. 品質保証の方法」による。」 — GB 1.2.1
- 「IDE のコード補完・チャット機能を部分的に用いるだけの開発は、本書でいう AI 駆動開発の中心ではない。ただし、…「1.3. 利用できる AI ツールと入力する情報」等の AI ツールに関する事項は適用される。」 — GB 1.2.1（注：CLAUDE.md の依頼者の定義「AI がほぼ自律的に進め、人の介入がほとんどない」より、GB は「人間が成果を確認・判断しながら進める」と書いており、人の関与がやや強い）

**① AI が担うべき領域（1.2.1）**
- 調査・整理（類似事例の調査、要件の曖昧さの洗い出し、既存コード・影響範囲の調査）
- 生成（反復的・定型的なコーディング、テスト・ドキュメント・仕様書の草案、リファクタリング）
- 比較・提案（設計段階での複数アプローチの比較、トレードオフの整理）
- 検証の支援（コードレビュー、テストケース・エッジケースの洗い出し、実装とは別の立場での検証、ルールに基づく解析では検出しにくい脆弱性の検出、既知の脆弱性に対する影響分析・修正案の作成）
- 運用・保守の支援（変更の影響の要約、障害・問い合わせ対応の案の作成）
- 条件：「ただし、AI による検出結果は誤検出・見落としを含み得るため、採否は人間が判断し、第三者による脆弱性診断…に代わるものではない。」 — GB 1.2.1

**② 人間が担うべき領域（1.2.1）**
- 利用者・ステークホルダー（利害関係者）との対話／セキュリティ・法令遵守・倫理的判断の責任／アーキテクチャ設計における最終判断／成果物の品質に対する説明責任／AI が担った作業の成果の確認と採否の判断（例：AI が作成した草案を確認・修正して確定する）
- 「上記はいずれも例示である。例示にない作業を AI に任せるかどうかは、成果物への影響とリスクを踏まえて PM が判断し、判断と責任は人間が負う。」 — GB 1.2.1

**4つの基本方針・人間中心（1.2.2 表4）**
- ② 人間中心の内容：「AI は作業を担うが、人間が検証の結果と重要な事項を確認し（ヒューマン・イン・ザ・ループ）、最終判断と責任は常に人間が負う」。目指す状態：「職員が、AI に担わせる作業と人間が判断すべき事項を見極め、AI を使いこなす開発体制が確立している」 — GB 1.2.2 表4
- ① 安全第一の目指す状態：「AI 特有のリスク（AI エージェントの権限、プロンプトインジェクション、外部連携、認証情報等）を踏まえて制御された環境で AI を活用している」 — GB 1.2.2 表4
- ③ 品質志向：「AI 導入前と同等以上の品質水準が確保されている」 — GB 1.2.2 表4

**説明責任（1.4.1 ①、FAQ Q1・Q4）**
- 「「AI が生成したから確認していない」「AI が正しいと言ったから」は免責の理由にならない。職員が自ら開発する場合は、AI 生成コードの品質・セキュリティ・機能について開発担当職員と PM が説明責任を負う。」 — GB 1.4.1 ①
- 表8：開発担当職員の責務は「本書及び組織の規程の遵守、AI 出力の責任ある利用、自らが採用した AI 生成コードに対する説明責任」 — GB 1.4.1 表8
- FAQ Q1：「AI 生成コードを採用する場合は、自分が理解し検証したコードとして責任を持ってください。」 — GB 付録 B FAQ Q1
- FAQ Q4：「レビューと検証を経た上であれば使用できます。必ず動作確認・セキュリティチェック・コードレビューを実施し、自分が内容を理解した上で採用してください。」 — GB 付録 B FAQ Q4
- 担当者の異動時には「AI エージェント設定ファイル・プロンプト・AI 利用ログの所在を含めて引き継ぐことが望ましい」 — GB 1.4.1 ①

**人間による関与範囲の適正化（1.6.3 ③）**
- 「AI の生成物は、全て人間による確認の対象とする。人間による確認には、個々の内容を直接確認する方法のほか、アウトプットを生成する方法や、生成物を検証する仕組みの妥当性を確認する方法を含む。例えば、多数のテストケースについては、その生成方法の妥当性を確認することで、全件の妥当性を担保することが考えられる。確認の方法は対象に応じて選択し、全ての生成物を精読することを前提としない。確認は品質確保のための手段であり、その実施自体を目的としないよう留意する。」 — GB 1.6.3 ③
- 形骸化の認識：「AI 駆動開発では、生成物が多くなるため、人間による確認が形式的なものとなりやすい。また、生成物を人間が確認しないまま採用する場合も生じ得る。いずれの場合も、人間が成果物の内容を把握しないまま開発が進行するおそれがある。」 — GB 1.6.3 ③
- 対応：「人間が確認すべき事項をあらかじめ明確に定め、その事項については人間が判断する。重要な設計判断、未解決リスクの受容及び成果物の受入れ判断は、責任主体である人間が行う。」 — GB 1.6.3 ③
- 説明できること：「テストで確かめられない事項、具体的には依存関係の変更、設定の変更、セキュリティ及び差分に現れない作業については、担当者が内容を説明できることを確認の条件とする。通常のレビューは確認者が読んで承認する形をとるが、担当者が理解しているかどうかの確認としては、担当者が説明する形で行うことが有効である。」 — GB 1.6.3 ③
- コード以外の生成物：「人間による確認を経る前に、AI の生成物を、本番環境への反映、外部への公開、対外的な回答、意思決定又は行政文書の確定版に用いてはならない。」 — GB 1.6.3 ③
- リスクに応じた体制：「個人情報・認証・セキュリティ・利用料金の請求等に関わる変更は複数の者でレビューし、影響の小さい変更は 1 人のレビューとすることが考えられる。」 — GB 1.6.3 ③
- 1.6.3 の冒頭：2つのリスク「実装と検証の速度及び処理量の差の拡大、並びに人間が内容を把握しないまま開発が進行するリスク」への対応と位置づける — GB 1.6.3

**品質ゲート関連（1.6.3 ①②）：AI の作業の範囲に関わるもの**
- 確定したテストケースは「実装を担う AI に変更させない」。期待結果は「要求及び仕様から人間が定める」。「実装を動かした結果を期待結果とすることは…行わない」 — GB 1.6.3 ①
- 「作る手段と確かめる手段を分け、実装とは独立した検証の仕組みを設けることが基本」。検証専用の AI は「人間による確認を代替するものではなく、人間が確認すべき事項を絞り込み、確認を効率的に行うために用いる」 — GB 1.6.3 ②
- 「規則、型、期待値又は正解データにより判定できる事項は、Lint、SAST、型検査、テスト、差分照合等の決定的な手段で確認する。生成 AI は、意味的なレビュー、差異の原因・影響及び人間が確認すべき事項の整理に用い、生成 AI による評価のみをもって品質ゲートの通過条件としないことが望ましい。最終的な採否及びリスクの受容は人間が判断する。」 — GB 1.6.3 ②
- 既存の品質確保策：「機械的に判定できる事項は、Lint・CI・フック等により自動で強制する（AI の判断に委ねない）」「設計標準等は組織管理リポジトリで正本として管理し、AI エージェント設定ファイルから参照させる」「標準の策定・改訂及び例外の承認は人間が行う」 — GB 1.6.3 ④

**7工程ごとの AI の関与（1.7.1 表18）** — GB 1.7.1 表18。各工程は「AI 活用→検証→ログ記録」のサイクルを含み、「成果物の受入れ判断は人間が行う」。
| 工程 | AI の主な関与（原文） |
| --- | --- |
| 企画 | 類似事例・先行研究の調査支援、問題構造の整理、選択肢の提示 |
| 要件定義 | ユーザーストーリー・ユースケースの作成・利用者要求事項の構造化・曖昧さの洗い出し |
| 設計 | 設計案の提示・トレードオフの列挙・セキュリティ観点の指摘 |
| 実装 | コード補完・生成・リファクタリング |
| テスト | テストケース設計・テストコード生成・エッジケース発見 |
| 品質確認 | 自動 SAST・差分レビュー・脆弱性指摘（最終判断は人間）。活動は「成果物の正確性・安全性・品質を人間が確認する（リリース判定）」 |
| リリース | リリースノート生成・変更影響の要約 |
- 運用・保守：「障害対応・利用者への影響の判断・セキュリティ対応・対外説明・リリース可否に係る最終判断は、AI の出力を参考としつつ、人間が、定められた確認・承認の手続に基づき行う。」 — GB 1.7.1 ①

**AI との作業の進め方（1.7.6、表23・24）**
- 表23：① 調査（変更対象と影響範囲を AI に調査させる）→ ② 方針確認（どう実装するか・どう検証するかを AI に提示させ、人間が承認する）→ ③ 実装（承認された方針に沿って実装する。テストが必要なら先に書く。目的は「合意済みの範囲に作業を限定する」）→ ④ 検証（①〜③の出力が指示どおりであるかを、別のエージェント等に検証させる） — GB 1.7.6 ① 表23
- 停止ルール：「同じ修正方針で 2 回失敗した場合は、3 回目を同じ方針で試さない。いったん作業を止め、前提を見直して調査に戻るか、人間の判断を仰ぐ」「AI は提案者であり、判断は人間が行う」「この停止ルールと、判断に迷う場合は作業を止めて人間に確認を求めることを、AI エージェント設定ファイル…に記載しておく」 — GB 1.7.6 ②
- 表24（完了の定義）：「AI がコードを生成した」ではなく「生成コードを人間がレビューし、動作を確認した」。「「デプロイしました」との報告で終える」ではなく「実際に動作を確認し、意図どおりに動くことを確認してから報告する」。「テストが通った」ではなく「テストにアサーション…があり、要求・仕様に基づく期待結果との照合等により、テストの妥当性を確認した上で成功している」 — GB 1.7.6 ③ 表24
- 表21（懸念）：「AI の出力は成果ではなく検証対象であり、速く作った分だけ検証と記録に投資する」。「大量生成による見落とし」への対応は「生成は小さな単位で行う」「人間が判断すべき箇所を確認できない量の出力は受け入れない」。「偽陽性テスト」は「アサートの有無・期待値の妥当性まで人間が確認する」 — GB 1.7.4 表21

**AI-Ready（1.7.3。後続の調査との接続用）**
- 「AI が成果物を正確に理解できる形になっているほど、生成・レビュー・保守の品質が上がる。この性質を「AI-Ready（AI 可読）」と呼ぶ。」原則は4つ：構造化、文脈の明示、トレーサビリティ、機械可読性（表20）。「AI-Ready は、特定のファイル形式を指すものではない。」正本は一つとする（Single Source of Truth） — GB 1.7.3

### Inferences
- GB の線引きは「作業の種類」ではなく「確認・判断・受容・責任が人間にある」ことで引かれている。AI が担う領域は、生成・調査・提案・検証の支援まで含み、検証も AI が担える。ただし「採否」「リスクの受容」「受入れ判断」は人間。勉強会では「AI がやってよいこと」の一覧より、「人間が判断する 5 つの場面」（採否、重要な設計判断、未解決リスクの受容、受入れ判断、説明責任）として示すと GB に忠実になる。
- 「全件精読しない」と「全件が確認対象」は両立する。確認方法（生成方法・検証の仕組みの妥当性確認、説明できること）を選ぶ、というのが GB の整理。資料でこの区別を落とすと、「全部読め」とも「任せてよい」とも誤読される。
- 開発者向けに必要な部分は、1.2.1、1.6.3 ①〜④、1.7.1 表18、1.7.6、2.3.1。表8のうち CAIO、AI 推進担当、AI 利用環境の管理者の責務は専用部門の仕事なので資料の対象外にできる。

### Gaps
- GB は「AI の主な関与」の列を工程別に示すが、各工程で「人間がやること」の列はない（表18の活動内容の列は工程の活動）。人間側の作業は 1.2.1 ②、1.6.3 ③ から読み取るしかない。
- 設定ファイルの内容（2.1、2.2）、AI-Ready のチェックリスト（2.4 D）の詳細は、この調査の対象外（別の調査担当）。

## Q2. 自律実行の許可レベル（表29）と、各ツールの現在のモード・権限の対応

### Takeaway
表29の5段階（読み込みのみ／読み込み＋ファイル書き込み／コマンド実行／判定の仕組みによる承認／（使用しない）全権限）は、Claude Code と Codex CLI の現在の公式ドキュメントと概ね合う。ただし、Claude Code は 2026年12月の時点で auto モードが対話の起動時の既定になっており、GB の「利用を認めるかどうかは組織が判断する」の前提と食い違う運用になりうる。Copilot と Gemini CLI は GB が例を示しておらず、公式ドキュメントのモード名で補う必要がある（一部は確認できなかった）。

### Cited Findings

**GB 表29と2.3.1（原文）**
- 表29：読み込みのみ（情報収集・調査・提案生成／条件なし）／読み込み＋ファイル書き込み（コード生成・修正／書き込み範囲をプロジェクトディレクトリ内に限定）／コマンド実行（ビルド・テスト実行等／テスト環境のみ。本番環境への直接実行は禁止）／判定の仕組みによる承認（「操作の可否を、人に代わって判定の仕組み（分類器等）が判断する」／「サンドボックス・権限ルールと組み合わせて用いる。利用を認めるかどうかは組織が判断する」）／（使用しない）全権限（「確認・制限をすべて省略する」／「使用しない（組織の管理用の設定で無効化する）」） — GB 2.3.1 ① 表29
- 対応例：読み込みのみ＝Claude Code の plan、Codex CLI の `sandbox_mode = "read-only"`。読み込み＋書き込み＝Claude Code の acceptEdits とサンドボックス、Codex CLI の `workspace-write`。コマンド実行＝Claude Code のサンドボックスと権限ルール、Codex の `workspace-write`（通信は必要な場合のみ許可）と `approval_policy = "on-request"`。全権限＝Claude Code の bypassPermissions、Codex の danger-full-access は使用しない。判定の仕組みによる承認は Claude Code の auto モード。「モードの名前・内容は各ツールの版により変わるため、公式ドキュメントで確認すること。」 — GB 2.3.1 ①
- 推奨される制約（2.3.1 ②）：本番 DB・シークレット・インフラ設定ファイルへの書き込み権限を付与しない／main/master への直接プッシュ権限を付与しない／「一定規模を超える変更（例：10 ファイル又は 300 行を超える変更）の前後に人間によるレビューポイントを設ける」／フック・セキュリティ設定を無効化しない（やむを得ない場合は上長の承認を得て記録）／確認・制限をすべて省略するモードは使用しない／人が確認しない自動実行（CI、定期実行）は「許可又は拒否のいずれかとし、権限を必要最小限にする。実行時間・利用料金の上限を設け、外部への操作（push・投稿・送信等）は自動実行から外し、人の承認を経て別の処理で行う」／「ファイルの削除、権限の変更、外部への送信・公開、デプロイ、課金を伴う操作…、本番環境の更新は、実行前に人間が承認する設定とする。これらの制限は、AI への指示・設定ファイルに頼らず、サンドボックス・ネットワーク制御・権限設定等、AI 自身が解除できない技術的な措置により行う」／エージェントの認証情報は人の利用者のものと分け最小権限／操作の実行ログを残す — GB 2.3.1 ②
- 設定ファイルと強制の違い：「設定ファイルは AI への指示（文脈）であり、AI が必ず従うことを保証するものではない。行わせてはならない操作は、ツールが強制する権限設定・サンドボックス・フックにより技術的に制限する」 — GB 2.1.1
- 権限・サンドボックス・フックの3つの組み合わせ（2.3.2）：権限ルールは「ツールが強制し、AI の判断では変えられない」。サンドボックスは「シェルコマンドのファイルアクセスと通信を、OS の機能で限られた範囲に閉じ込める」が、Read・Edit・WebFetch 等のツールは対象外。フックは補助的な対策で、「主な対策は、本番環境の認証情報をエージェントから参照できないようにすること」。設定例は `.claude/settings.json` の `permissions.deny/ask/allow`、`disableBypassPermissionsMode: "disable"`、`sandbox.enabled`、`PreToolUse` フック。拒否・確認・許可は「操作を取り消せるかどうか」で分ける — GB 2.3.2
- GB の自己の位置づけ：2章の例は「2026 年 12 月時点の各ツールの仕様に基づく」、「これらを採用することを求めるものではない」 — GB 2章冒頭

**Claude Code（公式ドキュメントのモード一覧）** — [Claude Code Docs: Permission modes](https://code.claude.com/docs/en/permission-modes)（確認日 2026-12-21。ページに更新日の記載なし）
- モード：`default`（別名 `manual`。作業ディレクトリ内の読み取りなど）、`acceptEdits`（読み取り、ファイル編集、`mkdir`・`mv`・`cp` 等）、`plan`、`auto`（「Everything, with background safety checks」）、`dontAsk`（事前承認済みのツール以外は拒否。CI 向け）、`bypassPermissions`（「Everything, with a few exceptions」。「Isolated containers and VMs only」）
- auto：「A classifier model reviews actions before they run and blocks the ones it judges risky.」既定の分類モデルは Claude Sonnet 5。分類器が連続3回または合計20回ブロックすると、auto は止まり確認に戻る。「Auto mode reduces permission prompts but does not guarantee safety.」
- 要件：モデルは Opus 4.6 以降、Sonnet 4.6 以降、Haiku 5.5、または Fable。「Team and Enterprise では、auto は既定で利用可能。管理者は managed settings の `permissions.disableAutoMode: "disable"` で組織として無効にできる。」
- 重要な食い違い：「With Claude Code v2.1.283 or later, auto mode is the built-in starting permission mode for interactive terminal and VS Code sessions on every plan and provider.」つまり auto が起動時の既定になった。GB の表29は「判定の仕組みによる承認：利用を認めるかどうかは組織が判断する」とし、2.3.2 の managed-settings 例にも `disableAutoMode` を認めない場合の選択肢として書く。GB の設定例（`defaultMode: "default"`）は既定を明示する設定なので矛盾はしないが、設定しないと auto で始まる。
- bypassPermissions：「disables most permission prompts and safety checks so tool calls execute immediately, including writes to protected paths.」「Only use this mode in isolated environments like containers, VMs, or dev containers without internet access」。`permissions.disableBypassPermissionsMode: "disable"`（managed settings）で禁止できる（GB の設定例と一致）。Deny ルールは bypassPermissions でも効く（「Deny rules block in every mode, including bypassPermissions」）。
- plan の説明：取得した要約では「Reads, plus commands that the auto mode classifier reviews and approves」となっており、GB の「plan＝読み込みのみ」より広い可能性がある。要約を通した情報なので、原文を直接確認すること（未確認）。

**Codex CLI（OpenAI）** — [Codex docs: Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security)（`developers.openai.com/codex/agent-approvals-security` から 308 で転送。ページに日付なし。確認日 2026-12-21）
- `sandbox_mode`：`read-only`、`workspace-write`、`danger-full-access`。「the default `workspace-write` sandbox mode keeps network access turned off unless you enable it」。
- `approval_policy`：`on-request`、`never`、`granular`（オブジェクト形式）。「Codex and ChatGPT no longer support `approval_policy = "untrusted"`.」
- 既定：バージョン管理下のフォルダは「Auto（workspace write + on-request approvals）」、管理外のフォルダは `read-only`。
- `danger-full-access` は「Elevated Risk」「not recommended」。`--dangerously-bypass-approvals-and-sandbox`（別名 `--yolo`）。
- 新機能：Auto-review（`approvals_reviewer = "auto_review"`）は「route eligible approval requests through a reviewer agent before Codex runs the action」。GB 表29の「判定の仕組みによる承認」に当たる機能が Codex にもあるが、GB は Claude Code の auto だけを例に挙げている。GB の Codex 例（`workspace-write` と `on-request`）は現行ドキュメントと合う。

**GitHub Copilot CLI** — [GitHub Docs: Copilot CLI の autopilot](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/autopilot)、[ツールの許可](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/allowing-tools)、[コマンドリファレンス](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)（検索結果の要約。ページ本体は未取得）
- `--allow-all-tools`（「Allow all tools to run automatically without confirmation」）、`--allow-all`（別名 `--yolo`。ツール・パス・URL すべて）、`--autopilot`（「runs multi-step work until the task is done」。`--max-autopilot-continues` の既定は無制限）、`--allow-tool`／`--deny-tool` で範囲を絞る、`/allow-all`・`/yolo`、`/reset-allowed-tools`。Copilot Business／Enterprise では管理者がこれらを止められる。
- GB 表29との対応（推論）：`--allow-all`／`--yolo` は「全権限」、`--allow-tool`／`--deny-tool` の絞り込みは「コマンド実行」、autopilot は自律実行そのもの。GB はこれらに触れていない。

**VS Code の Copilot エージェント** — [VS Code Docs: Agent tools](https://code.visualstudio.com/docs/copilot/agents/agent-tools)（ページの日付 2026-12-15）
- 「Your permission level, runtime decisions, and saved approvals affect whether a call needs review.」「Making a tool available or referencing it doesn't bypass approvals and permissions.」「Approving a command doesn't expand its sandbox access.」承認の選択肢は Allow Once／Skip。Autopilot の記述あり。
- 権限レベルの名前（Default Approvals、Bypass Approvals、Autopilot 等）は、詳細ページ（Approvals and Permissions）を取得できず（URL 推測が 404）、確認できなかった。

**Gemini CLI** — 検索結果の要約のみ（公式ページ本体は未取得）：[Gemini CLI configuration](https://geminicli.com/docs/reference/configuration.md)、[Plan mode](https://geminicli.com/docs/cli/plan-mode/)
- 承認モードは `default`、`auto_edit`、`plan`、`yolo`。「YOLO mode (auto-approve all actions) can only be enabled via command line (--yolo or --approval-mode=yolo)」。plan は読み取り専用ツールのみ。管理者が設定で YOLO を無効にできる、という記述は第三者の要約（DeepWiki）による（未確認）。GB は Gemini CLI を表29の例に挙げていない（表25で Vertex AI の対応ツールとして名前が出るだけ）。

### Inferences
- GB の5段階は、ツールごとの名前に依存しない一般化として妥当。ただし、GB は Claude Code と Codex だけを例示するので、部門で使う Copilot（VS Code、Copilot CLI）の対応表は資料で補う必要がある。補うときは、公式ドキュメントで名前を確認する。
- 「使用しない」の全権限モードは、Claude Code、Codex、Copilot CLI（`--allow-all`／`--yolo`）、Gemini CLI（yolo）のすべてにあり、名前も「yolo」で共通する。技術的な禁止は、Claude Code は managed settings、Copilot は管理者ポリシー。個人の開発者の手元では、専用部門が配る設定に従う、という書き方になる（専用部門の設定の作り方は対象外）。
- 「ツールが強制し、AI が解除できない」措置（権限・サンドボックス・フック）と、AI への指示（AGENTS.md 等）を分ける考えは、Claude Code のドキュメント（Deny ルールは全モードで有効）と整合する。

### Gaps
- VS Code の Copilot の権限レベルの正式名と、組織が無効にできる設定。Approvals and Permissions のページの正しい URL が見つからなかった。
- Copilot のクラウドエージェント（GitHub 上で動く）の権限の考え方。この調査では取得していない。
- Gemini CLI の公式ページの原文。サンドボックスの設定項目も未確認。
- Claude Code の plan モードの正確な動作（上記）。

## Q3. 直近3か月の動向：承認やマージまで AI に任せる機能、長時間の自律実行、複数エージェントの並行実行

### Takeaway
2026年9月以降、AI に PR の承認まで任せる機能が複数の製品で公開された（GitHub Copilot code review、Claude Approvals、Cursor、Dash0 など）。いずれも、承認できる範囲を人間が事前に定める（ファイルのパス、ポリシー）点と、人間の承認の数を調整できる点が特徴。GB の「最終的な採否及びリスクの受容は人間が判断する」とは、方針を人間が定める限りは両立するが、1件ごとの承認を人間が行わない運用が可能になっている点で食い違いうる。GB は PR の承認を AI に任せる機能そのものには触れていない（2.3.1 は「判定の仕組みによる承認」を操作の承認に限って書く）。

### Cited Findings
- GitHub Copilot code review が PR の承認を提出できる（パブリックプレビュー）：「Copilot code review can now indicate whether a pull request is ready to approve, and admins can allow it to submit approvals.」承認は既定でオフ。有効にすると Copilot の承認は必須承認数に数えられる。承認後に新しいコミットが push されると承認は取り消される。リポジトリ管理者が承認できるファイルのパスを選べる。対象は Pro、Pro+、Max、Business、Enterprise — [GitHub Changelog 2026-09-01](https://blog.github.com/changelog/2026-09-01-copilot-code-review-can-now-approve-pull-requests/)（`github.blog/changelog/...` から 301 で転送）。
- Claude Ship（2026年11月23日ごろに発表。複数の報道による）：Code Review（一般提供）、PR Steward（ベータ。承認もマージもしない設計）、Claude Approvals（パブリックベータ）。Team と Enterprise が対象 — [InfoQ: Anthropic Claude Ship](https://www.infoq.com/news/2026/11/anthropic-claude-ship)（Anthropic の発表ページ https://claude.com/resources/articles/introducing-claude-ship は InfoQ 経由で知ったもので、直接は未取得）。
- Claude Approvals の公式ドキュメント：`.claude/approvals.yml` のポリシーで、パスごとに「何人の人間が承認するか（seats）」と「Claude が承認してよいか（`claude: approves` か `comments`）」を定める。「Use Approvals to set how many people have to approve a change, with more on risky changes and fewer on routine ones.」ドキュメントの「Merges without human review」の節：「With `seats: 0`, a pull request can merge without any human review, whether a person or a bot wrote it.」`seats: 1` ならば作成者本人だけで満たせる。GitHub のブランチルールが「1承認」を要求する場合、Claude の承認がその1承認として数えられうる。最初は `mode: observe`（判定を表示するだけ）で始めることを勧める。ポリシーはデフォルトブランチから読むので、ポリシーを編集する PR は、すでにマージ済みのルールで判定される — [Claude Code Docs: Claude Approvals](https://code.claude.com/docs/en/approvals)（確認日 2026-12-21）。
- GitHub Agent Merge（クラウド）：2026年12月15日。人間のレビューコメント、Copilot code review の指摘、GitHub Advanced Security の指摘に対応する。「承認もマージもしない」。自動マージは別の設定で、必須のレビューとチェックが通ってから — 検索結果の要約（[letsdatascience の記事](https://letsdatascience.com/news/github-agent-merge-in-the-cloud-adds-review-fixes-and-org-wi-f5a0a96b)。GitHub の一次情報は未確認）。
- Dash0 AutoMerge（2026年11月6日）：リポジトリごとに Off／Dry run／Auto-approve／Auto-merge の4モード — [Dash0 docs](https://www.dash0.com/docs/dash0/ai-sdlc/automerge)（検索結果の要約。原文未取得）。
- 実績の自己申告：Vercel は大規模モノレポの PR の 58% が人間のレビューなしでマージされると公表（2026年4月。半年以内だが直近3か月ではない）— [Vercel blog](https://vercel.com/blog/58-percent-of-prs-in-our-largest-monorepo-merge-without-human-review)（タイトルのみ確認。本文未取得）。Intercom は 19% 超の PR が人間のレビューなしで自動承認と述べる（検索結果の要約）— [Intercom blog](https://intercom.com/blog/ai-is-approving-our-pull-requests-heres-how-we-made-it-safe)（本文未取得）。いずれも自社の発表で、独立した検証はない。
- Claude Code の auto モード（上記 Q2）は、操作ごとの承認を分類器に任せる。起動時の既定が auto になったのは v2.1.283 以降 — [Claude Code Docs: Permission modes](https://code.claude.com/docs/en/permission-modes)。
- Codex の Auto-review（`approvals_reviewer = "auto_review"`）：承認の依頼をレビュー用エージェントに回す — [Codex docs](https://learn.chatgpt.com/docs/agent-approvals-security)。
- Copilot CLI の autopilot：「runs multi-step work until the task is done」。`--max-autopilot-continues` の既定は無制限 — [GitHub Docs: Autopilot](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/autopilot)（検索結果の要約）。

### Inferences
- GB と食い違う点：(1) GB 1.6.3 は「AI の生成物は、全て人間による確認の対象」とし、方法は選べる。Claude Approvals の `seats: 0` や Copilot の承認は、PR 単位では人間が見ない運用を可能にする。ただし GB 自身も「確認の方法は対象に応じて選択し、全ての生成物を精読することを前提としない」「生成物を検証する仕組みの妥当性を確認する方法を含む」と書くので、「仕組みの妥当性を人間が確認し、パスやリスクで範囲を限る」運用は GB の枠内に収まる余地がある。(2) 一方、GB 1.6.3 ②「生成 AI による評価のみをもって品質ゲートの通過条件としないことが望ましい」、2.3.1 の「ファイルの削除…デプロイ…は、実行前に人間が承認」には、AI の承認だけで通る運用は反する。(3) GB は「リリース判定」を人間が行う活動とする（表18 品質確認）。
- 開発者向けの資料では、こうした機能の有無ではなく、「自分の部門では、専用部門が有効にした範囲だけで使う」「承認を AI に任せる範囲を人間が定める」という書き方が安全。GB が書いていないことは、GB の記述として書かない。
- 「実装した AI と承認する AI を分ける」考え方は GB 1.6.3 ②（別のセッションまたは別の AI で検証）と一致する。Claude Ship への外部の批判（同じモデルが書いて承認する場合）は、GB の独立性の考え方と同じ論点（InfoQ に載ったコミュニティの懸念で、一次情報ではない）。

### Gaps
- Anthropic の Claude Ship の発表ページ、GitHub の Agent Merge の発表、Dash0 の changelog、Vercel と Intercom の本文は直接確認できなかった。
- 長時間の自律実行（時間の長さ、チェックポイント）と複数エージェントの並行実行（Claude Code のサブエージェント、Copilot の並行実行、Codex のクラウド実行など）の、直近3か月の公式発表は調べきれなかった。
- Cursor の PR Routing & Approval（https://cursor.com/docs/approval-agents.md）は検索結果のタイトルのみで、本文は未確認。

## Q4. 人間の確認が形骸化する問題についての調査・研究

### Takeaway
開発者は AI 生成コードを信用していないが、コミット前に必ず確認する人の割合は半分以下で、確認が追いつかないという回答が多い。GB の「確認が形式的になりやすい」という認識を裏付ける調査はある。ただし、確認できた調査は検証ソフトのベンダー（Sonar）や AI レビューのベンダー（CodeRabbit）によるもので、一次の報告書は直接確認できていない。反証（確認は行われている）にあたる数値もある。

### Cited Findings
- Sonar「State of Code Developer Survey」第1版（2026年1月）：開発者 1,100人超。96% が「AI 生成コードは機能的に正しくない」と考える一方、コミット前に必ず確認するのは 48%。AI 生成コードのレビューは人間のコードより労力がかかる（38%）／かからない（27%） — [The Register, 2026-01-09](https://www.theregister.com/2026/01/09/devs_ai_code/)（検索結果の要約。ページ本体は転送されて未取得）。
- Sonar の次の版：AI がコミットするコードの 65% を生成または大きく支援／76% が AI の生成速度に検証が追いつかない／コミット前に必ず確認するのは 39%（前年は 48%）。検索結果は、この版の公表日に矛盾があり、「2027年の調査」と書く情報源もあるので、公表日は未確認 — 検索結果の要約（出典 URL: https://thenewstack.io/ai-code-verification-gap/）。
- LeadDev と CodeRabbit の調査（回答者 377人。AI コードレビューのベンダーがスポンサー）：45% がコードレビューの容量を、ソフトウェアデリバリーで最大のボトルネックと回答。82% は、AI 生成コードのほとんどまたはすべてを、マージ前に人が手動でレビューしていると回答（反証側） — 検索結果の要約（URL は未取得）。
- 書いた AI がレビューもするという回答：「エンジニアとリーダーのほぼ半数が、コードを書く AI エージェントがレビューもしていると回答」 — [VentureBeat](https://venturebeat.com/ai/nearly-half-of-surveyed-engineers-and-leaders-say-the-ai-agents-that-write-their-code-also-review-it)（タイトルのみ。調査主体、日付、数値は未確認）。
- GB 自身の認識：1.6.3 ②「実装の自動化のみが進み、検証工程の速度及び処理量がこれに追従しない場合、確認が形式的なものとなり、品質リスクが高まる」、1.6.3 ③（上記）、1.6.4「実装速度が向上した場合であっても、検証待ち、手戻り又は不具合対応に要する時間が増加すれば、開発全体の効率が改善したとは言えない」 — GB

### Inferences
- GB の「確認が形式的になりやすい」を支える数値として、Sonar の「96% が信用しない／48% しか必ず確認しない」は使えるが、ベンダー調査であること、二次情報であることを書く必要がある。資料に載せる前に Sonar の一次の報告書で原文を確認すること。
- 反証側（82% が人間がレビューしている、LeadDev と CodeRabbit）もあるので、「確認が行われていない」と言い切らず、「確認が追いつかなくなる」リスクとして書くのが GB と合う。

### Gaps
- Sonar の報告書の一次情報、公表日、設問の文言。2つ目の版の公表日。
- 学術研究（レビューの形骸化、自動化バイアス、AI の提案を受け入れる率）は、今回の調査では確認できなかった。METR、DORA、Stack Overflow Developer Survey 2026 などは未調査。
- 数値を資料に使うなら、各調査の対象（職種、地域）と、複数回答かどうかを一次情報で確認する必要がある。

## Q5. ほかの公的文書や規格は、AI を使う開発で人間の関与をどう求めているか

### Takeaway
EU AI Act の第14条（人間による監督）は、リスクの高い AI システムの運用者に、AI の出力を過信する傾向（自動化バイアス）への自覚を求める。AI 事業者ガイドラインは「人間中心」を共通の指針とする。機能安全（ISO 26262）では、AI ツールを「ツール」として評価し、出力を独立した決定的な検証で確かめるという実務者の見解がある。いずれも「AI を使う開発の人間の関与」を直接定めた文書ではなく、ガイドブックと食い違うものは見つからなかった。

### Cited Findings
- EU AI Act 第14条：リスクの高い AI システムに人間による監督を求める。自動化バイアスの条項は、監督者が「the possible tendency of automatically relying or over-relying on the output produced by an AI system」に注意し続けられるようにすることを求める — [EU AI Act Service Desk: Article 14](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-14)（検索結果の要約。条文の原文は未取得）。これは、AI を組み込んだシステムを提供する場合の規定で、AI を開発に使う場合の規定ではない（GB 1.2.1 も、「AI を組み込むシステムの開発」と「開発の手段として AI を使う開発」を区別する）。
- 研究者の見解：自動化バイアスを AI Act が名指しする点は議論があり、実際にバイアスが起きたことの立証は難しい — [Laux and Ruschemeier, arXiv 2502.10036](https://arxiv.org/pdf/2502.10036v1)（検索結果の要約）。
- AI 事業者ガイドライン：第1.2版が2026年3月31日に総務省と経済産業省から公表され、現行の最新版とされる。法的拘束力はなく、事業者の自主的な検討のための指針。共通の指針は10原則で、人間中心が前提 — [総務省 本編 PDF](https://www.soumu.go.jp/main_content/001099163.pdf)（検索結果の要約。PDF の中身は未取得。「人間中心」の条文、開発者向けの記述は未確認）。
- 機能安全（ISO 26262）：AI 開発ツールの出力に対する公式の見解は見つからなかった。コンサルティング会社の見解として、AI のワークフローをツールとして扱い、ISO 26262 Part 8 第11節のツール認定の考えでツール信頼度（TCL）を評価する／仕様と追跡可能なテスト条件から作られていない AI 生成のテストは、Part 6 の証拠にできない／独立して認定された検証でない限り AI を検証のループに入れない、との主張がある — [LHP Engineering Solutions のブログ](https://www.lhpes.com/blog/ai-in-safety-critical-engineering)（検索結果の要約。ベンダーの見解）。Qt の Axivion は、静的解析の中核に AI を使わないことで認定可能性を保てる、と主張する — [Qt: AI writes the code. Who guarantees the quality](https://www.qt.io/software-insights/ai-writes-the-code.-who-guarantees-the-quality)（ベンダーの見解）。
- ISO/PAS 8800（道路車両のための AI の安全）、Automotive SPICE、NIST AI RMF、IPA の文書は、今回の調査では取得していない。

### Inferences
- GB の「AI は決定的な手段で確かめられることは決定的な手段で確かめ、AI の評価だけを品質ゲートの通過条件としない」（1.6.3 ②）は、機能安全の実務者の見解（AI の出力を、独立した決定的な検証で確かめる）と方向が合う。HMI の開発（自動車の HMI なら ISO 26262 の対象になりうる）では、GB に加えて、自社の安全規格の要求が上乗せされる、という書き方ができる。ただし、HMI の部門が対象とする規格は未確認で、依頼者に確認が必要。
- GB は政府情報システムが対象で、HMI のような製品組み込みのソフトウェアは対象外。GB 自身が「発注者である行政機関の職員向けの参考文書」と書く（1.4.2）。資料では、GB の考え方を民間の開発に読み替える旨の1文が必要になる可能性がある。

### Gaps
- AI 事業者ガイドライン第1.2版の、開発者向けの具体的な記述（人間中心、人間の判断の確保）の原文。
- EU AI Act 第14条の原文、NIST AI RMF の該当箇所、IPA の文書、ISO/PAS 8800、Automotive SPICE（PAM 4.0 など）での AI ツール利用の記述。ISO 規格は有償で、原文を確認できない。
- ガイドブックと食い違う点は、今回の範囲では見つからなかったが、確認した文書が少ないので「食い違いなし」とは言えない。
