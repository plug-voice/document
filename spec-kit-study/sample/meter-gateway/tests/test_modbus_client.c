/* クライアント層の単体テスト（tcp_port のスタブを使う）。 */
#include <string.h>

#include "modbus_client.h"
#include "tcp_port_stub.h"
#include "test.h"

/* 応答フレームを作ってスタブの受信キューに積む */
static void push_read_resp(uint16_t tid, uint8_t fc, const uint16_t *regs, uint16_t n)
{
    uint8_t f[MB_FRAME_MAX];
    size_t i;

    f[0] = (uint8_t)(tid >> 8); f[1] = (uint8_t)tid;
    f[2] = 0; f[3] = 0; f[4] = 0; f[5] = (uint8_t)(3 + 2 * n);
    f[6] = 1; f[7] = fc; f[8] = (uint8_t)(2 * n);
    for (i = 0; i < n; i++) {
        f[9 + 2 * i] = (uint8_t)(regs[i] >> 8);
        f[10 + 2 * i] = (uint8_t)regs[i];
    }
    stub_push_recv(f, 9 + 2U * n);
}

static void push_exc_resp(uint16_t tid, uint8_t fc, uint8_t code)
{
    uint8_t f[9] = {0, 0, 0, 0, 0, 3, 1, 0, 0};

    f[0] = (uint8_t)(tid >> 8); f[1] = (uint8_t)tid;
    f[7] = (uint8_t)(fc | 0x80U);
    f[8] = code;
    stub_push_recv(f, 9);
}

static void push_write_resp(uint16_t tid, uint16_t addr, uint16_t value)
{
    uint8_t f[12] = {0, 0, 0, 0, 0, 6, 1, 6, 0, 0, 0, 0};

    f[0] = (uint8_t)(tid >> 8); f[1] = (uint8_t)tid;
    f[8] = (uint8_t)(addr >> 8); f[9] = (uint8_t)addr;
    f[10] = (uint8_t)(value >> 8); f[11] = (uint8_t)value;
    stub_push_recv(f, 12);
}

static void setup(modbus_client_t *c)
{
    stub_reset();
    modbus_client_init(c);
    (void)modbus_client_connect(c, "192.168.0.10", 502);
}

/* 仕様書の例の計測値を 1 つ積む */
static void push_sample(uint16_t tid)
{
    const uint16_t regs[6] = {0x03E9, 0x007B, 0x0000, 0x0064, 0x0000, 0x2710};

    push_read_resp(tid, 0x04, regs, 6);
}

static void test_connect_basic(void)
{
    modbus_client_t c;

    stub_reset();
    modbus_client_init(&c);
    TEST_ASSERT(c.state == MB_STATE_DISCONNECTED);
    TEST_ASSERT(modbus_client_connect(&c, "192.168.0.10", 502) == MB_OK);
    TEST_ASSERT(c.state == MB_STATE_CONNECTED);
    /* 接続済みでの再接続は先に切断する */
    TEST_ASSERT(modbus_client_connect(&c, "192.168.0.10", 502) == MB_OK);
    TEST_ASSERT(stub_close_count() == 1);
    modbus_client_disconnect(&c);
    TEST_ASSERT(c.state == MB_STATE_DISCONNECTED);
    TEST_ASSERT(stub_close_count() == 2);
    modbus_client_disconnect(&c);  /* 未接続でも安全 */
    TEST_ASSERT(stub_close_count() == 2);

    stub_set_connect_result(TCP_ERR_CONNECT);
    TEST_ASSERT(modbus_client_connect(&c, "192.168.0.10", 502) == MB_ERR_CONNECT);
    TEST_ASSERT(c.state == MB_STATE_DISCONNECTED);
    stub_set_connect_result(TCP_ERR_TIMEOUT);
    TEST_ASSERT(modbus_client_connect(&c, "192.168.0.10", 502) == MB_ERR_CONNECT);
}

