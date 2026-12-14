# 10. GitHub Copilot との使い分け

コードを扱う作業は GitHub Copilot に、社内の文書、メール、会議の情報を扱う作業は AWS Quick に依頼する。

## 10.1 扱う情報

GitHub Copilot は、ソフトウェア開発のための AI で、リポジトリのコード、Issue、プルリクエストを扱う[^1]。AWS Quick は、スペースの資料、SharePoint、Outlook、Teams の情報、Office の文書を扱う。

<picture>
  <source media="(max-width: 600px)" srcset="img/copilot-quick-narrow.png 2x">
  <img src="img/copilot-quick.png" alt="GitHub Copilot と AWS Quick が扱う情報。人は、GitHub Copilot と AWS Quick のそれぞれに依頼する。GitHub Copilot は、リポジトリのコード、Issue、プルリクエストを扱う。AWS Quick は、社内の情報（スペースの資料、SharePoint、Outlook、Teams、Office の文書）を扱う">
</picture>

ブラウザ版の AWS Quick は、PC にあるリポジトリのファイルの編集も、PC でのビルドやテストの実行もできない[^2]。

## 10.2 作業の例

仕様書のレビューや不具合の調査のように、どちらのツールにも依頼できる作業は、扱う情報の置き場所で選ぶ。

<picture>
  <source media="(max-width: 600px)" srcset="img/copilot-quick-tasks-narrow.png 2x">
  <img src="img/copilot-quick-tasks.png" alt="作業ごとの、GitHub Copilot と AWS Quick への依頼の例。仕様書のレビュー：GitHub Copilot は、リポジトリにある Markdown の仕様書を読み、指摘する。AWS Quick は、Word の仕様書に、拡張機能でコメントを付ける。不具合の調査：GitHub Copilot は、コードから原因を調べる。AWS Quick は、不具合管理表と Teams の議論から経緯をまとめる。報告：GitHub Copilot は、変更の内容をプルリクエストにまとめる。AWS Quick は、議事録と不具合管理表から週報を作成する">
</picture>

## 10.3 スキルとエージェント

スキルとエージェントは GitHub Copilot にもあり、ツールごとに作成する[^3][^4]。コードを扱う手順は GitHub Copilot のスキルに、社内の文書を扱う手順は AWS Quick のスキルにする。

<picture>
  <source media="(max-width: 600px)" srcset="img/copilot-quick-skills-narrow.png 2x">
  <img src="img/copilot-quick-skills.png" alt="GitHub Copilot と AWS Quick のスキルとエージェント。GitHub Copilot のスキル（例：単体テストの作成の手順）とカスタムエージェント（例：コードレビューの担当）は、リポジトリなどのフォルダに置く。AWS Quick のスキル（例：週報の作成の手順）とエージェント（例：PM-200 アシスタント）は、「カスタマイズ」で作成する">
</picture>

<div class="key-message" markdown>

使うツールは、作業で扱う情報が**リポジトリ**にあるか、**社内の文書やメール**にあるかで決まる。

</div>

[^1]: [GitHub Copilotについて（GitHub Docs）](https://docs.github.com/ja/copilot/get-started/about-github-copilot)
[^2]: [What is AWS Quick on desktop?（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/what-is-desktop.html)。PC のフォルダのファイルの読み書きと、PC でのコードの実行を、デスクトップ版で加わる機能として挙げている
[^3]: [エージェントのスキル（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/agent-skills)
[^4]: [カスタム エージェント（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/customizations/custom-agents)
