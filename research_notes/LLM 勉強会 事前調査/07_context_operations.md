# コンテキストウィンドウの運用（圧縮、セッションの切り替え、マルチエージェント）

調査日: 2026年12月16日。取得はすべて当日。ツール呼び出しの上限（約15回）に近づいたため、一部は検索結果の要約のみで、その旨を明記した。公式ドキュメントの引用は WebFetch の抽出結果に基づく（要約モデルを通しているため、原文との一字一句の一致は書く前に再確認が必要）。

## 判定の一覧

| 主張 | 判定 | 一言 |
| --- | --- | --- |
| A. `/compact` で会話を圧縮できる | 裏付けられた | Copilot CLI、VS Code、Claude Code、Codex のすべてに手動の圧縮コマンドがある。自動の圧縮もある（Codex のみ今回確認できず） |
| B. 同じ話題ならセッションを変えないほうがよい | 条件付き | GitHub Docs は「複数フェーズ、反復、探索的な作業は続ける」と述べる。ただし、何度も圧縮した後や、方向が違ったときは新しく始めることも推奨している |
| C. 別の話題ならセッションを切り替えたほうがよい | 裏付けられた | GitHub Docs、VS Code Docs、Claude Code Docs の3つが明記している |
| D. マルチエージェントでは使えるコンテキストが実質的に増える | 条件付き | サブエージェントが別のコンテキストウィンドウを持つことは公式に明記。ただし、合計のトークン消費は増え、情報は共有されない。Claude Code Docs は「コンテキスト切れはもはや主な問題ではない」と述べる |

## 1. 会話の圧縮（compaction）の仕組みと操作

### Takeaway
4ツールとも、手動の圧縮コマンドと自動の圧縮を持つ（Codex の自動圧縮は今回確認できなかった）。圧縮は古い履歴を要約に置き換えるもので、細部は失われ、元に戻せない。Copilot CLI の自動圧縮は、コンテキストウィンドウの約80%で開始する（GitHub Docs の記述）。

### Cited Findings