static void test_read_measurements(void)
{
    modbus_client_t c;
    mb_measurements_t m;
    const uint8_t req1[12] = {0, 1, 0, 0, 0, 6, 1, 4, 0, 0, 0, 6};
    const uint8_t req2[12] = {0, 2, 0, 0, 0, 6, 1, 4, 0, 0, 0, 6};

    setup(&c);
    push_sample(1);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_OK);
    TEST_ASSERT(m.voltage_dv == 1001 && m.current_ca == 123 && m.power_w == 100 &&
                m.energy_cwh == 10000);
    TEST_ASSERT(stub_sent_len() == 12 && memcmp(stub_sent_data(), req1, 12) == 0);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);

    /* 続けて 2 回目 */
    stub_clear_sent();
    push_sample(2);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_OK);
    TEST_ASSERT(memcmp(stub_sent_data(), req2, 12) == 0);
    TEST_ASSERT(stub_connect_count() == 1);
}

static void test_read_extremes(void)
{
    modbus_client_t c;
    mb_measurements_t m;
    const uint16_t neg[6] = {0, 0, 0xFFFF, 0xFE0C, 0xFFFF, 0xFFFF};

    setup(&c);
    push_read_resp(1, 0x04, neg, 6);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_OK);
    TEST_ASSERT(m.power_w == -500);
    TEST_ASSERT(m.energy_cwh == 4294967295U);
}

static void test_interval(void)
{
    modbus_client_t c;
    uint16_t ms = 7;
    uint16_t v1000 = 1000;
    uint16_t v50 = 50;
    uint16_t v20000 = 20000;
    uint16_t tid = 1;
    const uint16_t good[3] = {100, 1000, 10000};
    uint16_t out = 0;
    int i;

    setup(&c);
    push_read_resp(tid++, 0x03, &v1000, 1);
    TEST_ASSERT(modbus_client_read_interval(&c, &ms) == MB_OK && ms == 1000);
    push_read_resp(tid++, 0x03, &v50, 1);
    TEST_ASSERT(modbus_client_read_interval(&c, &ms) == MB_OK && ms == 50);
    push_read_resp(tid++, 0x03, &v20000, 1);
    TEST_ASSERT(modbus_client_read_interval(&c, &ms) == MB_OK && ms == 20000);

    for (i = 0; i < 3; i++) {
        push_write_resp(tid++, 0x0100, good[i]);
        TEST_ASSERT(modbus_client_write_interval(&c, good[i]) == MB_OK);
        push_read_resp(tid++, 0x03, &good[i], 1);
        TEST_ASSERT(modbus_client_read_interval(&c, &out) == MB_OK && out == good[i]);
    }
    /* 範囲外は送らない */
    {
        int before = stub_send_count();

        TEST_ASSERT(modbus_client_write_interval(&c, 99) == MB_ERR_ARG);
        TEST_ASSERT(modbus_client_write_interval(&c, 10001) == MB_ERR_ARG);
        TEST_ASSERT(stub_send_count() == before);
    }
    /* 範囲外のあとも接続は維持される */
    push_write_resp(tid++, 0x0100, 500);
    TEST_ASSERT(modbus_client_write_interval(&c, 500) == MB_OK);
}

static void test_write_failures(void)
{
    modbus_client_t c;
    uint16_t ms = 7;

    /* 例外 0x03 */
    setup(&c);
    push_exc_resp(1, 0x06, 0x03);
    TEST_ASSERT(modbus_client_write_interval(&c, 500) == MB_ERR_EXCEPTION);
    TEST_ASSERT(modbus_client_last_exception(&c) == 3);
    TEST_ASSERT(c.state == MB_STATE_CONNECTED);

    /* 応答なし */
    setup(&c);
    TEST_ASSERT(modbus_client_write_interval(&c, 500) == MB_ERR_NO_RESPONSE);
    TEST_ASSERT(c.state == MB_STATE_DISCONNECTED);

    /* 切断 */
    setup(&c);
    stub_push_recv_error(TCP_ERR_CLOSED);
    TEST_ASSERT(modbus_client_write_interval(&c, 500) == MB_ERR_DISCONNECTED);

    /* 読み出しの失敗で出力が変わらない */
    setup(&c);
    TEST_ASSERT(modbus_client_read_interval(&c, &ms) == MB_ERR_NO_RESPONSE);
    TEST_ASSERT(ms == 7);
}

