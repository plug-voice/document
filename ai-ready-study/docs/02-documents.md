# 2. 文書の種類と置き場所

仕様や決まりを1つの大きなファイルにまとめると、AI は必要な記述を見落とす。そこで、文書を種類ごとのファイルに分け、機能ごとのフォルダに置く。

## 2.1 文書の種類

機能を1つ追加するときの文書は、要件、設計、実装タスク、決定記録の4種類に分ける。要件、設計、実装タスクは、機能ごとに1ファイルずつ作成する。

<div class="fit-narrow" markdown>

| ファイル | 種類 | 書くこと |
| --- | --- | --- |
| `spec.md` | 要件 | 何を実現するのか、どうなれば完成なのか |
| `plan.md` | 設計 | どのファイルをどう変えて実現するのか |
| `tasks.md` | 実装タスク | 実装の作業を、進める順に並べた一覧 |
| `docs/decisions/` のファイル | 決定記録 | 設計で何を選び、なぜ選んだのか |

</div>

決定記録は ADR とも呼ばれ、決定1件を1ファイルに書く[^3][^4]。

## 2.2 機能ごとのフォルダ

`spec.md`、`plan.md`、`tasks.md` は、機能ごとのフォルダにまとめる。`pump-controller` では[^7]、空運転防止の文書を `specs/001-dry-run-protection/` に置いている。複数の機能に共通する文書は、`docs/` に置く。

<picture>
  <source media="(max-width: 600px)" srcset="img/example-tree-narrow.png 2x">
  <img src="img/example-tree.png" alt="pump-controller のフォルダ構成。AGENTS.md は指示ファイルで、目次の役割を持つ。specs フォルダの 001-dry-run-protection フォルダに、空運転防止の機能の spec.md（要件）、plan.md（設計）、tasks.md（実装タスク）を置く。docs フォルダに、機能をまたぐ文書として、task-messaging.md（タスク間通信仕様）、coding-rules.md（コーディング規約）、test-policy.md（試験方針）、glossary.md（用語集）と、decisions フォルダ（決定記録）を置く。src と tests は、コードとテストである">
</picture>

空運転防止の作業を AI に依頼するときは、このフォルダを指定する。

## 2.3 目次と正本

プロジェクト全体の決まりも、1つのファイルにまとめない。AI ツールは、プロジェクトの決まりを書いた `AGENTS.md` などのファイルを、作業の最初に必ず読み込む。この資料では、このファイルを指示ファイルと呼ぶ。指示ファイルは毎回読み込まれるので、短く保つ。書くのは、どの作業でも守る短い決まりと、詳しい文書への目次だけにし、詳しい内容は `docs/` の文書に分ける。

`pump-controller` の `AGENTS.md` は37行で、次の5つの見出しがある。「読む文書」が、詳しい文書への目次に当たる。

| 見出し | 書いていること |
| --- | --- |
| 構成 | フォルダと、置いているもの |
| コマンド | ビルド、単体試験、検査のコマンド |
| 試験 | 試験の決まり（7章） |
| 読む文書 | どの作業のときに、`docs/` のどの文書を読むのか（6章） |
| してはならないこと | AI にさせないこと（7章） |

同じ内容は、1つの文書にだけ書く。その内容を書いた文書を正本と呼び、変更するときは正本を直す。ほかの文書には内容を書き写さず、正本を参照する。

<div class="key-message" markdown>

文書は種類ごとに分け、機能ごとの文書は**機能のフォルダ**に置く。指示ファイルは**目次**にし、詳しい内容は正本の文書に書く。

</div>

## 2.4 もとにした実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 要件、設計、実装タスクを別のファイルに分ける | GitHub Spec Kit は `spec.md`、`plan.md`、`tasks.md` に、Kiro は `requirements.md`、`design.md`、`tasks.md` に分ける[^1][^2]。どちらも、先に仕様を文書にしてから AI に実装させるツールである |
| 機能ごとのフォルダに置く | Spec Kit は `specs/` の下に、Kiro は `.kiro/specs/` の下に、機能ごとのフォルダを作成する。Kiro は、コードベース全体を1つの仕様にまとめないよう勧めている[^5] |
| 指示ファイルを目次にする | OpenAI は、`AGENTS.md` を約100行の目次にし、詳しい内容を `docs/` の文書に分けた[^6] |

</div>

[^1]: [Spec Kit のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。2026年12月の v1.5.1
[^2]: [Specs（Kiro Docs）](https://kiro.dev/docs/specs/)、[Steering（Kiro Docs）](https://kiro.dev/docs/steering/)
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.2「各工程の成果物」の表19。設計の成果物に、ADR（設計決定記録）を挙げている
[^4]: [Markdown Architectural Decision Records（MADR）](https://adr.github.io/madr/)。決定記録を `docs/decisions/` に、`NNNN-title-with-dashes.md` の名前で置く
[^5]: [Best practices（Kiro Docs）](https://kiro.dev/docs/specs/best-practices/)
[^6]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月。1つの製品の開発での報告
[^7]: [ai-ready-study/sample/pump-controller（GitHub）](https://github.com/plug-voice/document/tree/main/ai-ready-study/sample/pump-controller)。この資料のために作成した。文書の検査、単体試験、カバレッジの判定は、実際に実行して確認した
