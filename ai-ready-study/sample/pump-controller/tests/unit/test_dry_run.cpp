// 空運転防止の単体テスト。テストの名前に、spec.md の受け入れ基準の番号を入れる
#include <gtest/gtest.h>

extern "C" {
#include "pump/dry_run.h"
}

namespace {

class DryRun : public ::testing::Test {
  protected:
    void SetUp() override {
        dry_run_init(&dry);
        pump_cmd_t run = {true};
        dry_run_on_cmd(&dry, &run);
    }

    // 同じ水位の通知を count 回送り、異常の通知が作成された回数を返す
    int Notify(uint16_t level_mm, int count, bool sensor_ok = true) {
        int notified = 0;
        level_update_t level = {level_mm, sensor_ok};
        for (int i = 0; i < count; i++) {
            if (dry_run_on_level(&dry, &level, &notify)) {
                notified++;
            }
        }
        return notified;
    }

    dry_run_t dry;
    msg_t notify = {};
};

TEST_F(DryRun, AC001_StopsAfter30LowLevels) {
    Notify(150, 29); // 水位 150 mm の通知を 29 回
    EXPECT_TRUE(dry.pump_running);
    Notify(150, 1); // 30 回目
    EXPECT_FALSE(dry.pump_running);
}

TEST_F(DryRun, AC002_KeepsRunningWhenLevelRecovers) {
    Notify(150, 29);
    Notify(151, 1);
    Notify(150, 29);
    EXPECT_TRUE(dry.pump_running);
}

TEST_F(DryRun, AC003_SendsFaultNotifyOnce) {
    EXPECT_EQ(Notify(150, 40), 1);
    EXPECT_EQ(notify.id, MSG_FAULT_NOTIFY);
    EXPECT_EQ(notify.body.fault_notify.fault, FAULT_DRY_RUN);
    EXPECT_EQ(notify.body.fault_notify.level_mm, 150);
}

TEST_F(DryRun, AC004_RejectsRunCommandDuringFault) {
    Notify(150, 30);
    pump_cmd_t run = {true};
    dry_run_on_cmd(&dry, &run);
    EXPECT_FALSE(dry.pump_running);
}

TEST_F(DryRun, AC005_IgnoresLevelWhenSensorIsNotOk) {
    Notify(150, 29);
    Notify(150, 1, false);
    EXPECT_TRUE(dry.pump_running);
    Notify(150, 1);
    EXPECT_FALSE(dry.pump_running);
}

TEST_F(DryRun, AC006_RestartsCountAfterPumpStops) {
    Notify(150, 29);
    pump_cmd_t stop = {false};
    dry_run_on_cmd(&dry, &stop);
    pump_cmd_t run = {true};
    dry_run_on_cmd(&dry, &run);
    Notify(150, 29);
    EXPECT_TRUE(dry.pump_running);
}

} // namespace
