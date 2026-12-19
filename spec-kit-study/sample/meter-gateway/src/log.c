#include "log.h"

#include <stdarg.h>
#include <stdio.h>

#define LOG_LINE_MAX 128

static void default_sink(const char *line)
{
    puts(line);
}

static log_level_t s_min_level = LOG_INFO;
static log_sink_t s_sink = default_sink;

void log_set_level(log_level_t min_level)
{
    s_min_level = min_level;
}

void log_set_sink(log_sink_t sink)
{
    s_sink = (sink != NULL) ? sink : default_sink;
}

void log_write(log_level_t level, const char *fmt, ...)
{
    static const char *const names[] = {"DEBUG", "INFO", "WARN", "ERROR"};
    char line[LOG_LINE_MAX];
    int n;
    va_list args;

    if (level < s_min_level || level > LOG_ERROR || fmt == NULL) {
        return;
    }
    n = snprintf(line, sizeof(line), "[%s] ", names[level]);
    va_start(args, fmt);
    (void)vsnprintf(line + n, sizeof(line) - (size_t)n, fmt, args);
    va_end(args);
    s_sink(line);
}
