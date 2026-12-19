/* EM-300 用 Modbus TCP クライアントの実装。OS 依存の処理は tcp_port.h の裏にある。 */
#include "modbus_client.h"

#include <stdbool.h>

#define MBAP_LEN 7U            /* MBAP ヘッダの長さ（ユニット ID を含む） */
#define REQ_LEN 12U            /* 要求フレームの長さ（読み出し・書き込みとも） */
#define FIRST_RECV_LEN 9U      /* 最初に受信する長さ（ヘッダ + 機能コード + 1 バイト） */
#define FC_READ_HOLDING 0x03U
#define FC_READ_INPUT 0x04U
#define FC_WRITE_SINGLE 0x06U
#define FC_EXCEPTION_FLAG 0x80U
#define REG_MEASURE_ADDR 0x0000U
#define REG_MEASURE_COUNT 6U
#define REG_INTERVAL_ADDR 0x0100U
#define READ_COUNT_MAX 125U

static void put_u16(uint8_t *p, uint16_t v)
{
    p[0] = (uint8_t)(v >> 8);
    p[1] = (uint8_t)(v & 0xFFU);
}

static uint16_t get_u16(const uint8_t *p)
{
    return (uint16_t)(((uint16_t)p[0] << 8) | p[1]);
}

/* ---- フレーム層 ---- */

static void put_request_head(uint8_t *buf, uint16_t tid, uint8_t function)
{
    put_u16(&buf[0], tid);
    put_u16(&buf[2], 0);  /* プロトコル ID */
    put_u16(&buf[4], 6);  /* 後続のバイト数 */
    buf[6] = (uint8_t)MB_UNIT_ID;
    buf[7] = function;
}

mb_result_t mb_build_read_request(uint8_t *buf, size_t buf_len, uint16_t tid,
                                  uint8_t function, uint16_t addr, uint16_t count,
                                  size_t *out_len)
{
    if (buf == NULL || out_len == NULL || buf_len < REQ_LEN) {
        return MB_ERR_ARG;
    }
    if ((function != FC_READ_HOLDING && function != FC_READ_INPUT) ||
        count < 1U || count > READ_COUNT_MAX) {
        return MB_ERR_ARG;
    }
    put_request_head(buf, tid, function);
    put_u16(&buf[8], addr);
    put_u16(&buf[10], count);
    *out_len = REQ_LEN;
    return MB_OK;
}

mb_result_t mb_build_write_request(uint8_t *buf, size_t buf_len, uint16_t tid,
                                   uint16_t addr, uint16_t value, size_t *out_len)
{
    if (buf == NULL || out_len == NULL || buf_len < REQ_LEN) {
        return MB_ERR_ARG;
    }
    put_request_head(buf, tid, FC_WRITE_SINGLE);
    put_u16(&buf[8], addr);
    put_u16(&buf[10], value);
    *out_len = REQ_LEN;
    return MB_OK;
}

mb_result_t mb_parse_header(const uint8_t *hdr, uint16_t *out_tid, size_t *out_rest_len)
{
    uint16_t length;

    if (hdr == NULL || out_tid == NULL || out_rest_len == NULL) {
        return MB_ERR_ARG;
    }
    length = get_u16(&hdr[4]);
    if (get_u16(&hdr[2]) != 0U || length < 2U ||
        (size_t)length - 1U + MBAP_LEN > MB_FRAME_MAX) {
        return MB_ERR_BAD_RESPONSE;
    }
    *out_tid = get_u16(&hdr[0]);
    *out_rest_len = (size_t)length - 1U;  /* ユニット ID の次から */
    return MB_OK;
}

/* 共通部分（長さ・ヘッダ・機能コードの検査）。例外応答なら MB_ERR_EXCEPTION を返す。 */
static mb_result_t parse_common(const uint8_t *frame, size_t len, uint16_t tid,
                                uint8_t function, uint8_t *out_exception)
{
    if (len < FIRST_RECV_LEN || len > MB_FRAME_MAX) {
        return MB_ERR_BAD_RESPONSE;
    }
    if (get_u16(&frame[0]) != tid || get_u16(&frame[2]) != 0U ||
        (size_t)get_u16(&frame[4]) != len - 6U || frame[6] != MB_UNIT_ID) {
        return MB_ERR_BAD_RESPONSE;
    }
    if (frame[7] == (uint8_t)(function | FC_EXCEPTION_FLAG)) {
        if (len != FIRST_RECV_LEN || frame[8] < 0x01U || frame[8] > 0x04U) {
            return MB_ERR_BAD_RESPONSE;
        }
        *out_exception = frame[8];
        return MB_ERR_EXCEPTION;
    }
    if (frame[7] != function) {
        return MB_ERR_BAD_RESPONSE;
    }
    return MB_OK;
}

