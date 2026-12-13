# 5. コードレビュー

Copilot コードレビューは、GitHub のプルリクエストを Copilot がレビューする機能である[^1]。レビューだけに使う観点は、`REVIEW.md` に書く。

## 5.1 レビューの依頼

Copilot にレビューを依頼するには、プルリクエストの「Reviewers」で、Copilot の「Request」をクリックする[^2]。

![GitHub のプルリクエストの「Reviewers」の欄。Copilot の右に「Request」のボタンが表示されている](img/gh-review-request.png){ width="400" }

プルリクエストを自動でレビューする設定もある[^3]。

## 5.2 読み込まれるファイル

`REVIEW.md` を読み込むのは Copilot コードレビューだけで、VS Code や Copilot CLI にプロンプトでレビューを依頼しても読み込まれない[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-context-narrow.png 2x">
  <img src="img/review-context.png" alt="VS Code、Copilot CLI と、Copilot コードレビューで読み込まれるファイルの違い。VS Code や Copilot CLI にプロンプトで実装やレビューを依頼したときは、copilot-instructions.md、AGENTS.md、*.instructions.md がコンテキストウィンドウに入り、REVIEW.md は読み込まれない。Copilot コードレビューが GitHub のプルリクエストをレビューするときは、copilot-instructions.md、AGENTS.md、*.instructions.md に加えて、REVIEW.md がコンテキストウィンドウに入る">
</picture>

## 5.3 REVIEW.md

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
[^2]: [GitHub Copilotを使ったコードレビュー（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/use-copilot-agents/use-code-review)。画像は、このページのもの（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)）
[^3]: [GitHub Copilotによるコード レビューの構成（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-on-github/set-up-copilot/configure-code-review)
[^4]: [さまざまな種類のカスタム命令のサポート（GitHub Docs）](https://docs.github.com/ja/copilot/reference/custom-instructions-support)
