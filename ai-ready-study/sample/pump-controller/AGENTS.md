# pump-controller

給水ポンプ制御装置のファームウェア。言語は C（C11）。RTOS のタスクとメッセージキューで構成する。

## 構成

- `specs/`：機能ごとの仕様（`spec.md`、`plan.md`、`tasks.md`）
- `docs/`：機能をまたぐ文書
- `src/`：ファームウェア。`src/ipc/msg.h` は生成物
- `tests/unit/`：単体テスト

## コマンド

- ビルド：`cmake -B build && cmake --build build`
- 単体テスト：`ctest --test-dir build --output-on-failure`
- カバレッジの判定：`make coverage`
- 文書の検査：`make docs-check`

## テスト

- 単体テストは GoogleTest で書く
- 先にテストを追加し、失敗することを確認してから実装する
- テストの名前に、受け入れ基準の番号を入れる（例：`AC001_StopsAfter30LowLevels`）
- テストを通すために、期待値の変更やテストの無効化をしない

## 読む文書

- タスクの間で送受信するメッセージを追加、変更するとき：`docs/task-messaging.md`
- テストの種類とカバレッジの基準を確認するとき：`docs/test-policy.md`
- C のコードを書くとき：`docs/coding-rules.md`
- 用語の意味を確認するとき：`docs/glossary.md`
- 設計で選んだことの理由を確認するとき：`docs/decisions/`

## してはならないこと

- `src/ipc/msg.h` を直接編集しない。`docs/task-messaging.md` の表を直し、`make msg` で生成し直す
- 仕様に `[要確認：` の印が残っている要件を、推測で実装しない
