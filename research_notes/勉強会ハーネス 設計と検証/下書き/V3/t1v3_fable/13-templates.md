# 13. テンプレート

テンプレートは、Spec Kit のコマンドが作成する文書のひな形で、標準で5つある。

## 13.1 役割

テンプレートは、文書の見出しと項目を決めた Markdown ファイルで、初期化で `.specify/templates/` に追加される。コマンドを実行すると、AI エージェントがテンプレートを読み込み、`[FEATURE NAME]` のような角括弧の欄を実際の内容に置き換えて、文書を作成する[^1]。

この章の例は、`meter-gateway` に、電力計 EM-300 と通信する機能を追加したときのものである（3.1）。

<div class="fig fig-map" markdown data-title="/speckit-specify による置き換え（抜粋）">

| spec-template.md（テンプレート） | spec.md（作成された文書） |
| --- | --- |
| 機能の名前<br>`[FEATURE NAME]` | EM-300 Modbus TCP クライアント |
| ユーザーストーリーの題名<br>`[Brief Title]` | 計測値の読み出し |

</div>

## 13.2 種類

5つのテンプレートは、それぞれ1つのコマンドに対応する。

<div class="fit-narrow" markdown>

| テンプレート | コマンド | 作成される文書の目的 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | プロジェクトの原則を定める（4章） |
| `spec-template.md` | `/speckit-specify` | 何を、なぜ作るかを決める（5章） |
| `plan-template.md` | `/speckit-plan` | どう実現するかを決める（6章） |
| `tasks-template.md` | `/speckit-tasks` | 作業を分け、実装の順に並べる（7章） |
| `checklist-template.md` | `/speckit-checklist` | 要件の抜けやあいまいな点を見つける（8章） |

</div>

## 13.3 構成

テンプレートの見出しは英語で、作成される文書にもほぼそのまま残る。

### constitution（原則）

プロジェクトの原則と、原則を変えるときの決まりを書く。

| 見出し | 書かれる内容 |
| --- | --- |
| Core Principles（基本の原則） | プロジェクトで守る原則 |
| `[SECTION_2_NAME]` など（内容に合わせて付ける見出し） | 技術の制約や開発の進め方など |
| Governance（運用の決まり） | 改訂の手順、バージョンの付け方 |

### spec（仕様）

仕様を、利用者の視点で書く。

<div class="fit-narrow" markdown>

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>（利用の場面とテスト） | ユーザーストーリー、受け入れシナリオ | 計測値の読み出し |
| Requirements<br>（要件） | 機能要件 | EM-300 に接続し、切断できる |
| Success Criteria<br>（成功基準） | 機能の目的の達成を測る基準 | 書き込んだ計測周期を読み戻すと一致する |
| Assumptions<br>（前提） | プロンプトにない点を AI エージェントが補った前提 | 対象の EM-300 は1台 |

</div>

### plan（計画）

仕様の実現方法と、原則に合うかどうかを書く。

| 見出し | 書かれる内容 |
| --- | --- |
| Summary（概要） | 主な要件と実現方法 |
| Technical Context（技術的な前提） | プログラミング言語や制約など |
| Constitution Check（原則との照合） | 計画が各原則に合っているかどうか |
| Project Structure（ファイルの構成） | 文書とソースコードの配置 |

### tasks（タスク）

タスクを、次のフェーズに分けて書く。

<div class="fig fig-flow" markdown data-title="フェーズの順序と、例のタスク">

1. **Setup（下準備）**：テスト用のスタブの作成など
2. **Foundational（全ユーザーストーリーの前提）**：接続と切断の関数の実装など
3. **User Story（ユーザーストーリーごと）**：計測値を読み出す関数の実装など
4. **Polish（仕上げ）**：全テストの実行など

</div>

テンプレートにあるタスクは見本で、spec.md や plan.md をもとにしたタスクに置き換えられる。

### checklist（チェックリスト）

要件の抜けやあいまいな点を見つけるための確認項目を、分類ごとに書く。

<div class="fig fig-map" markdown data-title="通信の異常時の要件を確認するチェックリスト（要約）">

| テンプレート | 例 |
| --- | --- |
| 分類<br>`[Category 1]` | 失敗の分類 |
| 確認項目<br>`CHK001` | `CHK001` 失敗の原因の6分類のそれぞれに、定義が書かれているか |

</div>

<div class="key-message" markdown>

テンプレートは**文書のひな形**で、原則、仕様、計画、タスク、チェックリストの5つがある。コマンドを実行すると、**AI エージェント**がテンプレートの欄を実際の内容に置き換えて、文書を作成する。

</div>

[^1]: [テンプレートの原文](https://github.com/github/spec-kit/tree/main/templates)と[コマンドの定義](https://github.com/github/spec-kit/tree/main/templates/commands)（github/spec-kit）
