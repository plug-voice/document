# タスク間通信仕様

## 目的

タスクの間では、メッセージキューでメッセージを渡して通信する。この文書は、メッセージの一覧と項目の正本である。`src/ipc/msg.h` は、この文書の表から `tools/gen_msg_h.py` で生成する。

## 対象外

- メッセージを受信した後の、タスクごとの処理（機能ごとの `spec.md` と `plan.md` に書く）
- 割り込みハンドラとタスクの間の通知

## 通信の方式

- タスクは、受信用のメッセージキューを1つずつ持つ
- 送信するタスクは、受信するタスクのキューに `msg_t` を1件ずつ送る
- タスクの間で、変数を共有しない

## メッセージ一覧

| ID | 名前 | 送信 | 受信 | 契機 | 構造体 |
| --- | --- | --- | --- | --- | --- |
| 0x01 | MSG_LEVEL_UPDATE | level_task | pump_task | 100 ms 周期 | level_update_t |
| 0x02 | MSG_PUMP_CMD | ui_task | pump_task | 操作時 | pump_cmd_t |
| 0x03 | MSG_FAULT_NOTIFY | pump_task | ui_task | 異常の発生時 | fault_notify_t |

## 項目

### level_update_t

| 項目 | 型 | 単位 | 範囲 | 意味 |
| --- | --- | --- | --- | --- |
| level_mm | uint16_t | mm | 0〜2000 | 水位 |
| sensor_ok | bool | なし | true、false | 水位センサーの値が有効かどうか |

### pump_cmd_t

| 項目 | 型 | 単位 | 範囲 | 意味 |
| --- | --- | --- | --- | --- |
| run | bool | なし | true、false | true は運転、false は停止 |

### fault_notify_t

| 項目 | 型 | 単位 | 範囲 | 意味 |
| --- | --- | --- | --- | --- |
| fault | uint8_t | なし | 1 | 異常の種類。1 は空運転異常（FAULT_DRY_RUN） |
| level_mm | uint16_t | mm | 0〜2000 | 異常が発生したときの水位 |

## 異常時の扱い

- 受信するタスクのキューが満杯のとき、送信するタスクは待たずに、そのメッセージを破棄する
- 一覧にない ID のメッセージを受信したタスクは、そのメッセージを破棄する

## 変更の手順

手順は、スキル `add-message`（`.github/skills/add-message/SKILL.md`）に従う。
