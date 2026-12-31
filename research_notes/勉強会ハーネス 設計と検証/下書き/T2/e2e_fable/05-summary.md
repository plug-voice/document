# 5. まとめと最初の一歩

この章では、ここまでの内容を短く振り返る。読み終えると、明日から何をすればよいかがわかる。

## 5.1 結果と費用は、モデルの段階とコンテキストで決まる

LLM は、渡された文章の続きを予測する部品である。LLM に記憶はない。これまでのやり取りのうち、答えるときに使えるのは、コンテキストウィンドウに入っている分だけである。Claude Code や Copilot のようなツールを使うとき、人が操作しているのは、その LLM を呼び出すハーネスである。

このことから、[概要](index.md)で挙げた3つの困りごとの理由と、人ができることがわかる。

<div class="fig fig-map" markdown>

| 困りごと | 理由 | できること |
| --- | --- | --- |
| どのモデルを選べばよいかわからない | 性能と単価の違う段階に分かれている | 上から2番目の段階から始め、作業に合わせて変える |
| 料金がどう決まるかわからない | トークンの量と単価の掛け算で決まる | 段階を選び、渡す文章を短く保つ |
| 前の指示を忘れ、答えが悪くなる | コンテキストが、前の作業の文章で埋まっている | 作業が変わるときに、セッションを切り替える |

</div>

## 5.2 最初の一歩は、確かめることと、切り替えること {#first-step}

次にいつものツールを開いたら、この順に進める。

<div class="fig fig-flow" markdown>

1. **モデルを見る**：今どの段階のモデルを使っているかを確かめる
2. **使用量を見る**：作業が1つ終わったら、コンテキストの使用量を確かめる
3. **切り替える**：次が別の作業なら、新しいセッションで始める

</div>

操作は、ツールごとに次のとおりである。`/` で始まるものは、依頼と同じ入力欄に入力する。

| ツール | モデル | コンテキストの使用量 | 新しいセッション |
| --- | --- | --- | --- |
| Claude Code | `/status` | `/context` | `/clear` |
| GitHub Copilot（VS Code） | チャットの入力欄のモデル名 | チャットの入力欄にある、使用量の表示 | `/clear` |
| GitHub Copilot CLI | `/model` | `/context` | `/clear` |
| Codex（ターミナル） | [公式の説明](https://learn.chatgpt.com/docs/developer-commands?surface=cli)を見る | `/status` | `/new` |

使用量を見るときは、**割合の大きさより、何が使用量を増やしたか**に注目する。大きなログを出したあとや、作業を2つ続けたあとに見ると、増え方がつかめる。

切り替える前に、これまでに決めたことのうち、次の作業でも使うものを、ファイルに書いておく。新しいセッションには、前の会話は引き継がれないからである。

## 5.3 もっと知りたくなったら、公式の文書を読む

モデルと単価は、すぐに新しくなる。使う前に、公式のページで今の値を確かめる。

| 知りたいこと | 読むもの |
| --- | --- |
| Anthropic のモデルと単価 | [Models overview](https://platform.claude.com/docs/en/models/overview)（英語） |
| OpenAI のモデルと単価 | [Models](https://developers.openai.com/api/docs/models)（英語）、[Pricing](https://developers.openai.com/api/docs/pricing)（英語） |
| コンテキストが埋まっていく様子 | [Explore the context window](https://code.claude.com/docs/en/context-window)（英語。図で見られる） |
| GitHub Copilot のコンテキストの管理 | [GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/prompting-and-context/context-management)（日本語） |
| ハーネスの仕組み | [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)（英語） |

## 5.4 この章のあとにすること

まず、5.2 の1番だけを、今すぐ行う。使っているツールを開き、モデルの名前を見て、[2章](02-models.md)の表で段階を探す。

次に、今日の作業が1つ終わったところで、コンテキストの使用量を見て、新しいセッションに切り替える。この2つができれば、最初の一歩は終わりである。
