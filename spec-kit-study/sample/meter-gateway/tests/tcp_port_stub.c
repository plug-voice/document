/* tcp_port.h のテスト用実装。静的配列のみを使う。 */
#include "tcp_port_stub.h"

#include <string.h>

#define Q_MAX 16
#define Q_DATA_MAX 64
#define SENT_MAX 256
#define TIMEOUT_LOG_MAX 32

typedef struct {
    int is_err;
    tcp_result_t err;
    uint8_t data[Q_DATA_MAX];
    size_t len;
    size_t pos;
} q_entry_t;

static q_entry_t g_q[Q_MAX];
static int g_q_head;
static int g_q_tail;
static uint8_t g_sent[SENT_MAX];
static size_t g_sent_len;
static tcp_result_t g_connect_result;
static tcp_result_t g_send_result;
static uint32_t g_time;
static uint32_t g_advance;
static int g_connect_count;
static int g_send_count;
static int g_recv_count;
static int g_close_count;
static uint32_t g_timeouts[TIMEOUT_LOG_MAX];

void stub_reset(void)
{
    memset(g_q, 0, sizeof(g_q));
    memset(g_sent, 0, sizeof(g_sent));
    memset(g_timeouts, 0, sizeof(g_timeouts));
    g_q_head = 0;
    g_q_tail = 0;
    g_sent_len = 0;
    g_connect_result = TCP_OK;
    g_send_result = TCP_OK;
    g_time = 0;
    g_advance = 0;
    g_connect_count = 0;
    g_send_count = 0;
    g_recv_count = 0;
    g_close_count = 0;
}

void stub_set_connect_result(tcp_result_t r) { g_connect_result = r; }
void stub_set_send_result(tcp_result_t r) { g_send_result = r; }

void stub_push_recv(const uint8_t *data, size_t len)
{
    q_entry_t *e = &g_q[g_q_tail++];

    e->is_err = 0;
    e->len = (len > Q_DATA_MAX) ? Q_DATA_MAX : len;
    e->pos = 0;
    memcpy(e->data, data, e->len);
}

void stub_push_recv_error(tcp_result_t r)
{
    q_entry_t *e = &g_q[g_q_tail++];

    e->is_err = 1;
    e->err = r;
}

const uint8_t *stub_sent_data(void) { return g_sent; }
size_t stub_sent_len(void) { return g_sent_len; }
void stub_clear_sent(void) { g_sent_len = 0; }

void stub_set_time(uint32_t ms) { g_time = ms; }
void stub_set_recv_advance(uint32_t ms) { g_advance = ms; }

int stub_connect_count(void) { return g_connect_count; }
int stub_send_count(void) { return g_send_count; }
int stub_recv_count(void) { return g_recv_count; }
int stub_close_count(void) { return g_close_count; }

uint32_t stub_recv_timeout_at(int index)
{
    return (index >= 0 && index < TIMEOUT_LOG_MAX) ? g_timeouts[index] : 0;
}

uint32_t stub_last_recv_timeout(void)
{
    return stub_recv_timeout_at(g_recv_count - 1);
}

tcp_result_t tcp_port_connect(tcp_conn_t *conn, const char *ip, uint16_t port,
                              uint32_t timeout_ms)
{
    (void)ip;
    (void)port;
    (void)timeout_ms;
    g_connect_count++;
    if (g_connect_result == TCP_OK) {
        conn->fd = 3;
    }
    return g_connect_result;
}

tcp_result_t tcp_port_send(tcp_conn_t *conn, const uint8_t *data, size_t len)
{
    (void)conn;
    g_send_count++;
    if (g_send_result != TCP_OK) {
        return g_send_result;
    }
    if (g_sent_len + len <= SENT_MAX) {
        memcpy(&g_sent[g_sent_len], data, len);
        g_sent_len += len;
    }
    return TCP_OK;
}

tcp_result_t tcp_port_recv(tcp_conn_t *conn, uint8_t *buf, size_t len, uint32_t timeout_ms)
{
    tcp_result_t result = TCP_OK;

    (void)conn;
    if (g_recv_count < TIMEOUT_LOG_MAX) {
        g_timeouts[g_recv_count] = timeout_ms;
    }
    g_recv_count++;
    g_time += g_advance;

    if (g_q_head == g_q_tail) {
        return TCP_ERR_TIMEOUT;
    }
    {
        q_entry_t *e = &g_q[g_q_head];

        if (e->is_err) {
            result = e->err;
            g_q_head++;
        } else if (e->len - e->pos < len) {
            result = TCP_ERR_TIMEOUT;
        } else {
            memcpy(buf, &e->data[e->pos], len);
            e->pos += len;
            if (e->pos == e->len) {
                g_q_head++;
            }
        }
    }
    return result;
}

void tcp_port_close(tcp_conn_t *conn)
{
    g_close_count++;
    conn->fd = -1;
}

uint32_t tcp_port_now_ms(void)
{
    return g_time;
}
