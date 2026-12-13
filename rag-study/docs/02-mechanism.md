# 2. 仕組み

RAG は、事前に文書を分割してインデックスを作成しておき、質問のたびに、質問に近い部分をインデックスから検索してプロンプトに加える[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/rag-pipeline-narrow.png 2x">
  <img src="img/rag-pipeline.png" alt="RAG の2つの処理。事前の処理では、文書（仕様書、データシートなど）を分割してチャンク（数百トークンの断片）にし、埋め込み（数値の並び）に変換してインデックスに登録する。質問ごとの処理では、質問「書き込み完了の確認方法は？」を埋め込みに変換してインデックスを検索し、上位のチャンクだけを質問と一緒にプロンプトに入れる">
</picture>

## 2.1 事前の処理

文書は数百トークン以下のチャンクに分割し[^2]、チャンクごとに埋め込みに変換する[^1]。埋め込みは、文章の意味の近さを計算で比べられる数値の並びで、ベクトルとも呼ぶ[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/chunk-embed-narrow.png 2x">
  <img src="img/chunk-embed.png" alt="事前の処理の例。データシートの 7.2 節を、「7.2 ステータスレジスタ…」「BUSY ビットは、書き込み中は 1…」「WEL ビットは、書き込み許可で 1…」の3つのチャンクに分割し、それぞれを [0.12, -0.48, 0.33, …] のような数値の並びの埋め込みに変換する">
</picture>

## 2.2 質問ごとの処理

質問も埋め込みに変換し、意味の近いチャンクを探して、上位のチャンクだけを LLM に渡す[^1][^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/similarity-narrow.png 2x">
  <img src="img/similarity.png" alt="埋め込みの近さのイメージ。質問「書き込みが終わったかを知る方法は？」の近くに、「書き込みの後は BUSY ビットを確認する」と「BUSY ビットは、書き込み中は 1」のチャンクがあり、「電源電圧の範囲」と「消去コマンドは 0x20」は遠い。近い2つのチャンクを、上位のチャンクとして LLM に渡す">
</picture>

## 2.3 検索の方式

検索には、埋め込みで意味の近さを比べるベクトル検索と、語の一致で探すキーワード検索があり、得意な質問が違う[^2]。

| 方式 | 比べるもの | 得意な質問 |
| --- | --- | --- |
| ベクトル検索 | 意味の近さ | 文書と言い回しが違う質問（「書き込みが終わったかを知る方法は？」） |
| キーワード検索 | 語の一致 | レジスタ名やコマンドなど、固有の語を含む質問（「BUSY ビットの位置は？」） |

2つを組み合わせるハイブリッド検索が、取りこぼしを減らす方法として推奨されている[^3]。

<div class="key-message" markdown>

RAG で LLM に渡るのは、文書の全体ではなく、**検索で選んだ一部のチャンク**だけである。

</div>

[^1]: [How Amazon Bedrock knowledge bases work（Amazon Bedrock User Guide）](https://docs.aws.amazon.com/bedrock/latest/userguide/kb-how-it-works.html)
[^2]: [Contextual retrieval in AI systems（Anthropic、2024年9月）](https://www.anthropic.com/research/contextual-retrieval)。ベクトル検索は意味の関係をとらえるが、完全一致を取りこぼすことがあり、キーワード検索は固有の識別子や技術用語を含む質問に強い、と説明している
[^3]: [RAG and Generative AI（Microsoft Learn、2026年12月更新）](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)
