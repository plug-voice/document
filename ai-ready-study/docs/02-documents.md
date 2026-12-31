# 2. 文書の種類と置き場所

必要なことを1つの大きなファイルにまとめると、1章で見た問題が起きる。そこで、文書を種類ごとのファイルに分け、機能ごとのフォルダに置く。

## 2.1 文書の種類

機能ごとに、仕様書 `spec.md`、設計書 `plan.md`、実装タスクの一覧 `tasks.md` の3つのファイルを作成する。複数の機能に関わる設計の決定は、決定記録として、決定1件ごとに1ファイルにする。どの文書も、人が書いても、AI に下書きを作成させてもよい。どちらの場合も、人が読んで承認する（9章）。

<div class="fit-narrow" markdown>

| ファイル | 種類 | 書くこと |
| --- | --- | --- |
| `spec.md` | 仕様書 | 何を実現するのか、どうなれば完成なのか |
| `plan.md` | 設計書 | どのファイルをどう変えて実現するのか |
| `tasks.md` | 実装タスク | 実装の作業を、進める順に並べた一覧 |
| `docs/decisions/` のファイル | 決定記録（ADR：Architecture Decision Record）[^1][^2] | 複数の機能に関わる設計で、何を選び、なぜ選んだのか |

</div>

## 2.2 機能ごとのフォルダ

`spec.md`、`plan.md`、`tasks.md` は、機能ごとのフォルダにまとめる。

サンプルでは、空運転防止の文書を `specs/001-dry-run-protection/` に置いている。複数の機能に共通する文書は、`docs/` に置く。

<picture>
  <source media="(max-width: 600px)" srcset="img/example-tree-narrow.png 2x">
  <img src="img/example-tree.png" alt="pump-controller のフォルダ構成。AGENTS.md は指示ファイルで、目次の役割を持つ。specs フォルダの 001-dry-run-protection フォルダに、空運転防止の機能の spec.md（要件）、plan.md（設計）、tasks.md（実装タスク）を置く。docs フォルダに、機能をまたぐ文書として、task-messaging.md（タスク間通信仕様）、coding-rules.md（コーディング規約）、test-policy.md（テスト方針）、glossary.md（用語集）と、decisions フォルダ（決定記録）を置く。src と tests は、コードとテストである">
</picture>

空運転防止の作業を依頼するときは、まずこのフォルダを AI に読ませる。`docs/` の文書は、必要なものだけを読ませる（6章）。

## 2.3 指示ファイル

プロジェクト全体の決まりは、指示ファイルに書く。指示ファイルは、AI ツールが作業の最初に必ず読み込むファイルで、`AGENTS.md` などの名前で置く。毎回読み込まれるので、短く保つ。DS-930 は、200行未満を目安としている[^3]。指示ファイルには、プロジェクトの概要と、どの作業でも守る短い決まりと、詳しい文書への目次を書く。

サンプルの `AGENTS.md` は37行で、次の5つの見出しがある。「読む文書」が、詳しい文書への目次である。

| 見出し | 書いていること |
| --- | --- |
| 構成 | フォルダと、置いているもの |
| コマンド | ビルド、単体テスト、検査のコマンド |
| テスト | テストの進め方の決まり（7章） |
| 読む文書 | どの作業のときに、`docs/` のどの文書を読むのか（6章） |
| してはならないこと | AI にさせないこと（7章） |

詳しい内容は `docs/` の文書に書き、指示ファイルには書き写さない。同じ内容を2か所に書くと、片方だけが変更されて食い違うためである。ある内容を書く文書は1つに決め、その文書を正本と呼ぶ。変更するときは、正本だけを直す。

<div class="key-message" markdown>

文書は種類ごとに分け、機能ごとの文書は**機能のフォルダ**に置く。指示ファイルには短い決まりと**目次**を書き、詳しい内容は正本の文書に書く。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.2「各工程の成果物」の表19。設計の成果物に、ADR（設計決定記録）を挙げている
[^2]: [Markdown Architectural Decision Records（MADR）](https://adr.github.io/madr/)。決定記録を `docs/decisions/` に、`NNNN-title-with-dashes.md` の名前で置く
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.2「運用上の原則」
