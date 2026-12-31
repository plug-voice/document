# 3 コンテキストウィンドウ

<div class="key-message" markdown>

LLM が**一度に読める範囲**には、上限があります。上限の前でも、**詰め込むほど精度は下がりやすく**なります。

</div>

## 一度に読める範囲のこと

**コンテキスト**は、LLM に渡す情報の全体です。**コンテキストウィンドウ**は、LLM が1回の呼び出しで扱えるコンテキストの範囲です。大きさはトークンで数えます。

Anthropic は、これを LLM の「作業記憶」と説明しています。[^anthropic-context] 作業机の広さのようなものです。LLM は、机に載せた資料と、学習した知識で答えます。

## 自分が書いた依頼文のほかにも、多くのものが入る

<div class="fig fig-nest" markdown data-title="コンテキストウィンドウに入るもの">

- **コンテキストウィンドウ**：LLM が1回の呼び出しで扱う範囲
    - **最初から入っているもの**：Copilot の基本の指示、自分たちの指示ファイル、使えるツールの説明
    - **会話で増えるもの**：これまでの質問と回答
    - **作業で増えるもの**：読んだファイル、コマンドの実行結果、ログ
    - **LLM が書くもの**：今回の回答と、回答の前に考えた内容

</div>

とくに増えやすいのは、**読んだファイルと、コマンドの実行結果**です。長いビルドログを丸ごと渡すと、それだけで大きな場所を取ります。

## 大きさは、4段階のどれでも約100万トークン

2章の8つのモデルは、どれも約100万トークンです。[^size] 上の段階のモデルに替えても、読める範囲は広がりません。

Copilot では、一部のモデルで、大きさを2つから選べます。[^supported]

| 大きさ | 使うとき |
| --- | --- |
| 通常 | ふだんの作業。GitHub は、こちらを基本にするよう勧めている |
| 拡張（100万トークン） | 複雑な作業だけ。VS Code と Copilot CLI で使える |

拡張を選ぶと、読む量が増えやすく、AI クレジットも多く使います。

## 埋まってくると、3つのことが起きる

| 起きること | 理由 |
| --- | --- |
| 料金が増える | 履歴を毎回全部、送り直すから。1往復で5,000トークン増えるなら、20往復した後は、毎回10万トークンを読ませることになる |
| 精度が下がりやすくなる | 量が増えるほど、必要な情報を正しく拾いにくくなるから。Anthropic は、これを context rot（コンテキストの腐敗）と呼んでいる[^anthropic-context] |
| 古い会話が要約される | 上限に近づくと、Copilot が自動で履歴を要約に置き換えるから。細かい情報は失われる（4章）[^vscode-context] |

つまり、上限に収まっていても、**関係のない情報は少ないほうがよい**のです。

<div class="supplement" markdown>

同じ内容を続けて読ませると、2回目からは割引された単価になります（プロンプトキャッシュ）。安くなるのは料金だけです。コンテキストウィンドウを占める量は変わりません。[^anthropic-context]

</div>

## 今の使用量を見る

| 使う場所 | 見る方法 |
| --- | --- |
| VS Code | チャット入力欄にある、コンテキストウィンドウの表示にマウスを重ねる[^vscode-chat] |
| Copilot CLI | `/context` と入力する[^cli-context] |

どちらも、使っているトークンの数と、何がどれだけ場所を取っているかの内訳が出ます。

## この章のまとめ

- コンテキストウィンドウは、LLM が一度に読める範囲。段階による差はない
- 依頼文のほかに、履歴、ファイル、実行結果、回答も入る
- 埋まるほど、料金が増え、精度が下がりやすくなる

次の章では、コンテキストを減らしたり、空にしたりする方法を見ます。

[^anthropic-context]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（英語、2026-12-16 確認）。「コンテキストの腐敗」という訳は、@IT「[コンテキストの腐敗（Context Rot）とは？](https://atmarkit.itmedia.co.jp/ait/articles/2512/04/news016.html)」（日本語、2025-12-04 公開）によります。
[^size]: Anthropic は100万、OpenAI は105万トークンです。Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」、OpenAI「[Models](https://developers.openai.com/api/docs/models)」（いずれも英語、2026-12-16 確認）。古いモデルには、20万トークンのものもあります。
[^supported]: GitHub Docs「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（英語、2026-12-16 確認）。
[^vscode-context]: VS Code Docs「[Understand context in AI agents](https://code.visualstudio.com/docs/copilot/concepts/context)」（英語、2026-12-15 更新）。
[^vscode-chat]: VS Code Docs「[Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)」（英語、2026-12-15 更新）。
[^cli-context]: GitHub Docs「[GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)」（日本語、2026-12-16 確認）。
