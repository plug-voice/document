/* 単体テスト用の最小限のマクロ。 */
#ifndef TEST_H
#define TEST_H

#include <stdio.h>

static int g_test_failures = 0;

#define TEST_ASSERT(cond)                                              \
    do {                                                               \
        if (!(cond)) {                                                 \
            printf("  FAIL %s:%d: %s\n", __FILE__, __LINE__, #cond);   \
            g_test_failures++;                                         \
        }                                                              \
    } while (0)

#define RUN_TEST(fn)            \
    do {                        \
        printf("%s\n", #fn);    \
        fn();                   \
    } while (0)

#define TEST_RESULT() (g_test_failures == 0 ? 0 : 1)

#endif /* TEST_H */
