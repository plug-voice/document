# 実装計画: EM-300 Modbus TCP クライアント

**Branch**: `001-em300-modbus-client` | **Date**: 2026-12-19 | **Spec**: [spec.md](./spec.md)

## Summary

既存の抽象層 `src/tcp_port.h` の上に、`src/modbus_client.h` / `src/modbus_client.c` として Modbus TCP クライアントを実装する。
処理を 2 層に分ける。

- **フレーム層（通信しない純粋関数）**: 要求フレームの組み立て、応答フレームの解析、レジスタ値の物理値への換算。バッファと値だけを扱い、`tcp_port_*` を呼ばない。
- **クライアント層（通信する関数）**: 接続、要求の送信、応答の受信、失敗原因の分類、失敗後の接続の維持／切断。`tcp_port_*` だけを使う。フレーム層の関数を呼ぶ。

単体テストは `tests/` に置き、`tcp_port.h` を実装するスタブ（`tests/tcp_port_stub.c`）とリンクして PC 上で実行する。EM-300 も実ソケットも使わない。

## Technical Context

**Language/Version**: C11（`-std=c11 -Wall -Wextra -Werror`、既存 Makefile のとおり）

**Primary Dependencies**: `src/tcp_port.h` のみ（応答全体の待ち時間の計測のため `tcp_port_now_ms` を追加。標準ライブラリは `<stdint.h>`、`<stddef.h>`、`<stdbool.h>`、`<string.h>`）

**Storage**: N/A

**Testing**: `tests/test.h` の最小マクロ。`make test` で `tests/test_*.c` を実行。通信は `tests/tcp_port_stub.c` で差し替える

**Target Platform**: 実機（TCP/IP スタック用の `tcp_port` 実装）と PC（`tcp_port_posix.c`）。本機能のコードは OS 非依存

**Project Type**: 組み込みファームウェアのライブラリ（単一プロジェクト）

**Performance Goals**: 無応答の待ち時間は要求の送信完了から応答全体で 500 ms。各 `recv` の待ち時間の上限は `500 - 経過時間`（SC-004、スタブで検証）。確定したら接続を閉じる

**Constraints**: 動的メモリ禁止。応答なしの待ち時間は、要求の送信完了から応答全体で 500 ms（`tcp_port_now_ms` で経過時間を計る）。要求・応答フレームは固定長バッファ（最大 PDU は本機能の範囲で 12 バイト程度、応答は最大 6 レジスタ分で 21 バイト（9 + 2n）。余裕を見て 32 バイト）。エラーはすべて戻り値

**Scale/Scope**: EM-300 1 台、機能コード 0x03 / 0x04 / 0x06、レジスタ 0x0000〜0x0005 と 0x0100 のみ

**未解決事項（NEEDS CLARIFICATION）**: なし。判断が必要だった点は [research.md](./research.md) に決定と理由を記録した。

## Constitution Check

| 原則 | 判定 | 根拠 |
| --- | --- | --- |
| I. C11 と警告のエラー扱い | 合格 | 既存 `CFLAGS` をそのまま使う。新しいコードも警告なしでビルドする |
| II. 動的メモリを使わない | 合格 | クライアントは呼び出し側が確保した構造体を使い、バッファは固定長配列 |
| III. エラーは戻り値で返す | 合格 | 全公開関数が `mb_result_t` を返し、NULL などの引数を検査する |
| IV. OS 依存は抽象層の裏 | 合格 | `modbus_client.c` は `tcp_port.h` だけを include し、ソケット API を直接使わない |
| V. コメントと文書は日本語 | 合格 | コメント、文書とも日本語 |

README の「固定幅の型」「公開関数の単体テスト」は憲法の原則ではないが、本機能では両方を守る（固定幅型を使い、公開関数すべてにテストを書く）。

**設計後の再評価**: 合格。違反なし。Complexity Tracking は不要。

## Project Structure

### Documentation (this feature)

```text
specs/001-em300-modbus-client/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── modbus_client_api.md   # 公開 API の契約
└── tasks.md                    # /speckit-tasks で作成（本コマンドでは作らない）
```

### Source Code (repository root)

```text
src/
├── modbus_client.h        # 新規: 公開 API（フレーム層とクライアント層）
├── modbus_client.c        # 新規: 実装
├── tcp_port.h             # 既存: 変更（tcp_port_now_ms を追加）
└── tcp_port_posix.c       # 既存: 変更（tcp_port_now_ms の実装を追加）

tests/
├── tcp_port_stub.h        # 新規: スタブの制御 API（応答の仕込み、送信内容の取得、時刻の設定）
├── tcp_port_stub.c        # 新規: tcp_port.h の実装（テスト専用）
├── test_modbus_frame.c    # 新規: フレーム層（通信なし）のテスト
└── test_modbus_client.c   # 新規: クライアント層のテスト（スタブ使用）

Makefile                   # 変更: 上記 2 テストのリンク指定、アプリへの modbus_client.c 追加
```

**Structure Decision**: 単一プロジェクト。ヘッダ・実装は指示どおり `src/modbus_client.{h,c}` の 1 組とし、フレーム層とクライアント層は同じファイル内で関数を分ける（ファイルは分けない）。テストはフレーム層とクライアント層で別ファイルにする。フレーム層のテストは `tcp_port_stub.c` を使わないが、`modbus_client.c` が `tcp_port_*` を参照するため、リンクにはスタブが必要。

## Complexity Tracking

違反なし。記載事項なし。
