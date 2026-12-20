#ifndef RING_BUFFER_H
#define RING_BUFFER_H

#include <stdbool.h>
#include <stdint.h>

/* バッファに格納できるデータの数 */
#define RB_SIZE 16u

typedef struct {
    uint8_t  buf[RB_SIZE];
    uint16_t head;  /* 次に書き込む位置 */
    uint16_t tail;  /* 次に読み出す位置 */
    uint16_t count; /* 格納されているデータの数 */
} ring_buffer_t;

/* バッファを空の状態にする */
void rb_init(ring_buffer_t *rb);

/* データを1バイト書き込む。満杯のときは書き込まずに false を返す */
bool rb_put(ring_buffer_t *rb, uint8_t data);

/* 最も古いデータを1バイト読み出す。空のときは false を返す */
bool rb_get(ring_buffer_t *rb, uint8_t *data);

#endif /* RING_BUFFER_H */
