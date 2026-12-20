# 追加の調査：リリース後の仕様変更、テストのタスクの種類

- 調査日：2026年12月20日
- 対象：github/spec-kit の main（コミット ef49c03、2026年12月17日。v1.5.1 の後）と、公式ドキュメント（github.github.io/spec-kit）
- きっかけ：資料の公開後の、依頼者の質問と指摘
    - Spec Kit で開発し、リリース済みのプロジェクトがあり、spec.md や plan.md がすでにある。その仕様を変更したいときは、どうすればよいか
    - 品質ゲートの章で、constitution に書くとテストを先に書くという記述と、「単体テスト、結合テスト、E2E テストごとのフェーズはない」という記述が、矛盾して見える。作成されるテストのタスクは、単体テスト、結合テスト、E2E テストのどれなのか。どれでもよいのか
- 実行した環境：Spec Kit 1.5.1、Claude Code（モデルは sonnet）。資料の例（`spec-kit-study/sample/meter-gateway/`）とは別の実行で、結果はリポジトリに入れていない

## 1. リリース後の仕様変更

仕様の変更は、チームが決めた運用モデルに従って、新しい機能のフォルダか既存の spec.md に書き、その後は機能の追加と同じ順にコマンドを実行する。

| 原文 | 出典 |
| --- | --- |
| "Follow the team's chosen persistence convention when deciding whether to create a new feature directory or revise retained artifacts." | [How to evolve specifications in an existing project](https://github.github.io/spec-kit/how-to/evolving-specs.html) |
| "1. Write the intended contract in `spec.md`. Use `/speckit.specify` to create a new feature directory under `specs/`, or revise an existing spec. 2. Run `/speckit.plan` or revise `plan.md` to define the implementation approach. 3. Run `/speckit.tasks` or revise `tasks.md` to derive the work breakdown. 4. Run `/speckit.analyze` to report cross-artifact inconsistencies before implementation." | 同上 |
| "All persistence models use the same delivery/completeness process: specify -> plan -> tasks -> implement -> converge." | 同上 |
| "Distinguish a defect against agreed intent from a proposed change to that intent." | 同上 |
| Flow-forward spec："Create a new feature directory for new requirements"。Living spec："Edit `spec.md`; regenerate derived artifacts" | [How to persist specifications after delivery](https://github.github.io/spec-kit/how-to/persisting-specs.html) |
| "Spec Kit tracks the active feature by the feature directory recorded in `.specify/feature.json` (overridable with the `SPECIFY_FEATURE_DIRECTORY` environment variable)." "To point commands at a different feature, update `.specify/feature.json` (or set `SPECIFY_FEATURE_DIRECTORY`)." | [Spec-Driven Development Quickstart](https://github.github.io/spec-kit/quickstart.html) |

- `/speckit-specify` は、常に新しい機能のフォルダを作成し、`.specify/feature.json` にそのフォルダを書く（`templates/commands/specify.md`）
- `.specify/feature.json` は、`.specify/.gitignore` で Git の管理外になっている。リポジトリを複製した直後にはないので、既存のフォルダの文書を直すときは、先に作成する。ないまま `/speckit-plan` を実行すると、スクリプトが "ERROR: Feature directory not found. Set SPECIFY_FEATURE_DIRECTORY or run the specify command to create .specify/feature.json." で止まる（`scripts/bash/common.sh`。複製した直後のリポジトリで確認）
- `setup-plan.sh` は、plan.md がすでにあれば、テンプレートの複製を省く

### 実行：待ち時間の仕様を、2通りの方法で変更

資料の例を実行し終えたリポジトリ（T028 を実装した時点）を2つ複製し、同じ仕様変更を、2通りの方法で進めた。変更の内容は、応答がないと判断するまでの待ち時間を、500 ms の固定値から、アプリケーションが 100〜5000 ms の範囲で指定できる値にすること。指定しないときは 500 ms。

#### A. 新しい機能のフォルダに書く（Flow-forward spec）

specify、plan、tasks、implement、converge の順に実行した。

```text
/speckit-specify EM-300 が応答しないと判断するまでの待ち時間を、アプリケーションが指定できるように変更したい。リリース済みの Modbus TCP クライアントの仕様は specs/001-em300-modbus-client/spec.md にあり、待ち時間は 500 ms の固定値である。通信の遅い回線では 500 ms では足りないことがわかったので、アプリケーションが、待ち時間を 100〜5000 ms の範囲で指定できるようにする。指定しないときは、これまでと同じ 500 ms とする。待ち時間のほかの振る舞いは変えない。
```

```text
/speckit-plan リリース済みの src/modbus_client.h と src/modbus_client.c を変更する。待ち時間は modbus_client_t に持たせ、設定する関数を追加する。既存の関数の引数は変えない。単体テストは tests/ に追加し、tcp_port.h のスタブを使って、EM-300 なしで PC 上で実行する。
```

- `specs/002-configurable-response-timeout/` が作成された（8ファイル、561行、タスク16件）
- 新しい spec.md に「既存の仕様との関係」の節が作成され、001 の FR-010、SC-004 などのうち、待ち時間の固定値の部分だけを置き換える、と書かれた
- `specs/001-em300-modbus-client/` に差分はなかった。001 の spec.md には「500 ms の固定値」の記述が残る
- コードの変更は、`src/modbus_client.c`（+18行）、`src/modbus_client.h`（+11行）、`tests/test_modbus_timeout.c`（279行、新規）、`Makefile`（+3行）
- converge は、1回目で不足なしと報告した。`make test` は成功した

#### B. 既存の文書を直す（Living spec）

`.specify/feature.json` に `{"feature_directory": "specs/001-em300-modbus-client"}` を書いてから、次の順に実行した。

| 順 | プロンプト | 結果 |
| --- | --- | --- |
| 1 | コマンドなしで、spec.md の仕様の変更を依頼 | spec.md の33行を変更。FR-010 を修正し、FR-019 を追加。受け入れシナリオ 8〜10 を追加。Clarifications に「Session 2026-12-20」を追加 |
| 2 | `/speckit-plan 仕様の変更（無応答の待ち時間を、アプリケーションが指定できるようにする）に合わせて、計画を更新する。…` | plan.md、research.md、data-model.md、contracts/modbus_client_api.md、quickstart.md の5ファイルを更新。作り直さず、変更に関わる箇所を更新した |
| 3 | `/speckit-tasks` | 完了済みの T001〜T028 を残し、T029〜T035 の7件を Phase 8 として追記 |
| 4 | `/speckit-analyze` | CRITICAL と HIGH はなし。MEDIUM 2件、LOW 4件。ファイルの変更なし |
| 5 | `/speckit-implement` | チェックリストに未チェックの項目が4件あり、続行するかを尋ねた。続行を指示して実装 |
| 6 | `/speckit-converge` | HIGH 1件、LOW 1件を、T036、T037 として追記 |
| 7 | `/speckit-implement`、`/speckit-converge` | 追記されたタスクを実装し、2回目の converge で不足なし |

- 最終のタスクは37件。`make test` は成功した
- 変更後の仕様は、001 の spec.md の1か所にまとまる

1のプロンプト。

```text
specs/001-em300-modbus-client/spec.md の仕様を変更する。EM-300 が応答しないと判断するまでの待ち時間を、500 ms の固定値から、アプリケーションが指定できる値に変更する。通信の遅い回線では 500 ms では足りないことがわかったためである。アプリケーションは、待ち時間を 100〜5000 ms の範囲で指定できる。指定しないときは、これまでと同じ 500 ms とする。待ち時間のほかの振る舞いは変えない。変更するのは spec.md だけで、ほかの文書とコードは変更しない。
```

### 資料に書いたこと、書かなかったこと

- 10.4「仕様の変更」に、2通りの方法と、その後のコマンドの順序を、図 `spec-change` で書いた。図の件数は、上の実行の結果
- 不具合と仕様変更の区別（"Distinguish a defect against agreed intent …"）は、書いていない。バグ修正の手順は、資料で扱っていない
- 図のコマンドの列に、analyze は入れていない。任意のコマンドで、8章で説明している
- B の implement がチェックリストの未チェックの項目で続行を尋ねたことは、書いていない

## 2. テストのタスクの種類

テストのタスクは、求めたときだけ作成される。テストの種類（単体テスト、結合テスト、E2E テスト）は Spec Kit では決められておらず、plan で決めた種類のテストがタスクになる。

| 原文 | 出典 |
| --- | --- |
| "**Testing**: [e.g., pytest, XCTest, cargo test or NEEDS CLARIFICATION]" | [plan.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/plan-template.md) の Technical Context |
| "**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification." | [tasks.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md) |
| "IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only. The … command MUST replace these with actual tasks based on: User stories from spec.md … Feature requirements from plan.md …" | 同上 |
| "**Tests are OPTIONAL**: Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach." "Within each story: Tests (if requested) → Models → Services → Endpoints → Integration" | [tasks のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md) |
| "Run the repository's established unit and integration test suites." | [How to adopt Spec Kit in an existing project](https://github.github.io/spec-kit/how-to/existing-projects.html) の、constitution を作成するプロンプトの例 |

- tasks.md のテンプレートのテストのタスクは、ユーザーストーリーごとの "Contract test for [endpoint]"、"Integration test for [user journey]" と、最後のフェーズの "Additional unit tests (if requested)"。これらは例で、実際のタスクは spec.md と plan.md から作成される
- フェーズは、Setup、Foundational、ユーザーストーリーごと、Polish。テストの種類ごとのフェーズはなく、テストのタスクは、ユーザーストーリーのフェーズの中に、実装のタスクより前に置かれる
- 資料の例の plan.md の Testing は「`tests/test.h` の最小マクロ。`make test` で `tests/test_*.c` を実行。通信は `tests/tcp_port_stub.c` で差し替える」で、作成されたテストのタスク（US1 は T009、T010）は、単体テストだった

### 実行：plan で、単体テストと結合テストを求める

3つの機能に分けた実行（`08_…md`）の、機能2の spec.md を作成した時点を複製し、plan のプロンプトで2種類のテストを求めた。

```text
/speckit-plan 追加済みの src/modbus_client.h と src/modbus_client.c に、読み出しの関数を追加する。フレームの組み立てと解析は、通信をしない関数に分ける。テストは2種類を書く。単体テストは tests/ に追加し、tcp_port.h のスタブを使う。結合テストは tests/integration/ に追加し、PC 上で EM-300 を模擬する TCP サーバーを起動して、tcp_port_posix.c を通して実際に通信する。
```

- plan.md の Testing に、「`make test`（単体）、`make test-integration`（結合）」と書かれた
- tasks.md（26件）では、ユーザーストーリーごとに、単体テストと結合テストのタスクが、実装のタスクより前に置かれた

| ユーザーストーリー | 単体テスト | 結合テスト | 実装 |
| --- | --- | --- | --- |
| US1 | T006、T007 | T008 | T009〜T013 |
| US2 | T014、T015 | T016 | T017〜T019 |
| US3 | T020 | T021 | T022 |

- T005 は、EM-300 を模擬する TCP サーバーの作成（Foundational のフェーズ）

### 実行：plan で、単体テストと E2E テストを求める

同じ時点（機能2の spec.md を作成した時点）を別に複製し、plan のプロンプトで、単体テストと E2E テストを求めた。

```text
/speckit-plan 追加済みの src/modbus_client.h と src/modbus_client.c に、読み出しの関数を追加する。フレームの組み立てと解析は、通信をしない関数に分ける。テストは2種類を書く。単体テストは tests/ に追加し、tcp_port.h のスタブを使う。E2E テストは tests/e2e/ に追加し、ビルドしたゲートウェイの実行ファイル build/meter-gateway を起動して、PC 上で EM-300 を模擬する TCP サーバーから計測値を読み出し、実行ファイルが出力するログを確認する。
```

- plan.md の Testing に、「`tests/test.h` + `make test`（単体）、`make e2e`（E2E、新設）」と書かれた
- tasks.md（30件）では、ユーザーストーリーごとに、単体テストと E2E テストのタスクが、実装のタスクより前に置かれた

| ユーザーストーリー | 単体テスト | E2E テスト | 実装 |
| --- | --- | --- | --- |
| US1 | T009、T010 | T011 | T012〜T017 |
| US2 | T018、T019 | T020 | T021〜T023 |
| US3 | T024 | T025 | T026、T027 |

- T007 は模擬サーバー（`tests/e2e/mock_em300.py`）、T008 は E2E のスクリプト（`tests/e2e/run_e2e.sh`）の枠組みの作成（Foundational のフェーズ）
- 結合テストと E2E テストの実行は、plan と tasks までで、implement は実行していない

### 資料に書いたこと、書かなかったこと

- 9.2 を、「テストのタスク」（求めたときだけ作成され、種類は plan で決める。図 `test-kinds`）と「テストの順序」（実装のタスクより前に置かれ、Red と Green に当たる。図 `test-first`）の2節に分けた
- 「単体テスト、結合テスト、E2E テストごとのフェーズはない」という文は、消した。「サポートしていない」と読まれた
- 図 `test-kinds` は、例（単体テスト）と、上の2つの実行（単体テストと結合テスト、単体テストと E2E テスト）の US1 のタスクを並べた
