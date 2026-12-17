# Visual Studio Code での GitHub Copilot の基本機能と操作（2026年12月16日時点）

注記: 本ノートの引用は WebFetch（要約モデル経由）の結果で、原文の逐語ではない箇所がある。資料に書く前に、各ページを自分で開いて原文を確認すること。VS Code Docs は 2026年内に URL が `docs/copilot/` から `docs/agents/` 以下へ移動しており、旧 URL は 404 または旧版の内容を返すものがある。

## 1. VS Code の Copilot の公式の名称と構成

### Takeaway
VS Code の Copilot は、「インライン候補（inline suggestions と next edit suggestions）」「Chat view」「Inline chat」「Agents window」の4つの入口で構成される。エージェントの実行基盤は「harness」で、2026年11月から Copilot harness が新規セッションの既定になった。Ask / Edit / Agent のモード切り替えは、現在は「エージェントのピッカー」（Ask / Agent / Plan）に置き換わっている。

### Cited Findings
- 概要ページの機能名: 「Try inline suggestions for code completions and next-edit suggestions directly in the editor.」「Work with an agent in the Chat view, focused on the current workspace」「Inline Chat and Quick Chat」。Agents window も名前が出る。概要ページにモード（Ask / Edit / Agent）の記述はない — [Build with AI in VS Code](https://code.visualstudio.com/docs/copilot/overview)（確認日 2026-12-16）
- 「Agents window」と「Chat view」はどちらもエージェントを実行する。Chat view は「コードを編集・デバッグしている横で協働する」用途、Agents window は「複数の独立したタスクの実行と監視」用途 — [Use the Agents window](https://code.visualstudio.com/docs/copilot/agents/agents-window)、[Agents overview](https://code.visualstudio.com/docs/copilot/agents/overview)
- ハーネスは Copilot / Local / Claude / Codex。Cloud は「実行先であって別のハーネスではない」。Local は非推奨で、2027年2月に削除予定。公式は「Start with the Copilot harness for day-to-day coding and agent tasks.」と推奨 — [Choose an agent harness](https://code.visualstudio.com/docs/agents/run/agent-harnesses)
- ハーネスの選択は「Session Target」で行い、最初のプロンプトを送る前に選ぶ。エージェントを切り替えてもハーネスは変わらない — 同上
- 組み込みエージェント（Copilot ハーネス）は Ask（読み取り専用）、Agent（変更を行う）、Plan（`/plan` で呼び出す）— 同上
- Ask エージェントは 1.142 で組み込みエージェントとして復活した（読み取り専用でコードを調べる）。Copilot harness は 2026年11月18日に新規セッションの既定になった（記事の日付 2026-11-18）。Local harness は3か月の移行期間後、2027年2月に削除 — [VS Code blog: Copilot harness](https://code.visualstudio.com/blogs/2026/11/18/copilot-harness)、[GitHub Changelog 2026-11-16](https://blog.github.com/changelog/2026-11-16-vs-code-retires-the-local-harness-in-february-2027/)（本文は未取得。URL と題名は検索結果で確認）
- チャットのセッションの制御は「Session Target」「Agent」「Language model」「Permissions」の4つ — [Chat agent mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode)
- Agents window のドロップダウンには Plan エージェントがなく、`/plan` コマンドを使う — [Use the Agents window](https://code.visualstudio.com/docs/copilot/agents/agents-window)
- チャットの入力欄から `!` を先頭に付けると、ターミナルコマンドを承認なしで即時実行できる（Local harness、クラウドセッションでは使えない）— [Chat agent mode](https://code.visualstudio.com/docs/copilot/chat/chat-agent-mode)
- GitHub Docs（日本語）は、チャットビューを「タイトルバーのチャット アイコン」で開き、モードを「チャット ビューの下部にあるエージェント ドロップダウン」で切り替えると記載。モードは「質問モード」「エージェント モード」「プラン モード」の3つ — [IDE で Copilot チャットを使う](https://docs.github.com/ja/copilot/how-tos/use-chat/use-chat-in-ide)（最終更新日の記載なし）
- 古い名称の扱い: 「Edit」モード（Copilot Edits）は、確認したどの現行ページにも記載がなかった。`@-mentions`（チャット参加者、例 `@workspace`）は、Copilot ハーネスでは「サポートされない」Local ハーネスの機能として表に載っており、「Ask Copilot directly with relevant files」と案内されている — [Chat context](https://code.visualstudio.com/docs/copilot/chat/copilot-chat-context)

### Inferences
- 勉強会では「Agents window」を使わず、Chat view の Copilot ハーネス、Agent / Ask のピッカーに絞るのが、初心者向けに簡潔と考えられる（推測）。
- Copilot Edits、`@workspace` は、現行の公式ページで見つからなかったので、資料に書かないのが安全（推測。「使えない」と断定する出典は確認できていない）。
- GitHub Docs 日本語版の「エージェント ドロップダウン」の記述は、Ask / Agent / Plan の3つとして VS Code Docs と一致する。

### Gaps
- Next Edit Suggestions の公式の別ページ（有効化の既定値、対応言語）は未確認。インライン候補のページに記述があった程度。
- 「Edit」モードが削除されたと明示する公式の記述は確認できなかった。

## 2. セットアップ（初めて使う人）

### Takeaway
VS Code を開き、Copilot の契約のある GitHub アカウントでサインインし、フォルダを信頼（Trust）する。Restricted Mode では Copilot のセットアップもエージェントの動作も止まる。Business / Enterprise は組織のアカウントとポリシーを使う。

### Cited Findings
- サインインの入口は、タイトルバーの Sign In、Accounts メニュー、ステータスバーの Copilot アイコン、Chat view。方法は GitHub / Google / Apple / GHE.com から選ぶ。完了後、ステータスバーの Copilot アイコンで状態を確認する — [Set up GitHub Copilot in VS Code](https://code.visualstudio.com/docs/copilot/setup)（確認日 2026-12-16）
- 「Restricted Mode blocks Copilot setup and prevents agents from running tools or editing files.」フォルダを信頼するよう促される — 同上
- 契約がない場合、サインインすると Copilot Free に登録される。Copilot Free は月ごとのインライン候補と AI クレジットの枠がある。モデルは契約プランの AI クレジットを消費する — 同上
- 「If your employer provides Copilot, use the account and policies for your organization.」Claude と Codex のハーネスは、Copilot の enterprise-managed settings の適用時は既定で無効 — 同上
- GitHub Copilot は 2026年6月1日から、全プランで AI クレジット課金（LLM 勉強会の前提と同じ。ここでは再確認していない）
- 必要な VS Code のバージョン: 概要・セットアップのページには記載なし。最新の安定版は 1.151（2026年12月15日）— [VS Code updates](https://code.visualstudio.com/updates)
- Business の管理者設定: GitHub Docs の組織向けポリシーのページ（Settings > Copilot の「Policies」「Models」）は、個別のポリシー名を記載していなかった — [Managing policies for Copilot in your organization](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)。「組織が上位のポリシーを設定していれば上書きできない」との記述はある

### Inferences
- Copilot 拡張機能が VS Code に標準で入っているかは、セットアップページに直接の記述がなく確認できなかった。ただし、`chat.disableAIFeatures` が「Copilot 拡張機能を無効にする」とあるので、組み込みである可能性が高い（推測）。
- 参加者が Business プランなら、モデルの一部（Claude など）は組織ポリシーで無効のことがある。事前に参加者の環境確認が必要（推測）。

### Gaps
- 必要な最小 VS Code バージョン、Business / Enterprise で管理者が有効にすべき具体的なポリシー名は確認できなかった。

## 3. チャットへのコンテキストの渡し方

### Takeaway
`#` でファイルやフォルダを指定、`+`（Add Context）から添付、Explorer からドラッグ＆ドロップ、`#selection` で選択範囲、画像の添付、スタックトレースやターミナル出力の貼り付けで渡せる。

### Cited Findings
- 「Type `#` followed by a file or folder name to mention it in your prompt」「type `#selection` to attach the code currently selected in the active editor」— [Chat context](https://code.visualstudio.com/docs/copilot/chat/copilot-chat-context)（確認日 2026-12-16）
- 「Select **Add Context** (`+` icon) and then **Files & Folders**」「**Add Context** (`+` icon) > **Files**」— 同上
- 「Drag and drop files or folders from the Explorer view, Search view, or editor tabs onto the Chat view」。ブラウザからの画像のドラッグ＆ドロップも可 — 同上
- 画像を添付して質問できる。「paste stack traces, terminal output, or code snippets directly into the chat input」— 同上
- 1.150（2026年12月9日）で、デバッグセッションをチャットに添付できる機能が追加された（「スナップショットで、ライブのデバッガ操作はできない」）。マルチルートのワークスペース対応（Experimental）では「Add Context > Folder」— [VS Code 1.150](https://code.visualstudio.com/updates/v1_150)
- チュートリアルでは `#codebase` を使う例がある — [Using tools with agents](https://code.visualstudio.com/learn/agents/1-using-tools-with-agents)
- GitHub Docs（日本語）: プロンプトで「`#`」に続けて変数名を入力する — [IDE で Copilot チャットを使う](https://docs.github.com/ja/copilot/how-tos/use-chat/use-chat-in-ide)

### Inferences
- 初心者向けには「#ファイル名」「+ から添付」「選択範囲」の3つで足りる（推測）。

### Gaps
- 新しい Chat view で、ターミナル出力を右クリックなどで添付する専用操作の有無は確認できなかった。`@terminal` などの参加者は現行 Copilot ハーネスでは対象外（上記）。

## 4. エージェントの編集とコマンド実行の流れ（承認、差分、Keep / Undo、チェックポイント）

### Takeaway
エージェントのツール実行は承認を求められ（Allow Once / Skip など）、編集結果は差分で確認して Keep か Undo を選ぶ。リクエスト単位で Restore Checkpoint により、ファイルとチャット履歴を巻き戻せる。

### Cited Findings
- 承認プロンプトにはツール名、入力、対象のコマンド・パス・宛先が表示される。ボタンは「Allow Once」と「Skip」。範囲は「In this Session」「Always Allow」— [Manage approvals and permissions](https://code.visualstudio.com/docs/agents/run/approvals)
- 権限レベル（Copilot ハーネス）: 「Manual permissions」（既定）、「Assisted permissions」、「Allow all」— 同上
- 一方、チュートリアル（Learn）の別ページは「Default Approvals」「Bypass Approvals」「Autopilot (Preview)」と記載 — [Using tools with agents](https://code.visualstudio.com/learn/agents/1-using-tools-with-agents)。**両者が食い違う**。クイックスタートの表記は「Manual permissions」。名称が変更途中の可能性があり、画面を実際に見て確認する必要がある
- 端末コマンドの承認ルールは `chat.tools.terminal.autoApprove`。サンドボックスは `chat.agent.sandbox.enabled`（macOS、Linux、WSL2。Windows ネイティブの記載は確認できなかった）— 検索結果の要約による（二次）。原文は [Manage approvals and permissions](https://code.visualstudio.com/docs/agents/run/approvals) で要確認
- 承認を保存済みにした後のリセットは、コマンド「Chat: Reset Tool Confirmations」（検索結果の要約）
- Keep / Undo: 「**Keep** retains the changes and clears their pending-review state.」「**Undo** reverts them without rewinding the agent conversation.」変更ごとにも、ファイル単位・全ファイル単位でも操作できる — [Review and revert agent changes](https://code.visualstudio.com/docs/agents/run/review-code-edits)
- 保留中の編集は既にディスクに保存されており、アプリやテストは変更後のファイルで動く — 同上（検索結果の要約）
- 変更されたファイルをエージェントの応答で選択すると差分が開く。ファイルの pill で、全変更をマルチ差分エディタで開ける — [Review code edits（旧 URL）](https://code.visualstudio.com/docs/copilot/chat/review-code-edits)
- チェックポイント: 「Before processing each request, VS Code creates a snapshot of affected workspace files.」操作は、前のリクエストにホバーして「Restore Checkpoint」を選び、確認する。「It doesn't reverse completed terminal commands, network requests, deployments, or changes that tools made to external services.」— 同上、[Review and revert agent changes](https://code.visualstudio.com/docs/agents/run/review-code-edits)
- Keep と Undo は 1.144 で、ファイル単位・変更単位に対応した — [VS Code blog: Copilot harness](https://code.visualstudio.com/blogs/2026/11/18/copilot-harness)
- 実行中のリクエストは、Send のドロップダウンの「Steer with Message」「Stop and Send」で制御できる。停止しても、完了済みの操作は元に戻らない — [Agent quickstart](https://code.visualstudio.com/docs/agents/quickstart)、[Agents overview](https://code.visualstudio.com/docs/copilot/agents/overview)
- 1.151（2026年12月15日）: Test Explorer などからの「Fix Test Failure」（失敗をエージェントに渡して修正と再実行）— [VS Code 1.151](https://code.visualstudio.com/updates/v1_151)

### Inferences
- 初心者のハンズオンでは、権限は既定（Manual permissions）のまま、承認で「何を実行しようとしているか」を読む練習が適切（推測。公式のクイックスタートも既定で行う）。
- 「Allow all」や Autopilot は初心者向けの資料に入れない方が無難（推測。公式の警告は検索結果の要約で「破壊的な操作も含めて承認を省く」とされる）。
- Copilot ハーネスは編集を直接ディスクへ書くので、Undo と Restore Checkpoint の使い分け（一部だけ戻す → Undo、ある時点まで戻す → Restore Checkpoint）が、安心して使うための基本操作になる。

### Gaps
- Keep の画面上のボタンの位置・見た目（全体の Keep、Undo All の表記）は、ページ間で表記が揺れており確認できなかった。「Undo All」「Fork」は、検索要約には出たが、原文ページの取得では確認できなかった。
- 承認の画面の実物は未確認（サインインできない環境のため）。

## 5. モデルの選択

### Takeaway
チャット入力欄のモデルピッカー（Language model）でモデルを選ぶ。Auto は、作業の複雑さと可用性で1リクエストごとにモデルを選ぶ。thinking effort は、推論モデルのピッカーから設定する。

### Cited Findings
- 「Use the language model picker in the chat input field to change the model」— [AI language models in VS Code](https://code.visualstudio.com/docs/copilot/customization/language-models)
- Auto: 「Automatically selects a single model per request based on task complexity and availability.」— 同上
- thinking effort: 「Some models support configurable thinking effort, context size, and other parameters.」モデルピッカーで推論モデルを選び、名前の横の矢印から「Thinking Effort」のサブメニューを開く（検索結果の要約）。推論モデルでないもの（GPT-4.1 など）にはサブメニューが出ない — [Automatic model selection](https://code.visualstudio.com/docs/agent-customization/automatic-model-selection)（検索結果の要約。原文は未取得）
- クイックスタートの既定は「Language model: Auto」。「モデルの比較や追加のツール設定は、最初のタスクでは不要」— [Agent quickstart](https://code.visualstudio.com/docs/agents/quickstart)
- 1.149（2026年12月2日）と 1.150（2026年12月9日）で、ピッカーに「Routers」タブ（モデルルーター、Experimental）が追加された。基本操作ではない — [1.149](https://code.visualstudio.com/updates/v1_149)、[1.150](https://code.visualstudio.com/updates/v1_150)
- 1.149: 応答の進行表示に、作業時間と出力トークン数のリアルタイム表示（Experimental）— 同上

### Inferences
- 勉強会は Auto から始め、「モデルを選んで差を見る」を発展として扱うのが公式の入門と整合する（推測）。
- 参加者のプランと組織ポリシーで、ピッカーに出るモデルが異なる可能性が高い（推測）。

### Gaps
- Auto が組織ポリシーで使えるか、Business での扱いは確認できなかった。

## 6. インライン候補、Inline chat

### Takeaway
ゴーストテキストを Tab で受け入れ、Esc で却下する。Inline chat は Ctrl+I で、結果は差分で表示され、Keep か Undo で決める。

### Cited Findings
- 「Dimmed text at your cursor suggests how to complete the code you're writing.」「Press Tab to accept it, or Escape to dismiss it.」— [Inline suggestions](https://code.visualstudio.com/docs/copilot/ai-powered-suggestions)
- Next edit suggestions: 「Based on your recent edits, Copilot suggests another change and where to make it.」Tab で提案箇所へ移動し、もう一度 Tab で受け入れ、Escape で却下 — 同上
- 有効化・無効化は、ステータスバーの Copilot メニュー、または設定 `github.copilot.enable` — 同上
- Alt+] による候補の切り替えは、このページに記載なし。代わりに「next and previous controls」で候補を比較する — 同上
- Inline chat: Ctrl+I（Windows、Linux）または、タイトルバーの Chat メニューの「Open Inline Chat」。プロンプトはアクティブなエディタのコードに限定され、結果は差分で表示、Keep / Undo で決める — [Inline chat](https://code.visualstudio.com/docs/copilot/chat/inline-chat)

### Gaps
- C 言語での補完の挙動の公式説明は確認できなかった（言語に依存する記述なし）。

## 7. 公式の入門チュートリアルの構成

### Takeaway
公式の入門は、すべて「エージェントに作らせる」題材（Web アプリ）で、Chat view か Agents window でプロンプトを送り、承認と差分を確認する流れ。コード補完から始まる構成ではない。

### Cited Findings
- Quickstart「Complete your first task with an agent」: フォルダ `agent-quickstart` を開き、Trust、Chat view で新規チャット、Session Target=Copilot、Agent=Agent、Language model=Auto、Permissions=Manual permissions。プロンプトで、単一の `index.html` にタスクリストの Web アプリ（追加、完了、削除、ローカルストレージ保存）を作らせ、統合ブラウザで検証させる。承認で「Allow in this Session」を選ぶ。「Restore Checkpoint」で巻き戻す — [Agent quickstart](https://code.visualstudio.com/docs/agents/quickstart)
- Tutorial「Agentic coding in VS Code」: `myportfolio` フォルダを作り `git init`、Agents window でポートフォリオページを作らせ、統合ブラウザで確認、テーマ切り替えを追加、バグ修正、コミット。3つの節、28のサブステップ。所要時間の記載なし — [Tutorial: Agentic coding in VS Code](https://code.visualstudio.com/docs/getstarted/getting-started)
- Learn「Using tools with agents」: リポジトリで認証フローを説明させる、Configure Tools、`#codebase`、ツールセット、権限レベル、サンドボックス。13節。手を動かす課題は「同じ作業を3通りで実行」— [Using tools with agents](https://code.visualstudio.com/learn/agents/1-using-tools-with-agents)

### Inferences
- 公式の題材は Web アプリで、組み込み（C 言語）の業務に直結しない。勉強会では、既存の C のコードを読む・説明する・修正する題材に置き換える価値がある（推測）。

## 8. 日本語の言語パックでの表記

### Takeaway
未確認。公式の日本語 UI の表記（ボタン、メニュー）は確認できなかった。

### Cited Findings
- GitHub Docs の日本語版では「チャット ビュー」「エージェント ドロップダウン」「質問モード」「エージェント モード」「プラン モード」と訳されている — [IDE で Copilot チャットを使う](https://docs.github.com/ja/copilot/how-tos/use-chat/use-chat-in-ide)。ただし、これは VS Code の画面上の表記ではない
- 表示言語は「Japanese Language Pack for Visual Studio Code」で切り替え、Copilot の応答言語は設定 `github.copilot.chat.localeOverride` で別に指定する（第三者のブログによる検索結果の要約。公式では未確認）

### Gaps
- Keep、Undo、Allow Once、Restore Checkpoint、Session Target などの日本語表記は「未確認」。言語パックでの画面は未撮影。

## 9. 直近3か月（2026年9月〜12月）のリリースノートの変更

### Takeaway
基本操作に関わる大きな変更は、Copilot ハーネスの既定化（1.143 以降、2026年11月）、Ask エージェントの復活（1.142）、Keep / Undo の細分化（1.144）、Local ハーネスの非推奨。直近の 1.149〜1.151 は基本操作の変更が少ない。

### Cited Findings
- 最新の安定版 1.151 は 2026年12月15日。1.150 は 2026年12月9日、1.149 は 2026年12月2日（毎週リリース）— [VS Code updates](https://code.visualstudio.com/updates)、[1.150](https://code.visualstudio.com/updates/v1_150)、[1.149](https://code.visualstudio.com/updates/v1_149)
- 1.142: Ask が組み込みエージェントとして復帰。1.143: Copilot ハーネスが新規セッションの既定。1.144: Keep と Undo が、ファイル・変更単位に。1.145: 長いチャットの再オープンが高速化 — [VS Code blog: Copilot harness](https://code.visualstudio.com/blogs/2026/11/18/copilot-harness)（日付の対応する版の正確なリリース日は未確認。Visual Studio Magazine は 1.142 を 2026年10月15日の記事で報じている）
- 1.150: デバッグセッションのチャット添付、再起動後のセッション再開 — [1.150](https://code.visualstudio.com/updates/v1_150)
- 1.151: Fix Test Failure、画像生成の GA（Pro、Pro+、Business、Enterprise に含まれ、AI クレジットを消費）— [1.151](https://code.visualstudio.com/updates/v1_151)
- 1.149、1.150 のリリースノートは、承認、チェックポイント、エージェントのピッカー、インライン候補の変更に言及していない — 同上

### Gaps
- 1.143〜1.148 のリリースノートの本文は未取得。1.146 で Local の非推奨とする第三者記事の記述は、公式で未確認。

## 10. 依頼者の主張「約1時間で入門から少し発展までのハンズオン」への裏付けと反証

### Takeaway
公式の入門は1つのタスクで完結する短い構成で、入門の範囲を1時間に収めることは可能と考えられる。ただし、公式の入門が、時間の目安を示していない。反証となる資料も直接は見つからなかった。

### Cited Findings
- 公式クイックスタートは「モデルの比較や追加のツール設定は不要」と、最初のタスクを単純に絞っている — [Agent quickstart](https://code.visualstudio.com/docs/agents/quickstart)
- 公式の Tutorial は28ステップで、所要時間の記載がない — [Tutorial](https://code.visualstudio.com/docs/getstarted/getting-started)
- 1つのタスクを3通りで実行する課題が公式にある（所要時間は不明）— [Using tools with agents](https://code.visualstudio.com/learn/agents/1-using-tools-with-agents)

### Inferences
- 反証になりうる点（推測）: (a) 参加者のサインイン、フォルダの Trust、組織ポリシーでの詰まりが、時間を食う。(b) 権限レベル、サンドボックス、ツールセット、カスタマイズは、公式が1節ずつ別のページで扱うほど量が多い。発展の範囲を絞らないと1時間に収まらない。(c) 公式の題材は Web アプリで、組み込みの C の業務とずれる。
- 裏付けになる点（推測）: インライン候補、チャット、エージェント、コンテキスト、Keep / Undo、モデルの6点は、それぞれ1つの操作で足りる。

### Gaps
- 「1時間のハンズオンが、Copilot 初心者に適切か」を直接検証した公式の資料や研究は確認できなかった。
