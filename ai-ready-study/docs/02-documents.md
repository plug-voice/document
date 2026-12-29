# 2. 文書の種類と置き場所

1つの大きなファイルにまとめると、AI は必要な記述を見落とす。そこで、文書を種類ごとのファイルに分け、機能ごとのフォルダに置く。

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

`spec.md`、`plan.md`、`tasks.md` は、機能ごとのフォルダにまとめる。例のプロジェクトでは[^7]、空運転防止の文書を `specs/001-dry-run-protection/` に置いている。複数の機能に共通する文書は、`docs/` に置く。

<picture>
  <source media="(max-width: 600px)" srcset="img/example-tree-narrow.png 2x">
  <img src="img/example-tree.png" alt="pump-controller のフォルダ構成。AGENTS.md は指示ファイルで、目次の役割を持つ。specs フォルダの 001-dry-run-protection フォルダに、空運転防止の機能の spec.md（要件）、plan.md（設計）、tasks.md（実装タスク）を置く。docs フォルダに、機能をまたぐ文書として、task-messaging.md（タスク間通信仕様）、coding-rules.md（コーディング規約）、test-policy.md（試験方針）、glossary.md（用語集）と、decisions フォルダ（決定記録）を置く。src と tests は、コードとテストである">
</picture>

AI が空運転防止の作業をするときに読むのは、このフォルダの3つのファイルと、`docs/` のうち必要な文書だけである。

## 2.3 目次と正本

プロジェクト全体の決まりも、1つのファイルに書き切らない。AI ツールは、プロジェクトの決まりを書いた `AGENTS.md` などのファイルを、作業の最初に必ず読み込む。この資料では、このファイルを指示ファイルと呼ぶ。指示ファイルは毎回読み込まれるので、短く保つ。書くのは、どの作業でも守る短い決まりと、詳しい文書への目次だけにし、詳しい内容は `docs/` の文書に分ける。

例の `AGENTS.md` は36行で、フォルダの構成、コマンド、どの文書をいつ読むのかを書いている。次は、そのうちの構成の章である。

```markdown
## 構成

- `specs/`：機能ごとの仕様（`spec.md`、`plan.md`、`tasks.md`）
- `docs/`：機能をまたぐ文書
- `src/`：ファームウェア。`src/ipc/msg.h` は生成物
- `tests/unit/`：単体試験
```

同じ内容を、指示ファイルと `docs/` の文書の両方には書かない。内容を変更するときに直すただ1つの文書を、正本と呼ぶ。

<div class="key-message" markdown>

文書は種類ごとに分け、機能ごとの文書は**機能のフォルダ**に置く。指示ファイルは**目次**にし、詳しい内容は正本の文書に書く。

</div>

## 2.4 各社の実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 要件、設計、実装タスクを別のファイルに分ける | GitHub Spec Kit は `spec.md`、`plan.md`、`tasks.md` に、Kiro は `requirements.md`、`design.md`、`tasks.md` に分ける[^1][^2]。どちらも、先に仕様を文書にしてから AI に実装させるツールである |
| 機能ごとのフォルダに置く | Spec Kit は `specs/` の下に、Kiro は `.kiro/specs/` の下に、機能ごとのフォルダを作成する。Kiro は、コードベース全体を1つの仕様にまとめないよう勧めている[^5] |
| 指示ファイルを目次にする | OpenAI は、`AGENTS.md` を約100行の目次にし、詳しい内容を `docs/` の文書に分けた[^6] |

</div>

[^1]: [Spec Kit のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。2026年12月の v1.5.1。`constitution.md` は `.specify/memory/` に置かれる
[^2]: [Specs（Kiro Docs）](https://kiro.dev/docs/specs/)、[Steering（Kiro Docs）](https://kiro.dev/docs/steering/)
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.2「各工程の成果物」の表19。設計の成果物に、ADR（設計決定記録）を挙げている
[^4]: [Markdown Architectural Decision Records（MADR）](https://adr.github.io/madr/)。決定記録を `docs/decisions/` に、`NNNN-title-with-dashes.md` の名前で置く
[^5]: [Best practices（Kiro Docs）](https://kiro.dev/docs/specs/best-practices/)
[^6]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月。1つの製品の開発での報告
[^7]: [ai-ready-study/sample/pump-controller（GitHub）](https://github.com/plug-voice/document/tree/main/ai-ready-study/sample/pump-controller)。この資料のために作成した。文書の検査、単体試験、カバレッジの判定は、実際に実行して確認した