mb_result_t mb_parse_read_response(const uint8_t *frame, size_t len, uint16_t tid,
                                   uint8_t function, uint16_t count,
                                   uint16_t *regs, uint8_t *out_exception)
{
    mb_result_t r;
    size_t i;

    if (frame == NULL || regs == NULL || out_exception == NULL ||
        (function != FC_READ_HOLDING && function != FC_READ_INPUT) ||
        count < 1U || count > READ_COUNT_MAX) {
        return MB_ERR_ARG;
    }
    r = parse_common(frame, len, tid, function, out_exception);
    if (r != MB_OK) {
        return r;
    }
    if (len != FIRST_RECV_LEN + 2U * (size_t)count || frame[8] != 2U * count) {
        return MB_ERR_BAD_RESPONSE;
    }
    for (i = 0; i < count; i++) {
        regs[i] = get_u16(&frame[9 + 2U * i]);
    }
    return MB_OK;
}

mb_result_t mb_parse_write_response(const uint8_t *frame, size_t len, uint16_t tid,
                                    uint16_t addr, uint16_t value, uint8_t *out_exception)
{
    mb_result_t r;

    if (frame == NULL || out_exception == NULL) {
        return MB_ERR_ARG;
    }
    r = parse_common(frame, len, tid, FC_WRITE_SINGLE, out_exception);
    if (r != MB_OK) {
        return r;
    }
    if (len != REQ_LEN || get_u16(&frame[8]) != addr || get_u16(&frame[10]) != value) {
        return MB_ERR_BAD_RESPONSE;
    }
    return MB_OK;
}

void mb_decode_measurements(const uint16_t regs[6], mb_measurements_t *out)
{
    uint32_t power;

    if (regs == NULL || out == NULL) {
        return;
    }
    power = ((uint32_t)regs[2] << 16) | regs[3];
    out->voltage_dv = regs[0];
    out->current_ca = regs[1];
    out->power_w = (int32_t)power;  /* 結合してから符号付きに解釈する */
    out->energy_cwh = ((uint32_t)regs[4] << 16) | regs[5];
}

/* ---- クライアント層 ---- */

/* 1 回の要求に対する応答の検査条件と結果 */
typedef struct {
    bool is_write;
    uint8_t function;
    uint16_t addr;
    uint16_t value;    /* 書き込む値 */
    uint16_t count;    /* 読み出すレジスタ数 */
    uint16_t *regs;    /* 読み出し結果の格納先 */
    uint8_t exception; /* 例外応答のときの例外コード */
} txn_t;

static mb_result_t check_response(const uint8_t *frame, size_t len, uint16_t tid, txn_t *t)
{
    if (t->is_write) {
        return mb_parse_write_response(frame, len, tid, t->addr, t->value, &t->exception);
    }
    return mb_parse_read_response(frame, len, tid, t->function, t->count, t->regs,
                                  &t->exception);
}

/* 接続を閉じて DISCONNECTED にする */
static void drop_connection(modbus_client_t *c)
{
    tcp_port_close(&c->conn);
    c->state = MB_STATE_DISCONNECTED;
}

static mb_result_t map_recv_error(modbus_client_t *c, tcp_result_t tr)
{
    drop_connection(c);
    return (tr == TCP_ERR_TIMEOUT) ? MB_ERR_NO_RESPONSE : MB_ERR_DISCONNECTED;
}

/* 要求を送り、応答全体を MB_RESPONSE_TIMEOUT_MS 以内に受信して検査する。 */
static mb_result_t transact(modbus_client_t *c, const uint8_t *req, size_t req_len, txn_t *t)
{
    uint8_t resp[MB_FRAME_MAX];
    uint16_t tid = c->next_tid;
    uint16_t resp_tid;
    size_t rest = 0;
    size_t total;
    uint32_t start;
    uint32_t elapsed;
    tcp_result_t tr;
    mb_result_t r;

    c->last_exception = 0;
    if (c->state != MB_STATE_CONNECTED) {
        return MB_ERR_DISCONNECTED;
    }
    c->next_tid = (uint16_t)(c->next_tid + 1U);

    tr = tcp_port_send(&c->conn, req, req_len);
    if (tr != TCP_OK) {
        /* 送信の失敗は、時間切れも含めて切断として扱う */
        drop_connection(c);
        return MB_ERR_DISCONNECTED;
    }
    start = tcp_port_now_ms();

    tr = tcp_port_recv(&c->conn, resp, FIRST_RECV_LEN, MB_RESPONSE_TIMEOUT_MS);
    if (tr != TCP_OK) {
        return map_recv_error(c, tr);
    }
    r = mb_parse_header(resp, &resp_tid, &rest);
    if (r != MB_OK || rest < 2U) {
        drop_connection(c);
        return MB_ERR_BAD_RESPONSE;
    }
    total = MBAP_LEN + rest;
    if (total > FIRST_RECV_LEN) {
        elapsed = tcp_port_now_ms() - start;
        if (elapsed >= MB_RESPONSE_TIMEOUT_MS) {
            drop_connection(c);
            return MB_ERR_NO_RESPONSE;
        }
        tr = tcp_port_recv(&c->conn, &resp[FIRST_RECV_LEN], total - FIRST_RECV_LEN,
                           MB_RESPONSE_TIMEOUT_MS - elapsed);
        if (tr != TCP_OK) {
            return map_recv_error(c, tr);
        }
    }

    r = check_response(resp, total, tid, t);
    if (r == MB_ERR_EXCEPTION) {
        c->last_exception = t->exception;  /* 接続は維持する */
    } else if (r != MB_OK) {
        drop_connection(c);
    }
    return r;
}

