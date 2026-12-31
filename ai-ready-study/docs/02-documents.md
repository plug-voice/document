# 2. 文書の種類と置き場所

仕様や決まりを1つの大きなファイルにまとめると、AI は必要な記述を見落とす。そこで、文書を種類ごとのファイルに分け、機能ごとのフォルダに置く。

## 2.1 文書の種類

機能の開発で作成する文書は、次の4種類のファイルに分ける。仕様書、設計書、実装タスクは、機能ごとに1ファイルずつ作成する。決定記録には、複数の機能に関わる設計上の決定を書き、決定1件ごとに1ファイル作成する。どの文書も、人が書いても AI に下書きさせてもよいが、人が確認してから次の文書に進む。

<div class="fit-narrow" markdown>

| ファイル | 種類 | 書くこと |
| --- | --- | --- |
| `spec.md` | 仕様書 | 何を実現するのか、どうなれば完成なのか |
| `plan.md` | 設計書 | どのファイルをどう変えて実現するのか |
| `tasks.md` | 実装タスク | 実装の作業を、進める順に並べた一覧 |
| `docs/decisions/` のファイル | 決定記録（ADR）[^3][^4] | 複数の機能に関わる設計で、何を選び、なぜ選んだのか |

</div>

## 2.2 機能ごとのフォルダ

`spec.md`、`plan.md`、`tasks.md` は、機能ごとのフォルダにまとめる。サンプルでは、空運転防止の文書を `specs/001-dry-run-protection/` に置いている。複数の機能に共通する内容は、機能横断の文書として `docs/` に置く。

<picture>
  <source media="(max-width: 600px)" srcset="img/example-tree-narrow.png 2x">
  <img src="img/example-tree.png" alt="pump-controller のフォルダ構成。AGENTS.md は指示ファイルで、目次の役割を持つ。specs フォルダの 001-dry-run-protection フォルダに、空運転防止の機能の spec.md（仕様書）、plan.md（設計書）、tasks.md（実装タスク）を置く。docs フォルダに、機能横断の文書として、task-messaging.md（タスク間通信仕様）、coding-rules.md（コーディング規約）、test-policy.md（試験方針）、glossary.md（用語集）と、decisions フォルダ（決定記録）を置く。src と tests は、コードとテストである">
</picture>

こうしておくと、空運転防止の作業を依頼するときに AI に読ませる機能の文書は、このフォルダのものだけで済む。

## 2.3 指示ファイル

プロジェクト全体の決まりは、指示ファイルに書く。指示ファイルは、AI ツールが作業の最初に必ず読み込むファイルで、ファイル名は `AGENTS.md` などである。

指示ファイルは毎回読み込まれるので、短く保つ。DS-930 は、200行未満を目安としている[^5]。書くのは、どの作業でも守る短い決まりと、詳しい文書への目次だけにする。

サンプルの `AGENTS.md` は37行で、見出しは次の5つである。「読む文書」が、詳しい文書への目次に当たる。

| 見出し | 書いていること |
| --- | --- |
| 構成 | フォルダと、置いているもの |
| コマンド | ビルド、テスト、検査のコマンド |
| 試験 | テストの決まり |
| 読む文書 | どの作業のときに、`docs/` のどの文書を読むのか |
| してはならないこと | AI にさせないこと |

詳しい内容は `docs/` の文書だけに書き、指示ファイルには書き写さない。同じ内容を2か所に書くと、片方だけが変更されて食い違うためである。ある内容を書く文書は1つだけに決め、その文書を正本と呼ぶ。変更するときは、正本だけを直す。

<div class="key-message" markdown>

文書は種類ごとに分け、機能ごとの文書は**機能のフォルダ**に置く。指示ファイルには短い決まりと**目次**だけを書き、詳しい内容は正本の文書に書く。

</div>

[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.2「各工程の成果物」の表19。設計の成果物に、ADR（設計決定記録）を挙げている
[^4]: [Markdown Architectural Decision Records（MADR）](https://adr.github.io/madr/)。決定記録を `docs/decisions/` に、`NNNN-title-with-dashes.md` の名前で置く
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.2「運用上の原則」
