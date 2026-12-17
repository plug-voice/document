# Copilot などのコーディングエージェントへの依頼の仕方（プロンプトとコンテキスト）と、初心者がつまずく点

調査日: 2026年12月16日。ページの公表日が表示されないものは「確認日 2026-12-16」と書く。引用は WebFetch が返した原文（英語）の抜粋。要約は日本語。

## 1. GitHub Docs と VS Code Docs は、依頼の仕方のベストプラクティスとして何を挙げているか

### Takeaway
どの公式ドキュメントも、「具体的に書く」「大きな作業を小さく分ける」「必要なファイルや検証手段を渡す」「生成結果を必ず確認する」「無関係な作業ではセッションを切り替える」を勧めている。VS Code Docs は、さらに「計画と実装を分ける」「検証手段（テスト、受け入れ条件）を依頼に含める」を明記している。

### Cited Findings
- GitHub Docs「Best practices for using GitHub Copilot」（公表日の表示なし、確認日 2026-12-16）。プロンプトは "Break down complex tasks."、"Be specific about your requirements."、"Provide examples of things like input data, outputs, and implementations." と述べる。結果が役に立たないときは、言い換えるか小さな複数のプロンプトに分ける — [Best practices for using GitHub Copilot](https://docs.github.com/en/copilot/get-started/best-practices)
- 同ページのコンテキスト: タスクに関係するファイルを開き、無関係なものを閉じる。"if a particular request is no longer helpful context, delete that request from the conversation."。会話のコンテキストがどれも役に立たないときは新しい会話を始める。チャットでは、リポジトリ、ファイル、シンボルの名前を指定して焦点を絞る — 同上
- 同ページの確認: "you should always validate the code it suggests."。理解できないコードは、実装する前に Copilot Chat に説明させる。機能、セキュリティ、"the readability and maintainability of the code moving forward" を確認し、自動テスト、lint、コードスキャン、IP スキャンを実行する — 同上
- GitHub Docs「Prompt engineering for GitHub Copilot」（確認日 2026-12-16）の6項目: "Start general, then get specific"（広い目的から始め、要件を重要な順に並べる）、"Give examples"（入出力例。単体テストも例になる）、"Break complex tasks into simpler tasks"、"Avoid ambiguity"（曖昧な指示語でなく具体的な名前を書く）、"Experiment and iterate"、"Keep history relevant"（新しいタスクごとに新しい会話を始める） — [Prompt engineering for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting/prompt-engineering)
- VS Code Docs「Best practices for using AI in VS Code」（公表日の表示なし、確認日 2026-12-16）。プロンプト: 入力、出力、制約を具体的に書く。"Instead of asking for an entire feature at once, decompose it into smaller, well-scoped steps."。"Provide test cases, expected results, or acceptance criteria so the AI can verify its own work."。"A prompt that omits the goal, target scope, or verification check forces the AI to guess." — [Best practices for using AI in VS Code](https://code.visualstudio.com/docs/copilot/best-practices)
- 同ページのコンテキスト: AI は自動でコード検索を行う。あいまいなときは、ファイル、フォルダ、シンボルを指定する。ソース管理の変更、ターミナル出力、テストの失敗などの環境の状態も含める。スクリーンショットも使える — 同上
- 同ページの計画: "For complex changes that span multiple files, separate planning from implementation."。手順は、Ask で調査、Plan エージェントで計画、Agent モードで検証付きの実装、レビュー。正確な変更内容が決まっているとき、検証できない危険な変更のときは手作業で編集する — 同上
- 同ページの確認: "Read through generated code before you commit or merge the changes."。「ほぼ正しい」変更（弱められたテスト、頼んでいない範囲変更、存在しない API、境界条件の抜け、説明できないロジック）に注意する。チェックポイントで復元できるが "Checkpoints don't reverse completed commands or changes to external services." — 同上
- 同ページのセッション: "Reusing one long session across unrelated tasks fills the context window with stale files and earlier decisions."。同じタスクの間は継続し、長くなったら `/compact`、無関係なタスクや区切りでは `/clear` か新しいチャット — 同上
- GitHub Docs「Best practices for GitHub Copilot CLI」（確認日 2026-12-16）。"Models achieve higher success rates when given a concrete plan to follow."（Plan mode、Shift+Tab か `/plan`）。流れは explore、plan、code、commit で、コミット前に検証する（例 "Run the tests and fix any failures."）。"While infinite sessions allow long-running work, focused sessions produce better results:"、"Use /clear or /new between unrelated tasks."。`/context` で使用量を確認でき、"You don't need to worry about running out of context." — [Best practices for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices)
- GitHub Copilot Cookbook のカテゴリ: Generate code、Debug errors、Refactor code、Communicate effectively、Analyze functionality、Testing code（例 "Generating unit tests"）、Analyze security — [GitHub Copilot Cookbook](https://docs.github.com/en/copilot/tutorials/copilot-chat-cookbook)

### Inferences
- 公式3ページ（GitHub Docs、VS Code Docs、Copilot CLI）の共通項は、具体性、分割、検証、セッション管理の4つ。ハンズオンの軸にできる（推測）。
- コンテキスト管理の記述は、Copilot CLI（自動管理）と VS Code（長いセッションは避ける）で強調点が違う。ハンズオンでは「無関係な作業は新しいセッション」で統一できる。

### Gaps
- GitHub Docs と VS Code Docs のページには公表日・更新日が表示されず、2026年6月以降に更新されたかは確認できなかった。ただし確認日時点の現行ページの記述である。
- GitHub Docs の日本語版の内容は確認していない（日本語版は機械翻訳のことがあるため、資料の脚注には英語版の題名の確認が必要）。

## 2. コーディングエージェントの提供元は、依頼の仕方と作業の進め方を何と勧めているか

### Takeaway
Anthropic と OpenAI も、(1) 見えない情報を具体的に書く、(2) 合否の返る検証手段を渡す、(3) 複雑な作業は先に計画する、(4) 無関係な作業ではセッションを分ける、を勧めている。GitHub と同じ方向。

### Cited Findings
- Anthropic「Best practices for Claude Code」（確認日 2026-12-16。ページの先頭に「Claude Opus 5.5 が既定」などの現行の記述がある）: "Give Claude something it can run that comes back pass or fail. Once it has that, it can keep going on its own and you don't have to watch." 検証手段の例はテストファイル、ビルドの終了コード、リンター — [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
- 同ページ: "If you name the file, describe the symptom, and say what "fixed" looks like up front, you usually save yourself a round of corrections later."。比較例は「fix the login bug」と、「users report login fails after the session times out. look at token refresh in src/auth/, write a failing test that reproduces it, then fix it」 — 同上
- 同ページ: ファイルは `@` で渡し、スクリーンショットやコマンド出力も渡す。リポジトリを読めばわかることは書かなくてよい ("Only write down what Claude can't find by reading the repo") — 同上
- 同ページ: "Whichever option you use, ask Claude for *evidence*: the command it ran and its output, or the screenshot. "All tests pass" on its own tells you very little" — 同上
- 同ページ: "Watch the first minute, press `Esc` the moment Claude drifts, and after two failed corrections run `/clear` and write a better prompt instead of a third."。同じ指摘を2回しても直らないときは `/clear` して、学んだことを含めた1つのプロンプトを書く — 同上
- 同ページ: `/clear` は無関係な作業の間に行う。現行のモデルは多くが100万トークンのコンテキストで自動圧縮されるので、枯渇は稀だが、"`/clear` between tasks is still worth doing, because a focused context gets you better answers and costs less." — 同上
- OpenAI「Best practices」（旧 developers.openai.com/codex/learn/best-practices から恒久リダイレクト、確認日 2026-12-16）: プロンプトは Goal、Context、Constraints、Done when の4部。"the biggest unlock is giving Codex the right context for the task"。複雑で曖昧な作業では先に Plan mode（"the easiest and most effective option"）。"Don't stop at asking Codex to make a change."（テストの作成・更新、チェックの実行、差分レビュー）。"Keep one chat per coherent unit of work." — [Best practices（OpenAI）](https://learn.chatgpt.com/guides/best-practices)

### Inferences
- 「Done when（完了条件）」を依頼に書く点は、VS Code Docs の "acceptance criteria" と同じ。ハンズオンの依頼テンプレート（目的、対象ファイル、制約、完了条件）の根拠にできる（推測）。

### Gaps
- Anthropic、OpenAI のページは公表日が表示されなかった。2026年6月以降の更新かは確認できなかった。
- 組み込み（C 言語）向けの記述は、どちらのページにもなかった。

## 3. 初心者や導入直後の開発者がつまずく点

### Takeaway
公式の記述では、曖昧な依頼、必要な情報の不足、長いセッション、検証なしの受け入れがつまずきとして挙がる。開発者調査では「ほぼ正しいが完全ではない出力」が最大の不満で、確認の習慣の重要性を裏付ける。ただし、つまずきを初心者に限定して測った調査は確認できなかった。

### Cited Findings
- VS Code Docs: 曖昧な依頼は "forces the AI to guess"。長いセッションは古いファイルや決定でコンテキストを埋める。AI の変更は「ほぼ正しい」状態（弱められたテスト、頼んでいない範囲変更、存在しない API、境界条件の抜け）になりうる — [Best practices for using AI in VS Code](https://code.visualstudio.com/docs/copilot/best-practices)
- Stack Overflow Developer Survey 2025（公表 2025年7月29日。Stack Overflow ブログ「getting ready for 2026 results」2026年9月30日で再掲）: AI ツールを使う開発者は 2023年44%、2024年62%、2025年79%。肯定的な見方は 72.0%（2024）から 59.7%（2025）に、否定的な見方は 6.4% から 20.4% に。75.3% が「AI の回答を信頼しないので、人の助けが必要」と回答。AI の不満の質問の回答者のうち 20.0% が「問題解決への自信が下がった」、16.3% が「コードがなぜ動くか理解しづらい」。エージェント利用は 2025年31%、2026年4月の pulse 調査で59% — [Stack Overflow ブログ, 2026-09-30](https://stackoverflow.blog/2026/09/30/getting-ready-for-2026-results-a-look-back-on-developer-survey-findings/)
- 「ほぼ正しいが完全ではない」が最大の不満（66%）、「AI 生成コードのデバッグに時間がかかる」45%、は検索結果の要約による。原文のブログは今回未確認 — 二次情報: [The Register, 2025-07-29](https://www.theregister.com/2025/07/29/coders_are_using_ai_tools/)
- DORA「State of AI-assisted Software Development」（2025年9月公表）: 約90% が AI を使う。信頼のパラドックス（「大いに」「かなり」信頼24%、「少し」「まったく」30%、検索結果の要約による）。AI は既存の工程の質を増幅する。小さな変更の単位（small batches）、AI の方針の明確化、トレーニングへの投資が成功する組織の特徴 — [InfoQ 日本語版 2026-07-28](https://www.infoq.com/jp/news/2026/07/ai-dora-report/)
- Anthropic の研究（2026年1月29日、52名、多くは初級のエンジニア。未知の Python ライブラリを学ぶ作業）: AI 使用群の理解度テストは平均50%、手作業群は67%（17ポイント低く、統計的に有意）。AI 群は約2分速かったが有意ではない。学習が保たれた使い方は、コードを生成したあと追加質問で理解を確認する（n=2）、コードと説明を一緒に依頼する（n=3）、概念の質問だけをして自分でエラーを解決する（n=7）で、いずれも平均65%以上 — [Anthropic, AI assistance coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills)。論文: [arXiv 2601.20245](https://arxiv.org/html/2601.20245v1)
- METR（2026年2月24日）: 2025年初の実験は AI 使用で19%遅く（信頼区間 +2% から +39%）。2025年後半の新規の開発者は -4%（-15% から +9%）、継続の10名は -18%（-38% から +9%）。ただし METR は、開発者が AI なしで作業したがらない選択バイアスのため、新しいデータは「現在の効果の信頼できない信号」で、データは早期2026年は2025年より速くなっている可能性が高いが非常に弱い証拠、と述べる — [METR](https://metr.org/blog/2026-02-24-uplift-update/)

### Inferences
- 初心者のつまずきとして資料に書ける根拠は、公式（VS Code Docs）の記述が最も強い。調査の数値は「確認の習慣が要る」ことの補足にとどめられる（推測）。
- Anthropic の研究は、「生成して終わらせず、説明を求めて理解を確かめる」使い方を支持する。ハンズオンの「理解できないコードは説明させる」（GitHub Docs と一致）の根拠にできる。ただし1時間の1回の作業の直後の理解度で、長期の技能ではない（原文の制約。二次情報による）。

### Gaps
- 「初心者が最もつまずく点」を順位付けして測った調査は確認できなかった。
- Stack Overflow Developer Survey 2026 の本体の結果ページは確認できなかった（検索結果は 2025年の調査と、2026年4月の pulse、10月の報道。報道間で数値が食い違う）。
- DORA の2026年版は確認できなかった。InfoQ 日本語版の公表日の食い違い（本文は原文を2026年3月17日とする）は未解決。

## 4. 導入しても使われない原因と、トレーニングやハンズオンの効果（裏付けと反証）

### Takeaway
GitHub と調査会社は、ライセンスの付与だけでは定着せず、チャンピオン、ハンズオン、実コードでの実践、フィードバックを勧める。ただし、ハンズオン形式の効果を測った信頼できる研究は確認できなかった。逆に、正式なトレーニングは受講されず、非公式の学習（試行錯誤、同僚の実演）が主だとする研究がある。

### Cited Findings
- GitHub Docs「Driving GitHub Copilot adoption in your company」（確認日 2026-12-16）: 社内のチャンピオンによる "training sessions, workshops, and other resources"。Copilot Chat Cookbook を教材の最初に。"Set aside a day or week where everyone focuses on using Copilot."（onboarding sprint）。経験者と新しいメンバーが実際のコードベースでペアになる。スプリントの振り返りなどでフィードバックを回す。阻害要因: プロキシ、ファイアウォール、証明書の設定 — [Driving GitHub Copilot adoption in your company](https://docs.github.com/en/copilot/tutorials/roll-out-at-scale/enable-developers/drive-adoption)
- GitHub Docs の導入追跡のページ: 使用率が低いのは、インストール、認知、価値の認識に問題がある可能性を示す。メトリクスは対応する IDE の利用のみを反映するので、Copilot CLI などの利用は席が未使用に見える場合がある（検索結果の要約による。原文のページは今回未確認） — [Tracking license activation and initial usage](https://docs.github.com/en/copilot/tutorials/roll-out-at-scale/assign-licenses/track-usage-and-adoption)
- DORA 2025: 成功する組織は、AI の方針の明確化とトレーニングへの投資を行う（InfoQ 日本語版の要約） — [InfoQ](https://www.infoq.com/jp/news/2026/07/ai-dora-report/)
- 反証・限定: Sahni と Chilton「Beyond Training: Social Dynamics of AI Adoption in Industry」（arXiv 2502.13281、2025年2月18日、Columbia 大学）。M365 Copilot の経験者10名への面接。10名中9名が正式なトレーニングは有益と答えたが7名がオンボーディング動画を見ていない。"No participants used formal training as their primary learning method."。試行錯誤が8名、同僚からの学習が6名。効率は上がったと感じるが、機能を使いこなせている自信がある人は少ない。著者の提案は、実践コミュニティ、ピアによるセッション、ツール内のガイド — [arXiv 2502.13281](https://arxiv.org/html/2502.13281v1)。対象は開発者でなく M365 Copilot、10名で小規模。
- 反証・限定: ベンダー系の事例（Xebia の顧客事例: 展開が30%で停滞し、構造化プログラムで4か月後に93%、DX の記事: 段階的な展開で導入と満足度が20%向上）は、ベンダー自身の報告で、検証されていない — 二次情報: [Xebia](https://xebia.com/customer-stories/github-copilot-adoption/)、[DX](https://newsletter.getdx.com/p/copilot-rollout)（検索結果の要約による。原文は未確認）
- 席の未使用率の数値（Zylo「32.3%」など）は、方法が確認できないベンダーの数値で、資料には使えない（検索結果の要約による）。

### Inferences
- 「1時間のハンズオン」自体の効果を直接測った調査はない。したがって資料では、効果を主張せず、GitHub Docs の「実際のコードベースで実践する」（onboarding sprint）の考え方に沿った設計とするのが安全（推測）。
- 反証（正式なトレーニングは受講されにくく、実践と同僚からの学習が効く）は、「自分の業務のコードで手を動かす」ハンズオンの設計を支持し、座学を避ける根拠になる（推測）。1回の勉強会で終わらせず、勉強会後の共有の場（GitHub Docs のチャンピオン、Discussions）を勧める根拠にもなる。

### Gaps
- ハンズオンやトレーニングの効果を、対照群を置いて測った開発者向けの研究は確認できなかった（検索で見つからず）。
- 導入しても使われない原因を調べた、サンプルのある2026年の調査は確認できなかった。
- 1時間という長さの妥当性を示す裏付けも反証も確認できなかった。

## 5. AI が生成したコードの確認について、公式は利用者に何を求めているか

### Takeaway
GitHub、VS Code、Anthropic、OpenAI のいずれも、生成されたコードを読んで検証してから受け入れることを利用者に求め、検証にテストやリンターを使うことを勧める。

### Cited Findings
- GitHub Docs: "you should always validate the code it suggests."。機能、セキュリティ、可読性と保守性を確認し、自動テスト、lint、コードスキャンを実行する — [Best practices for using GitHub Copilot](https://docs.github.com/en/copilot/get-started/best-practices)
- VS Code Docs: "Read through generated code before you commit or merge the changes."。弱められたテストや存在しない API に注意。認証情報を貼らない — [Best practices for using AI in VS Code](https://code.visualstudio.com/docs/copilot/best-practices)
- Copilot CLI: コミット前に検証する手順を含める — [Best practices for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/cli-best-practices)
- Anthropic: AI に実行したコマンドとその出力という証拠を求める。別の文脈のレビュー（`/code-review`）を使う — [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
- OpenAI: テストの実行、挙動の確認、差分のレビュー（`/review`） — [Best practices（OpenAI）](https://learn.chatgpt.com/guides/best-practices)

### Inferences
- ハンズオンの「確認」は、差分を読む、ビルドとテストを実行させる、理解できない箇所を説明させる、の3つに絞れる（推測）。

### Gaps
- 組み込み（実機が必要なテスト）で、どこまで AI に検証させるかの公式の記述は確認できなかった。

## 6. 入門者に最初に教える作業と、C 言語・組み込みでの記述や事例

### Takeaway
公式の Cookbook は、コード生成、デバッグ、リファクタリング、テスト生成、セキュリティ分析を例示するが、入門者向けの順序を示す公式の記述は確認できなかった。C 言語や組み込みについての公式の記述は確認できず、事例は第三者のものに限られる。

### Cited Findings
- GitHub Copilot Cookbook のカテゴリは Generate code、Debug errors、Refactor code、Communicate effectively、Analyze functionality、Testing code、Analyze security。テストでは "Generating unit tests" がある — [GitHub Copilot Cookbook](https://docs.github.com/en/copilot/tutorials/copilot-chat-cookbook)
- GitHub Docs: 理解できないコードは、実装する前に Copilot Chat に説明させる — [Best practices for using GitHub Copilot](https://docs.github.com/en/copilot/get-started/best-practices)
- VS Code Docs: 複雑な変更では、Ask でコードを調べてから Plan、Agent の順に進める。正確な変更内容がわかっているなら手作業で編集する — [Best practices for using AI in VS Code](https://code.visualstudio.com/docs/copilot/best-practices)
- Anthropic の研究: 概念の質問や、コードと説明の同時の依頼で理解が保たれた（上記3の引用）— [Anthropic](https://www.anthropic.com/research/AI-assistance-coding-skills)
- 組み込みの事例: Sun と Staron の論文（arXiv 2601.10220、2026年1月）は、組み込みの現場のエージェント型パイプラインの導入の実践と課題を扱う（Copilot に限らない。検索結果の要約による、本文は未確認） — [arXiv 2601.10220](https://arxiv.org/html/2601.10220v1)。METU の技術報告（2026年1月、トルコ語）は6つの LLM（Copilot を含む）が生成した MISRA C:2012 準拠の C コードを比較する（Copilot の結果は未確認） — 二次情報: [METU](https://open.metu.edu.tr/bitstream/handle/11511/118338/Comparative%20Analysis%20Of%20The%20Commonly%20Used%20Code%20Generated%20By%20Large%20Language%20Models%20For%20MISRA%20C%20Compliance.pdf)
- Reinhard Keil（EOC 2025）の講演は、Copilot が AUTOSAR や OSEK などの深い組み込み環境では弱いという個人の経験を述べる（一個人の経験で、統制された研究ではない。検索結果の要約による） — [Embedded Online Conference](https://embeddedonlineconference.com/session/Does_GitHub_CoPilot_Help_Embedded_Developers)
- ブログの記述「Copilot は HAL の API を捏造する」は、検索結果の要約にある匿名性の高い記事の記述で、裏付けは確認できなかった — [DEV Community](https://dev.to/jovan_chan_9500711396d4e6/ai-tools-for-embedded-and-firmware-developers-in-2026-what-actually-works-53b4)

### Inferences
- 入門の最初の作業としては、コードの説明（リスクが小さく、Anthropic の研究と GitHub Docs が支持）、小さな修正、単体テストの生成（Cookbook に例あり）が、公式の記述に最も沿う（推測）。C 言語固有の根拠は確認できていない。
- 組み込みでは、ハードウェアに依存する API（レジスタ、HAL）を AI が誤る可能性があるので、「実在するか確認する」「データシートやヘッダーのファイルを渡す」運用が必要と考えられる（推測。公式の記述では、存在しない API への注意とファイルの指定が根拠になる）。

### Gaps
- GitHub、Microsoft の公式ドキュメントに、C 言語・組み込み開発向けのガイドは確認できなかった。
- 組み込み開発での Copilot の効果を測った2026年の研究・調査は確認できなかった。
- 初心者向けの作業の順序を勧める公式の記述は確認できなかった。
