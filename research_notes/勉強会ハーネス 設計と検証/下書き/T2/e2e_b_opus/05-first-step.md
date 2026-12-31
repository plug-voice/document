# 5. まとめと最初の一歩

この章を読むと、ここまでの内容が1つにつながり、明日から何をすればよいかがわかる。

## 5.1 勧めたことの理由は、どれも、履歴が毎回送り直されることにある

LLM は会話を覚えていないので、ハーネスである Copilot が、毎回、履歴の全体を送り直す。この資料で勧めたことは、どれもここから出てくる。

<div class="fig fig-map" markdown data-title="理由と、すること">

| 理由 | すること |
| --- | --- |
| LLM は、送られた文章に書かれていない事情を知らない | 必要な条件を、依頼に書く（1章） |
| 送る量にモデルの単価を掛けた料金がかかる | 作業の難しさに合う段階を選ぶ（2章） |
| 履歴が増えると、質が落ち、料金が上がる | 要らない履歴を減らす（3章） |
| 人が変えられるのは、ハーネスに渡すものである | 依頼、履歴、モデルの順に見直す（4章） |

</div>

## 5.2 最初の一歩：使用量を見て、話題が変わったら切り替える

全部を一度に始めなくてよい。最初にするのは、次の2つだけである。

**1つ目：`/context` で、コンテキストウィンドウの使用量を見る。** 作業中の Copilot CLI で、次のコマンドを実行する。

```text title="Copilot CLI"
/context
```

最初の行に、使っているモデルの名前と、使用中のトークンの数と、その上限が出る。その下に内訳が出る[^github-context]。Copilot では上限を切り替えられるモデルがあるので、[3.1](03-context-window.md#31-llm)に書いた約100万トークンより小さい値が出ることもある。内訳は、最初は次の2つを見れば足りる。

| 表示 | 意味 |
| --- | --- |
| Messages | 会話の履歴。話すほど増える |
| Free Space | 残りの空き |

**2つ目：別の話題へ移るときに、新しいセッションを始める。** 温度センサーの不具合を直し終えて、通信のログの整形に移るなら、次のように打つ。

```text title="Copilot CLI"
/new
```

続けて、新しい話題を頼む。前の会話は LLM に送られないので、必要なことはこの依頼に書く。

```text title="新しいセッションでの、最初の依頼の例"
通信のログの各行から、時刻、送信か受信か、データの3つを取り出して、
CSV に書き出すスクリプトを作って。
```

ここでもう一度 `/context` を実行し、Messages が切り替える前より減ったことを確かめる。減った分だけ、LLM が読む余計な文章と、毎回送る量が減っている。

VS Code でも、同じことができる。チャットの入力欄にある小さな円が使用量を表し、マウスのポインターを重ねると、トークンの数と内訳が出る。新しい会話は、チャットで `/clear` を実行すると始まる[^vscode-sessions]。

## 5.3 慣れてきたら、場面に合わせて使い分ける

2つが習慣になったら、残りも試す。Copilot CLI では、場面に合わせて次のようにする。

| 場面 | すること | 詳しい説明 |
| --- | --- | --- |
| 同じ作業を続けるが、履歴が長い | `/compact` で圧縮する | [3.3](03-context-window.md#33) |
| 前の会話に戻りたい | `/resume` で選ぶ | [3.4](03-context-window.md#34) |
| たくさんのファイルを調べたい | サブエージェントに任せるように頼む | [3.5](03-context-window.md#35) |
| 作業の難しさが変わった | `/model` で段階を選び直す | [2.3](02-models.md#23) |

## 5.4 さらに詳しく知りたいとき

次のページは、どれも各社の公式のページで、英語で書かれている。必要になったときに、知りたいことに合うものを1つ開けばよい。

| 知りたいこと | 開くページ |
| --- | --- |
| 圧縮と、セッションを切り替える時期 | [GitHub：コンテキストの管理](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management) |
| Copilot CLI のコマンド | [GitHub：コマンドの一覧](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-command-reference) |
| Copilot での最新の単価 | [GitHub：モデルと料金](https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing) |
| Claude の選び方 | [Anthropic：モデルの選び方](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) |
| GPT の選び方 | [OpenAI：モデルの選び方](https://developers.openai.com/api/docs/guides/model-selection) |
| ハーネスの仕組み | [VS Code：ハーネスの説明](https://code.visualstudio.com/docs/agents/concepts/agent-harnesses) |

## 5.5 この章のあとにすること

今開いている Copilot CLI で、`/context` を実行する。Copilot CLI を開いていなければ、次に使うときに、作業の区切りで実行する。そして、別の話題に移るときに `/new` を打つ。これが最初の一歩である。

[^github-context]: GitHub「[Managing context for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/context-management)」（コンテキストの管理、英語）
[^vscode-sessions]: Visual Studio Code「[Manage agent sessions in VS Code](https://code.visualstudio.com/docs/agents/run/sessions/manage-sessions)」（セッションの管理、英語）