static void test_exceptions(void)
{
    modbus_client_t c;
    mb_measurements_t m = {1, 2, 3, 4};
    uint8_t code;

    setup(&c);
    for (code = 1; code <= 4; code++) {
        push_exc_resp(code, 0x04, code);
        TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_EXCEPTION);
        TEST_ASSERT(modbus_client_last_exception(&c) == code);
        TEST_ASSERT(c.state == MB_STATE_CONNECTED);
    }
    TEST_ASSERT(m.voltage_dv == 1 && m.energy_cwh == 4);
    TEST_ASSERT(stub_close_count() == 0);
    /* 再接続なしで次の操作が成功し、例外コードは 0 に戻る */
    push_sample(5);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_OK);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);
    TEST_ASSERT(stub_connect_count() == 1);
}

static void make_exception(modbus_client_t *c)
{
    mb_measurements_t m;

    push_exc_resp(c->next_tid, 0x04, 3);
    TEST_ASSERT(modbus_client_read_measurements(c, &m) == MB_ERR_EXCEPTION);
    TEST_ASSERT(modbus_client_last_exception(c) == 3);
}

/* 例外応答のあとの入力の誤り・接続失敗で、例外コードが 0 に戻る */
static void test_exception_cleared_without_traffic(void)
{
    modbus_client_t c;

    setup(&c);
    make_exception(&c);
    TEST_ASSERT(modbus_client_write_interval(&c, 0) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);

    make_exception(&c);
    TEST_ASSERT(modbus_client_write_interval(&c, 10001) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);

    make_exception(&c);
    TEST_ASSERT(modbus_client_read_measurements(&c, NULL) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);

    make_exception(&c);
    TEST_ASSERT(modbus_client_read_interval(&c, NULL) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);

    make_exception(&c);
    TEST_ASSERT(modbus_client_connect(&c, NULL, 502) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);

    make_exception(&c);
    stub_set_connect_result(TCP_ERR_CONNECT);
    TEST_ASSERT(modbus_client_connect(&c, "192.168.0.10", 502) == MB_ERR_CONNECT);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);
}

static void test_no_response(void)
{
    modbus_client_t c;
    mb_measurements_t m = {1, 2, 3, 4};
    uint8_t part[9] = {0, 1, 0, 0, 0, 15, 1, 4, 12};

    /* 全く届かない */
    setup(&c);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_NO_RESPONSE);
    TEST_ASSERT(stub_close_count() == 1);
    TEST_ASSERT(stub_recv_timeout_at(0) == 500);
    TEST_ASSERT(m.voltage_dv == 1);

    /* ヘッダだけ届く。2 回目の待ち時間は 500 - 経過 */
    setup(&c);
    stub_set_time(1000);
    stub_set_recv_advance(200);
    stub_push_recv(part, 9);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_NO_RESPONSE);
    TEST_ASSERT(stub_recv_count() == 2);
    TEST_ASSERT(stub_recv_timeout_at(0) == 500);
    TEST_ASSERT(stub_recv_timeout_at(1) == 300);
    TEST_ASSERT(stub_close_count() == 1);
    TEST_ASSERT(c.state == MB_STATE_DISCONNECTED);
    TEST_ASSERT(m.voltage_dv == 1 && m.energy_cwh == 4);

    /* 最初の受信で 500 ms 経過していたら 2 回目は recv しない */
    setup(&c);
    stub_set_time(0xFFFFFF00U);  /* 桁あふれをまたぐ */
    stub_set_recv_advance(500);
    stub_push_recv(part, 9);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_NO_RESPONSE);
    TEST_ASSERT(stub_recv_count() == 1);
    TEST_ASSERT(stub_close_count() == 1);

    /* 本体の途中まで届く */
    setup(&c);
    stub_set_recv_advance(100);
    {
        uint8_t half[15] = {0, 1, 0, 0, 0, 15, 1, 4, 12, 0, 0, 0, 0, 0, 0};

        stub_push_recv(half, 15);
    }
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_NO_RESPONSE);
    TEST_ASSERT(stub_close_count() == 1);
    TEST_ASSERT(m.voltage_dv == 1);
}

