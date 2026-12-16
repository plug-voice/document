# 4段階の単価差とセッション判断を裏付ける

依頼者の骨子は大筋で裏付けられるが、数値と言い方の修正が必要である。4段階（Fable・Opus・Sonnet・Haiku、Astra・Sol・Terra・Luna）は両社の公式ページで確認でき、各社が段階ごとの用途を1文で公表している。ただし、GitHub Copilot の公式の分類は Lightweight・Versatile・Powerful の3つで、Google の Gemini 4 も3段階（Carbon・Neon・Hydrogen）である。「各社4段階」は Anthropic と OpenAI にだけ当てはまる。単価は Copilot の課金が2026年6月1日にトークン従量（GitHub AI Credits、1クレジット＝0.01ドル）へ変わったので、「トークンあたりの単価」が公式の課金の単位になった。コンテキストウィンドウは両社の現行4モデルがすべて約100万トークンで、段階の差はサイズに出ない。「マルチエージェントで実質的に増える」は条件付きで、公式は「メインの会話を守る」ためと説明し、合計のトークン消費は増えると明記している。「同じ話題なら続ける」も条件付きで、何度も圧縮した後や修正が2回失敗した後は、同じ話題でも新しく始めることを公式が勧めている。「人は LLM を直接操作しない」は、API を直接呼べるため言い過ぎである。「Copilot はハーネス」は VS Code Docs が「Copilot harness」と書いて裏付けるが、Copilot CLI を名指しで「ハーネス」と呼んだ公式の原文は確認できなかった。調査はすべて2026年12月16日時点で、公式ページの取得は要約を介しているものが多い。資料に書く前に、数値と引用を原文で再確認する必要がある。

## 依頼者の主張ごとの判定

次の表は、依頼者の主張ごとの判定である。根拠は以降の節に書く。

| 主張 | 判定 | 要点 |
| --- | --- | --- |
| LLM は次のトークン（単語）を予測するモデルである | 条件付き | Anthropic と OpenAI が事前学習をそう説明する。ただし利用時のモデルは RLHF などで調整済みで、「予測するだけ」は公式より強い |
| 各社が4段階で出している | 条件付き | Anthropic と OpenAI は4段階。Google は3段階、GitHub の分類も3つ |
| 各社が用途を公式に発表している | 裏付けられた | Anthropic、OpenAI、Google が段階ごとに1文の説明を公表している |
| LLM ごとのトークン単価がある（Copilot） | 裏付けられた | 2026年6月1日からトークン従量。倍率（premium request）は旧課金にだけ残る |
| コンテキストウィンドウは LLM が参照する領域で、サイズ制限がある | 裏付けられた | 各社の定義と合う。ただし「LLM につき1つ」は「1リクエストごと」が正確 |
| マルチエージェントで実質的に増える | 条件付き | 別のウィンドウを持つのは事実。ただし増えるのは合計の消費で、情報は共有されない |
| `/compact` で圧縮できる | 裏付けられた | Copilot CLI、VS Code、Claude Code、Codex のすべてにある |
| 同じ話題ならセッションを変えないほうがよい | 条件付き | 続ける場面を GitHub Docs が挙げるが、圧縮の繰り返しや失敗の積み重ねでは新しく始めるよう勧める |
| 別の話題ならセッションを切り替えたほうがよい | 裏付けられた | GitHub Docs、VS Code Docs、Claude Code Docs の3つが明記 |
| 人は LLM を直接操作せず、必ずハーネスがある | 条件付き | API は直接呼べる。ハーネスの範囲は論者で違う |
| GitHub Copilot 自体はハーネスである | 裏付けられた | VS Code Docs が「Copilot harness」と明記 |
| GitHub Copilot CLI はハーネスである | 条件付き | 共有ランタイムを使うと書かれているが、名指しの原文は未確認 |

## LLM とは何か、トークンとは何か

