# Copilot ハンズオン教材の構成と環境準備（2026年12月16日時点の調査）

調査の範囲に関する注記: 調査の呼び出し回数を絞ったため、GitHub Skills の現行コース一覧、Microsoft Learn のラーニングパス、VS Code Docs と GitHub Docs のチュートリアルの章立ては、一部しか確認できていない。確認できなかった項目は各節の Gaps に書いた。出典のページ本文は取得ツールによる要約を経ており、原文の逐語引用ではなく、取得結果に含まれていた語を引用符で示したものである。

## 公式のハンズオン教材の構成（章立て、題材、演習の数、所要時間）

### Takeaway
公式教材の所要時間の表記は少なく、確認できたのは GitHub Skills の「1時間未満」と GitHub 公式ワークショップ全体の「約1時間」だけである。題材は、既存の小さなアプリの改修（Python の書籍管理アプリ、高校の課外活動サイト）が中心で、C 言語の公式教材は確認できなかった。

### Cited Findings
- GitHub Skills の「Getting started with GitHub Copilot」は3ステップ。(1) Codespace で VS Code をブラウザで動かす、(2) Copilot との対話の選択肢を学ぶ、(3) Copilot でプルリクエストを要約・レビューする。所要時間は原文で "This exercise takes less than one hour to complete."。題材は「Mergington High School の課外活動サイトの更新」。言語は原文に明記がない（requirements.txt などから Python と推測されるが推測） — [skills/getting-started-with-github-copilot](https://github.com/skills/getting-started-with-github-copilot)（確認日 2026-12-16）
- Microsoft Learn の「Introduction to GitHub Copilot」は7ユニット（導入、AI ペアプログラマー、Copilot との対話、設定とトラブルシューティング、演習、確認テスト、まとめ）。演習は GitHub Skills の演習へ誘導する形で、手順は「Codespaces で Copilot を導入する、プロンプトでコード提案を得る、提案を受け入れる」。ページの更新日は 2026-12-02。演習ページ自体の更新日は 2025-07-28 — [Introduction to GitHub Copilot](https://learn.microsoft.com/en-us/training/modules/introduction-to-github-copilot/)、[Exercise](https://learn.microsoft.com/en-us/training/modules/introduction-to-github-copilot/5-exercise)
- GitHub 公式の「Copilot CLI for Beginners」は全8章（00 Quick Start、01 First Steps、02 Context and Conversations、03 Development Workflows、04 Create Specialized AI Assistants、05 Automate Repetitive Tasks、06 Connect to GitHub, Databases & APIs、07 Putting It All Together）。題材は全章を通して「Python の書籍管理アプリ」1つ。所要時間の記載、完成コードやチェックポイントの記載は取得結果になかった。前提は GitHub アカウント、Copilot の利用権（無料プランを含む）、`cd` `ls` などのターミナル操作。`.devcontainer` と Codespaces のバッジがある — [github/copilot-cli-for-beginners](https://github.com/github/copilot-cli-for-beginners)
- Microsoft Developer Blog の記事（2026-03-03）は、Copilot CLI の無料のハンズオンコースを紹介している。Reactor のセッションでは、4部構成の2番目が「コードレビュー、リファクタリング、デバッグ、テスト生成、Git ワークフロー」 — [Get started with GitHub Copilot CLI: a free hands-on course](https://developer.microsoft.com/blog/get-started-with-github-copilot-cli-a-free-hands-on-course/)、[Reactor シリーズ](https://developer.microsoft.com/ja-jp/reactor/series/s-1651/)（検索結果の要約による。本文は未取得）
- GitHub Copilot app 向けの無料コース（Microsoft Developer Blog、2026-09-28）は全8章（00 Setup から 07 Automations）。題材は React、Vite、TypeScript の書籍アプリ `samples/book-app-web`。章ごとの時間の記載はなく、「セットアップに約20分」とある。前提は「リポジトリをクローンして `npm test` を実行できれば準備完了」 — [GitHub Copilot app for beginners](https://developer.microsoft.com/blog/github-copilot-app-for-beginners/)
- GitHub 公式ワークショップのサイトは、全ワークショップについて「約1時間で完了できる」と1行で述べ、「ドキュメントとハンズオンの演習を組み合わせる」としている。個別の所要時間は記載がない。日本語は「Copilot for Developers」「Copilot Chat for Developers」「Copilot Prompting」「GitHub Copilot Workshop 2025/08」など8種 — [GitHub Workshops](https://github.github.com/workshops/)
- GitHub 公式ワークショップ「GitHub Copilot Workshop 2025/08」（日本語）の章立て: 準備、自動補完、Next Edit Suggestions、インラインチャット、Chat ビュー、Agent モード、Coding Agent、まとめ、プロンプティング手法。題材は Python（掛け算関数、エラトステネスの篩、quickselect の解説）と HTML/CSS/JavaScript（オセロゲーム）。「練習」と明記された演習は7件。所要時間の記載なし。準備は VS Code、GitHub アカウント、Copilot 拡張のサインイン、設定項目（localeOverride、NES、chat.agent.enabled、Coding Agent） — [copilot-202508](https://github.github.com/workshops/copilot-202508/index.html)

### Inferences
- 公式教材は「1つの小さな題材アプリを通す」構成が多く、機能ごとに別の題材を用意する構成は少ない。
- 「1時間」と明示するのは GitHub Skills とワークショップサイト全体だけで、章数が8章の CLI コースや Copilot app コースは時間を示していない。8章構成の教材を1時間で全部こなす想定ではないと推測される（推測）。

### Gaps
- GitHub Skills の Copilot 関連コースの現行一覧（Copilot CLI、エージェント関連など）は確認できなかった。
- Microsoft Learn のラーニングパス、VS Code Docs のチュートリアル、GitHub Docs のチュートリアルの章立てと所要時間は確認できなかった。
- 「Copilot for Developers」など他のワークショップの個別の章立ては未確認。

## 日本語の教材

### Takeaway
日本語の公開教材で確認できたのは、GitHub Japan 系の公式ワークショップと、NTT テクノクロスの渡邉氏のワークショップ資料。後者は「初学者向け・3〜4時間」で、入門を1時間に収める例ではなかった。

### Cited Findings
- watany（NTT テクノクロス）「Agentic Coding 実践ワークショップ」（2026-01-21 公開版）は「初学者向け・3～4時間を想定」。構成は Vibe Coding 体験、Agentic Coding 体験（Agents.md、Agent Skills など）、仕様駆動開発（Spec Kit）。環境は GitHub Codespaces、モデルは Claude Haiku 4.5 を指定。題材は Node.js/React/TypeScript と「ハノイの塔アプリ」への機能追加 — [Speaker Deck](https://speakerdeck.com/watany/agentic-coding-workshops-20260121)
- MONOist「現役組み込みエンジニアが考える GitHub Copilot の使いどころと検証の実際」（2026-11-25、全3回の1回目）は、Copilot は生成より「全体構造の把握」に有用とし、関数呼び出し図、シーケンス図、状態遷移図の作成を例に挙げ、出力は鵜呑みにせず一次資料やソースで確認すべきとする。ハンズオン教材ではなく記事。取得ページは文字化けがあり、著者名は読み取れなかった — [MONOist](https://monoist.itmedia.co.jp/mn/articles/2611/25/news009.html)
- 日本語の公式ワークショップの演習題材は、上記のとおり Python と Web（オセロ）で、組み込みや C 言語ではない — [copilot-202508](https://github.github.com/workshops/copilot-202508/index.html)

### Inferences
- 組み込みエンジニアの記事が「既存コードの構造理解」を使いどころにしている点は、既存コードを読む演習が組み込み開発者に合う根拠になりうる（推測。記事は本稿の対象のハンズオンではない）。

### Gaps
- Zenn、Qiita、DevelopersIO、日本マイクロソフトの2026年公開の入門ハンズオンは、検索で個別に確認できなかった（Zenn の Azure OpenAI チャットアプリのハンズオンと Microsoft の Zenn 記事は検索結果に出たが、日付と中身は未確認）。
- 日本語で「約1時間」「入門から発展まで」を明示したハンズオン資料の実例は確認できなかった。

## 約1時間の実例と、1時間では足りないとする記述

### Takeaway
「1時間未満」の公式の実例は GitHub Skills の3ステップ演習で、扱う範囲は入門に限られる。入門から発展までを広く扱う教材は、3〜4時間か、時間を示さない複数章である。

### Cited Findings
- 1時間未満: GitHub Skills の3ステップ（Codespace の起動、対話方法、PR の要約とレビュー） — [skills/getting-started-with-github-copilot](https://github.com/skills/getting-started-with-github-copilot)
- 約1時間（サイト全体の表記）: GitHub 公式ワークショップ — [GitHub Workshops](https://github.github.com/workshops/)
- 3〜4時間: watany の初学者向けワークショップ — [Speaker Deck](https://speakerdeck.com/watany/agentic-coding-workshops-20260121)
- 「1時間では足りない」と明記した記述は確認できなかった。

### Inferences
- 反証として、同じ内容量の教材を並べると、エージェントや MCP まで含む構成は3〜4時間か8章で、1時間に収めるには機能を絞る必要がある（推測）。依頼者の主張を覆す記述ではなく、範囲の絞り込みが必要という示唆。

### Gaps
- 1時間で入門から発展まで実施した事例報告（所要時間の実績、参加者の感想）は確認できなかった。

## 演習の題材（改修と新規）、C 言語・組み込みの教材

### Takeaway
確認できた教材の題材は、既存の小さなアプリの改修と新規作成の両方があり、どちらかに偏るとは言えない。C 言語や組み込みを題材にした公式教材は確認できなかった。

### Cited Findings
- 既存アプリの改修: GitHub Skills（課外活動サイト）、CLI for Beginners（書籍管理アプリ）、Copilot app コース（書籍アプリ）。新規作成: GitHub Workshop 2025/08 のオセロ、掛け算関数、エラトステネスの篩 — 上記各出典
- C 言語・組み込みの教材は確認できなかった。組み込みエンジニアの記事（MONOist）が既存コードの構造把握を使いどころとする — [MONOist](https://monoist.itmedia.co.jp/mn/articles/2611/25/news009.html)

### Gaps
- C 言語、組み込みを題材にした公式・公開のハンズオン教材は、今回の検索では見つからなかった。

## 環境の準備で前提になること（プラン、ポリシー、ネットワーク、バージョン、CLI）

### Takeaway
組織で Copilot を契約している場合、Copilot CLI、MCP、エージェント、モデルは、組織や Enterprise のポリシーで管理者が有効化する必要がある。既定値と、CLI 専用のポリシーの有無は、取得したページでは確認できなかった。

### Cited Findings
- Copilot CLI は、組織や Enterprise の設定で管理者が無効にしていると使えない。要件は有効な Copilot サブスクリプション。Windows は PowerShell（Windows PowerShell 5.1 も可）。npm でのインストールは Node.js 22 以上が前提 — [Install Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/set-up-copilot-cli/install-copilot-cli)。日本語版の要約では「組織経由で契約している場合は、組織設定でポリシーを有効にする必要がある」 — [Copilot CLI について](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/about-copilot-cli)（検索結果の要約による）
- MCP は、Enterprise ポリシーの「MCP」で管理し、「MCP servers in Copilot」ポリシーが一般提供の MCP サーバーの使用を制御する。プレビュー機能は「Editor preview features」ポリシーで決まる。エージェントは「Agents」、モデルは「Copilot」の「Models」で管理。Enterprise が選んだポリシーは組織で上書きできない — [Enterprise ポリシーの管理（日本語）](https://docs.github.com/ja/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies)、[組織のポリシーの管理](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-organization/manage-policies)
- VS Code: 最低バージョンの記載は確認できなかった。Copilot プランのあるアカウントでサインインする。ワークスペースの信頼を済ませる（制限モードでは設定とツール実行がブロックされる）。会社が Copilot を提供する場合は組織のアカウントとポリシーを使う — [VS Code Docs: Set up GitHub Copilot](https://code.visualstudio.com/docs/copilot/setup)
- ネットワーク: 許可リストが必要な URL は、`github.com/login/*`、`api.github.com/copilot_internal/*`、`copilot-proxy.githubusercontent.com`、`*.githubcopilot.com`（またはプラン別のホスト）、`copilot-telemetry.githubusercontent.com` など。WebSocket は `wss://production-copilot-host.webpubsub.azure.com` と地域別のホスト。`github.com` は `*.github.com` に含まれない。プロキシの設定方法は当該ページに記載がなく、別ページを参照 — [Copilot allowlist reference](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)

### Inferences
- 事前に、参加者全員が VS Code と Copilot CLI でサインインでき、エージェント、MCP、使うモデルのポリシーが有効かを管理者に確認する必要がある（上記の出典からの推測）。

### Gaps
- ポリシーの既定値（Copilot CLI、MCP、エージェントが標準で有効か）は、取得したページに記載がなく確認できなかった。
- Copilot CLI のプロキシ設定の手順と、VS Code の最低バージョンは確認できなかった。

## Windows で C 言語の題材をビルド・実行する環境

### Takeaway
VS Code Docs が手順を示す Windows の C/C++ 環境は MinGW-w64（MSYS2）で、MSVC と WSL は別ページ。ビルド環境がなくても成り立つ演習の実例として、GitHub Skills は Codespace（ブラウザ）で完結する。

### Cited Findings
- MinGW-w64: MSYS2 をインストールし、`pacman -S --needed base-devel mingw-w64-ucrt-x86_64-toolchain` を実行、`C:\msys64\ucrt64\bin` を PATH に追加し、`gcc --version` で確認する。MSYS2 は 64 ビットの Windows 10（1809 以降）が必要。このページの最終更新は 2023-12-14 で、題材は C++（g++）。MSVC と WSL は別ページを案内 — [Using GCC with MinGW](https://code.visualstudio.com/docs/cpp/config-mingw)
- Codespaces: GitHub Skills のコースは、ビルド環境を手元に用意せず、構成済みの Codespace で実施する — [skills/getting-started-with-github-copilot](https://github.com/skills/getting-started-with-github-copilot)。CLI for Beginners と watany のワークショップも Codespaces を使う（後者は Codespaces の無料枠にも言及） — 上記各出典
- Dev Container は CLI for Beginners に `.devcontainer` があるが、内容は未確認。

### Inferences
- 組み込み向けのクロスコンパイラやターゲットは、ワークショップの環境に不要。ビルドを演習に含めない構成（コードの読解、説明、レビュー、テストコードの生成）なら、コンパイラの準備を省ける（推測）。
- 会社の PC から Codespaces に接続できるかは、会社のポリシーによる（確認できなかった）。

### Gaps
- MinGW-w64、MSVC、WSL、Dev Container のうち、C 言語の演習で一般的なのはどれかを示す調査は確認できなかった。
- 最新の MSYS2 の手順（2023年より後の更新）は未確認。

## 多人数での利用の制限（レート制限、AI クレジット、モデル）

### Takeaway
Copilot にはレート制限があり、全ユーザーで計算資源を共有するため一時的に制限されることがある。課金は AI クレジットが基本で、モデルによって消費が違う。ただし取得できた AI クレジットのページは個人プラン向けで、Business・Enterprise の付与量は確認できなかった。

### Cited Findings
- レート制限: 「Copilot を提供できる計算資源は限られている」。上限に達しても一時的なもので、少し待って再試行すれば解消することが多い。AI クレジットの枠とは別の制限。モデルごとの制限は当該ページに記載がなかった — [Copilot rate limits](https://docs.github.com/en/copilot/concepts/rate-limits)
- AI クレジット: 1 AI credit = $0.01。使用量はモデルとトークン数で決まる。高性能モデルは軽量モデルより消費が多い。Pro は月 1,500（基本 1,000 + フレックス 500）、Pro+ は 7,000、Max は 20,000。未使用分は繰り越されず、毎月1日 00:00 UTC にリセット。予算を設定しないと、リセットまで待つかアップグレードが必要 — [個人向けの従量課金（日本語）](https://docs.github.com/ja/copilot/concepts/billing/usage-based-billing-for-individuals)
- 軽量モデルへの切り替えは、利用枠を長持ちさせる方法の1つとされている（同上）
- 旧来のプレミアムリクエスト方式のページ（Pro 月300回、倍率あり）は、AI クレジット移行前の内容。2026-06-01 から Copilot の課金は AI クレジットに移行したと依頼文にあるが、本調査では移行を告知する一次情報は未確認 — [Copilot requests](https://docs.github.com/en/copilot/concepts/billing/copilot-requests)
- ハンズオンでのモデルの選び方についての公式の記述は確認できなかった。watany の資料はハンズオンで Claude Haiku 4.5 を指定している — [Speaker Deck](https://speakerdeck.com/watany/agentic-coding-workshops-20260121)

### Inferences
- 参加者が同時に実行する演習では、軽量モデルを指定するとクレジットの消費を抑えられる（上記出典からの推測）。

### Gaps
- Copilot Business / Enterprise の AI クレジットの付与量と、組織単位の予算の設定は確認できなかった。
- レート制限の具体的な数値、同時利用者数への影響は、公式ページに記載がなく確認できなかった。

## つまずいたときの工夫（完成コード、チェックポイント）

### Takeaway
今回確認できた範囲では、完成コードやチェックポイントの配布を明示した教材はなかった。GitHub Skills は演習の進行を自動で検証する仕組みを持つ。

### Cited Findings
- GitHub Skills / Microsoft Learn の演習は、リポジトリ内のワークフローが操作を検証してフィードバックする。ワークフローを変更すると検証できなくなる、との注意がある — [Exercise](https://learn.microsoft.com/en-us/training/modules/introduction-to-github-copilot/5-exercise)
- CLI for Beginners の `samples` と `appendices` フォルダの中身は取得結果から確認できなかった。完成コードやチェックポイントの記載は取得結果になかった — [github/copilot-cli-for-beginners](https://github.com/github/copilot-cli-for-beginners)
- watany の資料は、途中で止まらないよう自動承認と最大リクエスト数の引き上げを設定する。Codespaces のテンプレートで環境を揃える — [Speaker Deck](https://speakerdeck.com/watany/agentic-coding-workshops-20260121)

### Gaps
- 完成コードの配布、手順ごとの確認の実例は確認できなかった。

## 依頼者の主張「入門から少し発展までを約1時間のハンズオンで」への裏付けと反証

### Takeaway
裏付けは、GitHub 公式ワークショップが約1時間をうたう点。反証は、入門から発展（エージェント、スキル、MCP）まで広げた教材は3〜4時間か、時間を示さない複数章である点。

### Cited Findings
- 裏付け: GitHub Workshops は全体で約1時間、GitHub Skills は1時間未満 — 上記
- 反証: 発展を含む教材（CLI for Beginners 8章、Copilot app 8章、watany 3〜4時間）は1時間の表記なし — 上記

### Inferences
- 約1時間で入門から少し発展までを扱うには、機能を絞り、環境の準備を事前に済ませる設計が必要（推測）。

### Gaps
- 反証となる「1時間では不十分」という直接の記述は見つからなかった。
