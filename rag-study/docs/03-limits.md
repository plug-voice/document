# 3. 限界

RAG では、検索で取り出したチャンクに書かれていないことは、文書に基づいて回答できない。

## 3.1 取りこぼし

必要なチャンクが検索の上位に入らなければ、LLM はその内容を使えない[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/miss-narrow.png 2x">
  <img src="img/miss.png" alt="検索の結果を近い順に並べた例。1位から3位の「書き込みの後は BUSY ビットを確認する」「書き込みコマンドは 0x02」「ページは 256 バイト単位で書き込む」までを LLM に渡す。必要なチャンク「BUSY ビットは、書き込み中は 1」は4位で、LLM に渡らない">
</picture>

## 3.2 文脈の欠落

文書を分割すると、チャンクだけでは、どの製品のどの部分の話かがわからなくなり、検索で見つかりにくく、見つかっても正しく使われにくい[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/context-loss-narrow.png 2x">
  <img src="img/context-loss.png" alt="文脈の欠落の例。文書の「7.2 ステータスレジスタ」「ビット 0 は BUSY ビットである。」の後で分割すると、チャンクは「このビットは、書き込み中は 1 になる。書き込みが終わると 0 になる。」だけになり、どのレジスタのどのビットかが書かれていない">
</picture>

## 3.3 表と図

表や図は、テキストにして分割すると構造が崩れ、誤った回答の原因になる[^2][^3]。データシートのレジスタの一覧や、試験仕様書の表がこれにあたる。

<picture>
  <source media="(max-width: 600px)" srcset="img/table-split-narrow.png 2x">
  <img src="img/table-split.png" alt="表の分割の例。レジスタの一覧（列はビット、名前、説明）を、ビット 0 の行の後で分割すると、2つ目のチャンクは「1 | WEL | 書き込み許可で 1」「2 | BP0 | 保護する範囲」だけになり、見出しの行がないので列の意味がわからない">
</picture>

<div class="key-message" markdown>

3つの弱点は、どれも文書を**分割し、一部だけを渡す**ことから生じる。

</div>

[^1]: [Contextual retrieval in AI systems（Anthropic、2024年9月）](https://www.anthropic.com/research/contextual-retrieval)
[^2]: [設計書・図面の意味を損なわずAIで活用可能なナレッジへ変換する「RAG管理ソフトウェア」を販売開始（日立ソリューションズ・テクノロジー、2026年10月30日）](https://www.atpress.ne.jp/news/645310)。従来の一般的な RAG について、「図面・複雑な表の欠損や文脈の断絶による誤回答(ハルシネーション)が実務適用の大きな壁となっていました」と述べている
[^3]: Chinmay Gondhalekar ほか「[SQuARE: Structured Query & Adaptive Retrieval Engine For Tabular Formats](https://arxiv.org/abs/2512.04292)」（arXiv、2025年12月）。複数行の見出しやセルの結合がある Excel の表は、分割すると構造が崩れる、としている
