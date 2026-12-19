/* tcp_port.h のテスト用スタブの制御 API。実機にも実ソケットにも触れない。 */
#ifndef TCP_PORT_STUB_H
#define TCP_PORT_STUB_H

#include <stddef.h>
#include <stdint.h>

#include "tcp_port.h"

/* 状態をすべて初期化する（接続・送信は成功、受信キューは空、時刻は 0）。 */
void stub_reset(void);

void stub_set_connect_result(tcp_result_t r);
void stub_set_send_result(tcp_result_t r);

/* 受信キューにバイト列を追加する。1 回の recv で要求より少ない分しか残っていなければ TCP_ERR_TIMEOUT。 */
void stub_push_recv(const uint8_t *data, size_t len);
/* 受信キューに、次の recv が返すエラーを追加する。 */
void stub_push_recv_error(tcp_result_t r);

/* 送信記録（send されたバイト列の蓄積） */
const uint8_t *stub_sent_data(void);
size_t stub_sent_len(void);
void stub_clear_sent(void);

/* 時刻の制御: now_ms が返す値と、recv の呼び出しのたびに進める時間 */
void stub_set_time(uint32_t ms);
void stub_set_recv_advance(uint32_t ms);

/* 呼び出し回数 */
int stub_connect_count(void);
int stub_send_count(void);
int stub_recv_count(void);
int stub_close_count(void);

/* index 番目（0 始まり）の recv に渡された timeout_ms と、直近の値 */
uint32_t stub_recv_timeout_at(int index);
uint32_t stub_last_recv_timeout(void);

#endif /* TCP_PORT_STUB_H */
