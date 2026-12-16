# LLM の基本（1章「そもそも LLM とは」向け）

調査日: 2026-12-16。引用は、今日取得したページの原文（英語は原語のまま）。公式ドキュメントは版管理された最新ページを正とした。二次情報は「二次」と明記した。

## 1. 各ベンダーは LLM をどう定義し、「次のトークンを予測する」という原文はあるか

### Takeaway
Anthropic の用語集は LLM を「パラメータが多く、大量のテキストで学習した言語モデル」と定義し、事前学習を「次の単語を予測する」と説明している。OpenAI も、幻覚に関する研究記事で事前学習を「次の単語の予測」と述べている。Google の Gemini API ドキュメントには LLM の定義文は確認できなかった（トークンの説明のみ）。

### Cited Findings
- LLM の定義: "Large language models (LLMs) are AI language models with many parameters that are capable of performing a variety of surprisingly useful tasks. These models are trained on vast amounts of text data and can generate human-like text, answer questions, summarize information, and more." — [Anthropic, Glossary（公表日不明、確認日 2026-12-16）](https://platform.claude.com/docs/en/about-claude/glossary)
- 事前学習の定義: "Pretraining is the initial process of training language models on a large unlabeled corpus of text. In Claude's case, autoregressive language models (such as Claude's underlying model) are pretrained to predict the next word, given the previous context of text in the document." / "These pretrained models are not inherently good at answering questions or following instructions" / "Fine-tuning and RLHF are used to refine these pretrained models" — [Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
- 「Claude は素のモデルではない」: "Claude is not a bare language model; it has already been fine-tuned to be a helpful assistant." — [Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
- OpenAI: "Language models first learn through pretraining, a process of predicting the next word in huge amounts of text." 公表日は "September 5, 2025"（約15か月前。研究記事で、事前学習の定義は動向ではないので古くてもよい） — [OpenAI, Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)
- Anthropic のモデル一覧ページは Claude を "a family of state-of-the-art large language models developed by Anthropic" と書く — [Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview)

### Inferences
- 「LLM は次のトークンを予測するモデル」は、Anthropic の glossary と OpenAI の研究記事の両方で裏付けられる。ただし両者とも「単語（word）」と書き、「トークン」とは書いていない。トークンと単語の関係は次節の glossary の記述で補う。
- 利用時のモデルは、事前学習のあとに RLHF などで調整されている（"not a bare language model"）。「次の単語の予測だけをするモデル」と言い切ると、公式の記述より強い。

### Gaps
- Google の公式ドキュメントでの LLM の定義文は確認できなかった（Gemini API のトークンのページのみ取得）。
- OpenAI の公式ドキュメントのうち、LLM の定義を述べた用語集のページは確認できなかった。

## 2. トークンとは何か。日本語は1文字あたり何トークンか。料金とコンテキストウィンドウがトークンで数えられること

### Takeaway
トークンは単語・サブワード・文字・バイトに対応する、モデルが処理する単位。料金もコンテキストウィンドウもトークンで数える。日本語について、公式の「1文字あたり○トークン」という記述は確認できなかった。国内の計測（2026年5月、@IT）では、日本語は英語より入力トークンが約1.5倍かかった。

### Cited Findings
- Anthropic: "Tokens are the smallest individual units of a language model, and can correspond to words, subwords, characters, or even bytes (in the case of Unicode)." "For Claude, the number of characters a token represents depends on the model and the language." — [Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
- Anthropic: "Claude 4.7 and later models and Claude Mythos Preview use a newer tokenizer that produces approximately 30 percent more tokens for the same text than earlier models, on which a token represents approximately 3.5 English characters. To get exact counts, use token counting with the model you plan to use." — [Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
- Anthropic: "1M tokens is roughly 555k words or 2.5M Unicode characters on the current tokenizer (introduced with Claude Opus 4.7)" — [Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview)（Unicode 文字で約 2.5 文字/トークン相当。日本語に限定した記述ではない）
- OpenAI（英語の目安）: "Tokens are the units that OpenAI models use to process text." / "1 token is approximately 4 characters." / "100 tokens are approximately 75 words." / "other languages can have different relationships between characters, words, and tokens." — [OpenAI Help, What are tokens and how to count them](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
- Google: "Gemini and other generative AI models process input and output at a granularity called a token." / "For Gemini models, a token is equivalent to about 4 characters." / "the cost of a call to the Gemini API is determined in part by the number of input and output tokens." / "Each Gemini model has a maximum number of tokens it can handle." — [Google AI Studio Docs, Tokens（ai.google.dev から転送）](https://aistudio.google.com/docs/tokens)
- 料金: Anthropic のモデル表は "$4 / input MTok, $20 / output MTok"（Claude Opus 5.5）のように、100万トークン単位で価格を示す。"MTok: Million tokens." — [Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview)
- コンテキストウィンドウ: OpenAI は "the maximum number of tokens that can be used in a single request"、入力・出力・推論トークンの合計と述べる — [OpenAI, Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- 日本語（国内の計測、二次情報に近い独自調査）: @IT（Deep Insider AI Practice）、2026年5月13日。同じ内容の文章を8言語で用意し入力トークン数を比較。英語を 1.00 倍とすると、5モデルの平均で日本語は約 1.48 倍。モデル別は GPT-5.5 が 1.73 倍、Claude Opus 4.7 が 1.39 倍。入力トークンのみの計測。 — [@IT, 日本語でAIを使うと「約1.5倍」高く付く?](https://atmarkit.itmedia.co.jp/ait/articles/2605/13/news011.html)（公表から約7か月。モデルは Claude Opus 4.7 など旧世代で、現行の Opus 5.5 などで同じ倍率かは確かめていない）
- 日本語の解説サイトの目安は不一致: japan-ai.co.jp は「ひらがな1〜2トークン、漢字2〜3トークン」とする一方、同じページの表に別の数値があるとの検索結果の指摘がある（原文は未確認）。マネーフォワードは「固定換算はできず、モデルやトークナイザーによって変わる」と述べる（検索結果の要約のみ。原文は未取得）。

### Inferences
- 資料に「日本語は1文字あたり約○トークン」と書く根拠は見つからなかった。書くなら「モデルごとに違うので、トークンカウントの API などで数える」とし、国内の計測値は補足にとどめるのが安全。
- 英語の目安（4文字/トークン）を日本語に当てはめるのは、OpenAI 自身が否定している。

### Gaps
- 日本語1文字あたりのトークン数を、モデルのベンダーが公式に示した記述は確認できなかった。
- 現行モデル（Claude Opus 5.5、GPT-6.x）での日本語の倍率は確かめられなかった。

## 3. 学習と推論の違い。会話中に学習し直されないこと。知識のカットオフ

### Takeaway
公式ドキュメントでは、コンテキストウィンドウは「学習に使った大量のデータとは別の、作業記憶」と説明されている。モデルごとに知識のカットオフが公表されている。「会話中にモデルが学習し直されない」ことを明言した公式の一文は、今回は確認できなかった。

### Cited Findings
- Anthropic: "The "context window" refers to all the text a language model can reference when generating a response, including the response itself. This is different from the large corpus of data the language model was trained on, and instead represents a "working memory" for the model." — [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 知識のカットオフ（Anthropic、現行モデル）: Claude Fable 5.2、Opus 5.5、Sonnet 5.5、Haiku 5.5 はいずれも "Reliable knowledge cutoff: Jun 2026"、"Training data cutoff: Jun 2026"。定義: "Reliable knowledge cutoff: The date through which the model's knowledge is most extensive and reliable. Training data cutoff (under Additional details) is the broader range of data used." — [Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview)
- 知識のカットオフ（OpenAI、現行モデル）: GPT-6.3 Astra と GPT-6 Luna は "May 18, 2026"、GPT-6.2 Sol と GPT-6.1 Terra は "Jun 1, 2026"（表の列名は Knowledge cutoff） — [OpenAI, Models](https://developers.openai.com/api/docs/models)
- RAG の説明（情報を学習データの外から渡す）: "This allows the model to access and use information beyond its training data" "relevant information first must be retrieved ... and then passed to the model along with the original query" — [Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
- 国内の二次情報: 推論を「学習済みモデルに入力を与えて応答を生成する実行フェーズ」と説明する解説がある（検索結果の要約。原文未取得、二次） — [ISSOH, LLM推論とは](https://www.issoh.co.jp/tech/details/15363/)
- Simon Willison（二次、英語、2024年5月）は LLM を「ステートレスな関数呼び出し」として捉える。原文は未取得（検索要約のみ） — [Simon Willison's Weblog](https://simonwillison.net/2024/May/29/training-not-chatting/)

### Inferences
- 「会話するだけではモデルのパラメータは変わらない」は、会話履歴を毎回送り直す API の仕様（次節）と、コンテキストウィンドウが学習データと別物という定義から導ける。ただし、各社が「利用者の会話をモデルの学習に使うことがある」というデータ利用の方針は別の話で、今回は調べていない。資料に「学習し直されない」と書くなら、API の仕様の範囲での記述にとどめるのが安全。

### Gaps
- 「利用中の会話でモデルの重みが更新されない」ことを明記した、Anthropic・OpenAI・Google の公式の一文は確認できなかった。
- Google の知識のカットオフは調べていない。

## 4. モデルは会話を覚えていない（API はステートレス）

### Takeaway
Anthropic と OpenAI の両方の公式ドキュメントが、API はステートレスで、会話履歴は毎回送り直すと明記している。

### Cited Findings
- Anthropic: "By default, the Messages API is stateless, so you send the full conversation history with each request. To continue a conversation, add the response's `content` to `messages` as an `assistant` message." — [Anthropic, Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
- Anthropic: 履歴を毎回送る例として messages に user / assistant / user を並べる。ベータの "message threads" では "each later request sends only the new messages" だが、"A thread is best-effort and short-lived, so your application still keeps the whole conversation." — [Anthropic, Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)（反証・例外として重要）
- Anthropic: "Each turn consists of: Input phase: Contains all previous conversation history plus the current user message / Output phase: Generates a text response that becomes part of the input for the next turn" "previous turns are preserved completely" — [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- OpenAI: "each text generation request is independent and stateless"、継続するには追加のメッセージを入力に渡す、Responses API では "include the model's previous response output as input"（取得ツールによる要約。短い引用のみ） — [OpenAI, Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- チャット画面では、アプリがコンテキストを管理する: "Chat interfaces such as claude.ai can also manage the context window on a rolling "first in, first out" basis." — [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)

### Inferences
- 「会話履歴が残る」のは、モデルが覚えているのではなく、アプリケーション（ハーネス）が履歴を毎回入力に含めるから。これが「同じ話題なら続ける、別の話題ならセッションを分ける」の根拠になる。

### Gaps
- OpenAI の引用は取得ツールの要約。原文の逐語確認は、公開前に再取得が必要。

## 5. 回答の前に考える機能（reasoning / thinking）の各社の呼び名（2026年12月時点）

### Takeaway
Anthropic は "adaptive thinking" と "effort"（extended thinking は旧機能）、OpenAI は "reasoning" と "reasoning effort"。どちらも、考える過程のトークンは出力トークンとして課金され、コンテキストウィンドウも消費する。

### Cited Findings
- Anthropic の現行の呼び名: "Adaptive thinking lets the model decide how much to think, steered by effort. Extended thinking is the manual thinking.type "enabled" + budget_tokens mode on earlier models; it is deprecated on Claude Opus 4.6 and Claude Sonnet 4.6 and not accepted on later models." — [Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview)
- Anthropic: "Extended thinking is a legacy feature." "Claude 4.7 and later models do not support it and reject requests that use it, returning a 400 error." — [Anthropic, Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)
- Anthropic: "A model that answers in a single pass has to get everything right on the first try: no scratch work, no checking, no changing approach halfway through." — [Anthropic, Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)
- Anthropic: "Thinking has a cost: the tokens Claude spends reasoning are billed as output tokens, even when the thinking text isn't returned to you, and they count toward `max_tokens` alongside the response text." — [Anthropic, Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)
- Anthropic: 表示される thinking は要約。"what you see is never the raw chain of thought: the text in a thinking block is a summary of Claude's reasoning." — [Anthropic, Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)
- Anthropic: Claude 5 以降では thinking は既定でオン。"On Claude 5 and later models and Claude Mythos Preview, thinking is already on and needs no configuration." 現行4モデルの既定の effort は Fable 5.2 が high、Opus 5.5 が medium、Sonnet 5.5 が high、Haiku 5.5 が medium — [Anthropic, Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)、[Models overview](https://platform.claude.com/docs/en/models/overview)
- Anthropic: "With adaptive thinking, Claude determines whether and how much to think on each request. At lower effort settings, it might skip thinking entirely on easy inputs." — [Anthropic, Extended thinking](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)
- OpenAI: reasoning models "use internal reasoning tokens before producing a response"。"introduce reasoning tokens in addition to input and output tokens"。`reasoning.effort` の値は "none, minimal, low, medium, high, xhigh, max" のうちモデルごと — [OpenAI, Reasoning](https://developers.openai.com/api/docs/guides/reasoning)（取得ツールによる要約と引用）
- OpenAI: reasoning tokens "still occupy space in the model's context window and are billed as" output tokens — [OpenAI, Reasoning](https://developers.openai.com/api/docs/guides/reasoning)
- OpenAI の現行4モデルの effort: GPT-6.3 Astra と GPT-6.2 Sol は low〜max、GPT-6.1 Terra と GPT-6 Luna は none〜max — [OpenAI, Models](https://developers.openai.com/api/docs/models)
- 国内の二次情報: クラスメソッドの記事が、LLM は確率の高い次のトークンを出力しており、ハルシネーションもそこから説明できるという立場（検索結果の要約。記事自体の取得は 404 で原文未確認、二次） — [DevelopersIO](https://dev.classmethod.jp/articles/llm-extended-thinking-token-prediction-prompt-engineering-deep-dive/)

### Inferences
- 呼び名は、Anthropic: thinking（adaptive thinking）と effort、OpenAI: reasoning と reasoning effort。資料では「推論（reasoning）」という語が「推論（inference、学習の対義語）」と衝突する。国内の資料の用法の調査（次節以降）では、inference は「推論」と書かれていた。資料では reasoning を「リーズニング」または「思考」と書き分けるか、英語のまま書くかを、依頼者に確認する必要がある。
- Google の thinking の呼び名は調べていない。

### Gaps
- Google Gemini の thinking の呼び名と説明は未調査。
- reasoning / thinking の日本語の呼び名を、日本の実務者の資料で確かめきれていない（クラスメソッドの記事が「extended thinking」の語を使っていることは、タイトルの URL から分かる程度）。

## 6. 同じ入力でも出力が変わること（確率的な生成）と、ハルシネーション

### Takeaway
Anthropic は、temperature を 0 にしても結果は完全には決定的でないと明記している。ハルシネーションは Anthropic、OpenAI のどちらも「完全には防げない」と述べる。

### Cited Findings
- Anthropic: "Temperature is a parameter that controls the randomness of a model's predictions during text generation." "Users might encounter non-determinism in APIs. Even with temperature set to 0, the results will not be fully deterministic, and identical inputs might produce different outputs across API calls." — [Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
- Anthropic: Claude 4.7 以降では `temperature`、`top_p`、`top_k` は非対応。"Setting them to a non-default value returns a 400 error" "use prompting to guide the model's behavior instead." — [Anthropic, Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)（旧来の「temperature で調整する」という説明は現行モデルに当てはまらない）
- OpenAI: "the content generated from a model is non-deterministic" — [OpenAI, Text generation](https://developers.openai.com/api/docs/guides/text)（取得ツールの要約）
- Anthropic: "Even the most advanced language models, such as Claude, can sometimes generate text that is factually incorrect or inconsistent with the given context. This phenomenon, known as "hallucination," ..." — [Anthropic, Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- Anthropic: "although these techniques significantly reduce hallucinations, they don't eliminate them entirely. Always validate critical information, especially for high-stakes decisions." 対策は、「分からない」と言う許可、引用による根拠づけ、出典の検証、提供した文書だけを使う指示 — [Anthropic, Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- OpenAI: "Hallucinations are plausible but false statements generated by language models." "standard training and evaluation procedures reward guessing over acknowledging uncertainty." 2025年9月5日、約15か月前。記事は、GPT-5 で減ったが依然として起きると述べる（検索要約） — [OpenAI, Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)
- 国内の二次情報: Zenn（株式会社 HIBARI の中野氏、2025年10月25日）「LLMとは、「次に来る単語(トークン)をひたすら予測し続ける」ための、超巨大で高性能な統計モデルなのです。」「LLMが事実に基づかない情報をもっともらしく語ってしまう現象」 — [Zenn, how-llms-generate-text](https://zenn.dev/hibari_inc/articles/how-llms-generate-text)（約14か月前の個人・企業ブログ）

### Inferences
- 「同じ入力でも出力が変わる」は、Anthropic の glossary の原文で裏付けられる。ただし、現行の Claude では temperature を指定できないため、資料では原因の説明に temperature を使わず、結果（変わりうる）だけを書くのが現状に合う。

### Gaps
- OpenAI の現行モデル（GPT-6.x）で temperature が使えるかは確かめていない。

## 7. 日本の実務者による用語

### Takeaway
日本語の資料では、LLM を「大規模言語モデル」、tokens を「トークン」、inference を「推論」、training を「学習」または「トレーニング」、parameters を「パラメータ」（Red Hat のページは「パラメーター」）、hallucination を「ハルシネーション」と書く例が確認できた。

### Cited Findings
- 日本法人の解説（Red Hat 日本語版。機械翻訳の可能性があり、用語の根拠としては弱い）: "大規模言語モデル (LLM) とは人工知能の一種であり、機械学習技法を用いて人間の言語を理解し生成します。" 更新 2026年7月16日。「パラメーター」「トークン化 (テキストをモデルが理解できる単位に分割)」「事前トレーニング」「ファインチューニング」 — [Red Hat, 大規模言語モデルとは](https://www.redhat.com/ja/topics/ai/what-are-large-language-models)
- 日本企業のブログ（Zenn、HIBARI）: 「トークン(Token)」「次の単語を「確率」で計算」「ハルシネーション」 — [Zenn](https://zenn.dev/hibari_inc/articles/how-llms-generate-text)
- @IT: トークンの説明文は「AIが文章を入力するときの単位」 — [@IT](https://atmarkit.itmedia.co.jp/ait/articles/2605/13/news011.html)
- 書籍: 技術評論社『大規模言語モデル入門』（山田育矢ほか、B5判336ページ、ISBN 9784297136338）、『大規模言語モデル入門Ⅱ 〜生成型LLMの実装と評価』が存在する。目次の詳細と各用語の説明は確認していない — [技術評論社](https://gihyo.jp/book/2024/978-4-297-14393-0)
- Google の機械学習集中講座の日本語版は、トークンを「単語、サブワード、または1文字」と説明するが、Google 公式の翻訳ページなので用語の根拠にしない（検索要約のみ）。

### Inferences
- 「推論」が inference（学習済みモデルを動かすこと）と reasoning（回答前に考えること）の両方で使われ得る。国内の資料でどう書き分けているかは未確認。

### Gaps
- 技術評論社・オライリー・ジャパンの書籍、IPA の資料で、LLM の用語を原文で確認する作業は未完了（書誌情報のみ）。
- 「推論」の書き分け（reasoning の訳語）を示した国内資料は見つからなかった。

## 8. 依頼者の主張への裏付けと反証

### Takeaway
「LLM は渡されたコンテキストの範囲で動く」は、API の仕様（履歴を毎回送る）とコンテキストウィンドウの定義で裏付けられるが、「範囲」だけとは言えない（パラメータに入った学習済みの知識も使う）。「人は LLM を直接操作していない」は、Messages API で直接呼び出せるので、一般化はできない。

### Cited Findings
- 裏付け（コンテキスト）: "Everything in the request counts toward the context window: the system prompt, every message in `messages` (including tool results, images, and documents), and your tool definitions. The output Claude generates for the turn, including its extended thinking, counts too." — [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 反証（コンテキストだけではない）: コンテキストウィンドウは "different from the large corpus of data the language model was trained on" — [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)。モデルは学習で得た知識（知識のカットオフまで）を、渡されていなくても使う。
- 裏付け（量に上限）: 現行の Claude は 1M トークン、OpenAI の GPT-6.x は 1.05M トークン、最大出力は 128K — [Anthropic, Models overview](https://platform.claude.com/docs/en/models/overview)、[OpenAI, Models](https://developers.openai.com/api/docs/models)
- 裏付け（長いほど良いわけではない）: "more context isn't automatically better. As token count grows, accuracy and recall degrade, a phenomenon known as context rot." — [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 裏付け（圧縮）: "server-side compaction ... automatically summarizes earlier parts of the conversation on the server, so the conversation can continue past the context window limit."（ベータ。Claude 4.6 以降） — [Anthropic, Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- 裏付け（ハーネス）: Anthropic は2つの方法を並べる。Messages API は "Direct model prompting access"、"Best for: Custom agent loops and fine-grained control"。Claude Managed Agents は "Pre-built, configurable agent harness that runs in managed infrastructure" — [Anthropic, Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
- 反証（直接操作）: Messages API や OpenAI の API は、開発者がモデルにプロンプトを直接送る。ただしその場合も、履歴の保持やツールの実行は呼び出すアプリケーションの責務（上の「ステートレス」の記述）。つまり「人が LLM を直接操作しない」のではなく「人が使うツールの多くはハーネスを介する」が正確。
- 反証（コンテキスト以外の経路）: ツール呼び出しや RAG により、モデルは実行時に情報を取得できる。"although the model itself does not necessarily retrieve the data (but can with tool use and a retrieval function)" — [Anthropic, Glossary](https://platform.claude.com/docs/en/about-claude/glossary)。ただし取得した結果は、結局コンテキストに入る（裏付けにもなる）。

### Inferences
- 「LLM は、渡された情報（コンテキスト）と、学習で得た知識の2つで動く。会話の履歴や社内の文書は、コンテキストでしか渡せない」と書けば、公式の記述の範囲に収まる。
- 「ハーネス」という語は、Anthropic の公式ドキュメントが "agent harness" として使っている。GitHub Copilot をハーネスと呼ぶ記述は、別の調査員の担当範囲。

### Gaps
- OpenAI、Google の公式ドキュメントで "harness" という語を使った記述は、この調査では確認していない。

## 補足: 確認が必要な点（公開前）
- 取得ツールの要約に頼った引用（OpenAI の reasoning、conversation-state、text の各ページ）は、公開前に原文で再確認する。
- @IT の記事は2026年5月13日（約7か月前）で、旧世代のモデルの計測。資料に使うなら、現行モデルでも成り立つかを確かめる。
- モデル名・価格・知識のカットオフは変更が多いので、公開時に Anthropic の Models overview と OpenAI の Models ページを再取得する。
