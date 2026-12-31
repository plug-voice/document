# 3. コンテキストウィンドウ

長く続けた会話で、答えがずれてきたことはありませんか。原因の1つは、LLM に渡す情報が増えすぎることです。

<div class="key-message" markdown>

会話が続くほど、**毎回送る量が増えます**。料金は上がり、答えの精度は下がりやすくなります。

</div>

## LLM が一度に参照できる範囲

コンテキストウィンドウは、LLM が1回の答えを作るときに参照できる範囲です。学習した知識とは別の、作業用の記憶に当たります。[^an-cw] 大きさには上限があり、トークンの数で表します。

入るのは、あなたの質問だけではありません。

<div class="fig fig-nest" markdown>

- **コンテキストウィンドウ**：次のものが、1つの範囲を分け合う
    - **はじめから入るもの**：Copilot の基本の指示、カスタム指示、ツールの定義
    - **会話で増えるもの**：質問、答え、読んだファイル、コマンドの出力
    - **これから作るもの**：次の答えと、考えた過程

</div>

長いビルドログや大きなソースファイルを読ませると、「会話で増えるもの」が一気に増えます。

## 会話の全体を、毎回送り直している

LLM は、前の会話を覚えていません。そこで Copilot は、質問のたびに、それまでの会話を付けて送ります。

<div class="fig fig-map" markdown>

| あなたが入力するもの | LLM に送られるもの |
| --- | --- |
| 質問1 | 質問1 |
| 質問2 | 質問1、答え1、質問2 |
| 質問3 | 質問1、答え1、質問2、答え2、質問3 |

</div>

短い質問でも、長い会話の最後に入力すれば、それまでの全部が一緒に送られます。

<div class="supplement" markdown>

前回と同じ部分には、割引の単価が使われることがあります（プロンプトキャッシュ）。たとえば Opus 5.5 では、通常の入力の20分の1です。[^gh-price]

ただし、安くなるだけで、ウィンドウの中で占める量は減りません。[^an-cw]

</div>

## 増えると、3つのことが起きる

| 起きること | 理由 |
| --- | --- |
| 料金が上がる | 毎回送る入力のトークンが増える |
| 答えの精度が下がりやすい | 情報が多いほど、必要な情報を正しく見つけにくくなる。context rot（コンテキストの腐敗）と呼ばれる[^an-cw] |
| 上限に近づく | Copilot が古い会話を自動で要約し、細かい内容が失われる（4章） |

**入るからといって、全部入れるのはよくありません**。必要なファイルを選んで渡すほうが、安く、答えもよくなりやすくなります。

## サイズは、どの段階もほぼ同じ

現行のモデルは、Anthropic の4つがどれも100万トークン、OpenAI の4つがどれも105万トークンです。[^sizes] サイズの差は、段階を選ぶ理由になりません。

Copilot では、一部のモデルで、既定のサイズと、100万トークンに広げたサイズを選べます。GitHub は、ふだんは既定のサイズを使い、複雑な作業のときだけ広げるよう勧めています。広げると、消費する AI クレジットも増えるためです。[^gh-models]

## 今の使用量を見る

| 使うもの | 見る方法 | わかること |
| --- | --- | --- |
| VS Code | チャット入力欄にある、コンテキストウィンドウの表示にマウスを重ねる | 使用量、内訳、消費した AI クレジット[^vs-chat] |
| Copilot CLI | `/context` と入力する | 全体のサイズ、使用量、内訳、空き[^gh-context] |

次の章では、増えすぎたウィンドウを整える方法を扱います。

[^an-cw]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（英語）。定義、中身、context rot の説明。
[^gh-price]: GitHub「[How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing)」（英語）。表の Cached input の列が、割引の単価。
[^sizes]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」、OpenAI「[Models](https://developers.openai.com/api/docs/models)」（どちらも英語）。
[^gh-models]: GitHub「[GitHub Copilot でサポートされている AI モデル](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)」（日本語）。
[^vs-chat]: VS Code「[Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)」（英語）。
[^gh-context]: GitHub「[GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)」（日本語）。
