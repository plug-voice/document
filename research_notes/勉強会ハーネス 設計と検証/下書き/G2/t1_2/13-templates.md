# 13. テンプレート

テンプレートは、Spec Kit のコマンドで作成する文書のひな形で、文書の種類ごとに5つある。

## 13.1 役割

テンプレートは、文書の見出しと記入欄を決めた Markdown ファイルである。AI エージェントは、`[ ]` で書かれた記入欄を、実際の内容に置き換える[^1]。

<div class="fig fig-map" markdown data-title="spec.md のテンプレートと、例の spec.md">

| テンプレート | 作成された文書 |
| --- | --- |
| `**Created**: [DATE]` | `**Created**: 2026-12-19` |
| `### User Story 1 - [Brief Title] (Priority: P1)` | `### User Story 1 - 計測値の読み出し (Priority: P1)` |

</div>

例は、ゲートウェイのファームウェア `meter-gateway` に、電力計 EM-300 と通信する機能を追加したときの文書である（3.1）。

## 13.2 テンプレートの種類

5つのテンプレートは、それぞれ決まったコマンドが使う。ファイルは `.specify/templates/` にある。

<div class="fit-narrow" markdown>

| テンプレート | コマンド | 作成する文書の目的 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | プロジェクトの原則を定める |
| `spec-template.md` | `/speckit-specify` | 何を、なぜ作るかを決める |
| `plan-template.md` | `/speckit-plan` | どう実現するかを決める |
| `tasks-template.md` | `/speckit-tasks` | 実装の作業を分け、順序を決める |
| `checklist-template.md` | `/speckit-checklist` | 要件の抜けやあいまいな点を確認する |

</div>

constitution.md はプロジェクトに1つ、ほかは機能ごとに作成する。checklist は任意である。

## 13.3 constitution（原則）

constitution のテンプレートは、プロジェクトの原則と、原則を改訂する手順を書くためのものである[^2]。

| 見出し | 書く内容 | 例 |
| --- | --- | --- |
| Core Principles（原則） | 常に守る決まり。数は増減できる | 動的メモリを使わない |
| `[SECTION_2_NAME]` など（追加の節） | 技術の制約など | 現時点で原則に含めない決まり |
| Governance（運用） | 原則を改訂する手順 | 改訂したら、バージョンを更新する |

## 13.4 spec（仕様）

spec のテンプレートは、機能の仕様を、利用者の視点で書くためのものである[^3]。

| 見出し | 書く内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing（利用の場面とテスト） | 利用者から見た機能（ユーザーストーリー）と、受け入れシナリオ | 計測値の読み出し |
| Requirements（要件） | 機能要件と、扱うデータ | 計測周期を読み出せる |
| Success Criteria（成功基準） | 達成を測れる基準 | 書き込んだ周期を読み戻すと一致する |
| Assumptions（前提） | 指定のない点について置いた前提 | 対象の EM-300 は1台 |

決められない要件には、`[NEEDS CLARIFICATION]`（確認が必要）の印を付ける。

## 13.5 plan（計画）

plan のテンプレートは、仕様の実現方法を書くためのものである[^4]。

| 見出し | 書く内容 | 例 |
| --- | --- | --- |
| Summary（概要） | 要件と実現方法の要約 | 2層に分けて実装する |
| Technical Context（技術的な前提） | 言語、テスト、制約など | C11、動的メモリ禁止 |
| Constitution Check（原則の確認） | 原則ごとの判定 | 5つの原則にすべて合格 |
| Project Structure（ファイル構成） | 文書とソースコードの配置 | `src/` に2ファイルを追加 |
| Complexity Tracking（違反の理由） | 原則に違反するときの理由 | 違反なし |

plan は research.md なども作成するが（6.2）、テンプレートがあるのは plan.md だけである。

## 13.6 tasks（タスク）

tasks のテンプレートは、タスクをフェーズに分け、順に並べるためのものである[^5]。

| フェーズ | 入れるタスク | 例 |
| --- | --- | --- |
| Setup（下準備） | プロジェクトの準備 | テスト用のスタブを作成する |
| Foundational（全体の前提） | どのストーリーよりも先に終える作業 | 公開ヘッダを作成する |
| User Story（ユーザーストーリー） | 1つのストーリーを実現する作業 | 計測値の読み出しを実装する |
| Polish（仕上げ） | 複数のストーリーにまたがる作業 | 全テストを実行する |

## 13.7 checklist（確認項目）

checklist のテンプレートは、要件の書き方を人が確認する項目を、分類ごとに並べるためのものである[^6]。

例では、次のような項目を作成した。

```markdown
- [ ] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。
```

チェックは、要件の書き方に問題がないことを表し、実装の完了を表すものではない。

<div class="key-message" markdown>

テンプレートは、**文書の見出しと記入欄**を決めたひな形である。文書の種類ごとに**5つ**あり、コマンドを実行すると、AI エージェントが記入する。

</div>

[^1]: 1つのプロジェクトでテンプレートを変えるときは、`.specify/templates/overrides/` に差し替えるテンプレートを置く。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: `/speckit-specify` が作成する `checklists/requirements.md` も、このテンプレートの構成を使う。[checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
