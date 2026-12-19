/* 電力計ゲートウェイのファームウェア。PC 用のエントリポイント。 */
#include "log.h"

int main(void)
{
    log_set_level(LOG_INFO);
    log_write(LOG_INFO, "meter-gateway started");
    return 0;
}
