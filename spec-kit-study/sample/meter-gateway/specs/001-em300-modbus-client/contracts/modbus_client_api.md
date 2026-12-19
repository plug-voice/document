# 契約: `src/modbus_client.h` の公開 API

実装前の設計であり、シグネチャは tasks 段階で変えうる。全関数は引数に NULL があれば `MB_ERR_ARG` を返し、通信しない。

## 定数

| 名前 | 値 | 意味 |
| --- | --- | --- |
| `MB_RESPONSE_TIMEOUT_MS` | 500 | 要求の送信完了から、応答の全体を受信するまでの待ち時間（固定） |
| `MB_CONNECT_TIMEOUT_MS` | 3000 | 接続の待ち時間 |
| `MB_UNIT_ID` | 1 | ユニット ID |
| `MB_INTERVAL_MIN_MS` / `MB_INTERVAL_MAX_MS` | 100 / 10000 | 計測周期の範囲 |
| `MB_FRAME_MAX` | 32 | フレーム用バッファの大きさ |

## フレーム層（通信しない。`tcp_port_*` を呼ばない）

```c
/* 要求を buf に書き、書いた長さを *out_len に返す。buf_len が足りなければ MB_ERR_ARG。 */
mb_result_t mb_build_read_request(uint8_t *buf, size_t buf_len, uint16_t tid,
                                  uint8_t function, uint16_t addr, uint16_t count,
                                  size_t *out_len);   /* function は 0x03 か 0x04、count は 1〜125 */
mb_result_t mb_build_write_request(uint8_t *buf, size_t buf_len, uint16_t tid,
                                   uint16_t addr, uint16_t value, size_t *out_len);

/* MBAP ヘッダ 7 バイトを検査し、後続のバイト数（ユニット ID の次から）を返す。
 * プロトコル ID が 0 でない、または長さがバッファに入らない・2 未満なら MB_ERR_BAD_RESPONSE。 */
mb_result_t mb_parse_header(const uint8_t *hdr, uint16_t *out_tid, size_t *out_rest_len);

/* 応答全体（ヘッダ + 本体）を検査する。
 * 正常な読み出しなら、レジスタ値を regs（count 個）に入れる。値の範囲は検査しない。
 * 例外応答（機能コード = 要求 | 0x80、長さ 3、例外コード 0x01〜0x04）なら MB_ERR_EXCEPTION を返し、
 * *out_exception に例外コードを入れる。
 * トランザクション ID・プロトコル ID・長さ・ユニット ID・機能コード・バイト数、書き込みのアドレス・値の
 * いずれかの不一致、および未定義の例外コードは MB_ERR_BAD_RESPONSE。失敗時、regs は変更しない。 */
mb_result_t mb_parse_read_response(const uint8_t *frame, size_t len, uint16_t tid,
                                   uint8_t function, uint16_t count,
                                   uint16_t *regs, uint8_t *out_exception);
mb_result_t mb_parse_write_response(const uint8_t *frame, size_t len, uint16_t tid,
                                    uint16_t addr, uint16_t value, uint8_t *out_exception);

/* レジスタ値の換算。regs[0..5] は入力レジスタ 0x0000〜0x0005。 */
void mb_decode_measurements(const uint16_t regs[6], mb_measurements_t *out);
```

## クライアント層（`tcp_port_*` を使う）

```c
void        modbus_client_init(modbus_client_t *c);            /* 状態を DISCONNECTED にする */
mb_result_t modbus_client_connect(modbus_client_t *c, const char *ip, uint16_t port);
void        modbus_client_disconnect(modbus_client_t *c);
uint8_t     modbus_client_last_exception(const modbus_client_t *c);

mb_result_t modbus_client_read_measurements(modbus_client_t *c, mb_measurements_t *out);
                                         /* 入力レジスタ 0x0000 から 6 個を 1 要求で読む */
mb_result_t modbus_client_read_interval(modbus_client_t *c, uint16_t *out_ms);
mb_result_t modbus_client_write_interval(modbus_client_t *c, uint16_t ms);
                                         /* 範囲外は送信せず MB_ERR_ARG */
```

## 振る舞いの保証

- 1 回の呼び出しで、要求 1 つの送信と応答 1 つの受信（または無応答の確定）まで終えて戻る（FR-012）。
- 自動で再接続・再試行をしない（FR-013）。
- 応答なし（送信完了から 500 ms 以内に応答の全体を受信できない）・切断・不正な応答のときは接続を閉じ、以降は呼び出し側が再接続するまで `MB_ERR_DISCONNECTED`（通信しない）。例外応答と入力の誤りでは接続を維持する。遅れた応答の読み捨てはしない。
- 書き込み（`write_interval`）が `MB_ERR_NO_RESPONSE` または `MB_ERR_DISCONNECTED` のときは、書き込まれたかどうかは不明。呼び出し側は再接続後に `read_interval` で確認できる。
- `modbus_client_read_interval` は、読み出した値が範囲外でもそのまま返す。
- `modbus_client_last_exception` は、直近が例外応答のときだけ 0x01〜0x04 を返し、それ以外は 0 を返す。
- どの失敗でも、`modbus_client_t` は未定義状態にならない。`DISCONNECTED` なら再度 `modbus_client_connect` で復帰できる（FR-014、SC-005）。
- 失敗時、出力引数（`out` など）は変更しない（一部だけ受信できた場合も）。
- `modbus_client_t` は 1 つのスレッドから使う。

## 抽象層への追加（`src/tcp_port.h`）

```c
/* 単調増加のミリ秒。応答全体の待ち時間（500 ms）の計測に使う。差は符号なしの引き算で求める。 */
uint32_t tcp_port_now_ms(void);
```

## 要件との対応

| 要件 | 担当 |
| --- | --- |
| FR-001 | `modbus_client_connect` / `disconnect` |
| FR-002〜005 | `modbus_client_read_measurements`、`mb_decode_measurements` |
| FR-006, 007 | `read_interval`, `write_interval` |
| FR-008 | `write_interval` の範囲検査 |
| FR-009〜011 | `mb_result_t`、`modbus_client_last_exception` |
| FR-010 | `MB_RESPONSE_TIMEOUT_MS` と `TCP_ERR_TIMEOUT` の対応 |
| FR-012 | 同期呼び出し |
| FR-013, 014 | 状態遷移（data-model.md） |
| FR-015 | `mb_parse_*` の検査 |
| FR-016, 017, 018 | 出力引数を変更しない、範囲外の読み出し値をそのまま返す、書き込みの結果不明 |
