#ifndef BATTERY_LOG_H
#define BATTERY_LOG_H

#include <stddef.h>

#include "battery.h"

typedef void (*battery_log_write_t)(char *text, void *arg);

void battery_log_add(battery_info_t *info);
void battery_log_dump(battery_log_write_t write, void *arg);

#endif
