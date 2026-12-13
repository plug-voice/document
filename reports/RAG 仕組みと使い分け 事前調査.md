# RAG は検索方式の一つとして使い分ける

組み込み C 開発の文書とコードでは、RAG を中心に据える根拠は弱く、文書の種類と規模で手段を分けるのが一次情報に沿った判断である。RAG は、文書を分割して埋め込み、質問ごとに近い断片を検索してプロンプトに足す仕組みで、現在のベンダー文書はキーワード検索の併用や LLM によるクエリ分解までを RAG と呼ぶ。数十〜数百ページの文書は全文を渡せる規模になり、識別子が決まっているコードは grep で足りる。RAG が実際に使われているのは、データシートのように文書が巨大な場合と、過去の設計・不具合を横断して探す場合である。短く常に守る規約は検索ではなくカスタム指示に置く。規格書は、技術より先にライセンスが可否を決める。GitHub Copilot では、VS Code が grep・テキスト検索・意味検索を持ち、Copilot CLI が grep・glob・view を持つ。意味検索は GitHub 上のリポジトリが前提で、SVN の作業コピーでは使えない。反証も揃っている。「RAG は不要になった」と述べる組織の一次情報は見つからず、全文投入や grep が RAG に勝つという証拠は、小説の質問応答や Claude Code 作者の個人発言に偏る。直近3か月（2026-09-13 以降）に、3方式を同条件で比べた一次情報はなく、判断の多くは半年より古い出典と推論に頼る。本報告は、この限界を出典ごとに示す。

**確認の水準について。** 取得は WebFetch（小型モデルによる要約を経由）が中心で、引用は取得結果の断片である。Copilot の VS Code・CLI・Spaces・MCP に関する記述だけは、curl で公式ページの HTML 本文を取得して原文で確認した。以下、「原文確認」はこの curl 取得または PDF 本文での確認、「要約経由」は WebFetch の返答、「二次」はブログ・報道・検索要約を指す。

## RAG の定義は広がり、処理は事前と質問時の二段に分かれる

