# 9. 人による閲覧

文書の内容が正しいかどうかは、最後に人が読んで確かめる。ところが、Markdown の記号のままでは読みにくく、文書が増えると、すべてを細かく読むことも難しくなる。そこで、正本は Markdown のままにして、人はレンダリングした表示で読み、細かく読む文書を決めておく。

## 9.1 レンダリング

Markdown のファイルは、普段使うツールで、レンダリングした表示で読める。`pump-controller` の文書は、GitHub で読み、変更はプルリクエストでレビューする。

<div class="wrap-first" markdown>

| 場所 | できること |
| --- | --- |
| GitHub[^1] | ファイルをレンダリングして表示する。プルリクエストでは、変更の前後をレンダリングした表示で比べられる |
| VS Code[^2] | エディターの横にプレビューを表示する |
| SharePoint・OneDrive[^3] | ブラウザーで表示、編集する。`.md` のまま、Word に近い画面での編集、コメント、同時編集ができる |

</div>

## 9.2 Web サイト

文書が増えたら、Markdown から Web サイトを生成する。人は、目次と検索を使って読める。Web サイトは生成物なので、直すときは正本の Markdown を直す。

<picture>
  <source media="(max-width: 600px)" srcset="img/derive-narrow.png 2x">
  <img src="img/derive.png" alt="正本は Markdown のファイルで、人と AI が編集する。AI は Markdown のファイルを読む。Web サイトは Markdown から生成し、人が読む。Web サイトは手で直さない">
</picture>

## 9.3 人が読む範囲

人がどこまで読むのかは、文書ごとに決めておく。`pump-controller` では、次のように決めている。

| 文書 | 人の読み方 |
| --- | --- |
| `spec.md` | 全文を読み、要件と受け入れ基準を承認する |
| 決定記録 | 全文を読み、決定を承認する |
| `plan.md` | 全体に目を通し、構成と状態遷移図を確認する |
| `tasks.md` | 実装の順序を確認する。要件との対応は `make docs-check` で検査する |

<div class="key-message" markdown>

正本は Markdown のまま、人は**レンダリングした表示**や Web サイトで読む。**人が細かく読む文書**は、文書ごとに決めておく。

</div>

## 9.4 もとにした実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| Markdown から Web サイトを生成する | シンプレクスは、Excel の仕様書を Markdown に移し、静的サイトとして公開した[^4] |
| 人が読む範囲を決める | エブリーでは、AI に作成させた1つの機能の設計書と実装計画が、約3.6万行になった[^5]。誰も細かく読んでいない箇所に誤りが残ったので、人が細かく読む設計書と、主に AI が読む実装計画に分けた |

</div>

[^1]: [非コード ファイルの操作（GitHub Docs）](https://docs.github.com/ja/repositories/working-with-files/using-files/working-with-non-code-files)の「文章ドキュメントの差分をレンダリングする」
[^2]: [Markdown and Visual Studio Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/languages/markdown)
[^3]: [Introducing Markdown support in SharePoint and OneDrive（Microsoft Community Hub）](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174)（2026年4月）、[OneDrive Just Got a Major Upgrade: New Copilot Capabilities, Simpler Sharing, and Smarter Photos（Microsoft Community Hub）](https://techcommunity.microsoft.com/blog/onedriveblog/onedrive-just-got-a-major-upgrade-new-copilot-capabilities-simpler-sharing-and-s/4565995)（2026年10月）
[^4]: [AIエージェントでExcel仕様書をMarkdown化するために工夫したこと（シンプレクス）](https://note.com/simplex_engineer/n/n83b3801a7ece)。2026年6月
[^5]: [Claude Code ぶん回して仕様駆動開発を実践してみた 〜 設計書3.6万行と6つの落とし穴 〜（every Tech Blog）](https://tech.every.tv/entry/2026/10/14/120000)。2026年10月
