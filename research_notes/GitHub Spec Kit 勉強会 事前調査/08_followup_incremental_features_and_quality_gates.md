# 追加の調査：機能を少しずつ追加する進め方、テストと品質ゲート

- 調査日：2026年12月20日
- 対象：github/spec-kit の main（コミット ef49c03、2026年12月17日。v1.5.1 の後）と、公式ドキュメント（github.github.io/spec-kit）
- きっかけ：資料の公開後の、依頼者の2つの指摘
    - 大きな機能は、最初から全体の仕様を作成せず、小さな機能を実装までやりきってから、仕様を付け足して繰り返したい。その流れが資料から読み取れない
    - テストと品質ゲートについて、Spec Kit が標準で行うことと、ユーザーが追加することが読み取れない（何もしなくても TDD で進むのか。Red、Green、Refactor で進むのか。単体テスト、結合テスト、E2E テストを行うのか。AI レビュー、lint、静的解析、ビルド確認を標準でサポートしているのか）
- 実行した環境：Spec Kit 1.5.1、Claude Code（モデルは sonnet）。資料の例（`spec-kit-study/sample/meter-gateway/`）とは別の実行で、結果はリポジトリに入れていない

## 1. 機能を少しずつ追加する進め方

小さな機能を実装までやりきり、次の機能の仕様を付け足して繰り返す進め方は、Spec Kit の基本の流れである。