原論文は 2020-05-22 に提出され、RAG を「事前学習済みのパラメトリックな記憶と非パラメトリックな記憶を組み合わせた生成モデル」と定義した。非パラメトリックな記憶は Wikipedia の密ベクトル索引である（要約経由）([arXiv:2005.11401](https://arxiv.org/abs/2005.11401))。現在の用法はこれより広い。Microsoft Learn（2026-12-11 更新）は、RAG を「自社のコンテンツで応答を根拠づけるパターン」とし、ハイブリッド検索とセマンティックランキングによる classic RAG と、LLM がクエリを分解する agentic retrieval の2方式に分けた上で、「新しい実装は agentic retrieval から始める」と勧める ([Microsoft Learn](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview))。一方、OpenAI の資料はベクトル埋め込みによるセマンティック検索の説明が中心である ([OpenAI Docs](https://developers.openai.com/api/docs/guides/retrieval))。したがって勉強会では、「原論文の定義（密ベクトル）」と「現在のベンダー用法（広い）」を分けて示すのが安全で、「RAG はベクトル検索のこと」と言い切ると誤る。

処理は、AWS・Google・Microsoft の三社の記述が一致して二段に分かれる。事前に、文書を取り込んで解析し、**チャンクに分割し、埋め込みベクトルに変換して索引に登録する**。質問ごとに、質問を埋め込みに変換し、近いチャンクを検索し、必要ならリランキングして、取得した断片をプロンプトに足して生成する。AWS は「データをテキストにして扱いやすい断片に分割し、埋め込みにして、元文書との対応を保ったままベクトル索引に書く」と述べ、質問時は「ユーザーの質問を埋め込みにして、意味的に近いチャンクを探し、そのコンテキストでプロンプトを拡張する」と述べる ([AWS Docs](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-it-works.html))。Google Vertex AI RAG Engine も、取り込み、変換（分割）、埋め込み、索引化（corpus）、検索、生成の段階で説明する ([Google Cloud Docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/rag-engine/rag-overview))。チャンクの大きさは製品の既定値にすぎない。OpenAI は 800 トークン、重なり 400 トークンを既定とする（要約経由。一般則ではない）。Microsoft は、巨大な文書をそのまま送ると「トークンを浪費し、品質が下がる」ので、上位 k 件としきい値で絞るとする。

改善の手法で、公式に推奨が確認できたのは五つである。第一にハイブリッド検索で、Microsoft は「再現率を最大にするため、キーワードとベクトルを組み合わせる」と書く。第二にリランキングで、Microsoft は「意味に基づいて結果を再採点する」セマンティックランキングを挙げる。第三にクエリの書き換えと分解で、OpenAI は書き換えの設定を、Microsoft は LLM によるサブクエリへの分解と会話履歴の利用を提供する。第四にメタデータによる絞り込みで、OpenAI は属性フィルタを提供する。第五に Contextual Retrieval で、Anthropic は各チャンクに文脈を付けてから埋め込むと、上位 20 件の検索失敗率が 5.7% から、埋め込みのみで 3.7%、BM25 併用で 2.9%、リランキングも加えて **1.9%（67% 減）** になったと報告する ([Anthropic, 2024-09-19](https://www.anthropic.com/news/contextual-retrieval))。この数値は Anthropic 自身の評価で、公表が半年より古く、第三者の追試も現行ドキュメントでの再確認もない。

限界は、検索の取りこぼし、チャンク境界での文脈の欠落、長い入力の中央の情報が使われにくいことの三つである。Anthropic は、従来の RAG が符号化時に文脈を落とすと述べる（要約経由）。Liu らの研究は、関連情報が入力の先頭か末尾にあるときに性能が最も高く、**中央にあると大きく低下する**と報告した（2023-07-06 提出）([arXiv:2307.03172](https://arxiv.org/abs/2307.03172))。ただし 2023 年のモデルでの結果で、現行モデルでの再現を示す一次情報は見つからなかった。「RAG を使っても幻覚はゼロにならない」と直接述べる公式文は取得できておらず、間接的な根拠は RAGAS の faithfulness 指標（回答が取得結果で裏付けられるかを測る）にとどまる ([Ragas Docs](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/faithfulness/))。2026 年の SoK 論文は、agentic RAG の自律ループに「幻覚の累積」などの系統的なリスクがあると述べる（arXiv:2603.07379、2026-03-07。v2 は 2026-10-29 付で取り下げ表示があり、扱いに注意）([arXiv:2603.07379](https://arxiv.org/abs/2603.07379))。

## 全文投入・grep・MCP・指示ファイルは RAG の競合ではなく役割の違いである

各手段は、「必要な情報を、いつ、誰が、どの粒度でコンテキストに入れるか」が違う。全文投入は、小さな文書を丸ごと入れる。Anthropic は 2024-09-19 の記事で、ナレッジベースが 200,000 トークン（約 500 ページ）未満ならプロンプトに全体を入れてよいと述べた（原文確認。続きは取得が途中で切れた）([Anthropic](https://www.anthropic.com/news/contextual-retrieval))。その後、上限は拡大した。Claude の公式ドキュメントでは、Sonnet 5.5 を含む多くの現行モデルが **100 万トークン**のウィンドウを持ち、4.6 以降の多くのモデルは長い入力でも標準単価である。OpenAI の GPT-6 系は 1.05M、Gemini 4 は 1M である ([Claude Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)、[Claude Docs: Pricing](https://platform.claude.com/docs/en/about-claude/pricing)、[OpenAI Models](https://developers.openai.com/api/docs/models)、[Google Models](https://aistudio.google.com/docs/models))。しかし「入るなら全部入れる」とは言えない。Claude のドキュメントは、トークンが増えると精度と再現率が下がる context rot を明記し、Google は単一の needle は高精度でも複数の needle では精度が落ちると述べる ([Google Long context](https://aistudio.google.com/docs/long-context))。Chroma の研究（2025-07-14、ベクトル DB ベンダー）も、全実験で入力が長いほど性能が下がると報告する ([Chroma](https://www.trychroma.com/research/context-rot))。

エージェントの検索（grep など）は、実行時に必要なファイルを探して読む方式である。Anthropic は 2025-09-29 の記事で、Claude Code が CLAUDE.md を先に読み込み、glob と grep で必要なファイルを実行時に取得する「ハイブリッド」と述べる ([Anthropic Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents))。Claude の現行ドキュメントもこの記事を参照しており、2025-09 の内容は今も推奨されている。Claude Code の公式ドキュメントは検索を「パターンでファイルを探し、正規表現で内容を検索する」ものと説明する ([Claude Code Docs](https://code.claude.com/docs/en/how-claude-code-works))。「Claude Code はベクトルインデックスを使わない」と明言した Anthropic の公式ページは、見つからなかった。根拠は、Claude Code 作者 Boris Cherny の 2026-02-01 の投稿（初期版は RAG とローカルのベクトル DB を使ったが、agentic search が概ね優れていた）とされる。ただしこれは **個人の発言で、Zenn 記事による日本語訳の二次情報**であり、x.com は HTTP 402 で、英語の原文は確認できていない ([Zenn](https://zenn.dev/knowledgesense/articles/d015f1b810c05a))。資料に載せるときは、原文を確認した上で、個人の発言として書くのが妥当である。

MCP は検索の方式ではなく、外部のデータ源やツールをつなぐ標準プロトコルである。MCP 仕様（2026-07-28 版）は、Resources、Prompts、Tools をサーバーの機能とする ([MCP Specification](https://modelcontextprotocol.io/specification/latest))。つまり RAG の検索部分を、MCP サーバーとして差し込める。Azure AI Search の knowledge base は、1つずつがリモート MCP サーバーで、GitHub Copilot を含む MCP クライアントから `knowledge_base_retrieve` を呼べる（原文確認）([Microsoft Learn](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-retrieve))。Claude Code では MCP ツール定義を既定で遅延読み込みし、使うまでは名前だけがコンテキストを消費する。

カスタム指示とスキルは、検索ではなく、手順や規約を渡す手段である。Claude Code では、CLAUDE.md は毎セッション読み込まれ、スキルは説明だけが先に読み込まれて本文は使うときに読み込まれる ([Claude Code Docs](https://code.claude.com/docs/en/how-claude-code-works))。GitHub Copilot のカスタム指示は、リポジトリのあらゆる依頼に自動で適用され、「短く、自己完結した文のときに最も効果的」と GitHub Docs は書く（原文確認。日付なし）([GitHub Docs](https://docs.github.com/en/copilot/concepts/prompting-and-context/custom-instructions))。

では、どれが優れるのか。公表された測定は、条件で割れている。Cursor は、grep と意味検索の併用が最良で、意味検索により質問応答の精度が平均 12.5% 上がり、1,000 ファイル以上のコードベースではコード保持率が 2.6% 上がったと述べる（2025-11-06、自社評価）([Cursor](https://cursor.com/blog/semsearch))。arXiv:2608.01507（2026-08-02）は、SWE-QA で、事前インデックスの意味検索が正答率 **65.2% 対 46.2%** でサブエージェント方式の agentic grep 検索を上回り、1件あたりのコストも半分未満だったと報告する。ただし対象は Python で、読み取りだけの質問である（要約経由）([arXiv:2608.01507](https://arxiv.org/abs/2608.01507))。逆に、小説を対象にした SagaScale は、全文を直接渡す方式が他方式を大きく上回る場合があると述べる（arXiv:2601.09723、2025-12-27）。物語全体にまたがる質問という設定で、コードや仕様書ではない ([arXiv:2601.09723](https://arxiv.org/abs/2601.09723))。arXiv:2611.20455（2026-11-16）は、密検索の優位は BM25 に対する不公平な評価条件に由来する面があるとし、「どちらの検索器が勝つかを事前に予測する方法はない」として、BM25 と密検索の融合を勧める。対象は Python・JavaScript・Java などで、C は含まれない ([arXiv:2611.20455](https://arxiv.org/abs/2611.20455))。これらは条件が違い、同じ条件での3方式比較ではないので、「どれが常に優れる」という結論は出せない。

## 7つのユースケースの判断は、文書の規模・構造・更新・権利で決まる

次の表は、一次情報と、その上での推論をまとめた判断である。「根拠」の列は、判断を直接支える一次情報の強さを示す。

| ユースケース | 向く手段 | 根拠 |
| --- | --- | --- |
| 仕様書・設計書 | プロジェクト内は Markdown 化して直接読ませる。プロジェクト横断の過去設計検索は RAG | 中（事例は一次、規模の線引きは推論） |
| データシート・リファレンスマニュアル | ベンダー公式の文書検索 MCP（RAG）。結果の出典は人が確認 | 中（提供は原文確認、精度は未公表） |
| 不具合報告・障害対応記録 | 全文検索とベクトル検索の併用。課題管理が GitHub Issues なら MCP 経由の検索 | 中（国内事例は一次、比較実験なし） |
| ソースコード | grep・ファイル読み取りが中心。意味検索は名前が分からない探索の補助 | 中〜弱（C の証拠なし） |
| 規格書 | 技術の前にライセンスを確認。索引化は原則見送り | 中（条文は一部原文確認、ISO 本体は未確認） |
| 開発標準・手順書 | 短く常に守る規約はカスタム指示。長い手順はスキルやパス別の指示 | 中（GitHub Docs の説明からの推論） |
| 試験仕様書・試験結果 | 表のまま列で絞る（変換して読ませる、スクリプトや SQL）。構造を保つ分割が前提 | 弱（直接の一次情報なし） |

**仕様書・設計書** は、規模と範囲で分かれる。三菱電機は、社内技術文書検索システム Metriever を全社に展開し、対象は「設計図書、品質情報、マニュアル、カタログ等」で、導入理由は「ファインチューニングにかかる膨大なコスト」を避けることとした（2025-09、原文確認）([三菱電機技報](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2025/2509106.pdf))。同じ技報に精度の数値や失敗事例はない。日立ソリューションズ・テクノロジーは 2026-10-30 の発表で、従来の RAG は文書を機械的に分割するため、章・節の文脈が途切れ、図や複雑な表の構造が壊れると述べ、構造化、キーワード検索の併用、回答前の再検証で対応する製品を発売した（原文確認。製品発表であり、導入事例でも精度の測定でもない）([アットプレス](https://www.atpress.ne.jp/news/645310))。一方、1つのプロジェクトの仕様書が数百ページ以内なら、Markdown に分割してエージェントに必要なファイルを読ませる方法が成り立つ。これは Anthropic の 200,000 トークンの記述と、現行の 1M ウィンドウからの推論で、組み込みの仕様書で比べた研究は見つからなかった。「Markdown 見出しでのチャンク分割で精度が上がる」ことを示す比較実験も見つからなかった。

**データシート・リファレンスマニュアル** は、RAG が実際に使われている領域である。Espressif の公式ブログ（2026-04-08 公開、2026-06-10 更新）は、ドキュメント MCP サーバーが最新の公式文書に対して意味検索を行い、出典 URL つきの断片を返すと説明する（原文確認）([Espressif Developer Portal](https://developer.espressif.com/blog/2026/04/doc-mcp-server/))。精度は「幻覚を減らす」と書くのみで、ベンチマークはなく、古い ESP-IDF では版が合わない文書を返す場合があり、エージェントが MCP を呼ばずに学習データで答える場合もあると、同じ記事が認める。ST の STM32Cube for Agentic AI は、公式文書、シリコンのエラッタ、Sidekick の知識ベース検索を AI コーディングエージェントに接続する。リリース 1.1.0（2026-11-12）は GitHub Copilot をサポート対象に含み、ベータ版である（原文確認、ST コミュニティの投稿）([ST Community](https://community.st.com/stm32cube-for-agentic-ai-186/stm32cube-for-agentic-ai-1-1-0-now-supporting-stm32g5-and-stm32h7p-169402))。Microchip（2025-11-06）の MCP サーバーも製品仕様・データシートを返すが、原本ページは 403 で取得できず、再掲載で確認した ([Edge AI and Vision Alliance](https://www.edge-ai-vision.com/2025/11/microchip-technology-unveils-model-context-protocol-mcp-server-to-power-ai-driven-product-data-access/))。ただし、表・レジスタマップ・図に対する RAG の精度を示す一次情報は見つからなかった。MDPI Electronics の研究（2026-05-26）は、18件の MCU データシートで、同系列のデータシートの上位1位の一致が 13/18（72.2%）で、通信系 SoC のファミリは 0/3 だったと報告し、表やレジスタマップの検索精度は評価していない ([MDPI](https://www.mdpi.com/2079-9292/15/11/2301))。NVIDIA の技術ブログ（2025-07-23）は、VLM による PDF 抽出が表の構造を落とす場合があると述べる（一般文書での比較）([NVIDIA](https://developer.nvidia.com/blog/approaches-to-pdf-data-extraction-for-information-retrieval))。レジスタ値のように誤りが許されない情報は、出典を人が確認する前提になる。

**不具合報告・障害対応記録** で国内の一次情報にあるのは、全文検索とベクトル検索の併用である。三菱電機は、ソフトウェア開発向けの類似不具合検索を Elasticsearch と n-gram で作り、類義語辞書や完全一致検索を実装し、Redmine のプラグインとして「閲覧権限の制御」と低コストでの導入を実現した（原文確認）([三菱電機技報](https://www.giho.mitsubishielectric.co.jp/giho/pdf/2025/2509106.pdf))。つまり、埋め込みだけに頼る構成ではない。課題管理が GitHub なら、GitHub MCP server の `search_issues` などで、索引を作らずに検索できる（公式 README。日付なし）([github/github-mcp-server](https://github.com/github/github-mcp-server))。埋め込みによる重複不具合検出は、GPTrace（2025-12-01）が手作りのスタックトレース比較より改善したと報告する一方 ([arXiv:2512.01609](https://arxiv.org/abs/2512.01609))、IVI の白書（2026-08-01）は、品質保証が求める精度と、8割の正解で良いとされる生成 AI の相性の悪さ、秘匿性の高い品質情報を RAG に登録することへの現場の懸念を述べる（原文確認）([IVI 白書](https://iv-i.org/wp-content/uploads/2026/08/IVI_ASG-025_White-paper.pdf))。RAG が失敗した、または不要だった国内メーカーの一次情報は見つからなかった。

**ソースコード** は、手段の優劣が割れる領域だが、組み込み C に固有の証拠はない。VS Code の公式ドキュメントは、grep は「索引なしで動く」と書き、Tips で「関数名やクラス名など、コードにある語を使うとエージェントが完全一致で見つけられる」と書く（原文確認、12/9/2026）([VS Code Docs](https://code.visualstudio.com/docs/agents/reference/workspace-context))。識別子が決まっている問い（変数の変更箇所など）は grep の領域で、意味検索の出番は、名前が分からない概念検索に限られる、というのが推論である。C のマクロ、`#ifdef`、関数ポインタ、レジスタ名による間接参照が、grep や意味検索でどれだけ追えるかを述べた一次情報は、見つからなかった。

**規格書** は、技術ではなく権利が先に来る。ISO の委員会向け指針（Version 1.1、2025-03）は、ISO の著作物を無料・公開・非ライセンスの AI ツールに入力しないよう求める。ただし対象は ISO の委員会の役職者と専門家で、購入者の社内利用を定めたものではない（JSA の対訳 PDF で原文確認）([JSA](https://webdesk.jsa.or.jp/pdf/dev/md_6594.pdf))。ISO/IEC 規格の認定販売者 PECB のストア規約は、購入した規格を「AI・機械学習・類似の計算目的」に使うことを書面の許可なく禁じ、**ベクトル化と埋め込みを明示して**禁止し、購入しても AI 利用の権利は付与されないと述べる（原文確認）([PECB](https://pecb.com/en/about/pecb-store-customer-license-agreement))。ISO 自身の購入 PDF の条件は、iso.org が 403 で取得できず、確認できていない。MISRA の AI 方針と、IEC・JSA の規約も見つからなかった。したがって、「規格書を購入元のライセンスで確認する」までが言える範囲で、可否は断定できない。規格の要点を自社の規約にまとめた文書を RAG の対象にする案は、転載・翻案にあたるかが各規格の条件次第で、確認が要る。

**開発標準・手順書** は、RAG よりカスタム指示や指示ファイルが向く、というのが GitHub Docs の説明からの推論である。カスタム指示はすべての依頼に自動で適用され、短い文が最も効果的と書かれており、常に守らせたい規約を検索に任せると、取りこぼしの余地を作る。長い手順書を常時読み込むとコンテキストを使い続けるため、使うときだけ読み込むスキルや、対象ファイルを絞るパス別の指示に分ける判断になる。この使い分けの基準を、公式が明示したページは見つからなかった。開発規約を RAG にして失敗した、または指示ファイルに置き換えた事例も見つからなかった。

**試験仕様書・試験結果** は、Excel などの表である点が問題になる。SQuARE（arXiv:2512.04292、2025-12-03）は、複数行ヘッダー、結合セル、単位注記が単純なチャンク分割を壊すと述べ、シートの構造の複雑さで、構造保持の検索か SQL に振り分ける ([arXiv:2512.04292](https://arxiv.org/abs/2512.04292))。「Structure-Aware Chunking for Tabular Data in RAG」（arXiv:2605.00318、2026-05-01）も、一般的なチャンク分割は CSV・Excel で性能が落ちると主張し、行を key-value ブロックにする手法で、法務データの BM25 の Recall@1 が 0.366 から 0.754 に上がったと報告する。評価は文字列一致の経験則による関連性判定で、生成の評価はない ([arXiv:2605.00318](https://arxiv.org/abs/2605.00318))。列が決まった試験表は、列での絞り込みや SQL のほうが確実に網羅できる可能性が高い、というのは推論で、組み込みの試験表で実証した資料は見つからなかった。「既存の試験項目を試験仕様から検索して再利用する」ことを直接扱う一次情報もない。

## Copilot の検索は、リポジトリの置き場所と文書の形式で使える範囲が決まる

以下は、2026-12-13 に公式ページの本文で確認した内容である（VS Code Docs は 12/9/2026 付、GitHub Docs の多くは日付なし）。

VS Code は、組み込みの検索ツールとして、意味検索（`#codebase`、索引が必要）、テキスト検索、grep（索引なしで動く）、ファイル検索を持つ。小規模なプロジェクトは全体をエージェントのコンテキストに直接読み込む場合があり、大規模では検索戦略をエージェントが選ぶ。ページは、索引が「関連するスニペットを見つけるためのもので、ワークスペース全体を各リクエストに入れるものではない」こと、反復的な検索は「関連するファイルがすべて見つかることを保証しない」ことを明記する ([VS Code Docs: Workspace context](https://code.visualstudio.com/docs/agents/reference/workspace-context))。意味検索の索引は、GitHub.com と GitHub Enterprise Cloud のリポジトリには GitHub が作り（GitHub Enterprise Server は非対応）、Azure DevOps では自動で作られる。それ以外のローカルフォルダやリポジトリには「外部取り込み」があり、**ワークスペースのファイルを GitHub にアップロード**して検索可能にする。アカウントのポリシーで許可され、ワークスペースごとに有効化が必要で、Copilot Business・Enterprise ではポリシーが未設定だと使えない。索引がなくても、テキスト検索、grep、ファイル検索、言語ツールは使える。画像や PDF などのバイナリは索引されない。したがって、**SVN の作業コピーは、組織が外部取り込みを有効にしない限り意味検索の対象にならず、grep と一致検索で探すことになる**。Git・GitHub への移行後は、GitHub のリモート索引の対象になる。移行そのものが、Copilot の検索機能の範囲を変える点は、勉強会の論点にできる。

Copilot CLI は、コマンドリファレンスの表で、`glob`（パターンでファイルを探す）、`grep`（別名 `rg`）、`view`（ファイルやディレクトリの読み取り）を持つ ([GitHub Docs: CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference))。ripgrep は 2025-11-18 の changelog で同梱され、現在も環境変数 `USE_BUILTIN_RIPGREP` が残る ([GitHub changelog, 2025-11-18](https://blog.github.com/changelog/2025-11-18-github-copilot-cli-new-models-enhanced-code-search-and-better-image-support/))。大規模なリポジトリでは、Git リポジトリ内でファイル数が既定で **50,000（Windows は 10,000）以上**になると、自動で trigram 索引型の `tgrep` に切り替わる ([GitHub Docs: CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)、[microsoft/tgrep](https://raw.githubusercontent.com/microsoft/tgrep/main/README.md))。通常の組み込みプロジェクトは ripgrep が使われる、というのは推論である。意味検索は、CLI の changelog（v1.0.100、2026-10-19）に「オンラインのセッションで既定で有効」とあり、GitHub のコードインデックスから最大5件の抜粋を返す（v1.0.109）。ただし、これを説明する公式 Docs の本文はなく、changelog の記述のみである。C++ の言語サーバーによる全コードベース索引（2026-09-22）は C++ 向けで、C には適用されない ([GitHub changelog, 2026-09-22](https://blog.github.com/changelog/2026-09-22-faster-c-code-intelligence-with-whole-codebase-indexing))。

文書の形式は、VS Code と CLI で差がある。VS Code の「Add context to chat」は、「text files or supported images」を添付できると書き、PDF・docx・xlsx への言及は、取得した5ページに出現しなかった ([VS Code Docs: Add context to chat](https://code.visualstudio.com/docs/chat/copilot-chat-context))。CLI は、画像と PDF を添付できるが、対応モデルを使う場合に限られる ([GitHub Docs: Using Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/overview))。docx・xlsx を個別の形式として挙げた公式ドキュメントは見つからなかった。CLI の PDF 添付は、ファイルの内容をモデルに渡す機能で、大量の PDF を検索する用途には使えない。したがって、仕様書や試験仕様書は、Markdown や CSV などテキストに変換して置くのが、公式の記述の範囲で確実である。

Copilot Spaces は、GitHub 上でコンテキストをまとめる機能で、リポジトリを添付すると検索して関連部分だけを取り出し、個別ファイルを添付すると全文が毎回コンテキストに載る、と原文に書かれている ([GitHub Docs: Creating Copilot Spaces](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/copilot-spaces/create-copilot-spaces))。Copilot Free を含む全ライセンスで使える。IDE からは GitHub MCP server を介し、エージェントモードのみ、Spaces のツールセットは既定で無効で、**リポジトリのコンテキストとアップロードしたファイルは使えない**。サイズ・件数の上限と、GA かプレビューかの表示は、ページにない ([GitHub Docs: Using Spaces in your IDE](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/extend-copilot-with-tools-and-context/use-copilot-spaces))。

MCP は、VS Code と CLI の両方で追加でき、VS Code の Copilot Global の設定は CLI と共有される。CLI は `~/.copilot/mcp-config.json` と `/mcp add`、ワークスペースの `.mcp.json` などを読む。VS Code のワークスペース直下の `.mcp.json` は実験的設定で、`.vscode/mcp.json` は非推奨の Local ハーネス用である ([VS Code Docs: MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers)、[VS Code Docs: MCP Configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration))。Microsoft の Work IQ は、CLI と MCP サーバーの両方で提供され、Copilot から Microsoft 365 のデータ（文書、メール、会議）にアクセスできる。2026-06-16 に GA で、Copilot Studio の従量課金プランと Entra テナントでの管理者の同意が前提である ([Microsoft Learn: Work IQ CLI](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq/cli))。Foundry IQ の knowledge base は、GitHub Copilot から呼べると書かれているが、VS Code や CLI での接続手順の公式ページは見つからなかった。カスタム指示とスキルについて、CLI には、スキルを埋め込みで動的に取得する実験的設定（`--dynamic-retrieval skills`、v1.0.66、2026-06-30）が changelog にあるが、コードや文書の検索ではなく、実験機能である。

## 直近3か月の動きは小さく、半年より古い出典の確認状況に差がある

2026-09-13 以降に日付のある一次情報で、検索方式を主題にしたものは少ない。Microsoft Learn の Agentic Retrieval Overview（2026-11-24 更新）は、agentic retrieval を複数クエリのパイプラインと定義し、「単一クエリのパイプラインより遅延が増える」と明記し、REST API `2026-10-01` で計画と回答合成を GA とした ([Microsoft Learn](https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-overview))。論文では、arXiv:2609.20050（2026-09-17、v3 は 2026-11-19）が、エージェント向けの検索を「次の判断に足りない証拠を回収する」ものと捉え直し、完全な証拠の回収率を 5 件で 73.0%（ベースライン 61.4%）に上げたと報告する。grep や長いコンテキストとの比較はなく、1つのベンチマークの結果である ([arXiv:2609.20050](https://arxiv.org/abs/2609.20050))。arXiv:2611.20455（2026-11-16）は前節のとおり。国内では日立ソリューションズ・テクノロジー（2026-10-30）と、ST の Copilot 対応（2026-11）がある。Copilot の CLI は、tgrep の管理共有索引（v1.0.108、2026-11-09）と意味検索の既定有効化（v1.0.100、2026-10-19）を進めている。方向性としては、検索を捨てるのではなく、検索を高度化し、grep と索引を併用する流れである。ただし、「RAG は不要」と述べる組織の一次情報は今回も見つからず、この論調は個人のブログと Cherny の発言が中心で、検索方式を直接比較した新しい一次情報は、2026-10 以降に見つかっていない（検索は限られた回数で、網羅ではない）。

半年より古い出典の確認状況を、結論への影響が大きいものについて示す。

| 出典 | 日付 | 現在も成り立つかの確認 |
| --- | --- | --- |
| Anthropic Contextual Retrieval（200,000 トークン未満の記述、検索失敗率の数値） | 2024-09-19 | 記述は今もページにある。上限は現行で 1M に拡大（確認済み）。数値の再確認はなし |
| Lost in the Middle | 2023-07 | 現行モデルでの再現の一次情報なし |
| Chroma Context Rot | 2025-07-14 | Claude の現行ドキュメントが context rot を採用（確認済み） |
| Anthropic Effective context engineering | 2025-09-29 | Claude の現行ドキュメントが参照（確認済み） |
| Cognition SWE-grep | 2025-10-16 | 現行の再確認なし |
| Cursor semantic search | 2025-11-06 | 現行の再確認なし。公式ドキュメント側は、別ドメインへ転送され使えなかった |
| GitHub の意味検索ツール（コーディングエージェント） | 2026-03-17 | 現行の GitHub Docs の索引説明と矛盾しない。効果は「2% 短縮」にとどまる |
| Copilot CLI の ripgrep 同梱 | 2025-11-18 | 現行のコマンドリファレンスで確認済み。大規模では tgrep に切り替わる |
| Cherny の投稿（個人） | 2026-02-01 | 英語原文は未確認 |
| ISO の AI 指針 | 2025-03 | 「ISO は AI ツールを提供しない」が現在も成り立つかは未確認 |
| トヨタの RAG（講演記事、二次） | 2025-07-09 | 現行の再確認なし |

## 結論

この調査で変わるのは、勉強会の問いの立て方である。「RAG を入れるべきか」ではなく、「この文書は、規模・構造・更新頻度・権利のどこで、どの手段に分かれるか」と問うほうが、一次情報に沿う。RAG が必要になる条件は、全文が入らない巨大な文書（データシート）と、プロジェクトをまたぐ過去資料（設計、不具合）に絞られる。その場合も、取得の失敗を前提に出典を人が確認する運用が要る。反対に、規約と手順は、検索に任せず、指示ファイルとスキルに置く。

もう一つの含意は、環境の差である。Copilot の意味検索は GitHub の索引に依存するため、SVN から Git・GitHub への移行が、検索機能の範囲を変える。移行前は grep と、テキストに変換した文書で運用する前提になる。未確認の論点は残る。組み込み C に固有の RAG と grep の比較、表・レジスタマップでの RAG の精度、購入した規格書を社内で索引化してよいかは、いずれも一次情報がなく、資料に書く前にブラウザでの原文確認（Cherny の投稿、iso.org、microchip.com、st.com、Nordic の各ページ）と、契約の確認が要る。
