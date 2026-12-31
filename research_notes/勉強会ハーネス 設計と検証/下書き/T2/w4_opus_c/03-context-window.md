# 3 コンテキストウィンドウ

この章を読むと、LLM に一度に渡せる量に上限があることと、渡す量が増えると費用と正確さに何が起きるかがわかる。

## 3.1 コンテキストウィンドウは、LLM が一度に見られる範囲である

LLM が1回の依頼で見られる情報の範囲を、**コンテキストウィンドウ**という。Anthropic は、これを LLM の「作業記憶」と説明している[^window]。1.2 の2つの材料でいえば、「渡された情報」が入る場所である。

この範囲に入っていないものは、LLM には見えない。リポジトリにあるファイルでも、Copilot が読み込んで送らない限り、LLM は中身を知らずに答える。

範囲の中に入っている情報を、**コンテキスト**と呼ぶ。

## 3.2 依頼文のほかにも、多くのものが入っている

コンテキストの中で、自分が書いた依頼文が占める割合は小さい。Copilot が用意するものと、作業中に増えるものが、一緒に入っているからである。

<div class="fig fig-nest" markdown data-title="コンテキストウィンドウの中身">

- **コンテキストウィンドウ**：この全体に上限がある
    - **依頼する前から入っているもの**：Copilot への基本の指示、使えるツールの説明、チームで決めたカスタム指示
    - **作業中に増えるもの**：依頼文、LLM の答えと考えた過程、読み込んだソースコード、ビルドや試験の出力

</div>

特に増えやすいのは、読み込んだファイルと、コマンドの出力である。たとえば、全体をビルドして数千行の警告が出ると、その出力もコンテキストに入る。直したい警告が1つだけでも、残りの数千行が場所を取る。

## 3.3 上限は約100万トークンで、段階を上げても増えない

2章の8つのモデルは、どれもコンテキストウィンドウが約100万トークンである[^size]。上の段階にしても、一度に渡せる量は増えない。**「入りきらないから、上のモデルにする」という選び方は、役に立たない。**

Copilot では、対応するモデルで、通常のサイズと、100万トークンに広げたサイズを選べる。GitHub は、普段は通常のサイズを使い、複雑な作業のときだけ広げるよう勧めている[^copilot-size]。広げて多く送れば、その分の費用がかかるからである。

上限に近づくと、Copilot は古い会話を自動で要約し、空きを作る。会話が突然止まることは少ないが、要約で消える情報がある。この点は、4章で説明する。

## 3.4 会話が続くほど、1回に送る量が増える

1.3 で見たとおり、Copilot は、それまでの会話を毎回送り直す。そのため、同じ長さの依頼でも、会話の後ろのほうほど、送る量が多い。

たとえば、1回のやりとりでコンテキストが2万トークンずつ増えるとする。

<div class="bars" markdown>

| やりとり | LLM に送る量 |
| --- | --- |
| 1回目 | <meter min="0" max="20" value="2"></meter> 2万 |
| 2回目 | <meter min="0" max="20" value="4"></meter> 4万 |
| 5回目 | <meter min="0" max="20" value="10"></meter> 10万 |
| 10回目 | <meter min="0" max="20" value="20"></meter> 20万 |

</div>

10回目の依頼が「変数名を直して」の一言でも、LLM には20万トークンが届き、その分の費用がかかる。前と同じ内容を送った分は割引になる（キャッシュ）が、無料にはならず、場所を取ることも変わらない。

## 3.5 関係のない情報が多いと、正確さが下がる

入るのだから全部入れておけばよい、とは言えない。Anthropic は、トークンが増えるほど、LLM が情報を正しく取り出す力が下がると説明している。この現象を **context rot**（コンテキストの腐敗）という[^window]。

たとえば、午前に I2C の温度センサーを調べ、そのまま同じ会話で、午後に UART の不具合を調べるとする。LLM には、I2C のソースコードとログも毎回届く。見るべき UART の情報が、関係のない情報に埋もれるのである。

どれくらい下がるかは、作業の内容と、関係のない情報の量によって違う。大事なのは、空きがあるかどうかではなく、今の作業に必要なものだけが入っているかどうかである。

## 3.6 この章を読んだらすること

1. 今のセッションの使用量を見る。Copilot CLI では `/context` と入力する。VS Code では、チャットの入力欄にある使用量の表示に、マウスを重ねる[^view]。
2. いちばん場所を取っているものを確かめる。会話やファイルが多ければ、4章の方法で減らせる。
3. ビルドのログを渡すときは、全体ではなく、エラーの前後だけを渡す。

[^window]: Anthropic「[Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)」（英語）。中身、上限、context rot の説明がまとまっている。
[^size]: Anthropic「[Models overview](https://platform.claude.com/docs/en/models/overview)」、OpenAI「[Models](https://developers.openai.com/api/docs/models)」（どちらも英語、2026年12月16日確認）。
[^copilot-size]: GitHub Docs「[Supported AI models](https://docs.github.com/en/copilot/reference/ai-models/supported-models)」（英語。[日本語版](https://docs.github.com/ja/copilot/reference/ai-models/supported-models)もある）。通常のサイズが何トークンかは、VS Code のモデルの管理画面で確かめられる。
[^view]: GitHub Docs「[GitHub Copilot のコンテキストの管理](https://docs.github.com/ja/copilot/concepts/agents/copilot-cli/context-management)」（日本語）、VS Code Docs「[Chat sessions](https://code.visualstudio.com/docs/copilot/chat/chat-sessions)」（英語）。