| 原文 | 出典 |
| --- | --- |
| "Create a constitution once per project and repeat the remaining steps for each feature." | [github/spec-kit の README](https://github.com/github/spec-kit) |
| "Iterative Enhancement ("Brownfield") … Add features iteratively" | [How to understand Spec-Driven Development](https://github.github.io/spec-kit/how-to/sdd.html) |
| "Aim for slices that are independently testable — implementing just one should leave you with something demonstrable." | [How to break a large feature into smaller specifications](https://github.github.io/spec-kit/how-to/spec-of-specs.html) |
| "For each slice, write one line of intent and an explicit scope boundary (what is in, what is deferred to a sibling slice)." | 同上 |
| "The roadmap is deliberately shallow: it names and orders the sub-features but does **not** design them. The design happens when each slice runs through its own `/speckit.specify`." | 同上 |

### 実行：例のドライバを3つの機能に分けて追加

constitution を作成した時点のプロジェクトから、機能ごとに specify、plan、tasks、implement、converge を順に実行した。

| 機能 | フォルダ | タスク | テスト | `modbus_client.c` | 文書 |
| --- | --- | --- | --- | --- | --- |
| 1. 接続と切断 | `specs/001-em300-connect/` | 20件 | 9件 | 88行 | 482行 |
| 2. 計測値の読み出し | `specs/002-em300-read-measurements/` | 26件（converge が1件追記） | 33件 | 293行 | 584行 |
| 3. 計測周期の読み書き | `specs/003-em300-measurement-period/` | 28件 | 52件 | 492行 | 546行 |

- `make test` は、機能を追加するたびに、すべて成功した
- 各機能の spec.md のユーザーストーリーは3件
- 機能3は、1回目の converge で不足なしと報告された

specify のプロンプト（機能2）。追加済みの範囲と、後の機能で追加する範囲を書いた。

```text
/speckit-specify EM-300 から計測値を読み出せるようにしたい。EM-300 への接続と切断は、追加済みである。ゲートウェイのアプリケーションが、電圧、電流、有効電力、積算電力量を読み出せるようにする。EM-300 が例外応答を返したときと、応答がないときは、アプリケーションが原因を区別できるようにする。通信仕様は docs/em300-modbus-tcp.md にある。計測周期の読み書きは、この機能には含めず、後の機能で追加する。
```

plan のプロンプト（機能2）。

```text
/speckit-plan 追加済みの src/modbus_client.h と src/modbus_client.c に、読み出しの関数を追加する。フレームの組み立てと解析は、通信をしない関数に分ける。単体テストは tests/ に追加し、tcp_port.h のスタブを使って、EM-300 なしで PC 上で実行する。
```

## 2. テストと品質ゲート：標準のコマンドが行うこと

| 項目 | 標準の扱い | 原文 | 出典 |
| --- | --- | --- | --- |
| 公式が品質ゲートと呼ぶもの | clarify、checklist、analyze の3つ。対象は文書 | "The clarify, checklist, and analyze commands are quality gates you add for anything with meaningful ambiguity." | [Agentic SDD](https://github.github.io/spec-kit/reference/agentic-sdd.html) |
| 計画と原則の照合 | plan の Constitution Check | "GATE: Must pass before Phase 0 research. Re-check after Phase 1 design." | [plan-template.md](https://github.com/github/spec-kit/blob/main/templates/plan-template.md) |
| テストのタスク | 任意。求めたときだけ作成 | "**Tests are OPTIONAL**: Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach." | [tasks のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md) |
| テストと実装の順序 | テストのタスクを含むときは、実装の前 | "Tests (if included) MUST be written and FAIL before implementation" | [tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md) |
| implement での順序 | テストのタスクを先に実行するよう指示される | "Follow TDD approach: Execute test tasks before their corresponding implementation tasks" | [implement のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md) |
| implement の完了時 | テストの成功を確認するよう指示される | "Validate that tests pass and coverage meets requirements" | 同上 |
| リファクタリング | テストごとの段階はない。最後のフェーズのタスクの例にある | "Code cleanup and refactoring" | tasks-template.md |
| テストの種類ごとのフェーズ | ない。フェーズは、Setup、Foundational、ユーザーストーリーごと、Polish | "Contract test for [endpoint]"、"Integration test for [user journey]"、"Additional unit tests (if requested)" は、タスクの例 | tasks-template.md |
| コードと文書の照合 | converge。照合するのは、文書と constitution に書かれたことだけ | "sole source of intent (with the constitution as governing constraints)"、"do not infer scope beyond what the artifacts define" | [converge のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md) |
| converge の後 | レビューとプルリクエストへ進む | "On `converged`: recommend proceeding to review / opening a PR." | 同上 |
| ビルド確認、lint、静的解析、コードレビュー | 実行するコマンドも、手順の記述もない | implement、converge の定義に該当する記述なし | 同上 |
| constitution の原則の例 | テスト駆動開発を必須とする原則 | "III. Test-First (NON-NEGOTIABLE) … Red-Green-Refactor cycle strictly enforced" | [constitution-template.md](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md) |
| Spec Kit 自身の開発 | テスト、lint、コードスキャンは GitHub Actions | "conventional GitHub Actions run Python tests and Ruff, Markdown linting for documentation and ShellCheck for shell scripts, and CodeQL on PRs and pushes to `main`. Agentic convergence complements those independent checks." | [How Spec Kit Develops Spec Kit: An Agentic SDLC](https://github.github.io/spec-kit/guides/agentic-sdlc.html) |
| 品質ゲートの追加 | 拡張機能 | "Add a command, quality gate, or complete process → Extension" | github/spec-kit の README |

拡張機能のフックは、コマンドの前後（before_／after_ の specify、plan、tasks、implement、analyze、checklist、clarify、constitution、converge）に、別のコマンドを実行する。`optional: false` のフックは、確認なしで実行される（[Extensions Overview](https://github.github.io/spec-kit/extensions/overview.html)）。

## 3. 実行：テストを先に書いて失敗を確認したか

1 の3つの機能について、Claude Code の会話の記録から、ツールの呼び出しの順序を確かめた。tasks.md には、3つとも、テストを先に書いて実装前に失敗を確認する、と書かれていた。

| 機能 | implement での順序 | 失敗の確認 |
| --- | --- | --- |
| 1. 接続と切断 | テストと実装を同じ手順で作成 | なし |
| 2. 計測値の読み出し | 骨組み → テスト → `make test` で失敗（FAIL 553行）→ 実装 → 成功 | あり |
| 3. 計測周期の読み書き | 実装 → テスト | なし |

テストを先に作成して失敗を確認したのは、3つのうち1つだった。

### 対照：plan のプロンプトでテストに触れない場合

機能1を追加した時点から、機能2を、plan のプロンプトから単体テストの文を除いて実行した。

- plan が、既存のテストと README の決まりから、単体テストを定めた
- tasks.md に、テストのタスクが作成された。tasks の報告：「仕様書は単体テストを明示していないが、plan.md と quickstart.md が…単体テストを定めており、README の決まりも…」
- 既存のテストがあるプロジェクトでは、プロンプトで求めなくても、テストのタスクが作成されることがある。資料には書いていない（1回の実行の結果で、原文の決まりとは別の動き）

## 4. 実行：constitution に原則を追加した場合

機能1を追加した時点から、次の準備をして、機能2を実行した。plan のプロンプトでは、テストに触れていない。

- Makefile に `make lint` を追加（clang-tidy の `clang-analyzer-*`。警告はエラー扱い）。追加した時点で、`make lint` は成功
- README の「開発の決まり」に2項目を追加
- `/speckit-constitution` で、原則 VI と VII を追加

```text
/speckit-constitution README.md の「開発の決まり」に追加した2項目（公開関数を追加、変更するときは、テストを先に書き、失敗を確認してから実装する。変更を終える前に、make test と make lint を実行し、エラーと警告がないことを確認する）を、原則に追加する。ほかの原則は変えない。
```

| コマンド | 結果 |
| --- | --- |
| plan | Constitution Check に、VI と VII が「適合（手順で担保）」と書かれた |
| tasks | T001 が `make test` と `make lint` の基準の確認。ユーザーストーリーごとに、テストのタスクが実装のタスクの前。T024 が `make clean && make test`、T025 が `make lint`（憲法 VII） |
| implement | テストを先に作成し、`make test` で失敗（FAIL 92行）を確認してから実装した。`make test` と `make lint` は成功 |
| converge（1回目） | 「憲法 I〜VII は準拠。make clean && make test は全件通り、make lint は指摘なし」と報告。テストの不足1件（LOW）を T028 として追記 |
| implement、converge（2回目） | T028 を実装し、不足なし。タスクは28件 |

## 5. 実行：フックでコードレビューを追加

拡張機能を、`extension.yml` と `commands/run.md` の2ファイルで作成した。フックは `after_implement`、`optional: false`、コマンドは `speckit.review.run`（変更されたコードを、spec.md と constitution の原則に照らしてレビューし、機能のフォルダの `review.md` に指摘を書く）。

- `specify extension add --dev <path>` で導入すると、`.specify/extensions.yml` に登録され、スキル `speckit-review-run` が作成された
- `/speckit-implement` を実行すると、実装の後にレビューが実行され、`review.md`（LOW 2件）が作成された

## 6. 資料に書かなかったこと

- roadmap.md を先に作成する方法（spec-of-specs）。全体を先に単位に分ける方法で、依頼者の進め方（仕様を徐々に付け足す）と合わない
- ワークフロー機能（`specify workflow run speckit`。specify、plan、tasks、implement を、レビューのゲート付きで続けて実行する）
- コミュニティの拡張機能（review、tdd、gates、verify など）。Spec Kit のメンテナーが中身を審査しておらず、実行して確かめてもいない
- 3 の対照の結果と、5 の拡張機能の作成の手順
