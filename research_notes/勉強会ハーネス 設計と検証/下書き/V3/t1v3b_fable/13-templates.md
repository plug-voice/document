# 13. テンプレート

テンプレートは、Spec Kit のコマンドが作成する文書のひな形で、初期化すると、プロジェクトの `.specify/templates/` に5つ追加される[^1]。

## 13.1 コマンドと文書との対応

テンプレートごとに、使われるコマンドと、ひな形になる文書が決まっている[^2]。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | `constitution.md`（原則） |
| `spec-template.md` | `/speckit-specify` | `spec.md`（仕様） |
| `plan-template.md` | `/speckit-plan` | `plan.md`（計画） |
| `tasks-template.md` | `/speckit-tasks` | `tasks.md`（タスク） |
| `checklist-template.md` | `/speckit-checklist`<br>`/speckit-specify` | `checklists/` のチェックリスト |

</div>

## 13.2 角括弧の欄

テンプレートには、文書の見出しと、`[FEATURE NAME]`（機能の名前）のような角括弧の欄が書かれていて、AI エージェントが欄をプロジェクトや機能の内容に置き換える。次の表は、電力計 EM-300 と通信する機能を追加したときの、テンプレートと spec.md の対応である。

<div class="fig fig-map" markdown>

| spec-template.md | 例の spec.md |
| --- | --- |
| `# Feature Specification: [FEATURE NAME]` | `# Feature Specification: EM-300 Modbus TCP クライアント` |

</div>

`<!-- -->` のコメントには、AI エージェントへの指示や記入例が書かれている。

## 13.3 constitution-template.md

constitution.md のひな形で、プロジェクトの原則と、原則を改訂するときの決まりを書く（4章）。

| 主な見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Core Principles | 原則 | II. 動的メモリを使わない |
| Governance | 改訂の手順 | 変更内容を文書に残す |

## 13.4 spec-template.md

spec.md のひな形で、何を、なぜ作るかを書く（5章）。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing | 利用者の視点で書いた機能（ユーザーストーリー）と受け入れシナリオ、異常時の動作 | US1 計測値の読み出し |
| Requirements | 機能要件 | FR-006 計測周期を読み出せる |
| Success Criteria | 成功基準 | SC-002 書き込んだ計測周期を読み戻すと、一致する |
| Assumptions | 前提 | 対象の EM-300 は1台 |

## 13.5 plan-template.md

plan.md のひな形で、どう実現するかを書く（6章）。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Summary | 実現方法の要約 | TCP の通信には、既存の `tcp_port.h` の関数を使う |
| Technical Context | 言語やテストの方法などの技術的な前提 | C11、`make test` |
| Constitution Check | 計画が constitution.md の原則に合っているかを確認した結果 | 原則 I〜V は合格 |
| Project Structure | 文書とコードのファイル構成 | `src/modbus_client.c` は新規 |
| Complexity Tracking | 原則に違反するときの理由 | 違反なし |

## 13.6 tasks-template.md

tasks.md のひな形で、タスクをフェーズに分けて、実装の順に書く（7.1）。

| 主な見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Setup | 下準備 | T001〜T005（`tcp_port.h` に時刻を取得する関数を追加する、など） |
| Foundational | すべてのユーザーストーリーより先に実装する、共通の処理 | T006〜T008 |
| User Story 1、2、3 | ユーザーストーリーごとのタスク | US1 は T009〜T013 |
| Polish & Cross-Cutting Concerns | 仕上げ | T024〜T027 |

タスクの行の書式も決められていて、`[P]` は並列に実行できること、`[US1]` は対応するユーザーストーリーを表す。

## 13.7 checklist-template.md

spec.md の要件に抜けやあいまいな点がないかを確認するチェックリストのひな形で、分類ごとに、番号の付いた項目を書く（8.3）。

| テンプレートの記載 | 書かれる内容 | 例 |
| --- | --- | --- |
| Purpose | 確認の目的 | 通信の異常時の要件を確認する |
| `[Category 1]` など | 項目の分類 | 応答なし |
| `CHK001` など | 確認する項目 | CHK014 応答がなかった後に、接続を維持するか閉じるかが書かれているか |

<div class="key-message" markdown>

Spec Kit の**5つのテンプレート**は、`/speckit-specify` や `/speckit-plan` などのコマンドが作成する文書のひな形である。見出しと書式はテンプレートで決まり、**角括弧の欄**は AI エージェントが埋める。

</div>

[^1]: [テンプレートの原文（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)
[^2]: implement、converge、clarify、analyze には、対応するテンプレートがない。[コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
