# 5. コードレビュー

Copilot コードレビューは、GitHub のプルリクエストを Copilot がレビューする機能である[^1]。レビューだけに使う観点は、`REVIEW.md` に書く。

## 5.1 読み込まれるファイル

`REVIEW.md` を読み込むのは、Copilot コードレビューだけである[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-context-narrow.png 2x">
  <img src="img/review-context.png" alt="実装の依頼と、プルリクエストのレビューで読み込まれるファイルの違い。VS Code や Copilot CLI での実装の依頼では、copilot-instructions.md、AGENTS.md、*.instructions.md がコンテキストウィンドウに入り、REVIEW.md は読み込まれない。Copilot コードレビューによるプルリクエストのレビューでは、copilot-instructions.md、AGENTS.md、*.instructions.md に加えて、REVIEW.md がコンテキストウィンドウに入る">
</picture>

## 5.2 REVIEW.md

```markdown title="REVIEW.md"
# レビューの観点

- 割り込みハンドラと共有する変数に、`volatile` が付いているか
- 通信の待ち受けに、タイムアウトがあるか
- 追加した関数に、単体テストがあるか

## 指摘しないこと

- 書式。フォーマッタで統一している
```

<div class="key-message" markdown>

実装とレビューの両方で守る決まりは、`copilot-instructions.md` か `AGENTS.md` に書く。**レビューだけの観点**は、`REVIEW.md` に書く。

</div>

[^1]: [GitHub Copilot コード レビュー（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)
[^2]: [さまざまな種類のカスタム命令のサポート（GitHub Docs）](https://docs.github.com/ja/copilot/reference/custom-instructions-support)
