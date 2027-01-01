# 13. テンプレート

テンプレートは、Spec Kit のコマンドで作成する文書のひな形である。

## 13.1 役割

テンプレートでは、文書の見出しと書く内容が決まっている。コマンドを実行すると、AI エージェントがテンプレートを読み込み、角括弧の欄を埋めて文書を作成する[^1]。

<div class="fig fig-map" markdown>

| 仕様のテンプレート（抜粋） | 作成された spec.md |
| --- | --- |
| 見出し<br>`## Requirements`（要件） | 同じ見出しが残る |
| 角括弧の欄<br>`System MUST [specific capability]`（システムは［機能］できなければならない） | アプリケーションは、EM-300 に接続し、切断できなければならない |
| コメント<br>`<!-- ACTION REQUIRED: … -->`（書き方の指示） | 残らない |

</div>

この章の例には、電力計 EM-300 と通信する機能を `meter-gateway` に追加したときの文書を使う（3.1）。

## 13.2 種類

5つのテンプレートは `.specify/templates/` にあり、コマンドごとに使うものが決まっている。

<div class="fig fig-map" markdown>

| コマンド | テンプレート | 作成される文書 |
| --- | --- | --- |
| `/speckit-constitution` | `constitution-template.md` | `constitution.md`<br>プロジェクトの原則 |
| `/speckit-specify` | `spec-template.md` | `spec.md`<br>何を、なぜ作るか |
| `/speckit-plan` | `plan-template.md` | `plan.md`<br>どう実現するか |
| `/speckit-tasks` | `tasks-template.md` | `tasks.md`<br>どの順に作業するか |
| `/speckit-checklist` | `checklist-template.md` | `checklists/` の文書<br>要件の抜けやあいまいさを確認する項目 |

</div>

## 13.3 constitution（原則）

constitution のテンプレートは、プロジェクト全体で守る原則をまとめる文書のひな形である。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| Core Principles（基本の原則） | 原則の名前と説明 | 動的メモリを使わない |
| `[SECTION_2_NAME]` など2つ（内容に合わせて見出しを付ける節） | 技術の制約、レビューの進め方など | 原則に含めない決まり |
| Governance（原則の管理） | 原則を改訂する手順 | 改訂したら、バージョンを更新する |

## 13.4 spec（仕様）

spec のテンプレートは、作る機能とその目的をまとめる文書のひな形である。実現方法の節はない。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing（利用の場面とテスト） | 利用者から見た機能（ユーザーストーリー）と、受け入れシナリオ | 計測値の読み出し |
| Requirements（要件） | 機能要件、扱うデータ | 計測周期を読み出せる |
| Success Criteria（成功基準） | 測定できる基準 | 書き込んだ計測周期を読み戻すと一致する |
| Assumptions（前提） | AI エージェントが補った前提 | 対象の EM-300 は1台 |

## 13.5 plan（計画）

plan のテンプレートは、仕様の実現方法をまとめる文書のひな形である。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| Summary（概要） | 主な要件と実現方法 | TCP 通信には、既存の `tcp_port.h` の関数を使う |
| Technical Context（技術的な前提） | 言語、テストの方法、制約など | C11、動的メモリ禁止 |
| Constitution Check（原則との照合） | 原則に合っているかどうか | すべての原則を満たす |
| Project Structure（ファイル構成） | 文書とコードの配置 | `modbus_client.c` を新規に作成 |
| Complexity Tracking（複雑さの記録） | 原則に違反する場合の理由 | 違反なし |

## 13.6 tasks（タスク）

tasks のテンプレートは、実装のタスクを次のフェーズに分けて並べる文書のひな形である。

<div class="fig fig-flow" markdown>

1. **Setup（下準備）**：プロジェクトの準備
2. **Foundational（全体の前提）**：すべてのユーザーストーリーで使う共通のコードを、先に作成する
3. **User Story（ストーリー）**：ユーザーストーリーごとにフェーズを分けて、機能を実装する
4. **Polish（仕上げ）**：文書の更新、コードの整理、性能の改善など

</div>

## 13.7 checklist（チェックリスト）

checklist のテンプレートは、要件の抜けやあいまいさを確認する項目をまとめる文書のひな形である。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| `[Category 1]` など（分類） | 確認する項目 | 応答を待つ時間（500 ms）の起点と終点が定義されているか |
| Notes（注記） | チェックの付け方 | 修正が必要な項目は、未チェックのままにする |

## 13.8 差し替え

テンプレートの見出しや項目は、同じ名前のファイルを `.specify/templates/overrides/` に置くと変えられる。コマンドは次の順にテンプレートを探し、最初に見つかったものを使う[^2]。

<div class="fig fig-flow vertical" markdown>

1. **overrides/ のファイル**：1つのプロジェクトだけの差し替え
2. **プリセット**：複数のプロジェクトで使える、差し替え用のテンプレートやコマンドをまとめたもの
3. **拡張機能**：拡張機能に含まれるテンプレート（10章）
4. **標準のテンプレート**：`.specify/templates/` の5つ

</div>

<div class="key-message" markdown>

テンプレートは、コマンドで作成する**文書のひな形**である。原則、仕様、計画、タスク、チェックリストの**5つ**がある。見出しや項目は、`overrides/` に置いたファイルで**差し替え**られる。

</div>

[^1]: テンプレートの原文は、[constitution](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)、[spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)、[plan](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)、[tasks](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)、[checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)（github/spec-kit）にある。この章は v1.5.1 による
[^2]: [How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
