# 4. コンテキストの管理

コンテキストウィンドウの中身は、あなたが整えられます。方法は、続ける、切り替える、圧縮する、サブエージェントに任せる、の4つです。

<div class="key-message" markdown>

同じ作業は**続ける**。別の作業は**切り替える**。同じ作業が長くなったら**圧縮する**。

</div>

## 続けるか、切り替えるか

セッションを続けると、それまでの履歴を使えます。切り替えると、履歴のない状態から始まります。履歴が次の作業に役立つかどうかで決めます。

<div class="wrap-first" markdown>

| 状況 | 判断 | 理由 |
| --- | --- | --- |
| 同じ作業の続き、同じ問題の試行錯誤 | 続ける | 決めたことや、読んだファイルをそのまま使える |
| 別の作業に移る | 切り&#8288;替える | 前の履歴は役に立たず、毎回の料金だけが増える |
| 同じ作業だが、方向を間違えた | 切り&#8288;替える | 間違った前提が、履歴に残っている |
| 同じ作業だが、何度も圧縮した | 切り&#8288;替える | 大事な内容が、要約で失われている |
| 同じところを2回直しても、直らない[^cc-best] | 切り&#8288;替える | 失敗した試みを、LLM が毎回読み直す |

</div>

上の4つは GitHub の案内[^gh-context]、最後の1つは Anthropic の開発ツール Claude Code の案内をもとにしています。

**同じ作業でも、履歴が邪魔になったら切り替えます**。2回直してもだめなら、3回目を頼むより、わかったことを入れた新しい質問で始めるほうが、うまくいきます。

### 切り替える操作

- VS Code：`/clear` と入力します。今のチャットは保管され、新しいチャットが始まります。[^vs-chat]
- Copilot CLI：`/clear` か `/new` と入力します。前のセッションに戻るには、`/resume` を使います。[^cli]

### 必要なことは、ファイルで引き継ぐ

切り替えると、履歴は引き継がれません。続きに必要なことは、切り替える前にファイルへ書き出します。仕様をファイルに書いてから新しいセッションで始める方法は、Claude Code の公式ドキュメントも勧めています。[^cc-best]

```text title="切り替える前に頼む"
UART の DMA 対応について、決めたこと、試して失敗したこと、
残りの作業を docs/uart-dma.md に書き出してください。
```

```text title="新しいセッションで頼む"
docs/uart-dma.md を読んで、残りの作業を続けてください。
```

## 圧縮する

圧縮は、それまでの会話を要約に置き換えて、空きを作る操作です。VS Code でも Copilot CLI でも、`/compact` と入力します。

<div class="fig fig-compare plain" markdown data-title="Copilot CLI で圧縮したとき">

| 残るもの | 失われることがあるもの |
| --- | --- |
| 会話の要約 | 1つ1つのメッセージの正確な文 |
| あなたが出した、もとの指示 | コマンドの出力の全文 |
| 計画と To-Do の状態 | 早いうちに決めた、小さなこと |

</div>

**圧縮は、元に戻せません**。[^gh-context] 大事な決定は、圧縮する前にファイルへ書き出してください。残したい内容は、次のように指定できます。

```text title="残す内容を指定して圧縮する"
/compact DMA の設定で決めたことと、その理由を残して
```

圧縮は自動でも行われます。

- Copilot CLI：ウィンドウの約80%を使うと始まります。[^gh-context]
- VS Code：ウィンドウがいっぱいになると行われます。[^vs-chat]

自動の圧縮は、作業の途中でも始まります。設計が終わったときや、不具合が1つ直ったときなど、**区切りのよいところで、自分で圧縮する**のがお勧めです。

## サブエージェントに任せる

サブエージェントは、作業の一部を引き受ける、別のエージェントです。自分専用のコンテキストウィンドウを持ちます。[^gh-context] 複数のエージェントで作業を分けるやり方を、マルチエージェントと呼びます。

<div class="fig fig-flow" markdown data-title="ビルドログの調査を任せたとき">

1. **メインが頼む**：「このログから、警告の原因を調べて」
2. **サブエージェントが調べる**：長いログは、自分のウィンドウで読む
3. **結果だけが戻る**：メインには、短いまとめだけが増える

</div>

メインのウィンドウを汚さないので、使える範囲が増えたように見えます。ただし、**トークンの合計は、減るとは限りません**。サブエージェントも、自分で LLM に要求を送るからです。[^vs-sub] むしろ増えることが多いと考えてください。

| 向いている作業 | 向いていない作業 |
| --- | --- |
| 長いログや、多くのファイルの調査 | 小さな修正や、簡単な調べもの |
| 互いに関係のない作業を、並べて進める | 前の結果を待って、次に進む作業 |
| 作った人とは別の目でのレビュー | 同じファイルを、同時に編集する作業 |

サブエージェントには、メインの会話がそのまま伝わるわけではありません。頼むときは、対象のファイルや前提も書いてください。Copilot CLI では、`/fleet` で作業を分けて並列に進められます。[^cli]

[^gh-context]: GitHub「[GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)」（日本語）。圧縮の仕組みと、続ける場面、新しく始める場面。
[^cc-best]: Anthropic「[Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)」（英語）。Claude Code 向けの案内だが、考え方は Copilot でも使える。
[^vs-chat]: VS Code「[Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)」（英語）。
[^cli]: GitHub「[Copilot CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference)」（英語）。
[^vs-sub]: VS Code「[Use subagents in Visual Studio Code](https://code.visualstudio.com/docs/copilot/agents/subagents)」（英語）。OpenAI の「[Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)」（英語）は、1つのエージェントで行うより多く消費すると説明している。
