# AI エージェントのハーネス（harness / agent harness）とは何か

調査日：2026年12月16日。引用は取得したページの原文（英語は原語のまま）。WebFetch の要約モデル経由の抜粋なので、引用の語句は資料に使う前に原ページで再確認すること。

## 1. ハーネスの定義と由来

### Takeaway
各社は「モデルを取り巻くソフトウェア層（ループ、ツール、コンテキスト管理、ガードレール）」という同じ意味で使う。範囲は論者で広狭がある。「ハーネスエンジニアリング」は2026年2月に Hashimoto が命名し、OpenAI が同月に記事で広めた。

### Cited Findings
- VS Code Docs（2026年12月15日付）：「An agent harness is the software layer that runs an agent session.」「It turns a language model into an agent by connecting the model to context and tools」。モデルは推論とツール要求を決め、ハーネスがそれを「stateful workflow」として動かす（「by preparing model requests, coordinating tool calls and approvals,」）。 — [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- Anthropic（Claude Platform の記事、2026年4月2日）：「the software scaffolding around a model: the loop, tools, context management, and guardrails」。「agent harnesses encode assumptions about what Claude can't do on its own, but those assumptions grow stale as Claude gets more capable.」 — [Agent Harness Design: 3 Patterns](https://claude.com/resources/articles/harnessing-claudes-intelligence)
- Anthropic Engineering（2025年11月26日）：Claude Agent SDK を「a powerful, general-purpose agent harness adept at coding」と呼ぶ。 — [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- OpenAI（2026年1月23日、Michael Bolin）：「the Codex harness, which provides the core agent loop and execution logic.」「the role our agent (or "harness") plays in making use of an LLM.」 — [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop)
- LangChain（2026年3月10日）：「A harness is every piece of code, configuration, and execution logic that isn't the model itself.」「Agent = Model + Harness」。構成要素として System Prompts、Tools/Skills/MCPs、Bundled Infrastructure（filesystem、sandbox、browser）、Orchestration Logic（subagent spawning、handoffs、model routing）、Hooks/Middleware（compaction、continuation、lint checks）を挙げる。 — [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)
- 「ハーネスエンジニアリング」の命名：Mitchell Hashimoto（2026年2月5日）「I don't know if there is a broad industry-accepted term for this yet, but I've grown to calling this "harness engineering."」「anytime you find an agent makes a mistake, you take the time to engineer a solution such that the agent never makes that mistake again.」 — [My AI Adoption Journey](https://mitchellh.com/writing/my-ai-adoption-journey)
- OpenAI「Harness engineering: leveraging Codex in an agent-first world」（2026年2月11日、Ryan Lopopolo）。本文に定義の文はなく（取得結果では題名にのみ harness が出る）、「Humans steer. Agents execute.」と、環境、意図の仕様、フィードバックループの設計が仕事になったと述べる。 — [Harness engineering](https://openai.com/index/harness-engineering)
- 日本語の整理（技術評論社、渡邉洋平、2026年10月2日公開。『Software Design』2026年10月号の第1特集「自走AIのためのハーネス設計入門」第1章）：ハーネスは話し手により指す範囲が異なるバズワードとし、作り手側を内部ハーネス、利用者側を外部ハーネス（Birgitta Böckeler 氏の整理）と呼び分ける。外部ハーネスは「構築済みのエージェントを外側から制御するしくみの総体」（ルールファイル、スキル、テスト、CI/CD、権限設定）。ハーネスエンジニアリングは「エージェントが効率的に動作できるように改善していく一連の営み」。 — [Agentic Codingとハーネスエンジニアリング](https://gihyo.jp/article/2026/10/agentic-coding-and-harness-engineering)

### Inferences
- 資料では「ハーネス＝モデルを除く、エージェントを動かすソフトウェア層」と1文で定義するのが、VS Code Docs、Anthropic、LangChain の記述の最大公約数。
- Anthropic の「Claude Agent SDK」自体をハーネスと呼ぶ用法があるので、製品（Claude Code）と SDK の両方がハーネスに当たる。

### Gaps
- OpenAI の harness engineering 記事に定義文は確認できなかった（要約モデルの結果。原文再確認が望ましい）。
- 2026年9月16日以降の Anthropic、OpenAI の新しい定義記事は確認していない（Anthropic の上記3件はいずれも半年以上前または直近外。ただし VS Code Docs は12月15日付で最新）。

## 2. GitHub Copilot、Copilot CLI はハーネスか

### Takeaway
VS Code Docs は「Copilot harness」を製品側の語として明示している。Copilot CLI は harness の表に載っておらず、「Copilot CLI をハーネスと呼ぶ」公式の記述は確認できなかった。ただし CLI は Copilot harness と同じ共有ランタイムを使う。

### Cited Findings
- VS Code は複数のハーネスをサポートする：「VS Code supports multiple agent harnesses, including Copilot, Anthropic Claude, and OpenAI Codex.」 — [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- 「The Copilot harness uses a shared runtime for core capabilities」「more consistent behavior across VS Code, GitHub Copilot CLI, and the GitHub Copilot app.」 — 同上
- 表の記述：Copilot＝「Run tasks using the Copilot SDK, which provides the shared agent experience across GitHub Copilot products.」、Local＝「Run tasks within VS Code's built-in agent harness. The agent works in VS Code's extension host.」「The Local harness is deprecated and will be removed in February 2027.」、Claude＝「The Anthropic Claude Agent SDK is integrated into VS Code.」、Codex＝「OpenAI Codex runs through the built-in Agent Host integration by default, or through the OpenAI Codex extension.」、Cloud は実行先で別ハーネスではない（Copilot harness を managed environment で動かす）。 — [Choose an agent harness](https://code.visualstudio.com/docs/agents/run/agent-harnesses)
- 検索結果の要約では、Copilot harness は旧 Local harness と Copilot CLI harness を統合したもので、新規セッションの既定になった。この「統合」の記述は検索の要約によるもので、原文は取得ページでは確認できなかった。 — [Move from the Local to the Copilot harness](https://code.visualstudio.com/docs/agents/run/move-to-copilot)（未取得）
- モデルとハーネスは別：「Model access and harness choice are separate.」「Selecting a Claude model in the Copilot harness does not switch to the Claude harness.」 — [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- GitHub Docs の Copilot CLI の説明ページには harness の語がなく、「GitHub Copilot CLI gives you quick access to a powerful AI agent, without having to leave your terminal.」と書く。 — [About Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/about-copilot-cli)
- Claude と Codex のハーネスは、Copilot の企業管理設定が適用されると無効になる：「Claude and Codex harness integrations are disabled when Copilot enterprise-managed settings apply」。 — [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)

### Inferences
- 主張 B の「GitHub Copilot 自体がハーネス」は、VS Code Docs の用法（Copilot harness）で裏付く。「Copilot CLI がハーネス」は、定義（モデルとコンテキスト・ツールをつなぐソフトウェア層）に当てはまり、共有ランタイムを使うと書かれているので妥当だが、公式が名指しで「harness」と呼んだページは確認できなかった。
- Copilot CLI と VS Code の Copilot は「別の製品だが、同じ Copilot SDK の共有ランタイムを使う」と書くのが、確認できた範囲で正確。

### Gaps
- Copilot CLI を「harness」と呼ぶ GitHub 公式の原文は確認できなかった（github.blog、Copilot SDK のページは未確認）。

## 3. ハーネスが行う処理（エージェントループ）

### Takeaway
OpenAI の記事が、入力の組み立て、モデル呼び出し、ツール実行、結果の追記、再呼び出しの繰り返しを公式に説明している。

### Cited Findings
- 「At the heart of every AI agent is something called 'the agent loop.'」ループは「the core logic in Codex CLI that is responsible for orchestrating the interaction」（利用者、モデル、ツールの間）。手順：(1) 入力からプロンプトを組み立てる (2) モデルに推論させる (3) モデルが最終応答なら終了、ツール呼び出しならツールを実行して出力をプロンプトに追加 (4) 更新したプロンプトで再度モデルを呼ぶ。メッセージが返るまで繰り返す。 — [Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop)（要約モデルによる手順の言い換えを含む。原文再確認が望ましい）
- 「Context window management」はエージェントの責務の1つ。「Every model has a context window, which is the maximum number of tokens it can use for one inference call.」大きくなりすぎると Codex は会話を短い項目の並びに圧縮する。 — 同上
- VS Code Docs：ハーネスは「preparing model requests, coordinating tool calls and approvals,」を行う。 — [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)
- Anthropic：ハーネスは「the loop, tools, context management, and guardrails」。長時間作業ではコンテキストのリセットと compaction の違いを論じる（検索結果の要約）。 — [Claude Platform の記事](https://claude.com/resources/articles/harnessing-claudes-intelligence)
- Anthropic の長時間エージェントの記事：「a long-running agent harness to enable the model to make incremental progress」across context windows。 — [Effective harnesses](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)

### Inferences
- 資料の図は「人 → ハーネス（プロンプト組み立て、ツール定義の付与）→ モデル → ツール要求 → ハーネスが実行・承認確認 → 結果を追記して再度モデル → 最終応答」の流れで描ける。各段は上の記述で裏付く。
- 権限の確認は VS Code Docs（approvals）、コンテキスト圧縮は OpenAI と LangChain（compaction）の記述がある。システムプロンプトは LangChain の構成要素に載る。

### Gaps
- セッション、メモリの管理を明示した公式の1文は、取得できた範囲では未確認（LangChain の「state」、Anthropic の progress ファイルの例はある）。

## 4. モデルとハーネスの関係

### Takeaway
同じモデルでもハーネスで成績が大きく変わる。ただし数値の一次情報は部分的にしか確認できていない。

### Cited Findings
- LangChain：Terminal Bench 2.0 で、Claude Code 上の Opus 4.6 は、ほかのハーネス上の Opus 4.6 より大きく下回る。「improved our coding agent Top 30 to Top 5 on Terminal Bench 2.0 by only changing the harness.」 — [The Anatomy of an Agent Harness](https://www.langchain.com/blog/the-anatomy-of-an-agent-harness)（具体値は取得できず）
- 監査論文：Terminal-Bench と SWE-bench のリーダーボードで、ハーネスの優位がモデル固有かを検証した論文（arXiv 2612.00693）。検索結果の要約では、ハーネスだけで10〜30ポイントの差、ハーネスを替えるとモデルの順位が入れ替わる例があるとされるが、PDF の本文は取得できず確認できなかった。 — [arXiv 2612.00693](https://arxiv.org/pdf/2612.00693)（二次要約のみ）
- Simon Willison の集計の要約（二次）：同じ Claude Opus 4.6 で、Terminus-KIRA が74.9%、Mux が66.5%。 — [gist](https://gist.github.com/simonw/3bff274abcbbbf8766e9437a542db248)（原ページ未取得、数値は未検証）
- Snorkel の Terminal-Bench 2.0 の盤面は、バックボーンモデルで区分し、信頼区間が重なると注記（検索結果の要約）。 — [Snorkel](https://snorkel.ai/leaderboard/terminal-bench-2-0/)（未取得）
- Anthropic：ハーネスの前提はモデルが賢くなると古くなる。「Assumptions about what Claude can't do need to be re-tested with each step change in its capability.」 — [Claude Platform の記事](https://claude.com/resources/articles/harnessing-claudes-intelligence)
- VS Code Docs：モデルの選択とハーネスの選択は別。 — [Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses)

### Inferences
- 「モデルのベンダーが自社ハーネス向けにモデルを調整している」と明言した原文は確認できなかった。Anthropic の「Lean on the model, not the harness: use what Claude knows」は、Claude が得意なツールの形に合わせる推奨で、近いが同じではない。

### Gaps
- 同一モデルでハーネス違いの成績を、リーダーボードの原ページ（tbench.ai）で確かめていない。資料に数値を載せるなら、原ページで確かめる必要がある。
- ベンダーによる自社ハーネス向けの調整を述べた原文：確かめられなかった。

## 5. 主張 A・B の判定と、反証・限定

### Takeaway
A は「条件付き」。人が LLM に触れる経路には、必ず何らかの呼び出し側のソフトウェアがある。それを「ハーネス」と呼ぶ範囲は定義次第。B は、Copilot は裏付けられ、Copilot CLI は条件付き。

### Cited Findings
- 判定 A「人は LLM を直接操作しておらず、周りには必ずハーネスがある」：**条件付き**。
  - 裏付け：VS Code Docs の定義（「It turns a language model into an agent by connecting the model to context and tools」）と LangChain の「every piece of code ... that isn't the model itself」の広い定義なら、API を呼ぶアプリケーションも含み、成り立つ。
  - 限定：Anthropic と OpenAI の用法は「エージェント」のループ、ツール、コンテキスト管理を持つ層を指す。単発の API 呼び出しのスクリプトやチャット画面を「ハーネス」と呼んだ公式の記述は確認できなかった。ChatGPT、Claude のチャット画面をハーネスと呼ぶ一次情報も確認できなかった。
  - 日本語の整理：「ハーネスは話し手によって指す範囲が異なるバズワード」（渡邉洋平） — [技術評論社](https://gihyo.jp/article/2026/10/agentic-coding-and-harness-engineering)
  - 反証的な語法：Arize の記事（二次）は、LangChain や LangGraph は人が使うフレームワークでハーネスではなく、「ハーネス」は既存のエージェントフレームワークの言い換えにすぎないと主張（検索結果の要約）。 — [Arize](https://arize.com/blog/what-is-an-agent-harness/)（未取得）
  - 「scaffold」は Anthropic が「scaffolding」と書く（定義は同じ文の中）。 — [Claude Platform の記事](https://claude.com/resources/articles/harnessing-claudes-intelligence)
- 判定 B「Copilot CLI も Copilot 自体もハーネス」：
  - Copilot（VS Code、Copilot app）：**裏付けられた**（「Copilot harness」、VS Code Docs）。
  - Copilot CLI：**条件付き**（共有ランタイムを使うと書かれているが、CLI を「harness」と名指しした原文は未確認）。

### Inferences
- 資料では「API を直接呼ぶだけの場合も、呼び出す側のアプリケーションが要る」「その中でツール実行やコンテキスト管理を担うものをハーネスと呼ぶ」と書けば、A の言い過ぎを避けられる（推測）。

### Gaps
- ハーネスとエージェント、ランタイム、エージェントフレームワークを書き分けた公式の記述は、Anthropic の「scaffolding」と LangChain の定義以外は確認できなかった。
- ChatGPT、Claude のチャット画面と harness の関係：確かめられなかった。

## 6. 日本語での呼び名と定着度

### Takeaway
日本語では「ハーネス」「ハーネスエンジニアリング」とカタカナで定着しつつある。「エージェントハーネス」「内部ハーネス、外部ハーネス」も使われる。

### Cited Findings
- 技術評論社『Software Design』2026年10月号の特集「自走AIのためのハーネス設計入門」（9月18日発売）、gihyo.jp の記事の題「Agentic Codingとハーネスエンジニアリング」。 — [gihyo.jp](https://gihyo.jp/article/2026/10/agentic-coding-and-harness-engineering)
- 日本の企業、団体の解説が出ている（題名のみ確認。本文は未取得）：サーバーワークス「harness engineering overview」、日本HP「【完全攻略】今さら聞けないハーネスエンジニアリングとは?」、ASPIC「ハーネスエンジニアリング」。 — [サーバーワークス](https://blog.serverworks.co.jp/harness-engineering-overview)、[日本HP](https://jp.ext.hp.com/techdevice/ai/ai_explained_70/)、[ASPIC](https://aspicjapan.org/information/ai_report/2605_inside.html)
- 検索結果の要約（二次）：日本語の記事では「Agent = Model + Harness」、「2026年2月に OpenAI が提唱して以来」という説明が多い。実際は Hashimoto が先（2月5日）、OpenAI の記事が2月11日。

### Inferences
- 「エージェントハーネス」より「ハーネス」単独の用法が多い（検索結果の題名からの推測）。

### Gaps
- 日本の記事の本文は gihyo.jp の1件しか確認していない。国内企業の定義文の原文は未確認。
