# 7. 開発プロセスの文書

仕様書と設計書には、作るものを書く。テストの進め方やコーディング規約のような作り方の決まりも、書かれていなければ AI は推測で決める。そこで、作り方の決まりも文書に書き、機械で判定できる決まりは機械で判定する。

## 7.1 毎回守る決まり

どの作業でも守る決まりは、指示ファイルに直接書く。指示ファイルは毎回読み込まれるので、短い決まりだけを書き、詳しい基準は `docs/coding-rules.md` と `docs/test-policy.md` に分ける。サンプルの `AGENTS.md` は、試験の決まりと、AI にさせないことを書いている。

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

指示ファイルには、変わりにくい決まりだけを書く。指示ファイルの記述が古くなってコードと食い違うと、AI は古い記述のほうに従うことが多い。次の図は、Python のプロジェクトでの例である。

<picture>
  <source media="(max-width: 600px)" srcset="img/stale-narrow.png 2x">
  <img src="img/stale.png" alt="指示ファイルには「出力には print を使う」と書かれているが、記述が古く、既存のコードは logging を使っている。この状態で機能の追加を依頼すると、AI は、90.1% の割合で、指示ファイルの古い記述に従った">
</picture>

<div class="supplement" markdown>

指示ファイルの決まりと既存のコードが食い違う40のプロジェクトで、Claude Code と Codex CLI に機能を追加させ、どちらに従ったかを数えた研究の結果である[^7]。

</div>

## 7.2 テスト駆動開発

テストを先に書く進め方は、指示ファイルの決まりと、実装タスクの順序の両方に書く。上の `AGENTS.md` の「先にテストを追加し、失敗することを確認してから実装する」は、テスト駆動開発の決まりである。サンプルの `tasks.md` でも、テストを追加して失敗を確認する T001 を、処理を実装する T002 より前に置いている。

```markdown
- [x] T001 [FR-001] `tests/unit/test_dry_run.cpp` に、AC-001 と AC-002 のテストを追加し、AC-001 のテストが失敗することを確認する
- [x] T002 [FR-001] `src/pump/dry_run.c` に、水位下限値以下の通知を数えてポンプを停止する処理を実装する
```

## 7.3 スキル

特定の作業でしか使わない手順は、指示ファイルに書かず、スキルに分ける。スキルは、作業の手順をまとめたフォルダで、AI はその作業をするときだけ読み込む[^4]。サンプルでは、メッセージを追加、変更する手順を、スキル `add-message` にしている。次は、その `SKILL.md` である。

```markdown
---
name: add-message
description: タスクの間で受け渡すメッセージを追加、変更する。メッセージの追加、項目の追加や型の変更を依頼されたときに使う。
---

# メッセージの追加と変更

1. `docs/task-messaging.md` のメッセージ一覧と、項目の表を直す。新しいメッセージの ID は、一覧の最大の値の次にする。消したメッセージの ID は使わない
2. `make msg` を実行し、`src/ipc/msg.h` を生成し直す。`msg.h` は直接編集しない
3. `make docs-check` を実行し、`msg.h` が表と一致することを確認する
4. メッセージを送受信する機能の `plan.md` の「インターフェース」に、メッセージの名前を書く
```

## 7.4 機械による判定

指示ファイルやスキルに書いた決まりを、AI が必ず守るとは限らない[^5]。例外なく守らせたい決まりは、lint、CI、フックで機械的に判定し、違反した変更はマージしない。フックは、AI ツールが操作の前後に、決めたコマンドを自動で実行する仕組みである。

<picture>
  <source media="(max-width: 600px)" srcset="img/enforce-narrow.png 2x">
  <img src="img/enforce.png" alt="決まりを書く場所ごとの仕組みと守らせる強さ。指示ファイルは、AI が毎回読み込むが、AI が必ず守るとは限らない。スキルは、AI がその作業をするときだけ読み込み、AI が必ず守るとは限らない。lint、CI、フックは、機械が判定して実行するので、例外なく守らせることができる">
</picture>

サンプルでは、決まりごとに、書く場所と判定の方法を次のように分けている。機械で判定できる決まりは、`make` のコマンドで判定し、プルリクエストのたびに CI で実行する。`make docs-check` は、文書を検査するコマンドである（8章）。判定できない決まりは、人がレビューで確認する。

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

## 7.5 実装の結果

文書がある場合とない場合で、AI の実装がどう変わるのかを、サンプルで比べた。サンプルを実装の前の状態に戻し、それぞれ1回ずつ実装を依頼した[^9]。

文書のない場合は、`docs/`、`specs/`、`AGENTS.md` を消し、次の依頼をした。

```text
空運転防止の機能を実装してください。水位が低い状態がしばらく続いたら、ポンプを停止します。
```

文書のある場合は、次の依頼をした。

```text
specs/001-dry-run-protection/tasks.md の実装タスクを、T001 から順に実装してください。
```

<div class="fit-narrow wrap-code" markdown>

| 比べた点 | 文書なし | 文書あり |
| --- | --- | --- |
| 停止の条件 | 100 mm 未満が 5 秒。AI が決めた値 | 150 mm 以下が 3 秒。FR-001 の値 |
| 異常の後の運転の指令 | 受け付けて運転する。AI が決めた動作 | 受け付けない。FR-003 の動作 |
| 異常からの復帰 | 運転の指令で復帰する。AI が決めた動作 | 実装せず、FR-004 が決まっていないと報告した |
| テストの名前 | 番号がなく、どの動作を確認するテストかを仕様と照らし合わせられない | `AC001_` のような番号で始まり、6件の受け入れ基準と対応する |

</div>

文書のない場合、AI は値と動作を自分で決めた。文書のある場合は、仕様のとおりに実装し、決まっていない復帰の処理は実装しなかった。

<div class="key-message" markdown>

毎回守る決まりは**指示ファイル**に、特定の作業の手順は**スキル**に書き、機械で判定できる決まりは**機械で判定**する。サンプルでは、文書と決まりを渡すと、AI は値と動作を推測せずに実装した。

</div>

[^4]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.1「なぜ設定ファイルが重要か」
[^8]: 80% は、[DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.5「品質目標の設定」の表12の設定例の値である。DS-930 は、この値を基準として定めてはいない
[^9]: 2026年12月に、Claude Code（Sonnet）で、それぞれ1回実行した結果。文書のある場合の実装は、単体試験、カバレッジの判定、文書の検査に合格した
[^7]: [Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix（arXiv 2610.30571）](https://arxiv.org/abs/2610.30571)。2026年10月。Python のプロジェクトで、320回実行した
