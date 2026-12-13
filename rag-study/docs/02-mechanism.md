# 2. 仕組み

RAG は、事前に文書を分割してインデックスを作成しておき、質問のたびに、質問に近い部分をインデックスから検索してプロンプトに加える[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/rag-pipeline-narrow.png 2x">
  <img src="img/rag-pipeline.png" alt="RAG の2つの処理。事前の処理では、文書（仕様書、データシートなど）を分割してチャンク（数百トークンの断片）にし、埋め込み（数値の並び）に変換してインデックスに登録する。質問ごとの処理では、質問「書き込み完了の確認方法は？」を埋め込みに変換してインデックスを検索し、上位のチャンクだけを質問と一緒にプロンプトに入れる">
</picture>

## 2.1 事前の処理

チャンクは、文書を分割した断片で、数百トークン以下にすることが多い[^2]。埋め込みは、チャンクを変換した数値の並びで、ベクトルとも呼ぶ。埋め込みどうしを比べると、文章の意味の近さを計算できる[^1]。

## 2.2 質問ごとの処理

質問も埋め込みに変換し、チャンクの埋め込みと比べて、意味の近いチャンクを探す[^1]。LLM には、検索の上位のチャンクだけを、質問と一緒に渡す[^1][^2]。

## 2.3 検索の方式

検索には、埋め込みで意味の近さを比べるベクトル検索と、語の一致で探すキーワード検索があり、得意な質問が違う[^2]。

| 方式 | 比べるもの | 得意な質問 |
| --- | --- | --- |
| ベクトル検索 | 意味の近さ | 文書と言い回しが違う質問（「書き込みが終わったかを知る方法は？」） |
| キーワード検索 | 語の一致 | レジスタ名やコマンドなど、固有の語を含む質問（「BUSY ビットの位置は？」） |

2つを組み合わせるハイブリッド検索が、取りこぼしを減らす方法として推奨されている[^3]。

<div class="key-message" markdown>

RAG の回答は、必要なチャンクを**検索で取り出せるかどうか**で決まる。

</div>

[^1]: [How Amazon Bedrock knowledge bases work（Amazon Bedrock User Guide）](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-it-works.html)
[^2]: [Contextual retrieval in AI systems（Anthropic、2024年9月）](https://www.anthropic.com/research/contextual-retrieval)。ベクトル検索は意味の関係をとらえるが、完全一致を取りこぼすことがあり、キーワード検索は固有の識別子や技術用語を含む質問に強い、と説明している
[^3]: [RAG and Generative AI（Microsoft Learn、2026年12月更新）](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)
