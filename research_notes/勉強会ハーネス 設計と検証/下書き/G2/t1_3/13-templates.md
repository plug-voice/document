# 13. テンプレート

Spec Kit のテンプレートは、AI エージェントが仕様や計画を作成するときに使う、文書のひな形である。

## 13.1 役割

テンプレートには、文書に書く項目が並んでいる。コマンドを実行すると、AI エージェントが、`[FEATURE NAME]` のような角括弧の欄をプロジェクトの内容に書き換えて、文書を作成する[^1]。

<div class="fig fig-map" markdown>

| `spec-template.md` | `spec.md` |
| --- | --- |
| `Feature Specification: [FEATURE NAME]` | `Feature Specification: EM-300 Modbus TCP クライアント` |
| `User Story 1 - [Brief Title]` | `User Story 1 - 計測値の読み出し` |

</div>

この章の例は、ゲートウェイ `meter-gateway` に、電力計 EM-300 と通信する機能を追加したときの文書である（3.1）。

## 13.2 種類

テンプレートは5つあり、`.specify/templates/` に置かれている[^2]。

<div class="fit-narrow" markdown>

| テンプレート | 使うコマンド | 作成される文書 |
| --- | --- | --- |
| constitution | `/speckit-constitution` | プロジェクトの原則（`constitution.md`） |
| spec | `/speckit-specify` | 仕様（`spec.md`） |
| plan | `/speckit-plan` | 計画（`plan.md`） |
| tasks | `/speckit-tasks` | タスク（`tasks.md`） |
| checklist | `/speckit-checklist` | 要件のチェックリスト（`checklists/`）[^3] |

</div>

constitution.md はプロジェクトに1つ、そのほかは機能ごとに作成する。checklist は任意である。

## 13.3 constitution

constitution のテンプレートは、どの機能でも守るプロジェクトの原則を定めるために使う。

<div class="fit-narrow" markdown>

| 節 | 書く内容 | 例 |
| --- | --- | --- |
| Core Principles<br>（基本の原則） | 原則の名前と内容 | II. 動的メモリを使わない |
| 名前が空欄の2つの節 | 技術の制約、開発の進め方など | 現時点で原則に含めない決まり |
| Governance<br>（運用の決まり） | 原則を改訂する手順 | 改訂したら、バージョンを更新する |

</div>

## 13.4 spec

spec のテンプレートは、何を、なぜ作るかを、実現方法を含めずに定めるために使う。

<div class="fit-narrow" markdown>

| 節 | 書く内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>（利用場面とテスト） | ユーザーストーリーと受け入れシナリオ | US1 計測値の読み出し（P1） |
| Requirements<br>（要件） | 機能要件と、扱うデータ | FR-006 計測周期を読み出せる |
| Success Criteria<br>（成功基準） | 達成を測定できる基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions<br>（前提） | 依頼にない点を補った前提 | 対象の EM-300 は1台 |

</div>

ユーザーストーリーは、1つだけ実装しても動作を確認できる単位に分け、優先度（P1 など）を付ける。

## 13.5 plan

plan のテンプレートは、仕様をどう実現するかを定めるために使う。

<div class="fit-narrow" markdown>

| 節 | 書く内容 | 例 |
| --- | --- | --- |
| Summary<br>（概要） | 主な要件と実現方法 | 既存の `tcp_port.h` の上に実装する |
| Technical Context<br>（技術的な前提） | 言語、テスト方法、制約など | C11、動的メモリ禁止 |
| Constitution Check<br>（原則の確認） | 計画が原則に合っているか | 原則 I〜V はすべて合格 |
| Project Structure<br>（ファイル構成） | 文書とソースコードの置き場所 | `src/modbus_client.c` は新規 |
| Complexity Tracking<br>（複雑さの記録） | 原則に違反する場合の理由 | 違反なし |

</div>

## 13.6 tasks

tasks のテンプレートは、計画をタスクに分け、実装する順に並べるために使う。

<div class="fit-narrow" markdown>

| フェーズ | 書く内容 | 例 |
| --- | --- | --- |
| Setup<br>（下準備） | 最初に準備するもの | T004 テスト用のスタブを作る |
| Foundational<br>（全体の前提） | 全ストーリーに必要な処理 | T007 接続と切断を実装する |
| User Story<br>（ユーザーストーリー） | ユーザーストーリーごとの実装 | T012 計測値の読み出しを実装する |
| Polish<br>（仕上げ） | 全体の確認と修正 | T024 全テストを実行する |

</div>

並列に実行できるタスクには、`[P]` が付く。テストのタスクは、テストを求めたときだけ作成される（9.2）。

## 13.7 checklist

checklist のテンプレートは、要件に抜けやあいまいな点がないかを、人が確認するために使う。

<div class="fit-narrow" markdown>

| 節 | 書く内容 | 例 |
| --- | --- | --- |
| Purpose<br>（目的） | 何を確認するか | 通信の異常時の要件の抜け |
| Category<br>（分類） | 分類ごとの確認項目 | CHK011 500 ms の起点が定義されているか |
| Notes<br>（注記） | チェックの付け方 | 基準を満たす項目を `[x]` にする |

</div>

`[x]` は、実装が終わったことを示すものではない。

<div class="key-message" markdown>

テンプレートは、AI エージェントが作成する**文書のひな形**である。**原則、仕様、計画、タスク、要件のチェックリスト**の5つがある。

</div>

[^1]: テンプレートは差し替えられる。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^2]: ファイル名は `spec-template.md` のように、名前に `-template.md` が付く。原文は、[テンプレートのフォルダ（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)にある
[^3]: specify も、このテンプレートの構成で、仕様の書き方を確認する `checklists/requirements.md` を作成する。[specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
