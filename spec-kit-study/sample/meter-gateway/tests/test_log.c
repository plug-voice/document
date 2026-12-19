#include "log.h"
#include "test.h"

#include <string.h>

static char s_last[128];
static int s_count;

static void capture(const char *line)
{
    strncpy(s_last, line, sizeof(s_last) - 1);
    s_last[sizeof(s_last) - 1] = '\0';
    s_count++;
}

static void test_writes_level_and_message(void)
{
    s_count = 0;
    log_set_sink(capture);
    log_set_level(LOG_INFO);
    log_write(LOG_WARN, "value=%d", 42);
    TEST_ASSERT(s_count == 1);
    TEST_ASSERT(strcmp(s_last, "[WARN] value=42") == 0);
}

static void test_drops_below_min_level(void)
{
    s_count = 0;
    log_set_sink(capture);
    log_set_level(LOG_WARN);
    log_write(LOG_INFO, "ignored");
    TEST_ASSERT(s_count == 0);
}

int main(void)
{
    RUN_TEST(test_writes_level_and_message);
    RUN_TEST(test_drops_below_min_level);
    return TEST_RESULT();
}