void modbus_client_init(modbus_client_t *c)
{
    if (c == NULL) {
        return;
    }
    c->conn.fd = -1;
    c->state = MB_STATE_DISCONNECTED;
    c->next_tid = 1;
    c->last_exception = 0;
}

mb_result_t modbus_client_connect(modbus_client_t *c, const char *ip, uint16_t port)
{
    if (c != NULL) {
        c->last_exception = 0;
    }
    if (c == NULL || ip == NULL) {
        return MB_ERR_ARG;
    }
    modbus_client_disconnect(c);
    if (tcp_port_connect(&c->conn, ip, port, MB_CONNECT_TIMEOUT_MS) != TCP_OK) {
        c->state = MB_STATE_DISCONNECTED;
        return MB_ERR_CONNECT;
    }
    c->state = MB_STATE_CONNECTED;
    c->last_exception = 0;
    return MB_OK;
}

void modbus_client_disconnect(modbus_client_t *c)
{
    if (c == NULL) {
        return;
    }
    if (c->state == MB_STATE_CONNECTED) {
        tcp_port_close(&c->conn);
    }
    c->state = MB_STATE_DISCONNECTED;
}

uint8_t modbus_client_last_exception(const modbus_client_t *c)
{
    return (c == NULL) ? 0U : c->last_exception;
}

/* 読み出しの共通処理。成功したときだけ regs に値を入れる。 */
static mb_result_t read_registers(modbus_client_t *c, uint8_t function, uint16_t addr,
                                  uint16_t count, uint16_t *regs)
{
    uint8_t req[MB_FRAME_MAX];
    size_t req_len = 0;
    txn_t t = {0};
    mb_result_t r;

    r = mb_build_read_request(req, sizeof(req), c->next_tid, function, addr, count, &req_len);
    if (r != MB_OK) {
        return r;
    }
    t.function = function;
    t.count = count;
    t.regs = regs;
    return transact(c, req, req_len, &t);
}

mb_result_t modbus_client_read_measurements(modbus_client_t *c, mb_measurements_t *out)
{
    uint16_t regs[REG_MEASURE_COUNT];
    mb_result_t r;

    if (c != NULL) {
        c->last_exception = 0;
    }
    if (c == NULL || out == NULL) {
        return MB_ERR_ARG;
    }
    r = read_registers(c, FC_READ_INPUT, REG_MEASURE_ADDR, REG_MEASURE_COUNT, regs);
    if (r == MB_OK) {
        mb_decode_measurements(regs, out);
    }
    return r;
}

mb_result_t modbus_client_read_interval(modbus_client_t *c, uint16_t *out_ms)
{
    uint16_t reg = 0;
    mb_result_t r;

    if (c != NULL) {
        c->last_exception = 0;
    }
    if (c == NULL || out_ms == NULL) {
        return MB_ERR_ARG;
    }
    r = read_registers(c, FC_READ_HOLDING, REG_INTERVAL_ADDR, 1, &reg);
    if (r == MB_OK) {
        *out_ms = reg;  /* 範囲は検査しない */
    }
    return r;
}

mb_result_t modbus_client_write_interval(modbus_client_t *c, uint16_t ms)
{
    uint8_t req[MB_FRAME_MAX];
    size_t req_len = 0;
    txn_t t = {0};
    mb_result_t r;

    if (c != NULL) {
        c->last_exception = 0;
    }
    if (c == NULL || ms < MB_INTERVAL_MIN_MS || ms > MB_INTERVAL_MAX_MS) {
        return MB_ERR_ARG;
    }
    r = mb_build_write_request(req, sizeof(req), c->next_tid, REG_INTERVAL_ADDR, ms, &req_len);
    if (r != MB_OK) {
        return r;
    }
    t.is_write = true;
    t.function = FC_WRITE_SINGLE;
    t.addr = REG_INTERVAL_ADDR;
    t.value = ms;
    return transact(c, req, req_len, &t);
}
