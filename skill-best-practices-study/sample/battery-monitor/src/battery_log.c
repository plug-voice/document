#include "battery_log.h"

#include <stdio.h>

#define LOG_NUM       16u
#define LOG_TEXT_LEN  16u

static battery_info_t s_log[LOG_NUM];
static uint32_t s_count;

void battery_log_add(battery_info_t *info)
{
    s_log[s_count % LOG_NUM] = *info;
    s_count++;
}

void battery_log_dump(battery_log_write_t write, void *arg)
{
    char text[LOG_TEXT_LEN];
    uint32_t i;

    for (i = 0u; i < LOG_NUM; i++) {
        sprintf(text, "%5u mV, %3u %%\r\n", s_log[i].mv, s_log[i].percent);
        write(text, arg);
    }
}
