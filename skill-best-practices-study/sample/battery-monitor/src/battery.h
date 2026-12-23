#ifndef BATTERY_H
#define BATTERY_H

#include <stdbool.h>
#include <stdint.h>

#define BATTERY_SAMPLE_NUM  8u
#define BATTERY_SOC_NUM     5u

typedef struct {
    uint16_t mv;        /* 電圧 [mV] */
    uint8_t  percent;   /* 残量 [%] */
} battery_info_t;

void battery_init(void);
void battery_start(void);
void battery_adc_isr(void);
bool battery_get_info(battery_info_t *info);
uint8_t battery_mv_to_percent(uint16_t mv);

#endif
