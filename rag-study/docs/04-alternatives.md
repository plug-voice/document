# 4. ほかの手段

RAG のほかの手段では、コンテキストに入れる情報を、検索の仕組みではなく、人か AI エージェントが選ぶ。

| 手段 | 選ぶタイミング | 選ぶ主体 | コンテキストに入るもの |
| --- | --- | --- | --- |
| RAG | 質問ごと | 検索の仕組み | 検索の上位のチャンク |
| 全文を渡す | 事前 | 人 | 文書の全体 |
| AI エージェントの検索 | 作業中 | AI エージェント | AI エージェントが探して読んだファイル |
| カスタム指示とスキル | 事前 | 人 | 人が書いておいた決まりや手順 |

## 4.1 全文を渡す

文書がコンテキストウィンドウに収まるなら、分割せずに全体を渡せば、RAG は要らない[^1]。現在のモデルのコンテキストウィンドウは最大 100 万トークンで[^2]、数百ページの文書が入る[^1]。ただし、トークンが増えるほど、LLM は情報を正確に扱えなくなる[^2]。

## 4.2 AI エージェントの検索

コーディングエージェントは、インデックスを使わず、作業中に grep などのツールでファイルを探して読む[^3][^4]。見つけた箇所の前後を読めるので文脈の欠落は起きにくいが、文書にある語がわからないと見つけられない[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/agent-search-narrow.png 2x">
  <img src="img/agent-search.png" alt="AI エージェントの検索の例。探す語がわかる場合は、grep で「BUSY」を探すと spi_flash.md の 120 行目が見つかり、前後の行も読むので文脈がわかる。探す語がわからない場合は、grep で「書き込み完了」を探しても見つからない。仕様書には「BUSY ビット」と書いてある">
</picture>

## 4.3 カスタム指示とスキル

常に守る決まりや、決まった作業の手順は、検索させずに、カスタム指示やスキルに書いておく。カスタム指示は、すべての依頼に自動で加えられる[^5]。スキルは、名前と説明だけを先に読み込み、作業に関係するときに本文を読み込む[^6]。RAG で検索させると、3.1 の取りこぼしで、決まりが守られないことがある。

## 4.4 MCP

MCP は、LLM を使うアプリケーションと、外部のデータやツールをつなぐ規格である[^7]。検索の方式ではなく、外部のシステムが持つ検索を、AI エージェントが作業中に呼び出す経路になる。Espressif の文書検索の MCP サーバーが、その例である[^8]。

<picture>
  <source media="(max-width: 600px)" srcset="img/mcp-search-narrow.png 2x">
  <img src="img/mcp-search.png" alt="MCP による文書検索の例。手元の PC の AI エージェント（VS Code、Copilot CLI）が、ベンダー（Espressif）の MCP サーバーに質問を送る。MCP サーバーは、データシートなどのインデックスを検索し、チャンクと出典の URL を返す">
</picture>

<div class="key-message" markdown>

ほかの手段は、文書が小さい、探す語がわかる、決まりを事前に書ける、のどれかが成り立つときに使える。**どれも成り立たない文書**で、RAG が必要になる。

</div>

[^1]: [Contextual retrieval in AI systems（Anthropic、2024年9月）](https://www.anthropic.com/research/contextual-retrieval)。知識の量が 20 万トークン（約 500 ページ）より少なければ、RAG などを使わずに、全体をプロンプトに入れればよいとしている
[^2]: [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)。トークンが増えるほど正確さと再現率が下がる現象を、context rot と呼んでいる
[^3]: [How Claude Code works（Claude Code Docs）](https://code.claude.com/docs/en/how-claude-code-works)
[^4]: [How Copilot understands your workspace（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/reference/workspace-context)。コードにある関数名などの語を使うと、エージェントが完全一致で見つけられる、としている
[^5]: [GitHub Copilotのカスタム手順（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/prompting-and-context/custom-instructions)
[^6]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^7]: [Specification（Model Context Protocol）](https://modelcontextprotocol.io/specification/2026-07-28)
[^8]: [Espressif Documentation MCP Server: Power Your AI Agents with Espressif Docs（Espressif Developer Portal、2026年6月更新）](https://developer.espressif.com/blog/2026/04/doc-mcp-server/)
