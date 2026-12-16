# 1. LLM とは

LLM は入力されたテキストの続きを生成するモデルで、使えるのは、リリース前に学習した知識と、入力として渡された情報だけである。

## 1.1 LLM

LLM は Large Language Model の略で、日本語では大規模言語モデルと呼ぶ。入力されたテキストの続きを予測するモデルである[^1]。続きは「トークン」という単位で1つずつ予測し、そのトークンを入力の末尾に加えて、次のトークンを予測する[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/next-token-narrow.png 2x">
  <img src="img/next-token.png" alt="LLM は、入力「CAN の受信フィルタを」から、次のトークン「追加」を予測する。予測したトークンを入力の末尾に加え、「CAN の受信フィルタを追加」から「してください」を、「CAN の受信フィルタを追加してください」から「。」を予測する">
</picture>

## 1.2 トークン

トークンは、LLM がテキストを扱う単位で、単語や単語の一部に当たる[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/tokens-narrow.png 2x">
  <img src="img/tokens.png" alt="「受信フィルタを追加して」（11文字）は、「受」「信」「フィ」「ル」「タ」「を」「追加」「して」の8トークンに区切られる。「Add a receive filter」（20文字）は、「Add」「a」「receive」「filter」の4トークンに区切られる">
</picture>

LLM の料金（2章）と入力できる量の上限（3章）は、文字数ではなくトークン数で決まる。

## 1.3 パラメータ

LLM の中身は、多数のノードを接続したニューラルネットワークで、接続ごとの数値である「パラメータ」を大量に持つ[^4]。LLM は、入力にパラメータを掛けて足し合わせる計算を、ノードからノードへ繰り返して、次のトークンを予測する[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/parameters-narrow.png 2x">
  <img src="img/parameters.png" alt="LLM は、大量のパラメータを持つニューラルネットワークである。ノードを層ごとに並べ、隣の層のノードと接続している。パラメータは接続ごとの数値で、図の例では 0.8、−1.2、0.3 である。入力「CAN の受信フィルタを」をニューラルネットワークで計算し、次のトークン「追加」を予測する">
</picture>

## 1.4 学習と利用

LLM は、開発元の企業がリリース前に行う学習で、大量のテキストから得た知識をパラメータに蓄える[^6]。リリース後は、ユーザーが利用しても学習は行われず、知識は変わらない[^7]。

<picture>
  <source media="(max-width: 600px)" srcset="img/knowledge-narrow.png 2x">
  <img src="img/knowledge.png" alt="学習は、リリース前に行う。開発元の企業が、学習の時点までの大量のテキストを渡し、LLM が知識（パラメータ）を学習する。利用は、リリース後に行う。ユーザーが、入力（プロンプト、社内の情報など）を渡し、LLM が出力を生成する。利用しても、学習した知識は変わらない">
</picture>

学習後の出来事と、社内の仕様書やソースコードは知識に含まれないので、ユーザーが入力として LLM に渡す[^8]。

## 1.5 会話の履歴

利用しても知識は変わらないので、LLM は前のリクエストの内容も覚えていない。会話を続けるときは、それまでのプロンプトと回答を、新しいプロンプトと一緒に毎回送り直す[^9]。この送り直しは、人ではなく、GitHub Copilot などの AI ツールが行っている（5章）。

<picture>
  <source media="(max-width: 600px)" srcset="img/history-narrow.png 2x">
  <img src="img/history.png" alt="1回目のリクエストではプロンプト1を、2回目ではプロンプト1、回答1、プロンプト2を、3回目ではプロンプト1、回答1、プロンプト2、回答2、プロンプト3を、LLM に送る。リクエストのたびに、それまでのプロンプトと回答をまとめて送り直す">
</picture>

<div class="key-message" markdown>

LLM は、リリース前の学習でパラメータに蓄えた**知識**と、渡された**入力**から、続きをトークン単位で生成する。会話の履歴も、社内の情報も、入力として渡さなければ使えない。

</div>

[^1]: [Glossary（Claude Platform Docs）](https://platform.claude.com/docs/en/about-claude/glossary)の「LLM」と「Pretraining」 ／ [Machine Learning Glossary の「large language model」（Google for Developers）](https://developers.google.com/machine-learning/glossary#large-language-model)
[^2]: [Machine Learning Glossary の「auto-regressive model」（Google for Developers）](https://developers.google.com/machine-learning/glossary#auto-regressive-model)
[^3]: [Glossary（Claude Platform Docs）](https://platform.claude.com/docs/en/about-claude/glossary)の「Tokens」 ／ [Understanding and counting tokens（OpenAI Help Center）](https://help.openai.com/en/articles/4936856-understanding-and-counting-tokens)。図の区切りは、この記事が紹介しているライブラリ tiktoken の `o200k_base` で確認したもの
[^4]: [Glossary（Claude Platform Docs）](https://platform.claude.com/docs/en/about-claude/glossary)の「LLM」 ／ [Machine Learning Glossary の「neural network」（Google for Developers）](https://developers.google.com/machine-learning/glossary#neural-network)、[同「Transformer」](https://developers.google.com/machine-learning/glossary#transformer)。LLM の構造として使われている Transformer は、ニューラルネットワークの構造の1つである。図は、ニューラルネットワークの構造を簡略化したもの
[^5]: [Machine Learning Glossary の「parameter」（Google for Developers）](https://developers.google.com/machine-learning/glossary#parameter)、[同「neuron」](https://developers.google.com/machine-learning/glossary#neuron)。パラメータは、重みとバイアスの総称で、接続ごとの数値は重みと呼ぶ
[^6]: [Glossary（Claude Platform Docs）](https://platform.claude.com/docs/en/about-claude/glossary)の「Pretraining」 ／ [Machine Learning Glossary の「weight」（Google for Developers）](https://developers.google.com/machine-learning/glossary#weight)
[^7]: [Model IDs and versioning（Claude Platform Docs）](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)。Anthropic は、リリースしたモデルの重み（パラメータ）を更新せず、更新したモデルは新しいモデル ID でリリースする、としている ／ [Machine Learning Glossary の「inference」（Google for Developers）](https://developers.google.com/machine-learning/glossary#inference)
[^8]: モデルごとの学習の時点は、[Models overview（Claude Platform Docs）](https://platform.claude.com/docs/en/models/overview)の「Training data cutoff」と、[Models（OpenAI API）](https://developers.openai.com/api/docs/models)の「Knowledge cutoff」に書かれている
[^9]: [Using the Messages API（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/working-with-messages) ／ [Conversation state（OpenAI API）](https://developers.openai.com/api/docs/guides/conversation-state)
