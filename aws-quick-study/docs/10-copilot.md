# 10. GitHub Copilot との使い分け

GitHub Copilot と AWS Quick は、業務の場面によって使い分ける。

## 10.1 業務の流れ

機能を追加する業務では、打ち合わせと報告の場面で AWS Quick を、実装、テスト、コードレビューの場面で GitHub Copilot を使う。

<picture>
  <source media="(max-width: 600px)" srcset="img/scene-flow-narrow.png 2x">
  <img src="img/scene-flow.png" alt="機能を追加する業務の流れと、場面ごとに使う AI。打ち合わせの場面では、AWS Quick に決定事項の整理を依頼する。実装（コードの変更）、テスト（作成と実行）、コードレビュー（変更の確認）の場面では、GitHub Copilot に依頼する。報告の場面では、AWS Quick に週報の作成を依頼する">
</picture>

## 10.2 AWS Quick

AWS Quick は、会議、連絡、報告、資料作成、調査の場面で使う。

<picture>
  <source media="(max-width: 600px)" srcset="img/scene-quick-narrow.png 2x">
  <img src="img/scene-quick.png" alt="AWS Quick を使う場面と、依頼の例。会議の後（Teams のコネクタ）：「今日の定例の文字起こしから、決定事項と宿題をまとめて」。休み明け（Outlook、Teams のコネクタ）：「先週のメールと Teams の投稿から、対応が必要なものをまとめて」。週次の報告（スキル、スペース）：「今週の週報を作成して」。報告資料の作成（PowerPoint の拡張機能）：「この週報を、報告会用の 5 枚のスライドにして」。技術の調査（リサーチ）：「通信規格の改訂の内容を調べて、レポートにして」">
</picture>

## 10.3 GitHub Copilot

GitHub Copilot は、コードの調査、実装、テスト、コードレビューの場面で使う[^1][^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/scene-copilot-narrow.png 2x">
  <img src="img/scene-copilot.png" alt="GitHub Copilot を使う場面と、依頼の例。コードの調査：「通信モジュールの受信処理の流れを説明して」。実装と修正：「通信モジュールに、再送の処理を追加して」。テスト：「追加した処理の単体テストを作成して、実行して」。コードレビュー：「変更したコードをレビューして」">
</picture>

## 10.4 迷う場面

仕様書のレビューや不具合の調査のように、どちらにも依頼できる場面では、扱う情報の置き場所で選ぶ。

<picture>
  <source media="(max-width: 600px)" srcset="img/scene-split-narrow.png 2x">
  <img src="img/scene-split.png" alt="どちらにも依頼できる場面での選び方。仕様書のレビュー：Word の仕様書は、AWS Quick が拡張機能でコメントを付ける。リポジトリにある Markdown の仕様書は、GitHub Copilot が読み、指摘する。不具合の調査：AWS Quick は、不具合管理表と Teams の議論から経緯をまとめる。GitHub Copilot は、コードから原因を調べる。試験結果の集計：Excel の試験結果の表は、AWS Quick が拡張機能で集計する。ログは、GitHub Copilot が集計するスクリプトを作成し、実行する">
</picture>

<div class="key-message" markdown>

**コード**の場面では GitHub Copilot を、**会議、連絡、報告、資料作成**の場面では AWS Quick を使う。

</div>

[^1]: [GitHub Copilotについて（GitHub Docs）](https://docs.github.com/ja/copilot/get-started/about-github-copilot)
[^2]: [GitHub.com および GitHub Mobile でのGitHub Copilot（GitHub Docs）](https://docs.github.com/ja/copilot/concepts/copilot-surfaces/copilot-on-github)
