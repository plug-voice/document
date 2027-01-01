# 13. テンプレート

テンプレートは、Spec Kit のコマンドが作成する文書のひな形で、5つある。

## 13.1 コマンドと文書

テンプレートは `.specify/templates/` にあり、コマンドごとに使うものが決まっている[^1]。

<div class="fig fig-map" markdown>

| コマンド | テンプレート | 作成される文書 |
| --- | --- | --- |
| constitution | `constitution-template.md` | `constitution.md`<br>プロジェクトの原則 |
| specify | `spec-template.md` | `spec.md`<br>仕様 |
| plan | `plan-template.md` | `plan.md`<br>計画 |
| tasks | `tasks-template.md` | `tasks.md`<br>タスク |
| checklist | `checklist-template.md` | `checklists/` のファイル<br>要件の抜けを確認する項目 |

</div>

## 13.2 テンプレートの構成

テンプレートは、見出し、置き換える欄、コメントでできている。次は、constitution-template.md の一部である。

<div class="fig fig-anno" markdown>

```markdown
## Core Principles

### [PRINCIPLE_1_NAME]
<!-- Example: I. Library-First -->
```

`## Core Principles`
:   見出し（原則）。作成される文書に残る

`[PRINCIPLE_1_NAME]`
:   1つ目の原則の名前に置き換える欄

`<!-- … -->`
:   コメント。AI エージェントに向けた記入例や指示

</div>

13.3 から 13.7 の表の「例」の列は、`meter-gateway` に、電力計 EM-300 と通信するクライアントを追加したときの文書の内容である（3.1）。

## 13.3 constitution

constitution-template.md は、原則を書くひな形である[^2]。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| Core Principles | 原則 | II. 動的メモリを使わない |
| Governance | 改訂の手順 | 改訂日を更新する |

## 13.4 spec

spec-template.md は、何を、なぜ作るかを書くひな形である[^3]。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing | ユーザーストーリーと受け入れシナリオ | US2 計測周期の読み書き |
| Requirements | 要件 | FR-006 計測周期を読み出せる |
| Success Criteria | 成功基準 | SC-002 書き込んだ周期を読み戻すと一致する |
| Assumptions | 前提 | 自動再試行は含めない |

## 13.5 plan

plan-template.md は、実現方法を書くひな形である[^4]。

| 見出し | 内容 | 例 |
| --- | --- | --- |
| Summary | 要約 | Modbus TCP クライアントを実装する |
| Technical Context | 技術的な前提 | C11、動的メモリ禁止 |
| Constitution Check | 原則に合うかどうかの確認 | 原則 I〜V は合格 |
| Project Structure | ファイル構成 | `src/modbus_client.c` は新規 |
| Complexity Tracking | 原則に違反するときの理由 | 違反なし |

## 13.6 tasks

tasks-template.md は、タスクをフェーズに分けて、実装の順に書くひな形である[^5]。

| フェーズ | 内容 | 例 |
| --- | --- | --- |
| Setup | 下準備 | T004 テスト用のスタブを作る |
| Foundational | すべてのユーザーストーリーに共通する土台の実装 | T006 `src/modbus_client.h` を作る |
| User Story | ユーザーストーリーごとの実装 | T012 計測値を読み出す関数を実装する |
| Polish | 仕上げ | T024 全テストが成功することを確認する |

## 13.7 checklist

checklist-template.md は、要件に抜けやあいまいな点がないかを確認する項目を、分類ごとに並べるひな形である[^6]。

| 欄 | 内容 | 例 |
| --- | --- | --- |
| Purpose | 目的 | 通信の異常時の要件を確認する |
| [Category 1] | 分類 | 応答なし |
| CHK001 | 番号付きの確認項目 | 応答がないときに接続を閉じるかどうかが書かれているか |

## 13.8 テンプレートの差し替え

見出しを日本語にするなど、文書の形式を変えたいときは、テンプレートを差し替える。コマンドは、使うテンプレートを次の順に探し、最初に見つかったものを使う[^7]。

<div class="fig fig-flow vertical" markdown>

1. **上書き**：`.specify/templates/overrides/` のファイル
2. **プリセット**：`specify preset add` で追加した、差し替え用のテンプレート
3. **拡張機能**：インストールした拡張機能に含まれるテンプレート（10章）
4. **標準**：この章の5つのテンプレート

</div>

1つのプロジェクトだけなら `overrides/` に同じ名前のファイルを置き、複数のプロジェクトで使うならプリセットを作成して各プロジェクトに追加する。

<div class="key-message" markdown>

テンプレートは、**5つのコマンド**が作成する**文書のひな形**である。形式を変えるときは、**差し替える**。

</div>

[^1]: [コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: specify が作成する `checklists/requirements.md` も同じ形式だが、確認項目は specify のコマンドの定義に書かれている。[チェックリストのテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md) ／ [specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^7]: 既定の動作である。プリセットと拡張機能がそれぞれ複数あるときは、優先度の順に探す。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
