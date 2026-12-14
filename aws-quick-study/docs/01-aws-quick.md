# 1. AWS Quick とは

AWS Quick は、チャットで依頼すると、AI エージェントが社内の情報とツールを使って作業するサービスである。

## 1.1 概要

AWS Quick の用途は、作業の自動化、データの分析、調査、Web アプリケーションの作成である[^1]。チャットの依頼は、最初から用意されているエージェントの Quick が受け取る[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/overview-narrow.png 2x">
  <img src="img/overview.png" alt="AWS Quick の概要。人がチャットで依頼すると、エージェント「Quick」が、社内の情報（スペース、SharePoint、Outlook、Teams）とツール（Web 検索、文書の作成、データの分析）を使って、回答や文書を返す">
</picture>

## 1.2 歴史

AWS Quick は、BI サービスの Amazon QuickSight に、AI エージェントの機能を加えて発展したサービスである[^3][^4]。現在の名称になったのは、2026年11月である[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/history-narrow.png 2x">
  <img src="img/history.png" alt="名称の移り変わり。2016年11月に BI サービスの Amazon QuickSight、2025年10月に AI エージェントの機能を追加した Amazon Quick Suite、2026年2月に Amazon Quick、2026年11月に AWS Quick">
</picture>

<div class="supplement" markdown>

Web の記事には、以前の名称の Amazon Quick Suite や Amazon Quick で書かれたものが多い[^6]。QuickSight は、AWS Quick Sight という名称で、AWS Quick の機能の1つになっている[^5]。

</div>

## 1.3 構成

人は、チャット、拡張機能、フローからエージェントに作業を依頼する。エージェントは、スペース、コネクタ、スキルを使って作業する[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/building-blocks-narrow.png 2x">
  <img src="img/building-blocks.png" alt="AWS Quick の構成。人は、チャット（2章）、拡張機能（8章）、フロー（7章）から、エージェント（6章）に依頼する。エージェントは、スペース（3章。チームの資料）、コネクタ（4章。外部のサービス）、スキル（5章。作業の手順）を使う">
</picture>

## 1.4 画面

サインインすると、チャットの入力欄のあるホームが開き、ほかの機能には左のメニューから移動する[^7][^8]。スキル、エージェント、フロー、コネクタは、「カスタマイズ」にまとまっている[^9]。

<picture>
  <source media="(max-width: 600px)" srcset="img/screen-narrow.png 2x">
  <img src="img/screen.png" alt="ホームの画面の構成。中央にチャットの入力欄、左にメニューがある。メニューの「新しいチャット」でチャットを始める（2章）。「フィード」にルーチンの結果が届く（7章）。「カスタマイズ」でスキル、エージェント、フロー、コネクタを管理する（4〜7章）。「スペース」で資料をまとめる（3章）。「リサーチ」で調査を依頼する（2章）">
</picture>

## 1.5 社内で使える範囲

社内で使えるのは、ブラウザで開く Web アプリと、Office とブラウザの拡張機能である。コネクタでの書き込み、Outlook の拡張機能、ナレッジ、デスクトップ版は制限されている。

<picture>
  <source media="(max-width: 600px)" srcset="img/availability-narrow.png 2x">
  <img src="img/availability.png" alt="社内で使える範囲。使える：チャット、スペース、スキル、エージェント、フロー、拡張機能（Word、Excel、PowerPoint、ブラウザ）、コネクタ（SharePoint、Outlook、Teams の読み取り）。制限されている：コネクタでの書き込み、Outlook の拡張機能、ナレッジ、デスクトップ版">
</picture>

<div class="supplement" markdown>

ナレッジは、SharePoint などのデータソースに接続し、文書のインデックスを作成して検索できるようにする機能である[^10]。

</div>

<div class="key-message" markdown>

AWS Quick を使うと、**社内の情報**に基づく回答や文書の作成を、チャットで依頼できる。

</div>

[^1]: [What is AWS Quick?（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/what-is.html)
[^2]: [How AWS Quick works（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/how-quicksuite-works.html)
[^3]: [Amazon QuickSight Now Generally Available – Fast & Easy to Use Business Analytics for Big Data（AWS News Blog、2016年11月15日）](https://aws.amazon.com/blogs/aws/amazon-quicksight-now-generally-available-fast-easy-to-use-business-analytics-for-big-data/)
[^4]: [Introducing Amazon Quick Suite: your agentic AI-powered workspace（AWS What's New、2025年10月9日）](https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-quick-suite-agentic-ai-powered-workspace/)
[^5]: [Amazon Quick is now AWS Quick（AWS What's New、2026年11月9日）](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-quick-aws-quick/)
[^6]: [Amazon Quick Suite が Amazon Quick に名称変更されたようです（サーバーワークスエンジニアブログ、2026年2月12日）](https://blog.serverworks.co.jp/amazon-quick-suite-renamed-to-amazon-quick)。Amazon Quick への変更は、AWS の発表が見当たらない。この記事が、製品ページの名称が変わったことを報告している
[^7]: [Using the AWS Quick menu and landing page（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/using-quicksight-menu-and-landing-page.html)
[^8]: [[アップデート] AWS Quick の Web アプリの UI が一新されてデスクトップと統一されたぽいので確認してみた（DevelopersIO、2026年11月22日）](https://dev.classmethod.jp/articles/aws-quick-launches-new-web-experience-updated/)。メニューの日本語の表記は、この記事の画面で確認した
[^9]: [Customize with agents, skills, flows, and connectors（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/customize.html)
[^10]: [Knowledge（AWS Quick User Guide）](https://docs.aws.amazon.com/quick/latest/userguide/knowledge.html)
