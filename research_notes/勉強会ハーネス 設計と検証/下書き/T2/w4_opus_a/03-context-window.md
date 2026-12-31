# 3 コンテキストウィンドウ

この章を読むと、LLM が1回に読める範囲と、会話が長くなると困る理由がわかる。4章で行う判断の土台になる。

<div class="key-message" markdown>

会話が長くなるほど、費用が**増え**、精度は**下がる**。

</div>

## 3.1 コンテキストウィンドウは、LLM が1回に読める範囲である

LLM が回答を作るときに読める文章の範囲を、**コンテキストウィンドウ**という。Anthropic は、これを LLM の「作業記憶」と説明している。[^window]

1章で見たとおり、LLM は会話を覚えていない。コンテキストウィンドウに入っているものだけを見て回答する。入っていないものは、LLM にとって存在しないのと同じである。

たとえば、「前に決めたとおり、バッファは256バイトで」と頼んでも、その決定が別のセッションの話なら、コンテキストウィンドウには入っていない。

## 3.2 人が入力した文章のほかにも、多くのものが入る

コンテキストウィンドウに入るのは、人が書いた依頼文だけではない。次のすべてが、同じ1つの範囲を分け合う。

<div class="fig fig-nest" markdown data-title="コンテキストウィンドウの中身">

- **コンテキストウィンドウ**
    - **Copilot が最初に入れるもの**：LLM への基本の指示、使えるツールの説明、カスタム指示（チームのルールを書いたファイル）
    - **会話の履歴**：これまでの依頼と回答
    - **作業で読んだもの**：ソースコード、ビルドのログ、テストの結果
    - **LLM が作るもの**：今回の回答と、回答の前に考えた内容

</div>

大きくなりやすいのは「作業で読んだもの」である。「ビルドエラーを直して」という短い依頼でも、Copilot がソースファイルを何本も読み、ビルドのログを受け取れば、その全部が入る。

## 3.3 大きさには上限がある

コンテキストウィンドウの大きさは、モデルごとに上限が決まっている。2章で挙げた Anthropic と OpenAI の8つのモデルは、どれも約100万トークンである。[^window][^openai-models] つまり、上の段階を選んでも、読める範囲は広がらない。

Copilot では、対応するモデルで、通常の大きさと、100万トークンの拡張を選べる。GitHub は、ふだんは通常の大きさを使い、複雑な作業のときだけ拡張を使うよう勧めている。[^supported] 多く入れるほど、費用が増えるからである。

会話が上限に近づくと、Copilot は古い会話を自動で要約し、場所を空ける。これを**圧縮**という。会話は続けられるが、細かい内容は失われる。人が知らないうちに失われるのを防ぐ方法は、[4章](04-context-management.md)で説明する。

## 3.4 会話が長いほど、費用が増える

Copilot は、毎回、会話の全体を送り直す。そのため、同じ長さの質問をしても、会話の後のほうほど、送る量が増える。

1回のやり取りで、履歴が5,000トークンずつ増える場合を考える。

<div class="bars" markdown>

| やり取り | LLM に送る量 |
| --- | --- |
| 1回目 | <meter min="0" max="50000" value="5000"></meter> 5,000 |
| 5回目 | <meter min="0" max="50000" value="25000"></meter> 25,000 |
| 10回目 | <meter min="0" max="50000" value="50000"></meter> 50,000 |

</div>

10回分を合計すると、27万5,000トークンになる。5回目で話題が変わり、そこで新しいセッションに切り替えていれば、合計は15万トークンで済む。

実際には、前回と同じ部分の単価は割引される（プロンプトキャッシュ）。そのため差は小さくなるが、送る量が増えること自体は変わらない。

## 3.5 会話が長いほど、精度が下がる

「100万トークンも入るなら、全部入れておけばよい」とは言えない。Anthropic は、入れる量が増えるほど、LLM が中身を正確に使えなくなると説明している。これを **context rot**（コンテキストの腐敗）という。[^window]

たとえば、午前中に SPI の設定を試行錯誤し、同じセッションのまま、午後に UART の不具合を調べるとする。午後の LLM は、使わなくなった SPI の設定や、失敗した案も毎回読む。関係のない情報が多いほど、必要な情報を見落としたり、取り違えたりしやすくなる。

大事なのは、たくさん入れることではなく、いまの作業に要るものだけを入れることである。

## 3.6 この章を読んだらすること

いま開いているセッションの使用量を見る。どれくらい使っているか、何が多いかを一度見ておくと、4章の判断がしやすくなる。

- **VS Code**：チャットの入力欄にある、コンテキストの使用量の表示にマウスを重ねる[^vscode-sessions]
- **Copilot CLI**：`/context` と入力する[^cli-context]

関係のない作業の履歴が入っていたら、4章の「切り替える」を試す機会である。

[^window]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（英語。定義、中身、大きさ、context rot の説明。2026年12月16日確認）
[^openai-models]: OpenAI「[Models](https://developers.openai.com/api/docs/models)」（英語。各モデルの大きさ。2026年12月16日確認）
[^supported]: GitHub Docs「[Supported AI models in GitHub Copilot](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（英語。[日本語版](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)もある。2026年12月16日確認）
[^vscode-sessions]: VS Code Docs「[Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)」（英語。使用量の表示、圧縮、セッションの操作。2026年12月16日確認）
[^cli-context]: GitHub Docs「[GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)」（日本語。`/context` と `/compact` の説明。2026年12月16日確認）
