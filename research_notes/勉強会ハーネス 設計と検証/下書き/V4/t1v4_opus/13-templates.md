# 13. テンプレート

Spec Kit のコマンドは、5つのテンプレートをもとに、仕様や計画などの文書を作成する。

## 13.1 テンプレートの一覧

テンプレートは、コマンドが作成する文書のひな形で、初期化（3.2）で `.specify/templates/` に追加される[^1]。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | `constitution.md`<br>プロジェクトの原則 |
| `spec-template.md` | `/speckit-specify` | `spec.md`<br>仕様 |
| `plan-template.md` | `/speckit-plan` | `plan.md`<br>計画 |
| `tasks-template.md` | `/speckit-tasks` | `tasks.md`<br>タスク |
| `checklist-template.md` | `/speckit-checklist` | `checklists/*.md`<br>要件の抜けを確認するチェックリスト |

</div>

テンプレートには、英語の見出しと、`[ ]` で囲んだ記入欄がある。AI エージェントがコマンドを実行すると、記入欄は実際の内容に置き換えられる。

以降の例は、ゲートウェイのファームウェア `meter-gateway` に、電力計 EM-300 と通信する機能を追加したときの文書である（3.1）。

## 13.2 constitution-template.md

constitution-template.md は、プロジェクトの原則をまとめる constitution.md のひな形である[^2]。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| Core Principles<br>（中心になる原則） | 原則の名前と説明 | 「II. 動的メモリを使わない」など5つ |
| `[SECTION_2_NAME]`<br>`[SECTION_3_NAME]`<br>（節の名前） | 原則以外の決まり（技術の制約、開発の進め方など） | 「現時点で原則に含めない決まり」の節 |
| Governance<br>（運用の決まり） | 改訂の手順。末尾にバージョン、制定日、最終改訂日が入る | バージョン 1.0.0 |

## 13.3 spec-template.md

spec-template.md は、何を、なぜ作るかをまとめる spec.md のひな形である[^3]。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>（利用の場面とテスト） | ユーザーストーリー、受け入れシナリオ、境界値やエラーのときの動作 | ユーザーストーリー1「計測値の読み出し」 |
| Requirements<br>（要件） | 機能要件と、扱うデータ | FR-006 計測周期を読み出せる |
| Success Criteria<br>（成功基準） | 測定できる基準 | SC-002 書き込んだ周期を読み戻すと一致する |
| Assumptions<br>（前提） | プロンプトに書かれていない点について、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

## 13.4 plan-template.md

plan-template.md は、仕様をどう実現するかをまとめる plan.md のひな形である[^4]。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| Summary<br>（要約） | 主な要件と実現方法 | 通信する処理と通信しない処理を分ける |
| Technical Context<br>（技術的な条件） | 言語、依存ライブラリ、テスト、制約など9項目 | C11、動的メモリ禁止 |
| Constitution Check<br>（原則の確認） | 計画が constitution の原則に合っているかどうか | 5つの原則とも合格 |
| Project Structure<br>（ファイル構成） | 文書とソースコードの構成 | `src/modbus_client.c` を新規に作成 |
| Complexity Tracking<br>（複雑さの記録） | 原則に違反する場合の理由 | 違反なし |

## 13.5 tasks-template.md

tasks-template.md は、実装の作業を順に並べる tasks.md のひな形である[^5]。

| 主な見出し | 内容 | 例 |
| --- | --- | --- |
| Phase 1: Setup<br>（下準備） | プロジェクトの準備 | 時刻を取得する関数を追加する |
| Phase 2: Foundational<br>（全体の前提） | ユーザーストーリーより先に終える作業 | `modbus_client.h` を作成する |
| Phase 3 以降: User Story<br>（ユーザーストーリー） | ストーリーごとに1フェーズ | 計測値を読み出す関数を実装する |
| 最後の Phase: Polish<br>（仕上げ） | 複数のストーリーに関わる改善 | 警告なしでビルドできることを確認する |
| Dependencies & Execution Order<br>（依存関係と実行の順序） | 先に終えるタスクと、並列に実行できるタスク | 2つのテストの作成は並列にできる |

## 13.6 checklist-template.md

checklist-template.md は、要件に抜けやあいまいな点がないかを確認するチェックリストのひな形である[^6]。

| 主な見出し | 内容 | 例 |
| --- | --- | --- |
| `[Category 1]`<br>（分類の名前） | 要件を確認する項目。`CHK001` からの連番が付く | CHK011 応答を待つ時間の起点と終点が定義されているか |

<div class="key-message" markdown>

テンプレートは、**5つの文書のひな形**で、どの**見出し**に何を書くかを決めている。

</div>

[^1]: この章は、Spec Kit 1.5.1 のテンプレートによる。[コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
