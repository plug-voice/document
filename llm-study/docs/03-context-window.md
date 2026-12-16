# 3. コンテキストウィンドウ

コンテキストウィンドウには上限があり、会話が続くほど埋まっていく。

## 3.1 コンテキストウィンドウ

コンテキストウィンドウは、LLM が1回の応答で参照できる情報の範囲である[^1]。入力と出力を合わせたトークン数に、モデルごとの上限がある。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-window-narrow.png 2x">
  <img src="img/context-window.png" alt="LLM は、コンテキストウィンドウにある入力（指示、会話の履歴、ファイルの内容など）と出力（回答）を参照する。コンテキストウィンドウには、トークン数の上限がある。読み込んでいないファイルや、別のセッションの会話は、コンテキストウィンドウにないので、参照できない">
</picture>

<div class="supplement" markdown>

2章で挙げた8つのモデルの上限は、約100万トークンである[^2]。GitHub Copilot では、対応しているモデルで、既定のサイズと100万トークンのどちらかを選べる[^3]。

</div>

## 3.2 中身

コンテキストウィンドウに入るのは、人が入力したプロンプトだけではない[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-contents-narrow.png 2x">
  <img src="img/context-contents.png" alt="コンテキストウィンドウの中身。システムプロンプト、カスタム指示、ツールの定義は、プロンプトを入力する前から入っている。メッセージ（プロンプト、回答、ツールの実行結果）は、会話が続くと増える。残りは、空きとバッファである">
</picture>

使用量は、Copilot CLI では `/context` で、VS Code ではチャットの入力欄にあるコンテキストウィンドウの表示で確認できる[^5]。

## 3.3 会話の長さ

LLM は前のリクエストを覚えていないので（1.4）、GitHub Copilot は、リクエストのたびに、それまでのメッセージをすべて入力として送る。会話が続くほど、1回のリクエストで送る入力は増え、上限に近づく。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-growth-narrow.png 2x">
  <img src="img/context-growth.png" alt="1回のリクエストで送る入力。指示とツールの定義の量は毎回同じで、メッセージは1回目、2回目、3回目と増えていく。会話を続けると、入力は上限に近づく">
</picture>

読み込んだファイルの内容やコマンドの実行結果は、特に大きくなりやすい[^4]。

## 3.4 料金と精度

入力が増えると、料金が増える。送り直した履歴も、リクエストのたびに入力のトークンとして課金されるからである[^6]。

精度も下がる。コンテキストウィンドウのトークン数が増えるほど、回答は不正確になり、渡した情報の見落としも増える[^7]。

<div class="key-message" markdown>

上限に達していなくても、会話が長くなるほど、**料金**は増え、**精度**は下がる。

</div>

[^1]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management) ／ [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[^2]: [Models overview（Claude Platform Docs）](https://platform.claude.com/docs/en/models/overview) ／ [Models（OpenAI API）](https://developers.openai.com/api/docs/models)。2026年12月時点で、Claude の4つのモデルは100万トークン、GPT の4つのモデルは105万トークン
[^3]: [GitHub Copilotでサポートされている AI モデル（GitHub Docs）](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)。100万トークンを選べるのは、VS Code と Copilot CLI。選ぶと、消費する AI クレジットが増える
[^4]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management)
[^5]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management) ／ [Manage agent sessions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)
[^6]: [Conversation state（OpenAI API）](https://developers.openai.com/api/docs/guides/conversation-state) ／ [GitHub Copilot のモデルと価格設定（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-billing/models-and-pricing)。モデルが再利用する入力（キャッシュされた入力）には、通常の入力より低い単価が適用される
[^7]: [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)。Anthropic は、この現象を「context rot」と呼んでいる
