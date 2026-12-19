/* TCP 接続の抽象層。PC では tcp_port_posix.c、実機では TCP/IP スタック用の実装を使う。 */
#ifndef TCP_PORT_H
#define TCP_PORT_H

#include <stddef.h>
#include <stdint.h>

typedef enum {
    TCP_OK = 0,
    TCP_ERR_CONNECT, /* 接続できなかった */
    TCP_ERR_TIMEOUT, /* 時間内に完了しなかった */
    TCP_ERR_CLOSED,  /* 相手が切断した */
    TCP_ERR_IO       /* そのほかの送受信エラー */
} tcp_result_t;

typedef struct {
    int fd; /* 未接続のときは -1 */
} tcp_conn_t;

/* ip（"192.168.0.10" の形式）の port に接続する。 */
tcp_result_t tcp_port_connect(tcp_conn_t *conn, const char *ip, uint16_t port,
                              uint32_t timeout_ms);

/* data の len バイトをすべて送信する。 */
tcp_result_t tcp_port_send(tcp_conn_t *conn, const uint8_t *data, size_t len);

/* len バイトを受信するまで待つ。timeout_ms 以内にそろわなければ TCP_ERR_TIMEOUT を返す。 */
tcp_result_t tcp_port_recv(tcp_conn_t *conn, uint8_t *buf, size_t len,
                           uint32_t timeout_ms);

void tcp_port_close(tcp_conn_t *conn);

/* 単調増加のミリ秒。応答全体の待ち時間（500 ms）の計測に使う。差は符号なしの引き算で求める。 */
uint32_t tcp_port_now_ms(void);

#endif /* TCP_PORT_H */
