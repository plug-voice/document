# 13. テンプレート

Spec Kit のテンプレートは、コマンドが作成する文書のひな形で、文書の見出しと、その下に書く内容を決めている。

## 13.1 テンプレートの種類

テンプレートは5つあり、初期化すると `.specify/templates/` に追加される。コマンドを実行すると、AI エージェントが対応するテンプレートを読み込み、角括弧 `[ ]` の部分を実際の内容に置き換えて、文書を作成する。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | `constitution.md`<br>プロジェクトの原則 |
| `spec-template.md` | `/speckit-specify` | `spec.md`<br>仕様 |
| `plan-template.md` | `/speckit-plan` | `plan.md`<br>計画 |
| `tasks-template.md` | `/speckit-tasks` | `tasks.md`<br>タスクの一覧 |
| `checklist-template.md` | `/speckit-checklist` | `checklists/` のファイル<br>要件の抜けやあいまいな点を見つけるチェックリスト |

</div>

文書を日本語で作成しても、見出しの多くは英語のまま残る[^1]。次の節からは、主な見出しの意味と、そこに書かれる内容を、電力計 EM-300 と通信する Modbus TCP クライアント（3.1）の例で示す。

## 13.2 constitution-template.md

constitution-template.md は、プロジェクトの原則を書く constitution.md のひな形である[^2]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Core Principles<br>（基本原則） | 原則の名前と、守る内容 | II. 動的メモリを使わない |
| Governance<br>（運用の決まり） | 改訂の手順、バージョンの付け方 | 原則を追加したら、MINOR のバージョンを上げる |

## 13.3 spec-template.md

spec-template.md は、何を、なぜ作るかを書く spec.md のひな形で、実現方法を書く見出しはない[^3]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>（利用の場面とテスト） | 利用者の視点で機能を書いたユーザーストーリーと、動作の確認方法 | US1 計測値の読み出し |
| Edge Cases<br>（境界と異常時） | 境界の条件やエラーのときの扱い | 要求の送信後 500 ms 以内に応答の全体が届かなければ、無応答として扱う |
| Requirements<br>（要件） | 機能要件（FR）と、扱うデータ（Key Entities） | FR-006 計測周期を読み出せる |
| Success Criteria<br>（成功基準） | 作った機能が期待どおりかを、測定して判断する基準（SC） | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions<br>（前提） | プロンプトにない点について、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

## 13.4 plan-template.md

plan-template.md は、仕様をどう実現するかを書く plan.md のひな形である[^4]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Technical Context<br>（技術的な前提） | 使う言語とライブラリ、テストの方法、性能やメモリの制約 | 言語は C11、動的メモリは禁止 |
| Constitution Check<br>（原則の確認） | 計画が原則に合っているかどうか | II. 動的メモリを使わない：合格 |
| Project Structure<br>（ファイル構成） | 文書とソースコードの配置 | `src/modbus_client.c` は新規 |

## 13.5 tasks-template.md

tasks-template.md は、タスクを実装の順に並べる tasks.md のひな形で、ユーザーストーリーごとにフェーズを分ける[^5]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Setup<br>（下準備） | フォルダの作成やツールの設定など、最初に行う準備 | T003 スタブのヘッダを作成する |
| Foundational<br>（全体の前提） | どのユーザーストーリーよりも先に終えるタスク | T006 公開ヘッダを作成する |
| User Story 1、2、…<br>（ユーザーストーリー） | ユーザーストーリーの目標と、実装のタスク | T012 計測値の読み出しを実装する |

## 13.6 checklist-template.md

checklist-template.md は、要件に抜けやあいまいな点がないかを確認するチェックリストのひな形である[^6]。

| 項目 | 書かれる内容 | 例 |
| --- | --- | --- |
| Purpose<br>（目的） | 何を確認するか | 通信の異常時の要件が、もれなく書かれているか |
| `[Category 1]`、…<br>（分類） | 分類ごとの確認項目（CHK） | CHK021 応答の受信中に切断されたとき、受信済みのデータの扱いが定義されているか |

<div class="key-message" markdown>

テンプレートは、constitution、spec、plan、tasks、checklist の**5つ**で、文書の**見出しと、その下に書く内容**を決めている。

</div>

[^1]: 見出しも日本語にするには、テンプレートを差し替える。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^2]: [constitution のテンプレート](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)と[constitution のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)（github/spec-kit）
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)と[plan のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)（github/spec-kit）
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
