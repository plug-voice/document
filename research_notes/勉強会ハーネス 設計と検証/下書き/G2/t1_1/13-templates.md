# 13. テンプレート

テンプレートは、Spec Kit のコマンドが作成する文書のひな形である。

## 13.1 役割

テンプレートは、文書の見出しと、書く内容を決めている。コマンドを実行すると、AI エージェントが、角かっこで囲まれた記入欄を具体的な内容に置き換える。

<div class="fig fig-map" markdown data-title="spec-template.md の記入欄と、例の spec.md">

| テンプレート | 作成された文書 |
| --- | --- |
| `[Brief Title]`<br>短い題名 | 計測値の読み出し |
| `[action]`<br>操作 | アプリケーションが有効電力を読み出す |
| `[expected outcome]`<br>期待する結果 | -500 W を受け取る |

</div>

この章の例は、`meter-gateway` に、電力計 EM-300 と通信する機能を追加したときの文書である（3.1）。

## 13.2 一覧

テンプレートは5つあり、初期化すると `.specify/templates/` に追加される[^1]。

| テンプレート | コマンド | 作成される文書 | 文書の内容 |
| --- | --- | --- | --- |
| `constitution-template.md` | constitution | `constitution.md` | プロジェクトの原則 |
| `spec-template.md` | specify | `spec.md` | 何を、なぜ作るか |
| `plan-template.md` | plan | `plan.md` | どう実現するか |
| `tasks-template.md` | tasks | `tasks.md` | どの順に作業するか |
| `checklist-template.md` | checklist（任意） | `checklists/` のファイル | 要件の確認項目 |

## 13.3 constitution-template.md

プロジェクトの原則と、その改訂の決まりを書くためのひな形である。

| 見出し | 書く内容 | 例 |
| --- | --- | --- |
| Core Principles（原則） | 原則の名前と内容 | II. 動的メモリを使わない |
| [SECTION_2_NAME] など（追加の節） | 技術上の制約、開発の手順など | 現時点で原則に含めない決まり |
| Governance（運用の決まり） | 改訂の手順など | 改訂したら、バージョンを更新する |

原則の記入欄は5つあるが、原則の数は増減できる[^2]。

## 13.4 spec-template.md

何を、なぜ作るかを、利用者の視点で書くためのひな形である。

| 見出し | 書く内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing（利用の場面とテスト） | ユーザーストーリー、受け入れシナリオ、境界や異常の条件 | US1 計測値の読み出し |
| Requirements（要件） | 機能要件と、扱うデータ | FR-006 計測周期を読み出せる |
| Success Criteria（成功基準） | 達成を測定できる基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions（前提） | 指定されていない点に置いた前提 | 対象の EM-300 は1台 |

## 13.5 plan-template.md

spec.md の要件を、どう実現するかを書くためのひな形である。

| 見出し | 書く内容 | 例 |
| --- | --- | --- |
| Summary（概要） | 主な要件と、実現の方針 | 既存の `tcp_port.h` の上に実装する |
| Technical Context（技術的な前提） | 言語、依存ライブラリ、テスト、制約など | 言語は C11 |
| Constitution Check（原則の確認） | 計画が原則に合っているか | 5つの原則のすべてに合格 |
| Project Structure（ファイル構成） | 文書とコードの配置 | `src/modbus_client.c` を新規に作成する |
| Complexity Tracking（違反の理由） | 原則に違反するときだけ、その理由 | 違反なし |

## 13.6 tasks-template.md

実装のタスクを、フェーズに分けて順に並べるためのひな形である。

| フェーズ | 書く内容 | 例 |
| --- | --- | --- |
| Setup（下準備） | プロジェクトの準備 | T003 テスト用スタブのヘッダを作る |
| Foundational（全体の前提） | 全ユーザーストーリーに必要な実装 | T006 公開ヘッダを作る |
| User Story（ユーザーストーリー） | ストーリーごとの実装。テストは求めたときだけ | T012 計測値の読み出しを実装する |
| Polish（仕上げ） | 全体にかかわる改善と確認 | T024 全テストの成功を確認する |

フェーズの後には、依存関係と実装の進め方を書く節が続く。タスクの書き方は、7.1 にある。

## 13.7 checklist-template.md

要件の書き方に、抜けやあいまいな点がないかを確認する項目を並べるためのひな形である。

| 見出し | 書く内容 | 例 |
| --- | --- | --- |
| 冒頭（題名の下） | 確認の目的、チェックの意味 | 通信の異常時の要件を確認する |
| [Category 1] など（分類） | 分類ごとの確認項目 | CHK011 500 ms の起点と終点が定義されているか |
| Notes（注記） | チェックの付け方 | 確認できたときだけ `[x]` にする |

チェックは、レビューする人が付ける。tasks.md のチェックと違い、実装の完了ではなく、要件の書き方に問題がないことを表す[^3]。

<div class="key-message" markdown>

テンプレートは、コマンドが作成する**文書のひな形**である。**5つ**あり、それぞれが文書の見出しと書く内容を決めている。

</div>

[^1]: plan が作成する文書のうち、research.md、data-model.md、contracts/、quickstart.md（6.2）のテンプレートはない。テンプレートを差し替える方法は、[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)にある。テンプレートの原文：[constitution](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)、[spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)、[plan](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)、[tasks](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)、[checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)（github/spec-kit）
[^2]: [constitution のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
[^3]: specify が作成する `checklists/requirements.md` も、このテンプレートの構成を使うが、項目は specify の手順で決まっていて、チェックは specify と clarify が付ける。[specify のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)と[clarify のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/clarify.md)（github/spec-kit）
