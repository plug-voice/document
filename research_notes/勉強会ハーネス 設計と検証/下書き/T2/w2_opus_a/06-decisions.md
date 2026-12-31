# 6 場面ごとの判断

<div class="key-message" markdown>

モデルは**作業の難しさ**で、セッションは**履歴が役に立つか**で決めます。

</div>

## セッションをどうするか

上から順に見て、最初に当てはまったものを選びます。理由は[4章](04-context-management.md)にあります。

<div class="fig fig-map" markdown>

| いまの状況 | すること |
| --- | --- |
| 別の作業に移る | **切り替える**（`/clear`） |
| 同じ点を2回直しても直らない。または、方向がまちがっていた | わかったことをまとめて、**切り替える** |
| 何度も圧縮して、前の決定が抜けてきた | 決定をファイルに書いて、**切り替える** |
| 同じ作業がまだ続き、コンテキストが埋まってきた | 作業の区切りで、**圧縮する**（`/compact`） |
| どれにも当てはまらない | そのまま**続ける** |

</div>

## 場面ごとの例

モデルは、出発点の例です。足りなければ、effort、段階の順に上げます。

<div class="wrap-first" markdown>

| 場面 | モデル | セッション |
| --- | --- | --- |
| たくさんのログを、決まった形に直す | Luna、Haiku | ほかの作業とは分ける |
| 原因の見当がついている不具合を直す | Terra、Sonnet | 新しく始め、テストが通るまで続ける |
| ドライバーを新しい基板に移植する | Sol、Opus | 続ける。決定はファイルに書き、区切りで圧縮する |
| 大量のファイルから、関係する処理を探す | Terra、Sonnet | 調査をサブエージェントに任せ、結果だけを受け取る |
| 作ったコードをレビューしてもらう | Sol、Opus | 新しく始める。作ったときの考えに引きずられない |
| 何度頼んでも、原因のわからない不具合が残る | Astra、Fable | わかった事実だけをまとめて、新しく始める |

</div>

## 最初の一歩

今日の作業で、次の3つを試してください。

1. **いまの埋まり具合を見る。** Copilot CLI なら `/context`、VS Code ならチャットの入力欄の表示です
2. **いま使っているモデルの段階を、[2章の表](02-models.md)で確かめる。** 作業に対して、上すぎたり、下すぎたりしないかを見ます
3. **次に別の作業へ移るとき、`/clear` を使う。** 費用を減らし、精度も保ちやすくなります

## 最新の情報を確かめるところ

| 知りたいこと | ページ |
| --- | --- |
| Copilot で使えるモデル | [サポートされている AI モデル（日本語）](https://docs.github.com/ja/copilot/reference/ai-models/supported-models) |
| モデルごとの単価 | [How model pricing works](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing) |
| 圧縮とセッションの切り替え | [GitHub Copilot のコンテキストの管理（日本語）](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management) |
| Copilot CLI のコマンド | [CLI command reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) |
