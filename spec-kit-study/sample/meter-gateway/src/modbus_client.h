/* EM-300 用 Modbus TCP クライアント。
 * フレーム層（mb_*、通信しない）とクライアント層（modbus_client_*、tcp_port.h を使う）からなる。
 * modbus_client_t は 1 つのスレッドから使うこと（スレッド安全ではない）。 */
#ifndef MODBUS_CLIENT_H
#define MODBUS_CLIENT_H

#include <stddef.h>
#include <stdint.h>

#include "tcp_port.h"

#define MB_RESPONSE_TIMEOUT_MS 500U  /* 送信完了から応答全体を受信するまでの待ち時間 */
#define MB_CONNECT_TIMEOUT_MS 3000U  /* 接続の待ち時間 */
#define MB_UNIT_ID 1U                /* ユニット ID */
#define MB_INTERVAL_MIN_MS 100U      /* 計測周期の下限 */
#define MB_INTERVAL_MAX_MS 10000U    /* 計測周期の上限 */
#define MB_FRAME_MAX 32U             /* フレーム用バッファの大きさ */

/* 通信結果 */
typedef enum {
    MB_OK = 0,
    MB_ERR_ARG,          /* 入力の誤り（通信しない） */
    MB_ERR_CONNECT,      /* 接続失敗 */
    MB_ERR_DISCONNECTED, /* 切断（または接続が閉じられている） */
    MB_ERR_EXCEPTION,    /* 例外応答（コードは modbus_client_last_exception） */
    MB_ERR_NO_RESPONSE,  /* 応答なし */
    MB_ERR_BAD_RESPONSE  /* 不正な応答 */
} mb_result_t;

/* 計測値（固定小数点の整数） */
typedef struct {
    uint16_t voltage_dv; /* 0.1 V 単位 */
    uint16_t current_ca; /* 0.01 A 単位 */
    int32_t power_w;     /* 1 W 単位（負あり） */
    uint32_t energy_cwh; /* 0.01 kWh 単位 */
} mb_measurements_t;

typedef enum {
    MB_STATE_DISCONNECTED = 0,
    MB_STATE_CONNECTED
} mb_state_t;

/* クライアント（呼び出し側が確保する） */
typedef struct {
    tcp_conn_t conn;
    mb_state_t state;
    uint16_t next_tid;      /* 次の要求のトランザクション ID */
    uint8_t last_exception; /* 直近が例外応答のときだけ 0x01〜0x04、それ以外は 0 */
} modbus_client_t;

/* ---- フレーム層（通信しない） ---- */

/* 読み出し要求（function は 0x03 か 0x04、count は 1〜125）を buf に書き、長さを *out_len に返す。 */
mb_result_t mb_build_read_request(uint8_t *buf, size_t buf_len, uint16_t tid,
                                  uint8_t function, uint16_t addr, uint16_t count,
                                  size_t *out_len);
/* 書き込み要求（機能コード 0x06）を buf に書き、長さを *out_len に返す。 */
mb_result_t mb_build_write_request(uint8_t *buf, size_t buf_len, uint16_t tid,
                                   uint16_t addr, uint16_t value, size_t *out_len);

/* MBAP ヘッダ 7 バイトを検査し、トランザクション ID と後続のバイト数
 * （ユニット ID の次から）を返す。プロトコル ID ≠ 0、長さが 2 未満、
 * またはバッファに入らない場合は MB_ERR_BAD_RESPONSE。 */
mb_result_t mb_parse_header(const uint8_t *hdr, uint16_t *out_tid, size_t *out_rest_len);

/* 読み出し応答全体を検査する。正常なら regs に count 個入れる。
 * 例外応答は MB_ERR_EXCEPTION（*out_exception に例外コード）。
 * 不一致や未定義の例外コードは MB_ERR_BAD_RESPONSE。失敗時 regs は変更しない。 */
mb_result_t mb_parse_read_response(const uint8_t *frame, size_t len, uint16_t tid,
                                   uint8_t function, uint16_t count,
                                   uint16_t *regs, uint8_t *out_exception);
/* 書き込み応答全体を検査する（アドレスと値の一致を含む）。 */
mb_result_t mb_parse_write_response(const uint8_t *frame, size_t len, uint16_t tid,
                                    uint16_t addr, uint16_t value, uint8_t *out_exception);

/* 入力レジスタ 0x0000〜0x0005 の値を計測値に換算する。NULL なら何もしない。 */
void mb_decode_measurements(const uint16_t regs[6], mb_measurements_t *out);

/* ---- クライアント層 ---- */

/* 状態を DISCONNECTED にする。 */
void modbus_client_init(modbus_client_t *c);
/* 接続する。接続済みなら先に切断する。TCP_OK 以外はすべて MB_ERR_CONNECT。 */
mb_result_t modbus_client_connect(modbus_client_t *c, const char *ip, uint16_t port);
/* 切断する。未接続でも安全。 */
void modbus_client_disconnect(modbus_client_t *c);
/* 直近が例外応答のときだけ 0x01〜0x04、それ以外（NULL を含む）は 0。 */
uint8_t modbus_client_last_exception(const modbus_client_t *c);

/* 入力レジスタ 0x0000 から 6 個を 1 要求で読む。失敗時 out は変更しない。 */
mb_result_t modbus_client_read_measurements(modbus_client_t *c, mb_measurements_t *out);
/* 計測周期を読む。範囲外の値でも検査せずそのまま返す。 */
mb_result_t modbus_client_read_interval(modbus_client_t *c, uint16_t *out_ms);
/* 計測周期を書く。範囲外は送信せず MB_ERR_ARG。
 * MB_ERR_NO_RESPONSE / MB_ERR_DISCONNECTED のときは書き込まれたかどうか不明
 * （再接続後に read_interval で確認できる）。 */
mb_result_t modbus_client_write_interval(modbus_client_t *c, uint16_t ms);

#endif /* MODBUS_CLIENT_H */
