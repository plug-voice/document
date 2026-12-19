/* フレーム層（通信しない）の単体テスト。 */
#include <string.h>

#include "modbus_client.h"
#include "test.h"

/* 入力レジスタ n 個の正常応答を作る */
static size_t make_read_resp(uint8_t *f, uint16_t tid, uint8_t fc, const uint16_t *regs, uint16_t n)
{
    size_t i;

    f[0] = (uint8_t)(tid >> 8); f[1] = (uint8_t)tid;
    f[2] = 0; f[3] = 0;
    f[4] = 0; f[5] = (uint8_t)(3 + 2 * n);
    f[6] = 1; f[7] = fc; f[8] = (uint8_t)(2 * n);
    for (i = 0; i < n; i++) {
        f[9 + 2 * i] = (uint8_t)(regs[i] >> 8);
        f[10 + 2 * i] = (uint8_t)regs[i];
    }
    return 9 + 2U * n;
}

static size_t make_exc_resp(uint8_t *f, uint16_t tid, uint8_t fc, uint8_t code)
{
    uint8_t t[9] = {0, 0, 0, 0, 0, 3, 1, 0, 0};

    memcpy(f, t, 9);
    f[0] = (uint8_t)(tid >> 8); f[1] = (uint8_t)tid;
    f[7] = (uint8_t)(fc | 0x80U);
    f[8] = code;
    return 9;
}

static size_t make_write_resp(uint8_t *f, uint16_t tid, uint16_t addr, uint16_t value)
{
    uint8_t t[12] = {0, 0, 0, 0, 0, 6, 1, 6, 0, 0, 0, 0};

    memcpy(f, t, 12);
    f[0] = (uint8_t)(tid >> 8); f[1] = (uint8_t)tid;
    f[8] = (uint8_t)(addr >> 8); f[9] = (uint8_t)addr;
    f[10] = (uint8_t)(value >> 8); f[11] = (uint8_t)value;
    return 12;
}

static void test_build_read_request(void)
{
    uint8_t buf[MB_FRAME_MAX];
    const uint8_t expect[12] = {0x00, 0x01, 0x00, 0x00, 0x00, 0x06, 0x01, 0x04,
                                0x00, 0x00, 0x00, 0x06};
    size_t len = 0;

    TEST_ASSERT(mb_build_read_request(buf, sizeof(buf), 1, 0x04, 0x0000, 6, &len) == MB_OK);
    TEST_ASSERT(len == 12);
    TEST_ASSERT(memcmp(buf, expect, 12) == 0);
    TEST_ASSERT(mb_build_read_request(buf, 11, 1, 0x04, 0, 6, &len) == MB_ERR_ARG);
    TEST_ASSERT(mb_build_read_request(buf, sizeof(buf), 1, 0x04, 0, 0, &len) == MB_ERR_ARG);
    TEST_ASSERT(mb_build_read_request(buf, sizeof(buf), 1, 0x04, 0, 126, &len) == MB_ERR_ARG);
    TEST_ASSERT(mb_build_read_request(buf, sizeof(buf), 1, 0x06, 0, 1, &len) == MB_ERR_ARG);
    TEST_ASSERT(mb_build_read_request(NULL, sizeof(buf), 1, 0x04, 0, 6, &len) == MB_ERR_ARG);
    TEST_ASSERT(mb_build_read_request(buf, sizeof(buf), 1, 0x04, 0, 6, NULL) == MB_ERR_ARG);
}

static void test_build_write_request(void)
{
    uint8_t buf[MB_FRAME_MAX];
    const uint8_t expect[12] = {0x00, 0x02, 0x00, 0x00, 0x00, 0x06, 0x01, 0x06,
                                0x01, 0x00, 0x03, 0xE8};
    size_t len = 0;

    TEST_ASSERT(mb_build_write_request(buf, sizeof(buf), 2, 0x0100, 1000, &len) == MB_OK);
    TEST_ASSERT(len == 12);
    TEST_ASSERT(memcmp(buf, expect, 12) == 0);
    TEST_ASSERT(mb_build_write_request(buf, 11, 2, 0x0100, 1000, &len) == MB_ERR_ARG);
    TEST_ASSERT(mb_build_write_request(NULL, sizeof(buf), 2, 0x0100, 1000, &len) == MB_ERR_ARG);
    TEST_ASSERT(mb_build_write_request(buf, sizeof(buf), 2, 0x0100, 1000, NULL) == MB_ERR_ARG);
}

