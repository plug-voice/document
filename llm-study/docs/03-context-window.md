# 3. コンテキストウィンドウ

LLM が1回の応答で参照できる情報の量には上限があり、会話が続くほど、その上限に近づいていく。

## 3.1 コンテキストウィンドウ

LLM が応答のときに使える情報を、コンテキストと呼ぶ[^1]。コンテキストウィンドウは、LLM が1回の応答で参照できるコンテキストの範囲で、入力と出力を合わせたトークン数に、モデルごとの上限がある[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-window-narrow.png 2x">
  <img src="img/context-window.png" alt="LLM は、コンテキストウィンドウにある入力（指示、会話の履歴、ファイルの内容など）と出力（回答）を参照する。コンテキストウィンドウには、トークン数の上限がある。読み込んでいないファイルや、別の会話の履歴は、コンテキストウィンドウにないので、参照できない">
</picture>

<div class="supplement" markdown>

2章で挙げた8つのモデルの上限は、約100万トークンである[^3]。GitHub Copilot では、対応しているモデルで、既定のサイズと100万トークンのどちらかを選べる[^4]。

</div>

## 3.2 中身

コンテキストウィンドウに入るのは、人が入力したプロンプトだけではない[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-contents-narrow.png 2x">
  <img src="img/context-contents.png" alt="コンテキストウィンドウの中身。システムプロンプト（GitHub Copilot に組み込まれている指示）、カスタム指示（AGENTS.md など、利用者が用意した指示）、ツールの定義（ファイルの読み書きなど、LLM が使える操作の説明）は、プロンプトを入力する前から入っている。メッセージ（プロンプト、回答、ツールの実行結果）は、会話が続くと増える。残りは、空き（まだ使っていない領域）とバッファ（回答の生成のために確保されている領域）である">
</picture>

使用量は、Copilot CLI では `/context` で、VS Code ではチャットの入力欄にあるコンテキストウィンドウの表示で確認できる[^6]。

## 3.3 会話の長さ

LLM は前のリクエストを覚えていないので（1.4）、GitHub Copilot は、リクエストのたびに、それまでのメッセージをすべて入力として送る。会話が続くほど、1回のリクエストで送る入力は増え、上限に近づく。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-growth-narrow.png 2x">
  <img src="img/context-growth.png" alt="1回のリクエストで送る入力。指示とツールの定義の量は毎回同じで、メッセージは1回目、2回目、3回目と増えていく。会話を続けると、入力は上限に近づく">
</picture>

読み込んだファイルの内容やコマンドの実行結果は、特に大きくなりやすい[^5]。

## 3.4 料金と精度

入力が増えると、料金が増える。送り直した履歴も、リクエストのたびに入力のトークンとして課金されるからである[^7]。

精度も下がる。コンテキストウィンドウのトークン数が増えるほど、回答は不正確になり、渡した情報の見落としも増える[^8]。

<div class="key-message" markdown>

コンテキストウィンドウには**上限**があり、指示、ツールの定義、メッセージで埋まる。会話が長くなるほど、**料金**は増え、**精度**は下がる。

</div>

[^1]: [Understand context in AI agents（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/concepts/context)
[^2]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management) ／ [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[^3]: [Models overview（Claude Platform Docs）](https://platform.claude.com/docs/en/models/overview) ／ [Models（OpenAI API）](https://developers.openai.com/api/docs/models)。2026年12月時点で、Claude の4つのモデルは100万トークン、GPT の4つのモデルは105万トークン
[^4]: [GitHub Copilotでサポートされている AI モデル（GitHub Docs）](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)。100万トークンを選べるのは、VS Code と Copilot CLI。選ぶと、消費する AI クレジットが増える
[^5]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management)
[^6]: [GitHub Copilotのコンテキストの管理（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management) ／ [Manage agent sessions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)
[^7]: [Conversation state（OpenAI API）](https://developers.openai.com/api/docs/guides/conversation-state) ／ [GitHub Copilot のモデルと価格設定（GitHub Docs）](https://docs.github.com/ja/copilot/reference/copilot-billing/models-and-pricing)。モデルが再利用する入力（キャッシュされた入力）には、通常の入力より低い単価が適用される
[^8]: [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)。Anthropic は、この現象を「context rot」と呼んでいる
