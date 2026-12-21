# HMI ソフトウェア開発の実務と AI コーディングエージェント活用の最新動向

調査日：2026年12月21日。調査エージェントの予算（ツール呼び出し約15回）内で行ったため、確認できなかった項目は各節の Gaps に書いた。ガイドブックの引用は `guideline_01.txt`（PDF から抽出したテキスト）の原文。ガイドブックの PDF のページ番号は、抽出テキストの行の直後に現れるページ番号による。

## 1. HMI ソフトウェア開発の一般的な工程、成果物、技術、規格

### Takeaway
HMI（車載のメーター・IVI・HUD、産業機器、家電、医療機器の操作パネル）の開発は、デザインデータ（Figma 等）から UI フレームワーク上の実装を作り、シミュレータと実機で見た目・性能・操作を確認する流れが共通する。ただし、今回の調査では、工程・成果物・規格の包括的な一次情報（業界の標準的な工程の説明）は集められなかった。ここに書けるのは、個別の一次情報で確認できた範囲だけである。

### Cited Findings
- Qt Design Studio の AI アシスタントは、Figma のデスクトップ版の MCP サーバーに接続し、選択した Figma のノードを読み取って QML を生成する。Figma の Dev mode で MCP サーバーを有効にし、URL を Qt Design Studio に登録して使う。HMI で「デザインデータ → UI フレームワーク（QML）」の流れが実際に使われていることを示す（Qt のドキュメント。確認日 2026-12-21）— [Qt Design Studio: Figma MCP tutorial](https://doc.qt.io/qtdesignstudio/figma-mcp-tutorial.html)
- Altia は、Figma のデザイン成果物や XML ベースの UI 定義を解釈し、最適化したネイティブ C コードに変換する生成コードのサポートを2026年4月22日に発表した。HMI ツールチェーンの中に「デザイン → 量産用の C コード」の工程があることを示す（ベンダーのプレスリリース）— [Altia Expands Design-to-Production Workflow with Advanced Generated Code Support](https://altia.com/2026/04/22/altia-expands-design-to-production-workflow-with-advanced-generated-code-support/)（検索結果の要約による。本文は確認していない）
- LVGL は、小型 MCU から 3D 対応 MPU までの組み込み UI ライブラリで、商用エディタ LVGL Pro は CLI と Figma プラグインを持ち、ファームウェア用に最適化した C コードをエクスポートできる（GitHub のリポジトリの説明。検索結果の要約）— [lvgl/lvgl](https://github.com/lvgl/lvgl)
- NHTSA の Visual-Manual Driver Distraction Guidelines（2013年、Phase 1）は、自動車メーカー搭載機器の視覚・手動操作の副次タスクを対象とした法的拘束力のない自主ガイドラインで、注視時間（eye-glance）などの試験で評価する。ISO 15008:2003（車載の視覚表示の仕様と適合手順）と ISO 16673:2007（オクルージョン法）を参照している — [NHTSA ガイドライン（Federal Register 2013）](https://regulations.justia.com/regulations/fedreg/2013/04/26/2013-09883.html)
- Altia AI の発表は、量産の出力が MISRA、ASPICE、ISO の要件に適合する決定論的な C コードであると主張している（ベンダーの主張。第三者の裏付けの記載なし）— [Altia AI 発表（2026-07-21）](https://altia.com/2026/07/21/altia-launches-altia-ai-an-intelligent-layer-that-helps-hmi-teams-build-debug-and-optimize-faster-without-compromising-production-code/)
- AWS の解説によれば、タッチ、ジェスチャー、音声、AR HUD、視線追跡など入力手段が増え、HMI の検証が複雑になり、AI による自動テストが「任意」から「必須」になりつつあるとされる（検索結果の要約のみ。原文は取得できなかった。AWS のマーケティング記事）— [AWS for Industries: Accelerate Automotive UI Development with Kiro, Squish, and Virtual Targets](https://aws.amazon.com/blogs/industries/accelerate-automotive-ui-development-with-kiro-squish-and-virtual-targets-on-aws)

### Inferences
- 分野を問わず共通するのは「デザインデータ → フレームワーク上の実装 → シミュレータ／実機での確認」。車載では注視時間などのドライバーディストラクションの評価と、機能安全・標準（MISRA、ASPICE）が加わる、と言える。ただし分野ごとの違い（産業機器、家電、医療機器）は、今回は一次情報で確認していない。

### Gaps
- 画面仕様書、画面遷移図・状態遷移表、文言・多言語リスト、アニメーション仕様などの成果物の一般的な説明（一次情報なし）。
- ISO 9241-210、ISO 26262 のテルテール、IEC 62366 の原文確認（今回は ISO 15008 と NHTSA のみ）。IEC 62366 と ISO 26262 は検索したが、該当する結果が出なかった。
- Flutter、Rightware Kanzi、Unity、Unreal Engine の公式情報（今回は未調査）。Kanzi は AI の製品発表が見つからなかった（2024年の AMD の事例記事のみ）。
- 分野ごと（産業機器、家電、医療機器）の違い。

## 2. HMI 開発での AI コーディングエージェント活用の最新動向

### Takeaway
2026年9月以降の一次情報で確かめられたのは、Qt（ACP クライアント、MCP、エージェントスキル、ライブプレビュー）、Figma（MCP、Code Connect）、Android Studio（実機の操作とスクリーンショット確認、Journeys）、Altia（Altia AI）。どのベンダーも、AI の出力を「出発点」と位置づけ、人の確認を前提にしている。

### Cited Findings
**Qt**
- Qt は Qt AI Assistant を終了する。2026年9月30日で配布を終了し、技術サポートは2026年12月31日で終了する。理由は「A single-turn assistant no longer meets that expectation.」。後継は、Qt Creator 20 の ACP Client 拡張（Claude Code、Codex、GitHub Copilot などのエージェントをチャットパネルで使う）と、MCP Server 拡張（IDE の状態と操作をエージェントに公開）。公表日 2026-09-01 — [Qt AI Assistant retires as we invest in agentic development tools](https://www.qt.io/blog/qt-ai-assistant-retires-as-we-invest-in-agentic-development-tools)
- ※読む人が「Qt AI Assistant」を使う前提で書かないこと。この名称の製品は終了している（上の出典）。
- Qt の QML Live Preview MCP ツール：`run_qmlPreview` という1つのツールで、エージェントがアプリを起動し、QML の変更をリビルドと再起動なしでホットリロードする。開発者は同じプレビュー画面を見ながらフィードバックできる。Qt 6.12 以降限定。C++、qmldir、CMakeLists.txt の変更、新しい QML ファイルはリビルドが必要。編集が失われる、反映されないことがある。エンジンが複数あるアプリでは不安定。公表日 2026-10-08（更新 2026-10-22）。**エージェントが描画結果（スクリーンショット）を見られるかは、記事に書かれていない** — [Introducing the QML Live Preview MCP tool](https://qt.io/blog/introducing-the-qml-live-preview-mcp-tool-for-agentic-development-of-embedded-devices)
- Qt の Figma デザイン抽出スキル：Figma のデザイントークンを QML のシングルトンに変換するスキルと、Figma のコンポーネントを QML コントロールに変換するスキル（Qt 6 Quick 向け、Figma の MCP サーバー経由）。検索結果の要約による。公表日は未確認 — [Introducing the agentic Figma design extraction skills](https://www.qt.io/blog/introducing-the-agentic-figma-design-extraction-skills)
- Qt Design Studio の Figma MCP 連携の限界（公式ドキュメント）：「This is not a direct import.」、AI は「does not copy the design pixel by pixel」。間隔、フォント、色、レイアウトが異なることがある。画像は再現できず、手作業で置き換える。大規模言語モデルは非決定的なので、同じプロンプトでも結果が変わる。「Treat the output as a starting point that you refine, not a finished UI.」 — [Qt Design Studio: Figma MCP tutorial](https://doc.qt.io/qtdesignstudio/figma-mcp-tutorial.html)
- Qt Creator 20 の ACP クライアントのドキュメント — [Qt Creator: ACP client](https://doc.qt.io/qtcreator/creator-how-to-use-acp-client.html)（検索結果のみ。本文は未確認）

**Figma**
- Figma の「Workflow lab」（2026-08-26）は、エージェントが MCP 経由でデザインシステム（コンポーネント、トークン、レイアウト）を読み、Code Connect で既存の React コンポーネントに対応づける例を示す。**架空の会社の例で、実測の事例ではない**。限界として、デザインの文脈がないと最初の出力がデザインから外れた（アイコン、モーダルの間隔、失敗状態の欠落）、Code Connect は新しいパターンに対応できない、設定は手作業、ドリフトの検出は自動ではない、エンジニアがコードをレビューし、デザイナーがプレビューを確認する、と述べている — [Workflow lab: Moving between design and code with agents](https://www.figma.com/blog/workflow-lab-moving-between-design-and-code-with-agents/)
- Figma の自社テストで、Code Connect のテンプレートを設定すると、デザインからコードへの作業時間の中央値が19.6%短くなった（ベンダーの数値。第三者の検証なし。検索結果の要約）— [The benefits of Code Connect in MCP](https://figma.com/blog/the-benefits-of-code-connect-in-mcp)
- ※Figma の例は React（Web）で、HMI のフレームワーク（QML、LVGL など）の事例ではない。

**Google（Android / Android Automotive OS）**
- Android Studio の Agent Mode は、アプリを接続した端末に配置し、画面に表示されている内容を調べ、スクリーンショットを撮り、Logcat のエラーを確認し、動作中のアプリを操作できる（2026-01-15。Otter 3 Feature Drop）。Journeys は、自然言語の指示から Gemini が E2E の UI テストを作成・保守し、画面の表示に対するアサーションを Gemini が評価する。テストの各ステップのスクリーンショットと推論が表示される。ファイルの変更ごとに許可を求める（設定で無効化できる）。制限の一覧は記事にない。公表から約11か月経過しており、「直近3か月」の条件を満たさない。最新の状態は未確認 — [Android Developers Blog (2026-01)](https://android-developers.googleblog.com/2026/01/llm-flexibility-agent-mode-improvements.html)
- Android Automotive OS での Agent Mode の対応は、検索で確認できなかった。
- Compose Preview Screenshot Testing は実験段階（experimental）で、API が大きく変わる可能性があると、公式ドキュメントに書かれている（検索結果の要約）— [Compose Preview Screenshot Testing](https://developer.android.com/studio/preview/compose-screenshot-testing)

**Altia**
- Altia AI（2026-07-21）：自然言語で UI オブジェクトの作成・変更、アニメーションやロジックのデバッグ、コードの修正・リファクタリング、画像とフォントの使用状況の監査、テストケースの生成と実行を支援する。任意の LLM に接続でき、「Altia AI never generates code that runs on deployed hardware.」と述べ、量産の出力は決定論的な C コードのままと主張する。**ベンダーのプレスリリース**で、生成の変更のレビューや承認の手順は記載がなく、生産性の数値も提示していない — [Altia AI 発表](https://altia.com/2026/07/21/altia-launches-altia-ai-an-intelligent-layer-that-helps-hmi-teams-build-debug-and-optimize-faster-without-compromising-production-code/)

**LVGL**
- LVGL 公式の MCP やエージェント連携は見つからなかった。コミュニティのフォーラムに、SquareLine Studio のプロジェクトを生成する AI スキルの投稿がある（コミュニティの個人の投稿。ライセンスの疑問も出ている）— [LVGL forum](https://forum.lvgl.io/t/tool-ai-skill-that-generates-complete-squareline-studio-projects-to-export-as-lvgl-widget-trees/24322)

**車載 OEM・サプライヤー**
- Honda の担当者が Developers Summit 2026 KANSAI で、Claude Code などのエージェントが調査・実装・テストまで自律的に行う段階に入ったと述べ、安全性が求められる車載ソフトウェアでは、人が成果物を評価し責任を持つ体制が重要と指摘した（検索結果の要約のみ。ページが 403 で本文を確認できなかった。HMI に限った話かは未確認）— [CodeZine: Honda Developers Summit 2026 KANSAI](https://codezine.jp/article/detail/29545)
- AUMOVIO が AWS 上の Amazon Bedrock を使ったエージェント型コーディング支援を導入し、AUTOSAR や MISRA-C/C++ への準拠が背景にあると、AWS の事例が述べている（検索結果の要約のみ。本文は未確認。AWS のマーケティング記事）— [AWS ブログ（日本語）](https://aws.amazon.com/jp/blogs/news/aumovio-boosts-software-development-with-an-agentic-coding-assistant-powered-by-amazon-bedrock-jp/)

### Inferences
- Qt、Figma、Altia のいずれも、AI の出力を下書きとして扱い、人の確認を残している。ガイドブックの「AI の出力は成果ではなく検証対象」（1.7.4）と方向は一致する。
- ツールの名称と提供状況の変化が速い（Qt AI Assistant は2026年内に終了）。資料では製品名より「何を任せられるか」を中心に書くほうが古くならない。

### Gaps
- Flutter、Unity、Unreal Engine、Rightware Kanzi の2026年の一次情報（未調査／Kanzi は見つからなかった）。
- 国内の車載 OEM・サプライヤー・産業機器メーカーの HMI 開発での AI 活用の一次情報（技報、公式ブログ）。日本語で検索したが、HMI に限った事例は確認できなかった。
- Qt Creator 20 の ACP クライアントと MCP の本文の詳細（検索結果の要約のみ）。
- AWS の Kiro + Squish の記事の本文（取得時に切り詰められ、AI が行うことと人が確認することを確認できなかった）。

## 3. HMI 開発で AI に任せやすい作業と任せにくい作業

### Takeaway
デザインデータからの UI の骨組みの生成や、既存の部品の再利用は、ツールが対応している。一方、間隔・サイズ・位置合わせなどの細部の再現、画像、実機の操作感や性能は、一次情報が限界を示している。見た目の確認を AI だけで完結させる手段の精度は、研究で弱点が報告されている。

### Cited Findings
**任せやすい（ツールの公式情報）**
- デザインデータからの UI の実装：Qt Design Studio（Figma MCP）、Figma MCP と Code Connect、Altia の生成コード、Qt の Figma デザイン抽出スキル。いずれもベンダーの資料。上記 2 の出典。
- テストの生成：Android Studio Journeys（自然言語から E2E の UI テスト）、Altia AI（テストケースの生成と実行）。上記 2 の出典。
- ホットリロードによる反復：Qt の QML Live Preview。開発者がライブの画面を見ながら指示を出す。

**任せにくい、または人の確認が要る（反証・限界）**
- 画像は AI が再現できず、手作業で置き換える。間隔、フォント、色、レイアウトが変わる。結果は実行ごとに変わる — [Qt Design Studio: Figma MCP tutorial](https://doc.qt.io/qtdesignstudio/figma-mcp-tutorial.html)
- 新しいパターンは Code Connect で対応づけられない。デザインの文脈がないと、最初の出力がデザインから外れる — [Figma Workflow lab](https://www.figma.com/blog/workflow-lab-moving-between-design-and-code-with-agents/)
- マルチモーダル LLM のスクリーンショットからのコード生成の研究：
  - DesignBench は、フレームワークを使う開発では、素の HTML/CSS よりも MLLM の成績が大きく下がり、失敗の原因は、描画の不正確さとコンパイルエラーだと報告している — [DesignBench (arXiv 2506.06251)](https://arxiv.org/html/2506.06251v3)
  - FullFront は、要素の位置合わせ、サイズ、間隔などの細かい視覚の認識の不足を、主な限界としている — [FullFront (arXiv 2505.17399)](https://arxiv.org/html/2505.17399v1)
  - 「Pattern over Pixels」（arXiv 2608.03691、2026年8月5日、ASE '26 採択）は、モデルが、スクリーンショットではなく、繰り返される画面のパターンに合うコードを生成することがあると報告している。間隔やフォントサイズなどの細部で信頼性が最も低いとされる（検索結果の要約。**論文本文は取得できず、数値は未確認**）— [arXiv:2608.03691](https://arxiv.org/pdf/2608.03691)
  - いずれも Web のフロントエンドの評価で、HMI（QML、LVGL、車載）での評価ではない。
- 実機での操作感、性能、ユーザビリティ評価：任せられるとした一次情報は見つからなかった。ガイドブックは、この領域に人の評価を残すとしている（4 参照）。
- ※AI のエージェントが画面を見て確認する手段：Android Studio はスクリーンショットと実機の操作（2026-01-15）、Qt のライブプレビューは「開発者が同じ画面を見る」と書かれ、エージェントの視覚確認は記載がなかった。シミュレータやエミュレータの操作による確認の精度を検証した HMI の一次情報は見つからなかった。

### Inferences
- 「骨組みの生成、既存部品の再利用、テストの下書き」は任せやすく、「見た目の細部、画像、操作感、性能、ユーザビリティ」は人の確認が要る、と整理できる。ただし後者の根拠は、ベンダーの制限の記述と Web 向けの研究で、HMI での実測ではない。

### Gaps
- HMI（車載・組み込み）に限った、AI の見た目の確認の精度の研究や実測。
- AI に任せてうまくいかなかった HMI の事例（公開された失敗事例は見つからなかった）。
- 画面遷移ロジック、文言・多言語の対応を AI に任せた事例の一次情報。

## 4. ガイドブックの HMI 開発に関係が深い記述（節番号と原文）

### Takeaway
ガイドブックは、HMI に直接触れていないが、利用者との対話、利用者中心の活動（表15）、ユーザビリティのチェックリスト（B ④）、AI-Ready、実際の動作での確認（表21）、テストピラミッド（表28）が、HMI の開発にそのまま当てはまる。以下は PDF のテキストの原文（DS-930）による。

### Cited Findings
- **1.2.1（p.8）** 人間が担うべき領域：「利用者・ステークホルダー（利害関係者）との対話」「アーキテクチャ設計における最終判断」「AI が担った作業の成果の確認と採否の判断」。AI が担うべき領域：「調査・整理」「生成（反復的・定型的なコーディング、テスト・ドキュメント・仕様書の草案、リファクタリング）」「比較・提案」「検証の支援」「運用・保守の支援」。「例示にない作業を AI に任せるかどうかは、成果物への影響とリスクを踏まえて PM が判断し、判断と責任は人間が負う。」
- **1.2.1** 「IDE のコード補完・チャット機能を部分的に用いるだけの開発は、本書でいう AI 駆動開発の中心ではない。」
- **1.6.7（p.35–36）表15「DS-670.1 の活動と AI 駆動開発での対応」**（原文の「起きがちなこと」→「対応」）：
  - 3.1 利用ニーズの特定：「実装が先行し、想定利用者・利用状況の検討が省略される」→「実装開始前に利用像（…）を AI へのコンテキスト（…）として人間が明確化する」
  - 3.2 アクセシビリティニーズの特定：「AI が「一般的な利用者」を暗黙に想定して生成する」→「アクセシビリティの確保（…）を、AI 生成のハーネス（…）に条件として含める」
  - 3.4.1 利用時品質目標の設定：「生成後に後付けされ、出来上がったものに合わせて甘くなる」→「企画時に設定し、リリース後も利用時品質を計測して改善に反映する」
  - 3.4.3 画面仕様案の作成と評価：「プロトタイプが安価になる一方、評価されずに本番適用される」→「デザインシステム（デジタル庁デザインシステム等）を適用した上で、評価の頻度を高め、評価を経たものを本番に適用する」
  - 4.2 使用エラー対策（フェイルセーフ・フールプルーフ・バリデーション）：「生成コードから系統的に抜け落ちる」→「UI（ユーザーインターフェース）チェックリスト等のハーネスを機械可読な形で整備し、自動テストと人によるレビューを組み合わせて確認する」
  - 5.1 利用時品質評価：「「AI がテストした」ことで人の評価が省略される」→「支援技術の利用者を含む利用者による評価を省略せず、継続的に評価し、改善に反映する」
- **2.4 チェックリスト B ④ ユーザビリティ・アクセシビリティ（p.77）**：「UI・画面設計・ラベル表現・サポートテキスト（ヘルプ等の文言）に変更がある場合に実施する。」「開発担当者以外の第三者（できるだけ想定利用者に近い者。可能であれば実際の利用者）が、説明なしで主要操作を最後まで完了できることを模擬操作で確認した（完了できない場合はリリースを差し止め、対処すること）」。入力バリデーション・実行前の確認、エラー時の文言、「機械チェック及び目視によるアクセシビリティチェック」、利用時品質目標の達成状況の記録。
- **1.7.3（p.41–42）AI-Ready**：「AI が成果物を正確に理解できる形になっているほど、生成・レビュー・保守の品質が上がる。」4原則（表20）：構造化、文脈の明示、トレーサビリティ、機械可読性。「Office 文書（Word・Excel・PowerPoint 等）と Markdown 等のテキスト形式は、情報の性質と用途に応じて適宜併用」。「同一の情報についての正本は一つとする（Single Source of Truth）。」Office 文書を AI-Ready にする留意点：「標準の見出しスタイルを用いる、データの表は 1 行 1 件とし不要なセル結合を避ける、色や配置だけに意味を持たせない、図にしかない重要な事項は文章でも補う、未確定の事項は未確定と明記する」。「AI が Office 文書をどこまで正確に読み取れるかは利用する環境により異なるため、実際の環境で確認する。」
- **1.7.4（p.43）表21**：「もっともらしい誤り」→「AI による説明ではなく、実際の動作で確認する。動作確認を作業手順にあらかじめ組み込む」。「偽陽性テスト」→「テストはアサートの有無・期待値の妥当性まで人間が確認する」。「大量生成による見落とし」→「生成は小さな単位で行う。静的解析・コーディングルール・自動テスト・AI によるレビュー等で機械的に確認できる事項を自動化し…人間が判断すべき箇所を確認できない量の出力は受け入れない」。総論：「AI の出力は成果ではなく検証対象であり、速く作った分だけ検証と記録に投資する」。
- **2.2.8（p.59–60）表28 テストピラミッド**：L1 純粋関数（コスト計算・データ変換・バリデーション関数）、L2 集計ロジック、L3 外部依存（モック）（外部 API 呼び出し・DB 操作・通知送信）、L4 E2E シナリオ（エントリーポイントからの全体フロー）。用語集（付録）の定義：「テストを粒度ごとの層に分け、下位の層（単体テスト等）ほど多く、上位の層（E2E テスト等）ほど少なく作成する考え方」。

### Inferences（HMI への当てはめ。ガイドブックの記述ではなく推論）
- 表15の「3.4.3 画面仕様案の作成と評価」「5.1 利用時品質評価」は、HMI で、AI が画面を安価に作れても、評価を経たものだけを本番に適用し、実機での操作や運転中の使用状況の評価を省略しない、という当てはめになる。
- 表15の「4.2 使用エラー対策」は、HMI では、入力の取り消し、誤操作の防止、通信断や異常時の表示を、UI チェックリストとして機械可読な形で整備し、自動テストと人のレビューで確認する、という当てはめになる。
- 表28の L1〜L4 は Web 業務システムの例で書かれている。HMI では、L1＝表示値の整形や状態判定の関数、L2＝警告の優先順位の集計、L3＝信号やセンサー入力のモック、L4＝画面遷移のシナリオに当てはまる、と読める（推論。ガイドブックの記述ではない）。
- 表21の「もっともらしい誤り」は、HMI では、AI が「表示できた」と説明しても、実機の描画やフォント、性能で違うことがありうる、と当てはまる。実際の動作で確認する手順（シミュレータと実機）を作業手順に組み込む。
- ガイドブックは、Web の業務システムを主な対象とし、組み込みの実機や描画性能の確認、リアルタイム性には触れていない（今回読んだ範囲の限り）。

### Gaps
- 1.7.1（開発工程の定義）、1.6.3 は、今回の調査では詳しく読んでいない。

## 5. 勉強会資料全体を通す例の候補（3つ）

### Takeaway
HMI で小さく、仕様 → 設計 → 実装 → テスト → レビューを通せる題材として、(A) 警告表示の条件と優先順位、(B) 設定画面の項目の追加、(C) 画面遷移の追加の3つを挙げる。ガイドブックの観点（AI の作業の範囲、AI-Ready、品質ゲート）を通しやすいのは (A)。以下は調査ではなく、調査結果に基づく提案である。

### Inferences
- **(A) 警告表示の条件と優先順位**（例：複数の警告が同時に発生したとき、どれを表示するか）
  - 長所：純粋関数（表28の L1）で書ける判定ロジックが中心なので、単体テストを AI に生成させやすい。仕様の曖昧さの洗い出し（1.2.1 の AI が担う調査・整理）、トレーサビリティ（AI-Ready の表20）、「偽陽性テスト」の確認（表21）を通しやすい。車載・産業機器・家電・医療のどれでも警告表示がある。表示の見た目の確認（人）とロジックの確認（自動テスト）を分けて示せる。
  - 短所：見た目の確認の話（Figma からの UI 生成、スクリーンショットの確認）が薄くなる。分野によっては法規・規格（テルテール、アラーム）の要件が絡み、一般化しにくい。
- **(B) 設定画面の項目の追加**（例：設定項目を1つ追加し、保存と反映を実装する）
  - 長所：どの分野の読む人にも身近。デザインデータからの UI 実装、文言と多言語、既存の部品の再利用（Code Connect 的な対応）、入力バリデーション（表15の 4.2）を通せる。ユーザビリティの確認（チェックリスト B ④）も説明しやすい。
  - 短所：ロジックが単純で、テストピラミッドや仕様の曖昧さの話が薄い。UI フレームワークごとに実装の説明が変わる。
- **(C) 画面遷移の追加**（例：新しい画面を1つ追加し、既存の画面から遷移する）
  - 長所：状態遷移表（成果物）を AI-Ready にする話（構造化、トレーサビリティ）を通せる。E2E のシナリオ（表28の L4）の説明に合う。遷移の漏れや戻り操作の誤りは、AI が生成しやすい抜けとして示せる。
  - 短所：画面遷移の仕様の記述がフレームワークごとに違い、一般化しにくい。実機での確認（遷移の速さ、操作感）の説明が必要で、小さく説明しにくい。

### Gaps
- 3つの候補が、HMI の読む人の業務で実際に頻度が高いかを裏付ける一次情報は集めていない。依頼者への確認が必要。
