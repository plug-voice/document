# 7. 開発の決まり

AI は、テストの進め方やコーディング規約も、書かれていなければ推測で決める。こうした開発の決まりは、機能ごとの仕様書や設計書ではなく、指示ファイル、スキル、`docs/` の文書に書く。機械で判定できる決まりは、機械で判定する。

## 7.1 毎回守る決まり

どの作業でも守る決まりは、指示ファイルに直接書く。指示ファイルは毎回読み込まれるので、短い決まりだけを書き、詳しい基準は `docs/coding-rules.md` と `docs/test-policy.md` に分ける。

サンプルの `AGENTS.md` は、テスト駆動開発で進めることなどのテストの決まりと、AI にさせないことを書いている。

```markdown
## テスト

- 単体テストは GoogleTest で書く
- 先にテストを追加し、失敗することを確認してから実装する
- テストの名前に、受け入れ基準の番号を入れる（例：`AC001_StopsAfter30LowLevels`）
- テストを通すために、期待値の変更やテストの無効化をしない

## してはならないこと

- `src/ipc/msg.h` を直接編集しない。`docs/task-messaging.md` の表を直し、`make msg` で生成し直す
- 仕様に `[要確認：` の印が残っている要件を、推測で実装しない
```

指示ファイルには、変わりにくい決まりだけを書く。指示ファイルの記述が古くなってコードと食い違うと、AI は古い記述のほうに従うことが多い。次の図は、指示ファイルとコードが食い違うプロジェクトで、AI に機能を追加させた研究の結果である。

<picture>
  <source media="(max-width: 600px)" srcset="img/stale-narrow.png 2x">
  <img src="img/stale.png" alt="指示ファイルには「出力には print を使う」と書かれているが、記述が古く、既存のコードは logging を使っている。この状態で機能の追加を依頼すると、AI は、90.1% の割合で、指示ファイルの古い記述に従った">
</picture>

<div class="supplement" markdown>

40のプロジェクトで、Claude Code と Codex CLI に機能を追加させ、古い記述に従った実行の割合を数えた研究である[^1]。

</div>

## 7.2 スキル

特定の作業でしか使わない手順は、指示ファイルに書かず、スキルに分ける。スキルは、作業の手順をまとめたフォルダで、AI はその作業をするときだけ読み込む[^2]。

サンプルでは、メッセージを追加、変更する手順を、スキル `add-message` にしている。スキルを置くフォルダは、AI ツールごとに決まっている。次は、サンプルの `SKILL.md` で、GitHub Copilot が読み込む `.github/skills/add-message/` に置いている。AI は、先頭の `description` を見て、このスキルを使うかどうかを決める。

```markdown
---
name: add-message
description: タスクの間で受け渡すメッセージを追加、変更する。メッセージの追加、項目の追加や型の変更を依頼されたときに使う。
---

# メッセージの追加と変更

1. `docs/task-messaging.md` のメッセージ一覧と、項目の表を直す。新しいメッセージの ID は、これまでに使った最大の値の次にする。メッセージを消しても、その ID はほかのメッセージに使わない
2. `make msg` を実行し、`src/ipc/msg.h` を生成し直す。`msg.h` は直接編集しない
3. `make docs-check` を実行し、`msg.h` が表と一致することを確認する
4. メッセージを送受信する機能の `plan.md` の「インターフェース」に、メッセージの名前を書く
```

## 7.3 機械による判定

指示ファイルやスキルに書いた決まりを、AI が必ず守るとは限らない[^3]。例外なく守らせたい決まりは、lint や CI で機械的に判定し、違反した変更はマージしない。

<picture>
  <source media="(max-width: 600px)" srcset="img/enforce-narrow.png 2x">
  <img src="img/enforce.png" alt="決まりを書く場所ごとの仕組みと守らせる強さ。指示ファイルは、AI が毎回読み込むが、AI が必ず守るとは限らない。スキルは、AI がその作業をするときだけ読み込み、AI が必ず守るとは限らない。lint と CI は、機械が判定して実行するので、例外なく守らせることができる">
</picture>

サンプルでは、決まりごとに、書く場所と判定の方法を次のように分けている。機械で判定できる決まりは、`make` のコマンドで判定し、プルリクエストのたびに CI で実行する。`make docs-check` は、文書を検査するコマンドである（8章）。判定できない決まりは、人がレビューで確認する。

<div class="wrap-first fit-narrow wrap-code" markdown>

| 決まり | 書く場所 | 判定 |
| --- | --- | --- |
| `msg.h` を直接編集せず、表から生成する | `AGENTS.md` | `make docs-check` |
| テストの名前に、受け入れ基準の番号を入れる | `AGENTS.md` | `make docs-check` |
| 単体テストの分岐カバレッジは 80% 以上[^4] | `docs/test-policy.md` | `make coverage` |
| インデント、括弧の位置、1行の長さ | `.clang-format` | `make format-check` |
| C の規格、コンパイラの警告 | `CMakeLists.txt` | ビルド |
| 先にテストを追加し、失敗を確認してから実装する | `AGENTS.md` | 人のレビュー |
| テストを通すために、期待値を変えない | `AGENTS.md` | 人のレビュー |
| 未確定の印が残っている要件を、推測で実装しない | `AGENTS.md` | 人のレビュー |
| ツールで判定できないコーディングの決まり | `docs/coding-rules.md` | 人のレビュー |

</div>

<div class="key-message" markdown>

毎回守る決まりは**指示ファイル**に、特定の作業の手順は**スキル**に書き、機械で判定できる決まりは**機械で判定**する。

</div>

[^1]: [Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix（arXiv 2610.30571）](https://arxiv.org/abs/2610.30571)。2026年10月。Python のプロジェクトで、320回実行した
[^2]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.1「なぜ設定ファイルが重要か」
[^4]: 80% は、[DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.5「品質目標の設定」の表12の設定例の値である。DS-930 は、この値を基準として定めてはいない
