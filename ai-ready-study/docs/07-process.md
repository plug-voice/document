# 7. 開発プロセスの文書

開発の進め方の決まりは、AI に読ませる文書に書き、例外なく守らせるものは機械で強制する。

## 7.1 指示ファイル

テストの進め方などの毎回守る決まりは、指示ファイルに書く。DS-930 は、`AGENTS.md` の例を示している[^1]。

```markdown
## 構成・コマンド
- テスト：[例：pytest / npm test]（変更後に実行する）

## テスト・品質
- 機能の追加・変更では、先にテストを書き、失敗することを確かめてから実装する（テスト駆動開発）
- テストの名前又はコミットに要件 ID（[例：REQ-001]）を記載し、要件とテストの対応を追えるようにする

## してはならないこと
- 人間が期待結果を確定したテストを変更する（変更が必要と考える場合は理由を報告する）
```

DS-930 は、指示ファイルの長さの目安を200行未満としている[^2]。

## 7.2 テスト駆動開発

テスト駆動開発で進めるときは、段階ごとの決まりを指示ファイルに書く。テスト駆動開発は、3つの段階を繰り返して進める。

<picture>
  <source media="(max-width: 600px)" srcset="img/tdd-phases-narrow.png 2x">
  <img src="img/tdd-phases.png" alt="テスト駆動開発の3つの段階。Red：テストを追加し、失敗を確認する。Green：テストに合格する実装を書く。Refactor：動作を変えずに、コードを整理する。段階の間で、人がレビューする">
</picture>

VS Code のドキュメントは、プロジェクト全体の指示ファイルに書く決まりの例を示している[^3]。

```markdown
* Work on one agreed behavior at a time.
* In the red phase, add a test and confirm the expected failure before
  implementing behavior.
* Do not weaken assertions, skip tests, or change expected values solely
  to make tests pass.
* Run focused tests and the related suite after implementation changes.
  Report failures, skipped tests, and checks that could not run.
* Stop for review between red, green, and refactor phases.
```

## 7.3 スキル

特定の作業の手順は、スキルに書く。スキルは、手順をまとめたフォルダで、AI がその作業をするときだけ読み込む[^4]。

DS-930 は、複数の手順からなる作業を、必要なときだけ読み込まれるスキルなどの手順書に分けるとしている[^2]。

## 7.4 強制

AI は指示ファイルの決まりを必ず守るとは限らないので、例外なく守らせる決まりは機械で強制する[^5]。DS-930 は、機械で判定できることをフックや CI などで自動で強制するとしている[^6]。フックは、AI ツールが操作の前後に決めたコマンドを自動で実行する仕組みである。

<picture>
  <source media="(max-width: 600px)" srcset="img/enforce-narrow.png 2x">
  <img src="img/enforce.png" alt="決まりを書く場所ごとの仕組みと守らせる強さ。指示ファイルは、AI が毎回読み込むが、AI が必ず守るとは限らない。スキルは、AI がその作業をするときだけ読み込み、AI が必ず守るとは限らない。lint、CI、フックは、機械が判定して実行するので、例外なく強制できる">
</picture>

整形ツールや lint で強制する決まりは、指示ファイルに重ねて書かない[^7]。

## 7.5 本資料の整理

例では、決まりごとに書く場所と判定の手段を決めている。

<div class="wrap-first fit-narrow wrap-code" markdown>

| 決まり | 書く場所 | 判定 |
| --- | --- | --- |
| ビルドと単体試験のコマンド。単体試験は GoogleTest で書く | `AGENTS.md` | 人のレビュー |
| 先にテストを追加し、失敗を確認してから実装する | `AGENTS.md` | 人のレビュー |
| 単体試験、結合試験、E2E 試験で確認すること | `docs/test-policy.md` | 人のレビュー |
| 単体試験の分岐カバレッジは 80% 以上[^8] | `docs/test-policy.md` | `make coverage` |
| C の規格、コンパイラの警告 | `CMakeLists.txt` | ビルド |
| インデント、括弧の位置、1行の長さ | `.clang-format` | `make format-check` |
| ツールで判定できないコーディングの決まりと理由 | `docs/coding-rules.md` | 人のレビュー |

</div>

`AGENTS.md` には、試験の決まりと文書を読む条件を書いている。

```markdown
## 試験

- 単体試験は GoogleTest で書く
- 先にテストを追加し、失敗することを確認してから実装する
- テストの名前に、受け入れ基準の番号を入れる（例：`AC001_StopsAfter3s`）
- テストを通すために、期待値の変更やテストの無効化をしない

## 読む文書

- タスクの間で送受信するメッセージを追加、変更するとき：`docs/task-messaging.md`
- 試験の種類とカバレッジの基準を確認するとき：`docs/test-policy.md`
- C のコードを書くとき：`docs/coding-rules.md`
- 用語の意味を確認するとき：`docs/glossary.md`
```

<div class="key-message" markdown>

毎回守る決まりは**指示ファイル**に、特定の作業の手順は**スキル**に書く。例外なく守らせる決まりは、**機械で強制**する。

</div>

[^1]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」の AGENTS.md の例。一部の行を抜き出した
[^2]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.2「運用上の原則」
[^3]: [Practice test-driven development with AI（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agents/guides/test-driven-development-guide)
[^4]: [Use Agent Skills in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/agent-skills)
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.1「なぜ設定ファイルが重要か」
[^6]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」
[^7]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)。「Don't duplicate rules enforced by formatters or linters.」
[^8]: 80% は、[DS-930](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.5「品質目標の設定」の表12の設定例の値。DS-930 は、数値を客観的な基準として定めたものではないとしている