Anthropic の用語集は、LLM を「パラメータが多く、大量のテキストで学習した言語モデル」と定義し、事前学習を「直前までの文脈から次の単語を予測する」ことと説明する ([Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary))。OpenAI も、事前学習を「大量のテキストで次の単語を予測する過程」と書く ([OpenAI, Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/))。ただし同じ用語集は、**利用時の Claude は「素の言語モデルではなく」、ファインチューニングで調整済み**だとも述べる。1章は「次を予測するモデル」を出発点にし、「予測だけをする」とは書かないのが公式の範囲に収まる。Google の公式ドキュメントでは LLM の定義文を確認できなかった。

トークンは、単語・サブワード・文字・バイトに対応する処理の単位で、料金もコンテキストウィンドウもトークンで数える ([Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)、[OpenAI Help](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them))。**日本語1文字あたりのトークン数を、ベンダーが公式に示した記述は確認できなかった。** OpenAI の「1トークンは約4文字」は英語の目安で、OpenAI 自身が他の言語では関係が違うと述べる。国内の計測（@IT、2026年5月）では、日本語は英語より入力トークンが5モデル平均で約1.48倍だった ([@IT](https://atmarkit.itmedia.co.jp/ait/articles/2605/13/news011.html))。ただし旧世代のモデルでの計測で、現行モデルで同じ倍率かは確かめていない。資料には「モデルごとに違うので、トークン数は数えて確かめる」とだけ書くのが安全である。Claude 4.7 以降は新しいトークナイザーで、同じ文章でも約30%トークンが増える ([Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary))。

「会話を覚えていない」ことは、両社の公式ドキュメントで裏付けられる。Anthropic の Messages API は既定でステートレスで、リクエストのたびに会話履歴の全体を送る ([Anthropic, Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages))。OpenAI も、各リクエストは独立でステートレスと述べる ([OpenAI, Conversation state](https://developers.openai.com/api/docs/guides/conversation-state))。「同じ話題なら履歴が残る」のは、モデルが覚えているのではなく、呼び出す側が履歴を毎回入力に含めるからである。この説明が、後の「続ける・切り替える」の判断の根拠になる。一方、「会話中にモデルが学習し直されない」と明記した公式の一文は確認できなかった。「コンテキストウィンドウは学習データとは別の作業記憶」という定義までが公式の範囲である。

「同じ入力でも出力が変わる」と「ハルシネーション」も、1章に必要な前提である。Anthropic は、temperature を0にしても結果は完全には決定的でないと述べ ([Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary))、ハルシネーション対策は「減らすが、なくさない」と述べる ([Anthropic, Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations))。ただし Claude 4.7 以降は temperature などの指定が非対応のため、原因の説明に temperature は使わず、結果（変わりうる）だけを書くのが現状に合う。また、回答の前に考える機能は、Anthropic が adaptive thinking と effort、OpenAI が reasoning と reasoning effort と呼ぶ。どちらも考える過程のトークンを出力として課金し、コンテキストも消費する ([Anthropic, Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)、[OpenAI, Reasoning](https://developers.openai.com/api/docs/guides/reasoning))。

## 4段階は Anthropic と OpenAI で成り立ち、単価差は最大80倍になる

Anthropic の現行モデルは、Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5 の4つで、公式のモデル一覧が4列で並べる ([Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview))。Fable は2026年6月9日に追加された段階で、旧世代は Opus・Sonnet・Haiku の3段階だった ([Anthropic, Fable 5](https://platform.claude.com/docs/en/models/fable-5/overview))。Mythos 5.2 は、Fable 5.2 と同じモデルで、検証済みの組織にだけ提供される ([Anthropic, Fable 5.2](https://platform.claude.com/docs/en/models/fable-5-2/overview))。第5の段階ではない。OpenAI の現行モデルは、GPT-6.3 Astra、GPT-6.2 Sol、GPT-6.1 Terra、GPT-6 Luna で、公式のモデル一覧が4段階として載せる ([OpenAI, Models](https://developers.openai.com/api/docs/models))。段階ごとに世代の数字がそろっておらず、約2〜4週ごとに新しい版が出ている ([OpenAI, API changelog](https://developers.openai.com/api/docs/changelog))。資料には段階名を主に書き、モデル ID と取得日は添える程度にするのがよい。

公式の用途の説明は、次のとおりである。原文は英語で、下の表は要旨である。

| 段階 | Anthropic の公式の位置づけ | 段階 | OpenAI の公式の位置づけ |
| --- | --- | --- | --- |
| Fable 5.2 | 高度な推論と長時間のエージェント作業 | Astra 6.3 | 最も難しい作業向けの主力モデル |
| Opus 5.5 | 長時間のエージェントによるコーディングと知識作業 | Sol 6.2 | 日常の作業からエージェントの大規模運用までの標準 |
| Sonnet 5.5 | 速度と知能の最良の組み合わせ | Terra 6.1 | 視覚的な推論、精密なコンピューター操作、自然な文章 |
| Haiku 5.5 | 分類・抽出・ルーティングなど、大量で低遅延の作業 | Luna 6 | 限定的で大量の作業に最も効率的 |

出典は [Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview)、[OpenAI, Models](https://developers.openai.com/api/docs/models)、各モデルのページ（[Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)、[Terra](https://developers.openai.com/api/docs/models/gpt-6.1-terra)、[Luna](https://developers.openai.com/api/docs/models/gpt-6-luna)）である。これは「各社が用途を公式に発表している」を裏付ける。ただし用途は出発点の目安で、利用の制限ではない。Anthropic は「ほとんどの作業は Opus 5.5 から始める」とし、Fable は Opus で足りないときに上げる位置づけにする ([Anthropic, Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))。OpenAI の選び方のページは「Sol の medium effort から始める」と述べ、一方でモデル一覧のページは「迷ったら Astra」と案内する。**OpenAI の公式の中でも出発点が割れている**ので、両方を書くか、選び方のページを主にする ([OpenAI, Model selection](https://developers.openai.com/api/docs/guides/model-selection))。

単価は、次の表のとおりである。単位は100万トークンあたりのドル、入力と出力は標準・短いコンテキストの値で、Copilot の値は GitHub の「How model pricing works」による。

| 段階 | Anthropic API（入力 / 出力） | OpenAI API（入力 / 出力） | Copilot の分類 |
| --- | --- | --- | --- |
| 最上位 | Fable 5.2: 8 / 40 | Astra 6.3: 8 / 40 | Powerful |
| 2番目 | Opus 5.5: 4 / 20 | Sol 6.2: 2 / 10 | Powerful |
| 3番目 | Sonnet 5.5: 2 / 10 | Terra 6.1: 1 / 5 | Versatile |
| 最下位 | Haiku 5.5: 0.10 / 0.50 | Luna 6: 0.10 / 0.50 | Lightweight |

出典は [Anthropic, Pricing](https://platform.claude.com/docs/en/about-claude/pricing)、[OpenAI, Pricing](https://developers.openai.com/api/docs/pricing)、[GitHub, How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing) である。Copilot が各社の API と同額であることは、これらのページで確認した（Astra は 6.2 と 6.3 が $8 / $40 で一致し、旧世代の GPT-6 Astra は $10 / $50）。最上位と最下位の差は、入力・出力とも **80倍**である。Haiku 5.5 だけは、プロンプトが10万トークンを超えると入力 $0.50、出力 $2.50 に上がる。OpenAI は入力が272Kトークンを超えると全体が約2倍の単価になる。Copilot の分類は3つで、Opus も Fable も Astra も Sol も Powerful に入るため、**公式の分類は「4段階」と一致しない**。資料の表では、4段階の名前と、Copilot の分類の列を併記するのが正確である。

依頼者の「GitHub Copilot CLI などでトークン単価がある」は、現行の公式ページで裏付けられる。Copilot は2026年6月1日から、全プランで GitHub AI Credits（1クレジット＝0.01ドル）の消費で課金する ([GitHub Changelog, 2026-06-01](https://github.blog/changelog/2026-06-01-updates-to-github-copilot-billing-and-plans/))。入力、出力、キャッシュのトークンがモデルごとの単価で換算される ([GitHub, How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing))。premium request の倍率は、旧課金の年額プランにだけ残る。個人プランは Pro が月額10ドルで1,500クレジット、Pro+ が39ドルで7,000、Max が100ドルで20,000である ([GitHub, Usage-based billing for individuals](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-individuals))。Business と Enterprise は、利用者ごとの枠を組織でまとめて共有する ([GitHub, Usage-based billing for organizations and enterprises](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises))。読む人の契約のプランは確認できていない。コード補完は消費しない。Auto を使うと、有料の個人プランではモデル費用が10%引きで、課金は Auto が選んだモデルの単価で行われる ([GitHub, About auto model selection](https://docs.github.com/en/copilot/concepts/auto-model-selection))。組織向けのページには割引の記述がなく、Business と Enterprise での有無は確かめられなかった。

Anthropic と OpenAI のほかに、Copilot の対応モデルには Google（Gemini 4 の Carbon・Neon・Hydrogen）、Microsoft、Moonshot AI、xAI がある ([GitHub, Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models))。依頼者は「各社」と言ったが、特に求めたのは2社である。Google は Carbon が4 / 20、Neon が3 / 15、Hydrogen が1.50 / 7.50 で、3段階である ([Google, Pricing](https://aistudio.google.com/docs/pricing)、[Google, Models](https://aistudio.google.com/docs/models))。資料の目的はモデルの選択の判断なので、Google は1行の補足にとどめ、「4段階は Anthropic と OpenAI」と限定して書くのが正確である。

資料の判断に直接つながる公式の助言が2つある。1つは、段階を替える前に推論の深さを調整する助言である。Anthropic は「effort の調整は、モデルを替えるより良い手段であることが多い」と述べる ([Anthropic, Choosing the right model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))。OpenAI は「品質の基準を満たす最も軽い設定を使う」と述べる ([OpenAI, Model selection](https://developers.openai.com/api/docs/guides/model-selection))。もう1つは、GitHub が「モデル名ではなく作業で選ぶ」とし、迷ったら GPT-6.1 Terra から始めると述べることである ([GitHub, AI model comparison](https://docs.github.com/en/copilot/reference/ai-models/model-comparison))。ただしこの表の推奨には Claude Sonnet 4.6 などの旧世代が残り、ページが古い可能性がある。VS Code では、モデルピッカーで切り替え、推論モデルは名前の横から thinking effort を選ぶ。Copilot CLI では `/model` で切り替える ([VS Code Docs, Language models](https://code.visualstudio.com/docs/copilot/customization/language-models)、[GitHub, CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference))。

## コンテキストウィンドウは1リクエストの作業記憶で、サイズは段階の差にならない

各社の定義は、依頼者の説明と合う。Anthropic は「応答の生成時に参照できるすべてのテキスト（応答自体を含む）」で、学習データとは別の「作業記憶（working memory）」と定義する ([Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows))。OpenAI は「1リクエストで使えるトークンの最大数」で、入力・出力・推論のトークンの合計と述べる ([OpenAI, Conversation state](https://developers.openai.com/api/docs/guides/conversation-state))。VS Code Docs も、1リクエストで処理できる情報の最大量と書く ([VS Code Docs, Understand context in AI agents](https://code.visualstudio.com/docs/copilot/concepts/context))。依頼者の「LLM につき1つ」は、定義上は「1リクエストごとの範囲」で、会話が続くと履歴が加わって埋まっていく、と書くと正確である。

中身は入力だけではない。システムプロンプト、メッセージ（ツールの結果、画像、文書を含む）、ツール定義に加え、モデルの出力と思考も数えられる ([Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows))。Claude Code では、利用者が入力する前に、指示ファイル、MCP のツール名、スキルの説明がすでに入っている ([Claude Code Docs, Explore the context window](https://code.claude.com/docs/en/context-window))。Copilot CLI は `/context` で、システムプロンプト、カスタム指示、ツール、メッセージ、空きの内訳を表示する ([GitHub Docs, Managing context in GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management))。VS Code はチャット入力欄のコントロールにカテゴリー別の内訳を出す ([VS Code Docs, Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions))。

サイズは、Anthropic の現行4モデルがすべて **100万トークン**（最大出力は12.8万）で、1Mは既定で標準料金である。ただし Haiku 5.5 だけ、10万トークン超で単価が上がる ([Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview))。OpenAI の現行4モデルは **1,050,000トークン**（最大入力922,000、最大出力128,000）で、4段階が同じである ([OpenAI, Models](https://developers.openai.com/api/docs/models))。つまり、**段階の差は、ウィンドウの大きさではなく、価格・速度・推論の深さに出る**。「段階ごとにサイズが違う」とは書けない。一部の旧世代（Opus 4.5、Haiku 4.5）は200Kである。Copilot では、対応する一部のモデルで、既定のサイズと100万トークンの拡張を選べる。100万トークンは VS Code と Copilot CLI だけで、大きなウィンドウや高い推論は AI クレジットの消費を増やし、公式は「既定は通常のサイズで、複雑な作業にだけ拡張を使う」よう勧める ([GitHub, Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models))。**Copilot が各モデルに割り当てる既定のサイズ（トークン数）は、公式ページで見つからなかった。** VS Code の Language Models エディタが表示するので、資料に書くなら画面で確かめる。

大きければよいわけではない、という点は、公式が認めている。Anthropic は「トークンが増えると精度と再現率が下がる、context rot という現象がある」と述べる ([Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows))。Chroma の研究（2025年7月、18モデル）も、入力が長いほど性能が不安定になると報告した ([Chroma, Context Rot](https://www.trychroma.com/research/context-rot))。これは半年より古く旧世代のモデルの研究なので、現行モデルで成り立つ根拠は、Anthropic の最新ドキュメントの記述とする。一方、「最新の100万トークンのモデルは約900Kまで単純な検索が維持される」と述べる二次情報（OpenRouter のブログ）もあるが、原文は未確認である。劣化の大きさは課題とノイズの量による、と条件付きで書く。日本語では、@IT が「コンテキストの腐敗（Context Rot）」と書く ([@IT, 2025年12月4日](https://atmarkit.itmedia.co.jp/ait/articles/2512/04/news016.html))。プロンプトキャッシュは料金と遅延を下げるが、ウィンドウを占める量は変えず、context rot にも効かない ([Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows))。

## 圧縮・セッション・サブエージェントの判断は、公式が条件を付けている

圧縮は、4つのツールすべてで裏付けられる。Copilot CLI は `/compact` で履歴の要約に置き換え、`/compact focus on the auth module` のように保持したい内容を指定できる。**自動圧縮はウィンドウの約80%で始まり、約95%に達すると完了まで一時停止する**。要約には細部（メッセージの正確な文言、コマンドの全出力、早い段階の小さな決定）が含まれない場合があり、「完了した圧縮は元に戻せない」 ([GitHub Docs, Managing context in GitHub Copilot CLI](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management))。VS Code も、いっぱいになると自動で圧縮し、`/compact` で手動でも実行できるが、開始の割合は書かれていない ([VS Code Docs, Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions))。80%は Copilot CLI の数値として書き、VS Code や Claude Code の数値と混ぜない。別の GitHub Docs のページには「約75%以上は90%に近づくまで待つ」という要約があり、数値が一致しない。現行のコンテキスト管理のページに合わせるのが安全である。

セッションの判断は、依頼者の2つの主張で判定が分かれる。「別の話題なら切り替える」は裏付けられた。GitHub Docs は「無関係な作業への切り替え」で新しく始めることを勧め、VS Code Docs は `/clear` で新しいチャットを始める手順を示す。Claude Code Docs は、`/clear` を無関係な作業の間に使うよう勧め、理由を「前の会話が次に必要なファイルを押しのけ、毎回トークンを消費する」と書く ([Claude Code Docs, Best practices](https://code.claude.com/docs/en/best-practices))。「同じ話題なら続ける」は条件付きである。GitHub Docs は、複数フェーズ、反復、探索的な作業は続けるよう述べる。ところが、**同じ話題でも「会話が何度も圧縮された」「方向が間違った」ときは新しく始める**よう勧める。Claude Code Docs はさらに、同じ点を2回修正して直らないときは、`/clear` して学んだことを入れた新しいプロンプトを書くほうが「ほぼ毎回うまくいく」と述べる。失敗した試行の履歴が、後の回答に悪影響を与えるためである。引き継ぎは、仕様をファイルに書き出してから新しいセッションで始める方法が公式に示されている。「同じ話題で履歴を残すと回答の質が上がる」と直接述べた公式の記述は確認できなかった。

マルチエージェントは、「別のウィンドウを持つ」ことまでが裏付けられ、「実質的に増える」は条件付きである。Copilot CLI のサブエージェントは、メインとは別のコンテキストウィンドウを持つ ([GitHub Docs](https://docs.github.com/en/copilot/concepts/agents/copilot-cli/context-management))。VS Code Docs は、サブエージェントが自分のコンテキストで作業し、結果だけをメインに返すと述べる。同じページは「サブエージェントは自分でモデルへ要求を送るため、メインが小さくなっても合計の使用量は減るとは限らない」と述べる ([VS Code Docs, Subagents](https://code.visualstudio.com/docs/copilot/agents/subagents))。Claude Code Docs は、サブエージェントの別コンテキストを認めつつ、「コンテキスト切れはもはやほとんど問題ではない」と述べ、サブエージェントの利点を並列作業、ノイズの隔離、独立したレビューとし、それぞれが追加のトークンを使うと書く ([Claude Code Docs, Best practices](https://code.claude.com/docs/en/best-practices))。Codex も、同等の単独実行よりトークンを多く消費すると述べる ([Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents))。資料では「増える」ではなく、「作業のノイズをメインから隔て、要約だけ返す。合計の消費は増える」と書く。2025年6月の Anthropic の自社システムの値（エージェントはチャットの約4倍、マルチエージェントは約15倍）は半年より古いが、直近の公式ドキュメントが同じ方向なので、時期を添えて使える ([Anthropic Engineering](https://www.anthropic.com/engineering/multi-agent-research-system))。

## ハーネスは公式の語で、Copilot は名指しで裏付けられる

ハーネスの定義は各社でそろっている。VS Code Docs は「エージェントのセッションを動かすソフトウェア層」で、モデルをコンテキストとツールにつなぎ、モデルへの要求の準備、ツール呼び出しの調整、承認を行うと説明する ([VS Code Docs, Understand agent harnesses](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses))。Anthropic は「モデルを取り巻くスキャフォールド：ループ、ツール、コンテキスト管理、ガードレール」 ([Anthropic, Agent Harness Design](https://claude.com/resources/articles/harnessing-claudes-intelligence))、OpenAI は Codex のハーネスを「エージェントループと実行ロジックを提供するもの」と書く ([OpenAI, Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop))。資料に使える1文は「ハーネス＝モデルを除く、エージェントを動かすソフトウェア層」で、図は「プロンプトの組み立て → モデル → ツール要求 → ハーネスが実行 → 結果を追記して再度モデル」の繰り返しで描ける。コンテキストの管理（圧縮）もハーネスの責務である。つまり、前の章の `/compact` や、セッションの履歴の保持は、モデルではなくハーネスの機能である。

依頼者の「GitHub Copilot 自体がハーネス」は、VS Code Docs が「Copilot harness」と明記し、VS Code は Copilot・Claude・Codex の複数のハーネスに対応すると述べる。「Copilot CLI もハーネス」は、定義には当てはまり、Copilot harness が VS Code、Copilot CLI、Copilot アプリで共有ランタイムを使うと書かれている ([VS Code Docs](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses))。しかし、Copilot CLI を名指しで「ハーネス」と呼ぶ公式の原文は、確認できなかった。資料では「Copilot CLI と VS Code の Copilot は、同じ共有ランタイムを使うハーネス」と書くのが、確認できた範囲で正確である。もう1点、重要な限定がある。**モデルとハーネスの選択は別**で、Copilot のハーネスで Claude のモデルを選んでも、Claude のハーネスには切り替わらない ([VS Code Docs](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses))。この点は、「モデルの選択」と「ハーネスの機能」を分けて読んでもらうために使える。

「人は LLM を直接操作せず、必ずハーネスがある」は、言い過ぎである。Anthropic 自身が Messages API を「モデルへの直接のプロンプト」の手段として載せ、ハーネスを提供する Managed Agents と区別する ([Anthropic, Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages))。ただし、API を直接呼ぶ場合も、履歴の保持やツールの実行は呼び出すアプリケーションの責務になる。公式は、単発の API 呼び出しやチャット画面を「ハーネス」と呼んではいない。国内でも、技術評論社の整理は、ハーネスを「話し手により指す範囲が異なる」と述べる ([技術評論社, 渡邉洋平](https://gihyo.jp/article/2026/10/agentic-coding-and-harness-engineering))。資料の読む人は Copilot を使う開発者なので、「読む人が使う手段は、すべてハーネスを介する」と書けば成り立つ。「人はいつも LLM を直接操作できない」とは書かない。同じモデルでもハーネスで成績が変わるという主張は、LangChain などが述べるが、数値の一次情報（リーダーボードの原ページ）は確認できなかった。数値は載せない。

## 抜けている事項と、余計な事項

抜けている事項の第一は、段階と、推論の深さ（effort）を別の軸として扱うことである。両社が、段階を替える前に effort を調整するよう勧める。これは「モデルの選択」の判断に直結するが、依頼者の内容にはない。第二は、コンテキストを埋める要素の内訳（システムプロンプト、ツール定義、指示ファイル、履歴、読んだファイル、出力と思考）である。圧縮やセッションの判断の前に、何が埋めているかを示す必要がある。第三は、会話が続くほど毎回の入力が増えて課金が増えることである。OpenAI は、`previous_response_id` を使っても、チェーンの過去の入力はすべて入力トークンとして課金されると述べる ([OpenAI, Conversation state](https://developers.openai.com/api/docs/guides/conversation-state))。「別の話題ならセッションを切り替える」理由のうち、コストの面を裏付ける。第四は、context rot で、「大きいほどよい」という誤解を解く。第五は、圧縮で失われる情報があり、元に戻せないことで、重要な決定は圧縮の前に指示ファイルや仕様のファイルへ書き出す。これらは、目的「モデルの選択と、セッションを続ける・切り替える・圧縮するの判断」に直接つながる。

余計、または絞るべき事項もある。名前の由来、Mythos、ChatGPT のプランにある Sol Pro、OpenAI の Codex 専用モデル（gpt-5.3-codex は2027年4月に停止予定で、後継は gpt-6.2-sol）、Google 以外の Copilot 対応ベンダーの単価は、判断に必要ない。Fable のカタカナ表記（依頼者は「フェーブル」）が日本の実務者の資料で定着しているかは確認できなかったので、英語表記で書き、読みを添えるかは依頼者に確認が要る。直近3か月の動きは、Anthropic が Opus 5.5（9月22日）、Sonnet 5.5（9月28日）、Haiku 5.5（10月7日）、Fable 5.2（11月9日）、OpenAI が GPT-6.1〜6.3（9月29日〜12月11日）、Google が Gemini 4（10月13日〜11月18日）を出した。**モデル名と単価は数週間で入れ替わる**ので、資料には取得日を書き、段階の仕組みと選び方を主にするのがよい。

## 日本の実務者が使う用語

用語は、確認できたものと、確認できなかったものを分ける。確認できたのは、@IT の「コンテキストウィンドウ」「トークン」「コンテキストエンジニアリング」「コンテキストの腐敗（Context Rot）」、技術評論社の「ハーネス」「ハーネスエンジニアリング」「内部ハーネス、外部ハーネス」、「大規模言語モデル」「推論」「ハルシネーション」である。「エージェントハーネス」より「ハーネス」単独の用法が多いと推測される（題名からの推測）。compaction は、@IT の見出しが「自動要約（autocompact）」と書き、GitHub Docs の日本語版（機械翻訳の可能性があり、根拠にしない）は「圧縮」「コンパクション」と訳す。実務者の定訳は確認できなかった。`/compact` は実コマンドなので、「圧縮（`/compact`）」と書くのが無難だが、依頼者の語は「コンパクトコマンド」である。reasoning と inference は、どちらも「推論」と訳されうる。reasoning の日本の訳語を示した国内資料は見つからなかったので、reasoning を「リーズニング」とするか、英語のまま書くかは、依頼者に確認が要る。adaptive thinking と effort も、英語のまま書くのが安全である。

## 確かめられなかった事項

次の事項は、確かめられなかった。公開前に原文で確かめるか、資料に書かない。

- 日本語1文字あたりのトークン数の公式の値、現行モデルでの日本語の倍率。
- 「利用中の会話でモデルの重みが更新されない」と明記した公式の一文。Google の LLM の定義文。
- Copilot が各モデルに割り当てる既定のコンテキストサイズ。Copilot CLI の自動圧縮の閾値を変更する方法。VS Code の自動圧縮の開始割合。
- Copilot CLI を「ハーネス」と名指しした公式の原文。ベンダーが自社のハーネス向けにモデルを調整したと述べた原文。同一モデルでハーネスを替えたときの成績の一次の数値。
- Business と Enterprise での Auto の10%割引の有無。Business と Enterprise の標準枠（1,900 / 3,900クレジット）が現在も同じか。
- 取得の多くは要約を介している。OpenAI の各ページ、GitHub の supported-models、料金のページ、CLI のコマンド一覧は、書く前に原文で再確認する。supported-models のページの総数は、2つの調査で30件と31件で一致しなかった。使える場所の列（Copilot CLI、VS Code など）の確認も一部にとどまる。

## 結論

依頼者の骨子は、LLM → 各社のモデル → コンテキストウィンドウ → ハーネスの順で、目的に必要な章をほぼ網羅している。ただし、章をつなぐ軸は「4段階」ではなく、「毎回、履歴の全体を送り直すから、ウィンドウが埋まり、課金と精度に効く」という仕組みである。この軸で読むと、モデルの選択（段階と effort）、続ける・切り替える・圧縮する、サブエージェントの使い方が、すべて同じ理由で説明できる。ハーネスの章は、その「毎回送り直す」処理を担う層として位置づけると、圧縮やセッションの機能が、モデルではなくハーネス側にあることが伝わる。

構成の判断では、「各社4段階」を Anthropic と OpenAI に限定し、Copilot の3分類（Powerful・Versatile・Lightweight）と Google の3段階を併記するのが、公式の記述に合う。マルチエージェントは「増える」ではなく「隔てる。ただし合計の消費は増える」、同じ話題は「続けるが、圧縮の繰り返しや失敗の積み重ねでは新しく始める」と、公式の条件を付けて書く。ハーネスは「Copilot は名指しで裏付けられ、Copilot CLI は共有ランタイムまでが確認できた」と書き分ける。確かめられなかった事項は、資料に書かない。
