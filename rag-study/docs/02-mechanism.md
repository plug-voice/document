# 2. 仕組み

社内のチャットボットなど、RAG を使うアプリケーションは、プロンプトを受け取るたびに文書を検索し、見つかった部分をプロンプトに加えてから LLM に渡す[^1]。

## 2.1 インデックス

検索に備えて、事前に文書を数百トークン以下のチャンクに分割し、チャンクごとに埋め込みに変換して、インデックスに登録しておく[^2][^3]。埋め込みは、文章の意味を表す数値の並びで、文章どうしの意味の近さを計算で比べられる[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/chunk-embed-narrow.png 2x">
  <img src="img/chunk-embed.png" alt="インデックスの作成の例。データシートの 7.2 節を、「7.2 ステータスレジスタ…」「BUSY ビットは、書き込み中は 1…」「WEL ビットは、書き込み許可で 1…」の3つのチャンクに分割する。インデックスには、チャンクと、チャンクを変換した [0.12, -0.48, 0.33, …] のような埋め込みを、組にして登録する">
</picture>

## 2.2 回答までの流れ

アプリケーションは、プロンプトの埋め込みと近いチャンクをインデックスから探し、上位のチャンクだけをプロンプトに加えて LLM に渡す[^2][^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/rag-flow-narrow.png 2x">
  <img src="img/rag-flow.png" alt="プロンプトから回答までの流れ。① 人がアプリケーションにプロンプト「書き込み完了を確認する方法は？」を入力する。② アプリケーションがプロンプトを埋め込みに変換する。③ 事前に作成したインデックスで、埋め込みが近いチャンクを検索する。④ インデックスが、「BUSY ビットは、書き込み中は 1」などの上位のチャンクを返す。⑤ アプリケーションが、チャンクを加えたプロンプトを LLM に渡す。⑥ LLM が回答を返す。⑦ アプリケーションが、人に回答「BUSY ビットが 0 になるまで待つ」を返す">
</picture>

## 2.3 LLM に渡るプロンプト

⑤で LLM に渡るプロンプトは、指示と検索の結果に、人のプロンプトを組み合わせたものである[^4]。

```text title="LLM に渡るプロンプトの例" hl_lines="3 4 5"
次の検索の結果に基づいて、質問に回答する。

検索の結果：
[1] データシート 7.2：BUSY ビットは、書き込み中は 1 になり、書き込みが終わると 0 になる。
[2] データシート 7.2：ステータスレジスタのビット 0 は BUSY ビットである。

質問：書き込み完了を確認する方法は？
```

## 2.4 検索の方式

③の検索には、埋め込みで意味の近さを比べるベクトル検索と、語の一致で探すキーワード検索があり、得意な質問が違う[^3]。

| 方式 | 比べるもの | 得意な質問 |
| --- | --- | --- |
| ベクトル検索 | 意味の近さ | 文書と言い回しが違う質問（「書き込みが終わったかを知る方法は？」） |
| キーワード検索 | 語の一致 | レジスタ名やコマンドなど、固有の語を含む質問（「BUSY ビットの位置は？」） |

2つを組み合わせるハイブリッド検索が、取りこぼしを減らす方法として推奨されている[^1]。

<div class="key-message" markdown>

RAG で LLM に渡るのは、文書の全体ではなく、**検索で選んだ一部のチャンク**だけである。

</div>

[^1]: [RAG and Generative AI（Microsoft Learn、2026年12月更新）](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)。アプリケーションが検索にクエリを送り、検索の結果を LLM に渡す構成を、Classic RAG と呼んでいる
[^2]: [How Amazon Bedrock knowledge bases work（Amazon Bedrock User Guide）](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-it-works.html)
[^3]: [Contextual retrieval in AI systems（Anthropic、2024年9月）](https://www.anthropic.com/research/contextual-retrieval)。ベクトル検索は意味の関係をとらえるが、完全一致を取りこぼすことがあり、キーワード検索は固有の識別子や技術用語を含む質問に強い、と説明している
[^4]: [Configure and customize queries and response generation（Amazon Bedrock User Guide）](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-test-config.html)。Amazon Bedrock は、指示と検索の結果を、ユーザーの質問と組み合わせて、モデルに渡すプロンプトを作成する、と説明している
