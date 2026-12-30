#include "pump/dry_run.h"

void dry_run_init(dry_run_t *self) {
    self->low_count = 0;
    self->pump_running = false;
    self->fault = false;
}

bool dry_run_on_level(dry_run_t *self, const level_update_t *level, msg_t *notify) {
    if (!level->sensor_ok) {
        return false;
    }
    if (!self->pump_running || level->level_mm > LEVEL_LOW_MM) {
        self->low_count = 0;
        return false;
    }
    self->low_count++;
    if (self->low_count < DRY_RUN_LIMIT_COUNT) {
        return false;
    }
    self->pump_running = false;
    self->fault = true;
    notify->id = MSG_FAULT_NOTIFY;
    notify->body.fault_notify.fault = FAULT_DRY_RUN;
    notify->body.fault_notify.level_mm = level->level_mm;
    return true;
}

void dry_run_on_cmd(dry_run_t *self, const pump_cmd_t *cmd) {
    if (self->fault) {
        return;
    }
    self->pump_running = cmd->run;
    if (!cmd->run) {
        self->low_count = 0;
    }
}