#### GitHub Copilot CLI
- 公式ページ「Managing context in GitHub Copilot CLI」（日本語版の題名「GitHub Copilotのコンテキストの管理」）。公表日・更新日は不明（取得日 2026-12-16）。 — [英語版](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management)、[日本語版](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)
- `/compact` の原文（英語版）: "In the Copilot CLI and GitHub Copilot app, compaction can happen automatically or you can trigger it with `/compact`." Esc で手動圧縮をキャンセルできる。 — [英語版](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management)
- `/compact` の日本語版: 「Copilot CLIとGitHub Copilot appでは、`/compact` コマンドを入力することで、いつでも手動で圧縮をトリガーできます。」 — [日本語版](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)
- `/context` の原文: "In the Copilot CLI and GitHub Copilot app, use `/context` to check usage for the current session." 出力は、モデルのウィンドウ全体、使用中のトークン、内訳（システムプロンプト、カスタム指示、ツール、メッセージ、空き、バッファー）。 — 同上
- 自動圧縮の閾値（英語版）: "when your conversation reaches approximately 80% of the context window's capacity," 圧縮がバックグラウンドで始まる。"If the context fills to approximately 95% before compaction finishes, Copilot CLI pauses briefly" — [英語版](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management)
- 同じ内容の日本語版: 「会話がコンテキスト ウィンドウの容量の約 80% に達すると、Copilot CLI自動的にバックグラウンドでコンテキストの圧縮が開始されます。」「コンパクションが完了する前にコンテキストが約 95% に満たされた場合、 Copilot CLI は圧縮が完了するまでしばらく一時停止してから続行します。」 — [日本語版](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)
- 残るもの: "Replaces the old conversation history with the summary, along with any original user instructions"。計画や To-Do リストの現在の状態も含む。圧縮中に追加されたメッセージも保持される。 — 同上
- 失われるもの: "fine-grained details—such as the exact wording of every message, the full output of every command"。"You can't reverse a completed compaction." 日本語版: 「細かい詳細 (すべてのメッセージの正確な文言、すべてのコマンドの完全な出力、長い会話の早い段階で行われた小さな決定など) は含まれない場合があります。」「完成した圧縮を元に戻すことはできません。」 — 同上
- チェックポイント: "A checkpoint can be a saved summary produced by compaction"。ほとんどのクライアント（Copilot CLI を含む）で自動作成される。`/session checkpoints` で一覧できる。 — [英語版](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management)
- コマンドリファレンス（英語）: `/compact` は "Summarize the conversation history to reduce context window usage."、"Optionally provide focus instructions to steer the summary—for example, `/compact focus on the auth module`."。`/context` は "Show the context window token usage and visualization." — [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)（ページが長大で、取得は前半と中盤のみ。日本語版は未取得）
- 公式の起動時期の記述: 検索結果の要約によると、2026年1月の GitHub changelog が「95%に近づくと圧縮が始まり、事実上無限のセッションが可能」と説明している（検索結果の要約のみ。原文は未確認）。現行の GitHub Docs は 80% 開始・95% で一時停止と記述しており、changelog と記述が異なる。書くときは現行の GitHub Docs に合わせる。 — 検索結果: [changelog 2026-01-14](https://github.blog/changelog/2026-01-14-github-copilot-cli-enhanced-agents-context-management-and-new-ways-to-install/)（二次的な要約。未確認）
- ユーザーが閾値を変更できるか: 検索で見つかった GitHub issue #3026 は、Claude Code にある閾値の設定が Copilot CLI にはない、と述べる（issue の記述。公式ドキュメントでの確認はしていない）。 — [issue #3026](https://github.com/github/copilot-cli/issues/3026)

#### VS Code の GitHub Copilot
- ページ「Chat sessions」相当（URL: code.visualstudio.com/docs/copilot/chat/chat-sessions）。ページの最終更新日: 12/15/2026（2026年12月15日）。 — [VS Code Docs](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)
- 使用量の表示: "The context window control in the chat input shows how much context the active chat uses."。ホバーでトークン数、カテゴリー別の内訳、セッションの AI クレジットの合計が出る。 — 同上
- 圧縮の原文: "Compaction summarizes earlier history to free context space and reduce tokens sent with subsequent requests." "Conversations compact automatically when the context window fills." — 同上
- 自動圧縮の無効化: 設定 `github.copilot.chat.summarizeAgentConversationHistory.enabled` を `false`。 — 同上
- 手動圧縮: `/compact`（保持したい内容を付けられる。例 `/compact focus on the database schema decisions`）。コンテキストウィンドウのコントロールから "Compact Conversation" も選べる。 — 同上
- 自動圧縮が何 % で始まるかの記述: このページには見つからなかった（抽出結果に記載なし）。

#### Claude Code
- 「Explore the context window」: "When a long session compacts, Claude Code summarizes the conversation history to fit the context window." `/compact` は "replaces the conversation with a structured summary." — [Claude Code Docs: context window](https://code.claude.com/docs/en/context-window.md)（日本語版 [code.claude.com/docs/ja/context-window](https://code.claude.com/docs/ja/context-window) の存在を検索で確認。公式の日本語版なので用語の根拠にはしない）
- 自動圧縮: "Claude Code compacts automatically as you approach the auto-compact window, so a long conversation doesn't end your session." 閾値はモデルと設定による（「Default auto-compact thresholds」のページ参照。具体値は未取得）。`/autocompact 500k` のようにトークン数で変更できる。 — 同上
- 圧縮後に残るもの（表）: システムプロンプト、プロジェクトルートの CLAUDE.md、自動メモリ、プランモードの計画はディスクから再読み込み。"Claude gets back up to five of the most recently modified files."。呼び出したスキルは上限つきで再追加。パス指定のルールとサブディレクトリの CLAUDE.md は要約に含まれ、必要になったときに再読み込み。 — 同上
- 圧縮の例（図の数値）: 圧縮前 22,225 トークン、圧縮後 17,095 トークン（例示の数値。"The counts are illustrative"）。 — 同上
- 集中して圧縮: `/compact focus on the auth bug fix`。"The summary keeps what you choose instead of what the automatic pass guesses is important." — 同上
- 一部だけ圧縮: `/rewind` で "Summarize from here" / "Summarize up to here"。 — 同上
- 確認: `/context` で内訳。 — 同上
- コスト: "`/compact` is itself a big request, since it reads the whole conversation to summarize it" — [Best practices](https://code.claude.com/docs/en/best-practices)
- 圧縮で指示が消える注意: "the sentence can get lost when the conversation compacts, so anything that matters belongs in a deny rule." — 同上

#### OpenAI Codex
- URL は developers.openai.com/codex/... から learn.chatgpt.com/docs/... へ 308 で転送された。ページに日付の記載なし。 — [Codex developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
- `/compact`: "Summarize the visible chat to free tokens."、"Codex replaces earlier turns with a concise summary, freeing context while keeping critical details."、"Use after long runs so Codex retains key points without blowing the context window." — 同上
- `/status` で "remaining context capacity" を確認。 — 同上
- 自動圧縮: 取得した範囲には記述がなかった。サイドバーに「Compaction」の API ガイドがあることのみ確認。

### Inferences
- GitHub Docs の「80% で開始」は Copilot CLI の記述。VS Code の記述は「いっぱいになったとき」で、% は書かれていない。資料に書くなら、80% は Copilot CLI の数値と明示する。
- 4ツール共通の要点は「古い履歴を要約に置き換える。細部は失われる。復元できない」。

### Gaps
- Copilot CLI の自動圧縮の閾値の変更方法（公式ドキュメントでの記述）は確認できなかった。
- Codex の自動圧縮の有無と閾値、Claude Code の既定の閾値は確認できなかった。
- 日本の実務者の呼び名は 5. を参照。

## 2. セッションを続けるか切り替えるか

### Takeaway
GitHub Docs は、関係ない作業への切り替え、何度も圧縮した後、方向が違ったときに新しいセッションを推奨し、複数フェーズ・反復・探索的な作業では続けることを勧める。Claude Code Docs も、関係ない作業の間で `/clear` し、2回の修正の後は `/clear` して新しいプロンプトを書くよう推奨している。

### Cited Findings

#### GitHub Copilot（GitHub Docs）
- 続ける場合: 複数フェーズの作業、問題の反復、探索的な作業（抽出結果による言い換え。原文の引用は未取得）。 — [英語版](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management)
- 新しく始める場合: "You're switching to an unrelated task. Copilot doesn't need the context of your previous work"、"The conversation has gone through many compactions" — 同上
- 日本語版: 「関連のないタスクに切り替えます。」「会話は多くの圧縮を経て、要約プロセスで重要なコンテキストが失われていると感じています。」。作業が間違った方向に進んだときも新しく始める選択肢がある。 — [日本語版](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)
- セッションの再開: 「一部のクライアントとサーフェスでは、最初からやり直す代わりに、前のセッションを再開して既存の会話コンテキストを保持したまま続けられます。」 — 同上
- このページには `/clear`、`/new`、`/resume` の説明はない（`/resume` の語も出ない）。

#### Copilot CLI のコマンド
- `/clear [PROMPT]`、`/new [PROMPT]`、`/reset [PROMPT]` は同じ行: "Start a new conversation. `/new worktree` starts an empty session in a new Git worktree instead of clearing the current one" — [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)
- `/resume` または `--resume` でセッションの選択画面を開き、前のセッションを再開できる。サイドバーに過去のセッションが出る。 — 同上

#### VS Code
- "run `/clear` in the Chat view to archive the current chat and start a new one." Agents ウィンドウでは New Session。 — [VS Code Docs](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)
- 決定表: "Start related work with fresh context" は入れ子のセッション（対応する場合）、"Begin unrelated work" は新しいセッション（抽出結果による要約。原文は表の語）。別の会話は、ファイルの変更を分離しない。変更を分けるなら新しい worktree。 — 同上

#### Claude Code
- `/clear` は関係ない作業の間に使う: "`/clear` between unrelated tasks. It costs nothing, and it means the next task doesn't keep paying for the previous one's history." `/clear oauth-migration` で離れるセッションに名前を付けて、後で戻れる。 — [Best practices](https://code.claude.com/docs/en/best-practices)
- context-window ページ: "Clear between tasks: run `/clear` when switching to unrelated work. Old conversation crowds out the files you need next and costs tokens on every message." — [context window](https://code.claude.com/docs/en/context-window.md)
- 移行の注記（反証側）: "The context window is your main constraint, manage it aggressively" という従来の助言について、"Most current models have a 1M-token window and compaction happens on its own, so running out is rare. `/clear` between tasks is still worth doing, because a focused context gets you better answers and costs less." — [Best practices](https://code.claude.com/docs/en/best-practices)
- 失敗した試行の履歴（主張 B への反証）: "If you've corrected the same thing twice and it's still wrong, a third correction mostly adds to a conversation that already contains two failed attempts for Claude to keep re-reading. `/clear` plus one new prompt that folds in what you learned works better almost every time." — 同上
- 長時間の放置: "a session past about 200K tokens that sits idle is compacted shortly before the cache expires, so after lunch you continue from a summary. If you don't need the history at all, a fresh session still costs less." — 同上
- 仕様のファイルから新しいセッションで作る: "Once `SPEC.md` exists, start a fresh session to build from it, so the build begins with a clean context and a written definition of done." — 同上
- 再開: `/rename oauth-migration` と `claude --resume oauth-migration`。`/rewind` は会話、コードの両方、またはどちらかを巻き戻す。 — 同上
- 別のコスト: プロンプトキャッシュは、サブスクリプションで約1時間、API キーなどで5分（同ページ）。「全リクエストが会話全体を再送する」ので、関係ない作業が溜まると、毎ターン再読み込みされる。

#### OpenAI Codex
- `/clear`: "Codex clears the terminal, resets the visible transcript, and starts a fresh chat in the same CLI session." `/new`: "Start a new chat inside the same CLI session." `/resume`: "Resume a saved chat from your session list." `/fork`: "Branch the active session to explore a new approach without losing the current transcript." — [Codex developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
- Codex の公式ドキュメントで「関係ない作業のときは新しいチャット」と推奨する記述: 取得した範囲では見つからなかった。

### 主張 B・C の判定
- B（同じ話題なら変えない）: 条件付き。GitHub Docs は続ける場面を挙げるが、「何度も圧縮した後」「間違った方向」は同じ話題でも新しく始める理由になる。Claude Code は、同じ話題でも2回の修正の失敗の後は `/clear` を推奨する。「履歴が残るので有利」は、圧縮が情報を失うことと、失敗の履歴が悪影響になることで限定される。
- C（別の話題なら切り替える）: 裏付けられた。GitHub Docs、VS Code Docs、Claude Code Docs のすべてが推奨。理由は、不要な履歴が空きを使い、トークンを消費し（毎回再送）、回答の質を下げうるため（Claude Code Docs: "a focused context gets you better answers and costs less"）。

### Inferences
- 3社の理由の書き方は異なる。GitHub は「前の作業の文脈は不要」、Claude Code は「コストと集中」を挙げる。

### Gaps
- 「同じ話題では履歴を残すほうが回答の質が上がる」ことを直接述べた公式の記述は確認できなかった。GitHub Docs の「続ける場面」の列挙のみ。
- Anthropic の記事（claude.com の "Using Claude Code: session management and 1M context"、2026年4月）は検索で存在を確認しただけで、原文は未取得。

## 3. セッションをまたいで情報を引き継ぐ手段

### Takeaway
公式が挙げる手段は、設定ファイル（CLAUDE.md、カスタム指示）、セッションの再開、計画のファイル化、チェックポイント。Copilot のメモリ機能は今回調べきれなかった。

### Cited Findings
- Claude Code: 圧縮後も CLAUDE.md と自動メモリはディスクから再読み込みされる。プランモードの計画も同様。 — [context window](https://code.claude.com/docs/en/context-window.md)
- Claude Code: 仕様のファイル（`SPEC.md`）を書いてから新しいセッションで作る。 — [Best practices](https://code.claude.com/docs/en/best-practices)
- Claude Code: `claude --resume <名前>` で再開。 — 同上
- Copilot CLI: 前のセッションを再開、チェックポイント（圧縮の要約）、計画と To-Do は圧縮で保持される。 — [GitHub Docs](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management)
- Anthropic の multi-agent research system: リードエージェントは計画をメモリに保存する。理由は "if the context window exceeds 200,000 tokens it will be truncated." また、制限の近くでは "spawn fresh subagents with clean contexts" し、保存した計画を取り出す。公表日 2025年6月13日。 — [Anthropic Engineering](https://www.anthropic.com/engineering/multi-agent-research-system)（半年より古い。計画をファイルに保存する運用は、上記 Claude Code Docs の SPEC.md と一貫しており、今も成り立つ）
- 日本語の二次情報: 圧縮で会話は要約に置き換わるため、引き継ぎたい決定事項は CLAUDE.md に書き出す、という Qiita 記事の紹介（検索結果の要約のみ）。 — 二次情報: [Qiita](https://qiita.com/yureki_lab/items/d6c0c93c4f97dd9498c0)（未確認）

### Gaps
- Copilot のメモリ機能、カスタム指示の「セッションをまたぐ」説明は取得できなかった。
- 「要約や引き継ぎのメモを作って新しいセッションで再開する」ことを推奨する GitHub Copilot の公式の記述は見つからなかった。Claude Code の SPEC.md が最も近い。

## 4. サブエージェント／マルチエージェント

### Takeaway
VS Code、Copilot CLI、Claude Code、Codex のいずれも、サブエージェントは別のコンテキストで動くと述べる。ただし、合計のトークン消費は減らず、増える。「使えるコンテキストが実質的に増える」は、メインの会話を守るという意味では成り立つが、単純な増加ではない。

### Cited Findings

#### 別のコンテキストウィンドウ
- Copilot CLI（GitHub Docs）: "Copilot can delegate work to subagents, which have context windows separate from the main agent." 日本語版: 「Copilot は、メイン エージェントとは別のコンテキスト ウィンドウがあるサブエージェントに作業を委任できます。」 — [英語版](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management)、[日本語版](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)
- Copilot CLI のコマンド: `/fleet` は "Enable parallel subagent execution of parts of a task." — [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)。GitHub Docs のコンテキスト管理のページには fleet の言及はなかった。
- VS Code Docs（"Use subagents in Visual Studio Code"、2026年12月15日付）: "A subagent performs a focused task in its own context and returns a result to the main agent." "This keeps intermediate research or review out of your main conversation" — [VS Code Docs: subagents](https://code.visualstudio.com/docs/copilot/agents/subagents)
- VS Code Docs: "Subagents make their own model requests, so a smaller main context doesn't necessarily mean lower total usage or cost."（合計の使用量は減らない）。サブエージェントには渡した文脈しか届かない（"a subagent gets only the task and context supplied to it"）。独立した作業だけを並列にする: "Delegate independent work in parallel only when the tasks don't depend on each other's results." 小さな編集や簡単な調べものには直接の依頼で足りる。 — 同上
- Claude Code: "Each subagent runs in its own context window with a custom system prompt, specific tool access, and your permission rules. It also sends its own requests, which count toward the same usage limits as your main conversation." "the subagent does that work in its own context and returns only the summary." — [Sub-agents](https://code.claude.com/docs/en/sub-agents.md)
- Claude Code context-window ページ: サブエージェントは別のコンテキストウィンドウで調べ、"Only the summary and a small metadata trailer come back." 例示で、メイン 22,225 トークン、サブエージェント側に別の 9,890 トークン。 — [context window](https://code.claude.com/docs/en/context-window.md)
- Claude Code のエージェントチーム（実験的、既定で無効）: "Teammates work independently, each in its own context window"。"The lead's conversation history does not carry over." 表: サブエージェントは "Own context window; results return to the caller"、チームは "Own context window; fully independent"。トークン: サブエージェントは "Lower: results summarized back to main context"、チームは "Higher: each teammate is a separate Claude Code instance"。 — [Agent teams](https://code.claude.com/docs/en/agent-teams.md)
- Codex: サブエージェントは "moving noisy work off the main thread"。"Return summaries from subagents instead of raw intermediate output." ページに日付の記載なし。 — [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

#### 主張 D への反証
- Codex: "subagent workflows consume more tokens than comparable single-agent runs." — [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- Claude Code（Best practices）: サブエージェントのコストは "mostly tokens"、"a fresh subagent first has to gather context your conversation already had, so it can end up *slower* than doing the task where you are." — [Best practices](https://code.claude.com/docs/en/best-practices)
- Claude Code（Best practices の移行表）: 旧助言「Use subagents to protect your context window」について、"Running out of context is rarely the problem anymore. Subagents are still great for parallel work, keeping noisy output out of your way, and independent review, but each of those costs extra tokens." また "Handing the same task to a subagent doesn't make the answer any better. A fresh reviewer does help, because it hasn't seen your reasoning" — 同上
- Claude Code のエージェントチーム: "Agent teams add coordination overhead and use significantly more tokens than a single session." 逐次的な作業、同じファイルの編集、依存の多い作業には、単一のセッションかサブエージェントのほうが効果的。"Token costs scale linearly"。 — [Agent teams](https://code.claude.com/docs/en/agent-teams.md)
- Anthropic の multi-agent research system（2025年6月13日。半年より古い）: "agents typically use about 4× more tokens than chat interactions" "multi-agent systems use about 15× more tokens than chats." サブエージェントは "their own context windows" を持つ。"some domains that require all agents to share the same context" は "not a good fit for multi-agent systems today"。コーディングは並列化できる部分が少ない例として挙げられている。 — [Anthropic Engineering](https://www.anthropic.com/engineering/multi-agent-research-system)（2026年12月時点でこの記事が更新されたかは未確認。数値は「2025年6月時点の Anthropic 自身のシステムの値」と書く。直近の公式ドキュメント（上の Claude Code Docs、Codex、VS Code Docs）が同じ方向の記述をしているので、主張自体は今も成り立つ）

### 主張 D の判定
条件付き。別のコンテキストウィンドウを持つことは裏付けられた。ただし「使えるコンテキストが増える」ではなく、「作業のノイズをメインから離し、要約だけ返す」と書くのが正確。合計のトークンと費用は増え、情報はそのままでは共有されない。1M トークンのウィンドウが普及し、Claude Code Docs は「コンテキスト切れはもはや主な問題ではない」と述べる（2026年12月時点）。

### Inferences
- 実質的な増加という言い方は、並列にした各エージェントの作業量の合計が、1つのウィンドウに収まらない場合にだけ当てはまる（推測）。公式は、増加ではなく「メインを汚さない」を理由にしている。

### Gaps
- 2026年（直近3か月）の、マルチエージェントのトークン消費に関する新しい研究は検索していない（ツール呼び出しの上限）。
- Copilot CLI の `/fleet` の詳しい記述（別のコンテキストを持つか）は、コマンド一覧の1行しか確認できなかった。

## 5. 日本の実務者の呼び名

### Takeaway
検索結果の要約では、「コンテキストウィンドウ」「圧縮」「コンパクション」「自動要約（autocompact）」「セッション」「サブエージェント」が使われている。確実な根拠にするには原文の確認が必要。

### Cited Findings
- @IT（2026年6月9日付）の記事の題名に「自動要約(autocompact)」「コンテキストを腐らせる」がある。本文では「コンテキストロット」。 — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2606/09/news050.html)（検索結果の題名と要約のみ。本文は未取得。二次情報）
- Qiita の記事の題名: 「自動コンテキスト圧縮(Auto-Compact)対策」 — [Qiita](https://qiita.com/satoshi_061/items/384431785299573da4ec)（題名のみ。二次情報）
- GitHub Docs の日本語版（機械翻訳の可能性あり。用語の根拠にはしない）は、compaction を「圧縮」「コンパクション」、subagent を「サブエージェント」と訳している。 — [日本語版](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)

### Gaps
- 日本の組織や著者の資料の本文で、compaction と subagent をどう呼ぶかを一つずつ確認する作業は、上限のため行っていない。@IT 記事の本文の確認を推奨する。

## 資料に書くときの注意（調査者の提案）
- 80% / 95% は Copilot CLI の GitHub Docs の数値。VS Code や Claude Code の数値と混ぜない。
- 「マルチエージェントでコンテキストが増える」は、「メインの会話を守る」と書き、合計のトークン消費が増えることを併記する。
- 引用は、書く前に原文で再確認すること（今回は抽出モデルを通した引用を含む）。
