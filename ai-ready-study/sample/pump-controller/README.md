# pump-controller

勉強会資料「AI-Ready」の例のプロジェクト。給水ポンプ制御装置のファームウェアに、空運転防止の機能を追加した状態である。文書の構造を示すための見本で、装置として動作するファームウェアではない。

| 置き場所 | 内容 |
| --- | --- |
| `AGENTS.md` | AI への指示。コマンド、テストの決まり、読む文書 |
| `.github/skills/add-message/` | メッセージを追加、変更する手順のスキル |
| `docs/` | 機能をまたぐ文書（タスク間通信仕様、コーディング規約、テスト方針、用語集、決定記録） |
| `specs/001-dry-run-protection/` | 機能ごとの仕様（`spec.md`、`plan.md`、`tasks.md`） |
| `src/`、`tests/unit/` | C のコードと、GoogleTest の単体テスト |
| `tools/` | 文書の検査と、`src/ipc/msg.h` の生成 |

## 実行

| コマンド | 内容 | 必要なもの |
| --- | --- | --- |
| `make test` | 単体テスト | CMake、C と C++ のコンパイラ、GoogleTest |
| `make coverage` | 分岐カバレッジの判定（80% 以上） | gcovr |
| `make docs-check` | 見出し、番号、未確定の印、生成物との一致の検査 | Node.js、Python 3 |
| `make format-check` | コードの整形の判定 | clang-format |
