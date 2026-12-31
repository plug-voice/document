# 9. 人による閲覧

内容が正しいかどうかは最後に人が読んで確かめるが、文書が増えると、すべてを細かくは読めない。そこで、人が細かく読む箇所を絞り、レンダリングした表示で読む。

## 9.1 人が読む範囲

人が細かく読む箇所は、文書ごとに決めておく。仕様書と決定記録は、人が全文を読んで承認する。設計書と実装タスクは、要点だけを読む。サンプルでは、次のように決めている。

<div class="wrap-first" markdown>

| 文書 | 人の読み方 |
| --- | --- |
| `spec.md` | 全文を読んで、承認する |
| 決定記録 | 全文を読んで、承認する |
| タスク間通信仕様 | 変更された表を読んで、承認する |
| `plan.md` | 構成の表と状態遷移図を読んで、承認する。ほかの見出しは、必要なときに読む |
| `tasks.md` | 実装の順序だけを確認する。要件ごとに実装タスクがあることは、`make docs-check` で検査する |

</div>

<div class="supplement" markdown>

エブリー社では、AI に作成させた1つの機能の設計書と実装計画が、約3.6万行になった[^3]。誰も細かく読んでいない箇所に誤りが残ったので、同社は、人が細かく読む設計書と、主に AI が読む実装計画に文書を分けた。

</div>

## 9.2 レンダリング

人が読むときは、Markdown をレンダリングした表示で読む。GitHub や VS Code は、Markdown のファイルをレンダリングして表示できる[^1][^2]。GitHub のプルリクエストでは、文書の変更の前後も、レンダリングした表示で比べられる。

## 9.3 Web サイト

文書が増えたら、Markdown から Web サイトを生成する。人は目次と検索を使って読める。Web サイトは生成物なので、直すときは正本の Markdown を直す。

<picture>
  <source media="(max-width: 600px)" srcset="img/derive-narrow.png 2x">
  <img src="img/derive.png" alt="正本は Markdown のファイルで、人と AI が編集する。AI は Markdown のファイルを読む。Web サイトは Markdown から生成し、人が読む。Web サイトは手で直さない">
</picture>

<div class="key-message" markdown>

**人が細かく読む箇所**は、文書ごとに決めておく。正本は Markdown のまま、人は**レンダリングした表示**や Web サイトで読む。

</div>

[^3]: [Claude Code ぶん回して仕様駆動開発を実践してみた 〜 設計書3.6万行と6つの落とし穴 〜（every Tech Blog）](https://tech.every.tv/entry/2026/10/14/120000)。2026年10月
[^1]: [非コード ファイルの操作（GitHub Docs）](https://docs.github.com/ja/repositories/working-with-files/using-files/working-with-non-code-files)の「文章ドキュメントの差分をレンダリングする」
[^2]: [Markdown and Visual Studio Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/languages/markdown)