static void test_disconnects(void)
{
    modbus_client_t c;
    mb_measurements_t m = {1, 2, 3, 4};
    uint8_t part[9] = {0, 1, 0, 0, 0, 15, 1, 4, 12};

    /* 送信中 */
    setup(&c);
    stub_set_send_result(TCP_ERR_IO);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_DISCONNECTED);
    TEST_ASSERT(stub_close_count() == 1 && stub_recv_count() == 0);

    setup(&c);
    stub_set_send_result(TCP_ERR_CLOSED);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_DISCONNECTED);

    /* 受信前 */
    setup(&c);
    stub_push_recv_error(TCP_ERR_CLOSED);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_DISCONNECTED);
    TEST_ASSERT(stub_close_count() == 1);

    setup(&c);
    stub_push_recv_error(TCP_ERR_IO);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_DISCONNECTED);

    /* 受信の途中 */
    setup(&c);
    stub_push_recv(part, 9);
    stub_push_recv_error(TCP_ERR_CLOSED);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_DISCONNECTED);
    TEST_ASSERT(stub_close_count() == 1);
    TEST_ASSERT(m.voltage_dv == 1 && m.power_w == 3);

    setup(&c);
    stub_push_recv(part, 9);
    stub_push_recv_error(TCP_ERR_IO);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_DISCONNECTED);
}

/* 応答 1 つに対して、バイト idx を xor して不正にする */
static void bad_case(size_t idx, uint8_t x)
{
    modbus_client_t c;
    mb_measurements_t m = {1, 2, 3, 4};
    uint8_t f[21] = {0, 1, 0, 0, 0, 15, 1, 4, 12};

    setup(&c);
    f[idx] ^= x;
    stub_push_recv(f, 21);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(stub_close_count() == 1);
    TEST_ASSERT(c.state == MB_STATE_DISCONNECTED);
    TEST_ASSERT(m.voltage_dv == 1 && m.energy_cwh == 4);
}

static void test_bad_responses(void)
{
    modbus_client_t c;
    mb_measurements_t m;
    uint8_t exc5[9] = {0, 1, 0, 0, 0, 3, 1, 0x84, 5};

    bad_case(1, 1);  /* トランザクション ID */
    bad_case(3, 1);  /* プロトコル ID */
    bad_case(6, 1);  /* ユニット ID */
    bad_case(7, 1);  /* 機能コード */
    bad_case(8, 1);  /* バイト数 */

    setup(&c);
    stub_push_recv(exc5, 9);  /* 未定義の例外コード */
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(stub_close_count() == 1);
    TEST_ASSERT(modbus_client_last_exception(&c) == 0);
}

static void test_bad_header_length(void)
{
    modbus_client_t c;
    mb_measurements_t m = {1, 2, 3, 4};
    uint8_t big[9] = {0, 1, 0, 0, 0xFF, 0xFF, 1, 4, 12};  /* バッファに入らない長さ */
    uint8_t one[9] = {0, 1, 0, 0, 0, 1, 1, 4, 12};        /* 短すぎる長さ */

    setup(&c);
    stub_push_recv(big, 9);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(stub_recv_count() == 1);  /* 残りを recv しない */
    TEST_ASSERT(stub_close_count() == 1);

    setup(&c);
    stub_push_recv(one, 9);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(stub_recv_count() == 1 && stub_close_count() == 1);
    TEST_ASSERT(m.voltage_dv == 1);
}

