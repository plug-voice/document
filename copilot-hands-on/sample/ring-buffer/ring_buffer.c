#include "ring_buffer.h"

void rb_init(ring_buffer_t *rb)
{
    rb->head = 0;
    rb->tail = 0;
    rb->count = 0;
}

bool rb_put(ring_buffer_t *rb, uint8_t data)
{
    if (rb->count >= RB_SIZE) {
        return false;
    }

    rb->buf[rb->head] = data;
    rb->head = (uint16_t)((rb->head + 1u) % RB_SIZE);
    rb->count++;
    return true;
}

bool rb_get(ring_buffer_t *rb, uint8_t *data)
{
    if (rb->count == 0u) {
        return false;
    }

    *data = rb->buf[rb->tail];
    rb->tail = (uint16_t)((rb->tail + 1u) % RB_SIZE);
    rb->count--;
    return true;
}
