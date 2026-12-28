/* 空運転防止。仕様：specs/001-dry-run-protection/spec.md */
#ifndef PUMP_DRY_RUN_H
#define PUMP_DRY_RUN_H

#include "ipc/msg.h"

#define LEVEL_LOW_MM 150       /* 水位下限値（FR-001） */
#define DRY_RUN_LIMIT_COUNT 30 /* 3 秒に当たる通知の回数（FR-001） */
#define FAULT_DRY_RUN 1        /* 空運転異常（FR-002） */

typedef struct {
    uint16_t low_count; /* 水位下限値以下の通知が続いた回数 */
    bool pump_running;  /* ポンプが運転中かどうか */
    bool fault;         /* 空運転異常かどうか */
} dry_run_t;

void dry_run_init(dry_run_t *self);

/* 水位の通知を処理する。空運転異常になったときは、notify に
 * MSG_FAULT_NOTIFY を作成して true を返す（FR-001、FR-002） */
bool dry_run_on_level(dry_run_t *self, const level_update_t *level, msg_t *notify);

/* 運転と停止の指令を処理する。空運転異常の間は、運転しない（FR-003） */
void dry_run_on_cmd(dry_run_t *self, const pump_cmd_t *cmd);

#endif /* PUMP_DRY_RUN_H */