static void test_decode(void)
{
    const uint16_t regs[6] = {0x03E9, 0x007B, 0xFFFF, 0xFE0C, 0xFFFF, 0xFFFF};
    mb_measurements_t m = {0};
    mb_measurements_t keep = {1, 2, 3, 4};

    mb_decode_measurements(regs, &m);
    TEST_ASSERT(m.voltage_dv == 1001);
    TEST_ASSERT(m.current_ca == 123);
    TEST_ASSERT(m.power_w == -500);
    TEST_ASSERT(m.energy_cwh == 4294967295U);
    mb_decode_measurements(NULL, &keep);
    mb_decode_measurements(regs, NULL);
    TEST_ASSERT(keep.voltage_dv == 1 && keep.current_ca == 2 && keep.power_w == 3 &&
                keep.energy_cwh == 4);
}

static void test_parse_header(void)
{
    const uint8_t ok[7] = {0x12, 0x34, 0, 0, 0, 0x0F, 1};
    uint8_t bad[7];
    uint16_t tid = 0;
    size_t rest = 0;

    TEST_ASSERT(mb_parse_header(ok, &tid, &rest) == MB_OK);
    TEST_ASSERT(tid == 0x1234 && rest == 14);
    memcpy(bad, ok, 7); bad[3] = 1;
    TEST_ASSERT(mb_parse_header(bad, &tid, &rest) == MB_ERR_BAD_RESPONSE);
    memcpy(bad, ok, 7); bad[5] = 1;
    TEST_ASSERT(mb_parse_header(bad, &tid, &rest) == MB_ERR_BAD_RESPONSE);
    memcpy(bad, ok, 7); bad[5] = 0;
    TEST_ASSERT(mb_parse_header(bad, &tid, &rest) == MB_ERR_BAD_RESPONSE);
    memcpy(bad, ok, 7); bad[5] = 0xFF;
    TEST_ASSERT(mb_parse_header(bad, &tid, &rest) == MB_ERR_BAD_RESPONSE);
    memcpy(bad, ok, 7); bad[4] = 1;
    TEST_ASSERT(mb_parse_header(bad, &tid, &rest) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(mb_parse_header(NULL, &tid, &rest) == MB_ERR_ARG);
    TEST_ASSERT(mb_parse_header(ok, NULL, &rest) == MB_ERR_ARG);
    TEST_ASSERT(mb_parse_header(ok, &tid, NULL) == MB_ERR_ARG);
}

static void test_parse_read_response_ok(void)
{
    const uint16_t in[6] = {1, 2, 3, 4, 5, 6};
    uint16_t regs[6] = {0};
    uint8_t f[MB_FRAME_MAX];
    uint8_t exc = 0;
    size_t len = make_read_resp(f, 1, 0x04, in, 6);

    TEST_ASSERT(len == 21);
    TEST_ASSERT(mb_parse_read_response(f, len, 1, 0x04, 6, regs, &exc) == MB_OK);
    TEST_ASSERT(memcmp(regs, in, sizeof(in)) == 0);
}

static void test_parse_interval_out_of_range(void)
{
    uint16_t v50 = 50;
    uint16_t v20000 = 20000;
    uint16_t out = 0;
    uint8_t f[MB_FRAME_MAX];
    uint8_t exc = 0;
    size_t len = make_read_resp(f, 3, 0x03, &v50, 1);

    TEST_ASSERT(mb_parse_read_response(f, len, 3, 0x03, 1, &out, &exc) == MB_OK);
    TEST_ASSERT(out == 50);
    len = make_read_resp(f, 3, 0x03, &v20000, 1);
    TEST_ASSERT(mb_parse_read_response(f, len, 3, 0x03, 1, &out, &exc) == MB_OK);
    TEST_ASSERT(out == 20000);
}

static void test_parse_write_response(void)
{
    uint8_t f[MB_FRAME_MAX];
    uint8_t exc = 0;
    size_t len = make_write_resp(f, 5, 0x0100, 1000);

    TEST_ASSERT(mb_parse_write_response(f, len, 5, 0x0100, 1000, &exc) == MB_OK);
    TEST_ASSERT(mb_parse_write_response(f, len, 6, 0x0100, 1000, &exc) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(mb_parse_write_response(f, len, 5, 0x0101, 1000, &exc) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(mb_parse_write_response(f, len, 5, 0x0100, 999, &exc) == MB_ERR_BAD_RESPONSE);
    len = make_exc_resp(f, 5, 0x06, 0x03);
    TEST_ASSERT(mb_parse_write_response(f, len, 5, 0x0100, 1000, &exc) == MB_ERR_EXCEPTION);
    TEST_ASSERT(exc == 3);
}

static void test_exception_codes(void)
{
    uint8_t f[MB_FRAME_MAX];
    uint16_t regs[6] = {9, 9, 9, 9, 9, 9};
    uint8_t exc;
    uint8_t code;
    size_t len;

    for (code = 1; code <= 4; code++) {
        exc = 0;
        len = make_exc_resp(f, 1, 0x04, code);
        TEST_ASSERT(mb_parse_read_response(f, len, 1, 0x04, 6, regs, &exc) == MB_ERR_EXCEPTION);
        TEST_ASSERT(exc == code);
    }
    exc = 0;
    len = make_exc_resp(f, 1, 0x04, 0x00);
    TEST_ASSERT(mb_parse_read_response(f, len, 1, 0x04, 6, regs, &exc) == MB_ERR_BAD_RESPONSE);
    len = make_exc_resp(f, 1, 0x04, 0x05);
    TEST_ASSERT(mb_parse_read_response(f, len, 1, 0x04, 6, regs, &exc) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(exc == 0);
    TEST_ASSERT(regs[0] == 9 && regs[5] == 9);
}

/* 正常な応答を 1 か所だけ壊して、すべて BAD_RESPONSE かつ regs 不変になること */
static void test_bad_responses(void)
{
    const uint16_t in[6] = {1, 2, 3, 4, 5, 6};
    uint8_t good[MB_FRAME_MAX];
    uint8_t f[MB_FRAME_MAX];
    uint16_t regs[6];
    uint8_t exc = 0;
    size_t len = make_read_resp(good, 1, 0x04, in, 6);
    size_t i;
    /* 壊す位置: tid(1)、pid(3)、長さ(5)、ユニット ID(6)、機能コード(7)、バイト数(8) */
    const size_t pos[] = {1, 3, 5, 6, 7, 8};

    for (i = 0; i < sizeof(pos) / sizeof(pos[0]); i++) {
        memcpy(f, good, len);
        f[pos[i]] ^= 0x01U;
        memset(regs, 0xAA, sizeof(regs));
        TEST_ASSERT(mb_parse_read_response(f, len, 1, 0x04, 6, regs, &exc) == MB_ERR_BAD_RESPONSE);
        TEST_ASSERT(regs[0] == 0xAAAA && regs[5] == 0xAAAA);
    }
    /* 受信長が足りない・長さフィールドと実長の不一致 */
    TEST_ASSERT(mb_parse_read_response(good, len - 2, 1, 0x04, 6, regs, &exc) == MB_ERR_BAD_RESPONSE);
    TEST_ASSERT(mb_parse_read_response(good, 5, 1, 0x04, 6, regs, &exc) == MB_ERR_BAD_RESPONSE);
    /* 要求と違う個数 */
    TEST_ASSERT(mb_parse_read_response(good, len, 1, 0x04, 5, regs, &exc) == MB_ERR_BAD_RESPONSE);
}

static void test_null_args(void)
{
    uint8_t f[MB_FRAME_MAX] = {0};
    uint16_t regs[6];
    uint8_t exc;

    TEST_ASSERT(mb_parse_read_response(NULL, 9, 1, 0x04, 6, regs, &exc) == MB_ERR_ARG);
    TEST_ASSERT(mb_parse_read_response(f, 9, 1, 0x04, 6, NULL, &exc) == MB_ERR_ARG);
    TEST_ASSERT(mb_parse_read_response(f, 9, 1, 0x04, 6, regs, NULL) == MB_ERR_ARG);
    TEST_ASSERT(mb_parse_write_response(NULL, 12, 1, 0x0100, 1000, &exc) == MB_ERR_ARG);
    TEST_ASSERT(mb_parse_write_response(f, 12, 1, 0x0100, 1000, NULL) == MB_ERR_ARG);
}

int main(void)
{
    RUN_TEST(test_build_read_request);
    RUN_TEST(test_build_write_request);
    RUN_TEST(test_decode);
    RUN_TEST(test_parse_header);
    RUN_TEST(test_parse_read_response_ok);
    RUN_TEST(test_parse_interval_out_of_range);
    RUN_TEST(test_parse_write_response);
    RUN_TEST(test_exception_codes);
    RUN_TEST(test_bad_responses);
    RUN_TEST(test_null_args);
    return TEST_RESULT();
}
