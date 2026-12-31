# 9. 人による確認

文書の内容が正しいかどうかは、最後に人が読んで確かめる。人が読みやすい表示を用意し、人が細かく読む箇所を絞っておく。

## 9.1 レンダリング

Markdown のファイルは、GitHub や VS Code で、レンダリングした表示で読める[^1][^2]。文書の変更は、プルリクエストでレビューする。GitHub のプルリクエストでは、変更の前後を、レンダリングした表示で比べられる。

## 9.2 Web サイト

文書が増えたら、Markdown から Web サイトを生成する。人は、目次と検索を使って読める。Web サイトは生成物なので、直すときは正本の Markdown を直す。

<picture>
  <source media="(max-width: 600px)" srcset="img/derive-narrow.png 2x">
  <img src="img/derive.png" alt="正本は Markdown のファイルで、人と AI が編集する。AI は Markdown のファイルを読む。Web サイトは Markdown から生成し、人が読む。Web サイトは手で直さない">
</picture>

## 9.3 人が読む範囲

人が細かく読む箇所は、文書ごとに決めておく。機能が増えるほど文書も増え、すべてを人が細かく読むことは難しくなる。要件と決定は、人が全文を読んで承認する。設計と実装タスクは、要点だけを読む。サンプルでは、次の表を `docs/review-guide.md` に置いている。

<div class="wrap-first" markdown>

| 文書 | 人の読み方 |
| --- | --- |
| `spec.md` | 全文を読んで、承認する |
| 決定記録 | 全文を読んで、承認する |
| タスク間通信仕様 | 変更された表を読んで、承認する |
| `plan.md` | 構成の表、状態遷移図、決定を読んで、承認する。ほかの内容は、必要なときに読む |
| `tasks.md` | 実装の順序だけを確認する。要件ごとに実装タスクがあることは、`make docs-check` で検査する |

</div>

<div class="supplement" markdown>

エブリー社の開発チームでは、AI に作成させた1つの機能の設計書と実装計画が、約3.6万行になった[^3]。誰も細かく読んでいない箇所に誤りが残ったので、人が細かく読む設計書と、主に AI が読む実装計画に分けた。

</div>

<div class="key-message" markdown>

人は、Markdown を**レンダリングした表示**や Web サイトで読む。**人が細かく読む箇所**は、文書ごとに決めておく。

</div>

[^1]: [非コード ファイルの操作（GitHub Docs）](https://docs.github.com/ja/repositories/working-with-files/using-files/working-with-non-code-files)の「文章ドキュメントの差分をレンダリングする」
[^2]: [Markdown and Visual Studio Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/languages/markdown)
[^3]: [Claude Code ぶん回して仕様駆動開発を実践してみた 〜 設計書3.6万行と6つの落とし穴 〜（every Tech Blog）](https://tech.every.tv/entry/2026/10/14/120000)。2026年10月
