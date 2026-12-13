# 1. RAG とは

RAG は、AI が学習していない社内の文書を、質問のたびに検索してコンテキストに加える仕組みである。

## 1.1 LLM が使える情報

LLM が回答に使えるのは、学習した知識と、コンテキストウィンドウにある情報だけである[^1]。SPI フラッシュメモリのドライバの仕様書や過去の不具合記録は、学習した知識に含まれないので、コンテキストウィンドウに入れる必要がある。

<picture>
  <source media="(max-width: 600px)" srcset="img/llm-info-narrow.png 2x">
  <img src="img/llm-info.png" alt="LLM が回答に使える情報。LLM は、学習した知識と、コンテキストウィンドウ（プロンプトなど、回答の生成で参照するテキスト）を使う。仕様書や不具合記録などの社内の文書は、どちらにも含まれない">
</picture>

## 1.2 RAG

RAG を使うと、質問に関係する文書の断片が、プロンプトと一緒にコンテキストウィンドウに入る[^2]。名前は Retrieval-Augmented Generation の略である[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/rag-context-narrow.png 2x">
  <img src="img/rag-context.png" alt="質問「書き込み完了を確認する方法は？」に対するコンテキストウィンドウの比較。RAG なしでは、コンテキストウィンドウにはプロンプトだけが入り、LLM は学習した知識から一般的な方法を答える。RAG ありでは、プロンプトに加えて、検索した断片（データシート 7.2 の「BUSY ビットは、書き込み中は 1」と、仕様書 4.3 の「書き込みの後は BUSY ビットを確認する」）が入り、LLM はデータシートと仕様書に基づいて答える">
</picture>

RAG と呼ばれる仕組みは幅広い[^4]。この資料では、事前に文書のインデックスを作成し、質問に関係する部分をインデックスから検索する仕組みを RAG と呼ぶ。

<div class="key-message" markdown>

RAG では、コンテキストウィンドウに入る文書の内容は、質問ごとの**検索の結果**で決まる。

</div>

[^1]: [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[^2]: [Contextual retrieval in AI systems（Anthropic、2024年9月）](https://www.anthropic.com/research/contextual-retrieval)
[^3]: Patrick Lewis ほか「[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)」（arXiv、2020年）。RAG という名前を付けた論文
[^4]: [RAG and Generative AI（Microsoft Learn、2026年12月更新）](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)。キーワード検索とベクトル検索を組み合わせる方式と、LLM が検索の計画を立てる方式の2つを、RAG として説明している
