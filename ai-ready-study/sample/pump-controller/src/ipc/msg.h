/* このファイルは生成物である。直接編集しない。
 * 正本：docs/task-messaging.md　生成：python3 tools/gen_msg_h.py */
#ifndef IPC_MSG_H
#define IPC_MSG_H

#include <stdbool.h>
#include <stdint.h>

/** メッセージの ID */
typedef enum {
    MSG_LEVEL_UPDATE = 0x01, /**< level_task から pump_task へ。100 ms 周期 */
    MSG_PUMP_CMD = 0x02, /**< ui_task から pump_task へ。操作時 */
    MSG_FAULT_NOTIFY = 0x03, /**< pump_task から ui_task へ。異常の発生時 */
} msg_id_t;

typedef struct {
    uint16_t level_mm; /**< 水位。単位は mm。範囲は 0〜2000 */
    bool sensor_ok; /**< 水位センサーの値が有効かどうか */
} level_update_t;

typedef struct {
    bool run; /**< true は運転、false は停止 */
} pump_cmd_t;

typedef struct {
    uint8_t fault; /**< 異常の種類。1 は空運転異常（FAULT_DRY_RUN）。範囲は 1 */
    uint16_t level_mm; /**< 異常が発生したときの水位。単位は mm。範囲は 0〜2000 */
} fault_notify_t;

/** タスクの間で渡すメッセージ */
typedef struct {
    msg_id_t id;
    union {
        level_update_t level_update;
        pump_cmd_t pump_cmd;
        fault_notify_t fault_notify;
    } body;
} msg_t;

#endif /* IPC_MSG_H */
