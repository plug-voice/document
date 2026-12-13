# 1. RAG とは

RAG は、AI が学習していない社内の文書を、質問のたびに検索してコンテキストに加える仕組みである。

## 1.1 LLM が使える情報

LLM が回答に使えるのは、学習した知識と、コンテキストウィンドウにある情報だけである[^1]。社内の文書は、学習した知識に含まれないので、使わせるにはコンテキストウィンドウに入れる必要がある。

<picture>
  <source media="(max-width: 600px)" srcset="img/llm-info-narrow.png 2x">
  <img src="img/llm-info.png" alt="LLM が回答に使える情報。LLM は、学習した知識と、コンテキストウィンドウ（プロンプトなど、回答の生成で参照するテキスト）を使う。仕様書や不具合記録などの社内の文書は、どちらにも含まれない">
</picture>

## 1.2 RAG

RAG は Retrieval-Augmented Generation の略で、検索で見つかった文書の部分をプロンプトに加えて、LLM に回答させる[^2][^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/rag-context-narrow.png 2x">
  <img src="img/rag-context.png" alt="RAG の流れ。社内の文書（データシートなど）を検索し、見つかった部分「BUSY ビットは、書き込み中は 1」（データシート 7.2）を、プロンプト「書き込み完了を確認する方法は？」と一緒にコンテキストウィンドウに入れる。LLM は、それに基づいて「BUSY ビットが 0 になるまで待つ」と回答する">
</picture>

RAG と呼ばれる仕組みは幅広い[^4]。この資料では、事前に文書のインデックスを作成し、質問に関係する部分をインデックスから検索する仕組みを RAG と呼ぶ。

<div class="key-message" markdown>

RAG を使うと、LLM は**学習していない社内の文書**に基づいて回答できる。

</div>

[^1]: [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[^2]: [Contextual retrieval in AI systems（Anthropic、2024年9月）](https://www.anthropic.com/research/contextual-retrieval)
[^3]: Patrick Lewis ほか「[Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://arxiv.org/abs/2005.11401)」（arXiv、2020年）。RAG という名前を付けた論文
[^4]: [RAG and Generative AI（Microsoft Learn、2026年12月更新）](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview)。キーワード検索とベクトル検索を組み合わせる方式と、LLM が検索の計画を立てる方式の2つを、RAG として説明している