/* 閉じられた後の要求は通信せず MB_ERR_DISCONNECTED。再接続後は成功する */
static void check_after_close(modbus_client_t *c)
{
    mb_measurements_t m;
    int s = stub_send_count();
    int r = stub_recv_count();

    TEST_ASSERT(modbus_client_read_measurements(c, &m) == MB_ERR_DISCONNECTED);
    TEST_ASSERT(stub_send_count() == s && stub_recv_count() == r);
    TEST_ASSERT(modbus_client_write_interval(c, 500) == MB_ERR_DISCONNECTED);
    TEST_ASSERT(stub_send_count() == s && stub_recv_count() == r);

    TEST_ASSERT(modbus_client_connect(c, "192.168.0.10", 502) == MB_OK);
    push_sample(c->next_tid);
    TEST_ASSERT(modbus_client_read_measurements(c, &m) == MB_OK);
}

static void test_after_close(void)
{
    modbus_client_t c;
    mb_measurements_t m;
    uint8_t bad[21] = {0, 9, 0, 0, 0, 15, 1, 4, 12};

    setup(&c);  /* 切断 */
    stub_push_recv_error(TCP_ERR_CLOSED);
    (void)modbus_client_read_measurements(&c, &m);
    check_after_close(&c);

    setup(&c);  /* 応答なし */
    (void)modbus_client_read_measurements(&c, &m);
    check_after_close(&c);

    setup(&c);  /* 不正な応答 */
    stub_push_recv(bad, 21);
    (void)modbus_client_read_measurements(&c, &m);
    check_after_close(&c);
}

static void test_arg_errors_keep_connection(void)
{
    modbus_client_t c;
    mb_measurements_t m;

    setup(&c);
    TEST_ASSERT(modbus_client_write_interval(&c, 0) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_read_measurements(&c, NULL) == MB_ERR_ARG);
    TEST_ASSERT(stub_send_count() == 0 && stub_close_count() == 0);
    push_sample(1);
    TEST_ASSERT(modbus_client_read_measurements(&c, &m) == MB_OK);
    TEST_ASSERT(stub_connect_count() == 1);
}

static void test_null_args(void)
{
    modbus_client_t c;
    mb_measurements_t m;
    uint16_t ms;

    setup(&c);
    modbus_client_init(NULL);
    TEST_ASSERT(modbus_client_connect(NULL, "1.2.3.4", 502) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_connect(&c, NULL, 502) == MB_ERR_ARG);
    modbus_client_disconnect(NULL);
    TEST_ASSERT(modbus_client_read_measurements(NULL, &m) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_read_measurements(&c, NULL) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_read_interval(NULL, &ms) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_read_interval(&c, NULL) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_write_interval(NULL, 500) == MB_ERR_ARG);
    TEST_ASSERT(modbus_client_last_exception(NULL) == 0);
    TEST_ASSERT(stub_send_count() == 0 && stub_recv_count() == 0);
    TEST_ASSERT(stub_connect_count() == 1);  /* setup の 1 回だけ */
}

int main(void)
{
    RUN_TEST(test_connect_basic);
    RUN_TEST(test_read_measurements);
    RUN_TEST(test_read_extremes);
    RUN_TEST(test_interval);
    RUN_TEST(test_write_failures);
    RUN_TEST(test_exceptions);
    RUN_TEST(test_exception_cleared_without_traffic);
    RUN_TEST(test_no_response);
    RUN_TEST(test_disconnects);
    RUN_TEST(test_bad_responses);
    RUN_TEST(test_bad_header_length);
    RUN_TEST(test_after_close);
    RUN_TEST(test_arg_errors_keep_connection);
    RUN_TEST(test_null_args);
    return TEST_RESULT();
}
