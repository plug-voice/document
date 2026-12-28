# 9. 人による閲覧

正本は Markdown のまま、人はレンダリングした表示で読む。

## 9.1 レンダリング

Markdown のファイルは、GitHub、VS Code、SharePoint・OneDrive で、レンダリングした表示で読める。

<div class="wrap-first" markdown>

| 場所 | できること |
| --- | --- |
| GitHub[^1] | ファイルをレンダリングして表示する。プルリクエストでは、変更の前後をレンダリングした表示で比べられる |
| VS Code[^2] | エディターの横にプレビューを表示する |
| SharePoint・OneDrive[^3] | ブラウザーで表示、編集する。`.md` のまま、Word に近い画面での編集、コメント、同時編集ができる |

</div>

## 9.2 Web サイト

Markdown から Web サイトを生成すると、人は目次と検索を使って読める。

<picture>
  <source media="(max-width: 600px)" srcset="img/derive-narrow.png 2x">
  <img src="img/derive.png" alt="正本は Markdown のファイルで、人と AI が編集する。AI は Markdown のファイルを読む。Web サイトは Markdown から生成し、人が読む。Web サイトは手で直さない">
</picture>

シンプレクスは、Excel の仕様書を Markdown に移し、Markdown を静的サイトとして公開して、Web ページで参照できるようにした[^4]。

## 9.3 文書の量

AI が作成する文書の量は、人が読める量を超えるので、人が精読する文書を決める。

エブリーでは、1つの機能の設計書と計画書が約3.6万行になり、書いてあっても誰もきちんと読んでいない箇所の誤りが、レビューを通った[^5]。エブリーは、人が読む文書と AI が読む文書を分けた。

<picture>
  <source media="(max-width: 600px)" srcset="img/volume-narrow.png 2x">
  <img src="img/volume.png" alt="エブリーの例。design.md は設計書で、主な読み手は人。何を、なぜ作るかを書き、人がしっかり読んで議論する。plan.md は実装計画で、主な読み手は AI。どうやって作るかを書き、人はファイルの数、実装タスクの順序、コミットの粒度を中心に確認する">
</picture>

## 9.4 本資料の整理

例の文書は、GitHub のレンダリングした表示で読み、変更はプルリクエストでレビューする。人が読む深さは、文書ごとに決める。

| 文書 | 人の読み方 |
| --- | --- |
| `spec.md` | 全文を読み、要件と受け入れ基準を承認する |
| 決定記録 | 全文を読み、決定を承認する |
| `plan.md` | 構成、状態遷移図、インターフェースを確認する |
| `tasks.md` | 順序を確認する。要件との対応は `make docs-check` で検査する |

<div class="key-message" markdown>

正本は Markdown のまま、人は**レンダリングした表示**や Web サイトで読む。表示を変えても量は減らないので、**人が精読する文書**を決める。

</div>

[^1]: [非コード ファイルの操作（GitHub Docs）](https://docs.github.com/ja/repositories/working-with-files/using-files/working-with-non-code-files)の「文章ドキュメントの差分をレンダリングする」
[^2]: [Markdown and Visual Studio Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/languages/markdown)
[^3]: [Introducing Markdown support in SharePoint and OneDrive（Microsoft Community Hub）](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174)（2026年4月）、[OneDrive Just Got a Major Upgrade: New Copilot Capabilities, Simpler Sharing, and Smarter Photos（Microsoft Community Hub）](https://techcommunity.microsoft.com/blog/onedriveblog/onedrive-just-got-a-major-upgrade-new-copilot-capabilities-simpler-sharing-and-s/4565995)（2026年10月）
[^4]: [AIエージェントでExcel仕様書をMarkdown化するために工夫したこと（シンプレクス）](https://note.com/simplex_engineer/n/n83b3801a7ece)。2026年6月
[^5]: [Claude Code ぶん回して仕様駆動開発を実践してみた 〜 設計書3.6万行と6つの落とし穴 〜（every Tech Blog）](https://tech.every.tv/entry/2026/10/14/120000)。2026年10月
