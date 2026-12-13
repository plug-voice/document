# 5. AI レビュー

テストで判定できない点は、実装した AI エージェントとは別の AI エージェントが、別のコンテキストウィンドウでレビューする。

## 5.1 レビューの観点

テストに合格した生成物でも、次の観点は判定されていない[^1]。

| 観点 | 確認すること |
| --- | --- |
| 設計 | 変更が、システムのほかの部分と整合しているか |
| 複雑さ | 必要以上に複雑になっていないか |
| 可読性 | 名前とコメントが、読む人に伝わるか |
| 仕様との適合 | 仕様の要件が、すべて実装されているか |
| テストの妥当性 | テストケースが、仕様の要件と境界値を確認しているか |

## 5.2 コンテキストウィンドウの分離

この観点でのレビューは、実装した AI エージェントではなく、別のコンテキストウィンドウを使う別の AI エージェントに任せる[^2]。コンテキストウィンドウは、AI エージェントが応答を生成するときに参照できる情報の全体である[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-context-narrow.png 2x">
  <img src="img/review-context.png" alt="実装した AI エージェントのコンテキストウィンドウには、指示と仕様、実装中の判断と試行錯誤、実装したコードが入っている。別の AI エージェントのコンテキストウィンドウには、仕様、レビューの観点、実装したコードだけが入る">
</picture>

別のコンテキストウィンドウには、実装中の判断や試行錯誤が入らないので、レビューする AI エージェントは、仕様とコードだけを元に判断する[^2]。

<div class="supplement" markdown>

Claude Code の開発チームは2026年11月に、ファイルを生成する社内のテストで、生成したものを別の採点役が評価基準に照らして確認すると、タスクの成功率が最大 10 ポイント上がったと報告した[^4]。

</div>

## 5.3 ツールの機能

Claude Code と GitHub Copilot は、実装とは別の AI エージェントがレビューする機能を備えている。

<div class="fit-narrow" markdown>

| 時点 | Claude Code | GitHub Copilot |
| --- | --- | --- |
| 実装の完了前 | `/code-review`：実装の会話を見ていない別の AI エージェントが、差分をレビューする[^2] | Copilot クラウドエージェント：Copilot コードレビューでセカンドオピニオンを得て、指摘された問題の解決を試みる[^5] |
| 実装の完了後 | Code Review：プルリクエストを、複数の AI エージェントがレビューし、指摘を検証してからコメントする[^6] | Copilot コードレビュー：プルリクエストをレビューし、修正を提案する[^7] |

</div>

どちらのレビューも、既定ではプルリクエストを承認しない（3.4）[^8]。

<div class="key-message" markdown>

レビューする AI エージェントには、**実装中の判断を渡さず、仕様、レビューの観点、コードだけを渡す。**

</div>

[^1]: 設計、複雑さ、可読性、テストの妥当性：[What to look for in a code review（Google Engineering Practices Documentation）](https://google.github.io/eng-practices/review/reviewer/looking-for.html) ／ 仕様との適合：[Best practices for Claude Code（Claude Code Docs）](https://code.claude.com/docs/en/best-practices)
[^2]: [Best practices for Claude Code（Claude Code Docs）](https://code.claude.com/docs/en/best-practices) ／ [Review locally with /code-review（Claude Code Docs）](https://code.claude.com/docs/en/code-review-local)
[^3]: [Context windows（Claude Platform Docs）](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[^4]: [How the Claude Code team thinks about verification（claude.dev Blog、2026年11月16日）](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/)
[^5]: [GitHub Copilot クラウド エージェントのリスクと軽減策（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations)
[^6]: [Code Review（Claude Code Docs）](https://code.claude.com/docs/en/code-review)
[^7]: [GitHub Copilot コード レビュー（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)
[^8]: 脚注6の Claude Code Docs ／ [GitHub Copilotを使ったコードレビュー（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/use-copilot-agents/use-code-review)
