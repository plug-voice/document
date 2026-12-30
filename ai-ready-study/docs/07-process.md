# 7. 開発プロセスの文書

仕様書と設計書には、何を作るのかを書く。テストの進め方やコーディング規約のような作り方の決まりも、書かれていなければ AI は推測で決める。そこで、作り方の決まりも文書に書き、例外なく守らせたい決まりは機械で強制する。

## 7.1 指示ファイル

どの作業でも守る決まりは、指示ファイルに直接書く。指示ファイルは毎回読み込まれるので、短い決まりだけを書く。詳しい基準は、6章の `docs/coding-rules.md` と `docs/test-policy.md` に分けている。例の `AGENTS.md` は、試験の決まりと、AI にさせないことを書いている。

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

例の `AGENTS.md` の「先にテストを追加し、失敗することを確認してから実装する」は、テスト駆動開発の決まりである。テスト駆動開発は、Red、Green、Refactor の3つの段階を繰り返す進め方である。

<picture>
  <source media="(max-width: 600px)" srcset="img/tdd-phases-narrow.png 2x">
  <img src="img/tdd-phases.png" alt="テスト駆動開発の3つの段階。Red：テストを追加し、失敗を確認する。Green：テストに合格する実装を書く。Refactor：動作を変えずに、コードを整理する。段階の間で、人がレビューする">
</picture>

この進め方は、実装タスクの順序にも表れている。例の `tasks.md` では、テストを追加して失敗を確認する T001 が、処理を実装する T002 より前にある。

```markdown
- [x] T001 [FR-001] `tests/unit/test_dry_run.cpp` に、AC-001 と AC-002 のテストを追加し、AC-001 のテストが失敗することを確認する
- [x] T002 [FR-001] `src/pump/dry_run.c` に、水位下限値以下の通知を数えてポンプを停止する処理を実装する
```

## 7.3 スキル

特定の作業でしか使わない手順は、指示ファイルに書かず、スキルに分ける。スキルは、作業の手順をまとめたフォルダで、AI はその作業をするときだけ読み込む[^4]。

## 7.4 強制

指示ファイルやスキルに書いた決まりを、AI が必ず守るとは限らない[^5]。例外なく守らせたい決まりは、lint、CI、フックで機械的に判定する。フックは、AI ツールが操作の前後に、決めたコマンドを自動で実行する仕組みである。

<picture>
  <source media="(max-width: 600px)" srcset="img/enforce-narrow.png 2x">
  <img src="img/enforce.png" alt="決まりを書く場所ごとの仕組みと守らせる強さ。指示ファイルは、AI が毎回読み込むが、AI が必ず守るとは限らない。スキルは、AI がその作業をするときだけ読み込み、AI が必ず守るとは限らない。lint、CI、フックは、機械が判定して実行するので、例外なく強制できる">
</picture>

例では、決まりを1つずつ、どこに書き、何で判定するのかを決めている。判定のコマンドは `make` にまとめているので、CI からも同じコマンドを実行できる。ツールで判定できる決まりは、ツールで判定する。判定できない決まりは、文書に書いて、人がレビューで確認する。

<div class="wrap-first fit-narrow wrap-code" markdown>

| 決まり | 書く場所 | 判定 |
| --- | --- | --- |
| 単体試験は GoogleTest で書く | `AGENTS.md` | 人のレビュー |
| 先にテストを追加し、失敗を確認してから実装する | `AGENTS.md` | 人のレビュー |
| 単体試験、結合試験、E2E 試験で確認すること | `docs/test-policy.md` | 人のレビュー |
| 単体試験の分岐カバレッジは 80% 以上[^8] | `docs/test-policy.md` | `make coverage` |
| C の規格、コンパイラの警告 | `CMakeLists.txt` | ビルド |
| インデント、括弧の位置、1行の長さ | `.clang-format` | `make format-check` |
| ツールで判定できないコーディングの決まりと理由 | `docs/coding-rules.md` | 人のレビュー |

</div>

<div class="key-message" markdown>

毎回守る決まりは**指示ファイル**に、特定の作業の手順は**スキル**に書く。例外なく守らせる決まりは、**機械で強制**する。

</div>

## 7.5 各社の実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 毎回守る決まりを、指示ファイルに短く書く | DS-930 は、`AGENTS.md` の例に、テストのコマンド、テストを先に書くこと、AI にさせないことを書いている[^1]。長さの目安は200行未満としている[^2] |
| テスト駆動開発の決まりを書く | VS Code のドキュメントは、指示ファイルに書く決まりの例を示している[^3]。失敗を確認してから実装すること、テストを通すために期待値を変えないことなどである |
| 特定の作業の手順を、スキルに分ける | DS-930 は、複数の手順からなる作業を、必要なときだけ読み込まれる手順書に分けるとしている[^2] |
| 例外なく守らせる決まりを、機械で強制する | DS-930 は、機械で判定できることを、フックや CI などで自動で強制するとしている[^6] |
| ツールで強制する決まりを、指示ファイルに重ねて書かない | VS Code のドキュメントが勧めている[^7] |

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」の AGENTS.md の例
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.2「運用上の原則」
[^3]: [Practice test-driven development with AI（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide)
[^4]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.1「なぜ設定ファイルが重要か」
[^6]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」
[^7]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)。「Don't duplicate rules enforced by formatters or linters.」
[^8]: 80% は、[DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.5「品質目標の設定」の表12の設定例の値。DS-930 は、数値を客観的な基準として定めたものではないとしている
