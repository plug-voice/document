# 7. 開発プロセスの文書

仕様書と設計書には、何を作るのかを書く。テストの進め方やコーディング規約のような作り方の決まりも、書かれていなければ AI は推測で決める。そこで、作り方の決まりも文書に書き、例外なく守らせたい決まりは機械で強制する。

## 7.1 指示ファイル

どの作業でも守る決まりは、指示ファイルに直接書く。指示ファイルは毎回読み込まれるので、短い決まりだけを書く。詳しい基準は、6章の `docs/coding-rules.md` と `docs/test-policy.md` に分けている。`pump-controller` の `AGENTS.md` は、試験の決まりと、AI にさせないことを書いている。

```markdown
## 試験

- 単体試験は GoogleTest で書く
- 先にテストを追加し、失敗することを確認してから実装する
- テストの名前に、受け入れ基準の番号を入れる（例：`AC001_StopsAfter30LowLevels`）
- テストを通すために、期待値の変更やテストの無効化をしない

## してはならないこと

- `src/ipc/msg.h` を直接編集しない。`docs/task-messaging.md` の表を直し、`make msg` で生成し直す
- 仕様に `[要確認：` の印が残っている要件を、推測で実装しない
```

## 7.2 テスト駆動開発

`pump-controller` の `AGENTS.md` の「先にテストを追加し、失敗することを確認してから実装する」は、テスト駆動開発の決まりである。テスト駆動開発では、先にテストを追加して失敗を確認し、次にテストに合格する実装を書き、最後にコードを整理する。この3つの段階を、Red、Green、Refactor と呼ぶ。

<picture>
  <source media="(max-width: 600px)" srcset="img/tdd-phases-narrow.png 2x">
  <img src="img/tdd-phases.png" alt="テスト駆動開発の3つの段階。Red：テストを追加し、失敗を確認する。Green：テストに合格する実装を書く。Refactor：動作を変えずに、コードを整理する。段階の間で、人がレビューする">
</picture>

この進め方は、実装タスクの順序にも表れている。`pump-controller` の `tasks.md` では、テストを追加して失敗を確認する T001 が、処理を実装する T002 より前にある。

```markdown
- [x] T001 [FR-001] `tests/unit/test_dry_run.cpp` に、AC-001 と AC-002 のテストを追加し、AC-001 のテストが失敗することを確認する
- [x] T002 [FR-001] `src/pump/dry_run.c` に、水位下限値以下の通知を数えてポンプを停止する処理を実装する
```

## 7.3 スキル

特定の作業でしか使わない手順は、指示ファイルに書かず、スキルに分ける。スキルは、作業の手順をまとめたフォルダで、AI はその作業をするときだけ読み込む[^4]。`pump-controller` では、メッセージを追加、変更する手順を、スキル `add-message` にしている。次は、その `SKILL.md` である。

```markdown
---
name: add-message
description: タスクの間で受け渡すメッセージを追加、変更する。メッセージの追加、項目の追加や型の変更を依頼されたときに使う。
---

# メッセージの追加と変更

1. `docs/task-messaging.md` のメッセージ一覧と、項目の表を直す。ID は、使っていない最小の値にする
2. `make msg` を実行し、`src/ipc/msg.h` を生成し直す。`msg.h` は直接編集しない
3. `make docs-check` を実行し、`msg.h` が表と一致することを確認する
4. メッセージを送受信する機能の `plan.md` の「インターフェース」に、メッセージの名前を書く
```

## 7.4 機械での強制

指示ファイルやスキルに書いた決まりを、AI が必ず守るとは限らない[^5]。例外なく守らせたい決まりは、lint、CI、フックで機械的に判定する。フックは、AI ツールが操作の前後に、決めたコマンドを自動で実行する仕組みである。

<picture>
  <source media="(max-width: 600px)" srcset="img/enforce-narrow.png 2x">
  <img src="img/enforce.png" alt="決まりを書く場所ごとの仕組みと守らせる強さ。指示ファイルは、AI が毎回読み込むが、AI が必ず守るとは限らない。スキルは、AI がその作業をするときだけ読み込み、AI が必ず守るとは限らない。lint、CI、フックは、機械が判定して実行するので、例外なく守らせることができる">
</picture>

`pump-controller` では、決まりごとに、書く場所と判定の方法を決めている。機械で判定できる決まりは `make` のコマンドで判定し、判定できない決まりは人がレビューで確認する。

<div class="wrap-first fit-narrow wrap-code" markdown>

| 決まり | 書く場所 | 判定 |
| --- | --- | --- |
| `msg.h` を直接編集せず、表から生成する | `AGENTS.md` | `make docs-check` |
| 受け入れ基準ごとに、番号を名前に入れたテストを用意する | `AGENTS.md` | `make docs-check` |
| 単体試験の分岐カバレッジは 80% 以上[^8] | `docs/test-policy.md` | `make coverage` |
| インデント、括弧の位置、1行の長さ | `.clang-format` | `make format-check` |
| C の規格、コンパイラの警告 | `CMakeLists.txt` | ビルド |
| 先にテストを追加し、失敗を確認してから実装する | `AGENTS.md` | 人のレビュー |
| テストを通すために、期待値を変えない | `AGENTS.md` | 人のレビュー |
| 未確定の印が残っている要件を、推測で実装しない | `AGENTS.md` | 人のレビュー |
| ツールで判定できないコーディングの決まり | `docs/coding-rules.md` | 人のレビュー |

</div>

`make` のコマンドは、プルリクエストのたびに CI で実行する。1つでも失敗したプルリクエストは、マージしない。

インデントのような整形の決まりは、整形ツールの設定だけに書き、指示ファイルには書かない。

## 7.5 実装の依頼

ここまでの文書と決まりがあれば、実装の依頼は1文で済む。`pump-controller` を実装の前の状態に戻し、AI に次の依頼をした[^9]。段階ごとの人のレビューは省き、最後の実装タスクまで続けて実装させた。

```text
specs/001-dry-run-protection/tasks.md の実装タスクを、T001 から順に実装してください。
```

AI は、指示ファイルと機能のフォルダの3つのファイルを読んでから実装した。`pump-controller` は文書が少ないので、`docs/` の文書もすべて読んだ。文書に書いたことは、次のように結果に表れた。

<div class="wrap-first fit-narrow wrap-code" markdown>

| 文書に書いたこと | AI の結果 |
| --- | --- |
| `tasks.md` の順序 | T001 から順に進め、テストが実装の前に失敗することを確認した |
| テストの名前に、受け入れ基準の番号を入れる | 受け入れ基準の4件と、「前提」を確認する4件のテストを作成した。名前は、すべて `AC001_` のような番号で始まる |
| `spec.md` の「前提」 | 数えた回数を 0 に戻す条件と、`sensor_ok` が false のときの扱いを、前提のとおりに実装した |
| FR-004 の `[要確認：…]` | 復帰の処理を実装せず、復帰の方法が決まっていないことを報告した |
| `msg.h` を直接編集しない | `msg.h` を変更しなかった |

</div>

停止の条件は、文書のとおりに実装された。決まっていない復帰の方法は、AI が推測で実装せずに、未確定として報告した。

<div class="key-message" markdown>

毎回守る決まりは**指示ファイル**に、特定の作業の手順は**スキル**に書き、例外なく守らせる決まりは**機械で強制**する。文書と決まりがそろっていれば、実装の依頼は短い文で済む。

</div>

## 7.6 もとにした実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 毎回守る決まりを、指示ファイルに短く書く | DS-930 は、`AGENTS.md` の例に、テストのコマンド、テストを先に書くこと、AI にさせないことを書いている[^1]。長さの目安は200行未満としている[^2] |
| テスト駆動開発の決まりを書く | VS Code のドキュメントは、指示ファイルに書く決まりの例を示している[^3]。失敗を確認してから実装すること、テストを通すために期待値を変えないことなどである |
| 特定の作業の手順を、スキルに分ける | DS-930 は、複数の手順からなる作業を、必要なときだけ読み込まれる手順書に分けるとしている[^2] |
| 例外なく守らせる決まりを、機械で強制する | DS-930 は、機械で判定できることを、フックや CI などで自動で強制するとしている[^6] |
| 整形の決まりを、指示ファイルに書かない | VS Code のドキュメントは、整形ツールや lint が判定する決まりを、指示ファイルに重ねて書かないよう勧めている[^7] |

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」の AGENTS.md の例
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.2「運用上の原則」
[^3]: [Practice test-driven development with AI（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide)
[^4]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.1「なぜ設定ファイルが重要か」
[^6]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」
[^7]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)。「Don't duplicate rules enforced by formatters or linters.」
[^8]: 80% は、[DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.5「品質目標の設定」の表12の設定例の値。DS-930 は、数値を客観的な基準として定めたものではないとしている
[^9]: 2026年12月に、Claude Code（Sonnet）で1回実行した結果。単体試験、カバレッジの判定、文書の検査は、AI が実行して合格を確認した
