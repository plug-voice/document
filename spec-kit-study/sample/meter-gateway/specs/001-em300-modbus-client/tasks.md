---

description: "EM-300 Modbus TCP クライアントの実装タスク"
---

# Tasks: EM-300 Modbus TCP クライアント

**Input**: `/specs/001-em300-modbus-client/` の設計文書（plan.md, spec.md, research.md, data-model.md, contracts/modbus_client_api.md, quickstart.md）

**Prerequisites**: plan.md, spec.md（どちらもあり）

**Tests**: 含める。plan.md の構成と quickstart.md が単体テストを前提にしており、README の「公開関数には単体テストを書く」にも従う。各ストーリーの中で、実装より先にテストを書き、失敗を確認する。

**Organization**: ユーザーストーリーごとにまとめる。US1・US2・US3 の順（優先度 P1・P2・P1）。US3 も P1 だが、US1 の通信経路（Foundational）の上に積むため最後に置く。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 並列実行できる（別ファイルで、未完了のタスクに依存しない）
- **[Story]**: 対応するユーザーストーリー（US1, US2, US3）
- `data-model.md` の制約は、タスク中の `data-model.md` `Entity.field` の引用で参照する（制約の文面は複製しない）

## Path Conventions

単一プロジェクト。`src/` と `tests/` をリポジトリ直下に置く（plan.md の Project Structure）。コメントと文書は日本語、動的メモリは使わない、`-Wall -Wextra -Werror` で警告なし（憲法）。

---

## Phase 1: Setup（共通の下準備）

**Purpose**: 抽象層への時刻関数の追加、テスト用スタブ、Makefile

- [X] T001 `src/tcp_port.h` に `uint32_t tcp_port_now_ms(void)` の宣言を追加する（単調増加のミリ秒。契約: contracts/modbus_client_api.md「抽象層への追加」）
- [X] T002 `src/tcp_port_posix.c` に `tcp_port_now_ms` を実装する（`clock_gettime(CLOCK_MONOTONIC)` を使い、ミリ秒に換算して `uint32_t` で返す）
- [X] T003 [P] `tests/tcp_port_stub.h` を作る。制御 API を宣言する: `stub_reset()`、接続結果の設定、`send` 結果の設定、受信キューへの追加（バイト列を渡す／`TCP_ERR_*` を返す）、送信記録の取得、現在時刻の設定と `recv` ごとに進める時間の設定、`connect`/`send`/`recv`/`close` の呼び出し回数、直近の `recv` の `timeout_ms` の取得（research.md D8）
- [X] T004 `tests/tcp_port_stub.c` を作り、`tcp_port.h` の 5 関数（`connect`/`send`/`recv`/`close`/`now_ms`）と T003 の制御 API を実装する。キューが空または要求長に足りないバイト数しかない `recv` は `TCP_ERR_TIMEOUT` を返す。静的配列のみで動的メモリは使わない（T003 に依存）
- [X] T005 **（T007 の後に行う。`src/modbus_client.c` ができる前に `APP_SRCS` へ加えると `make` が失敗する）** `Makefile` を更新する。`APP_SRCS` に `src/modbus_client.c` を追加し、`$(BUILD)/test_modbus_frame` と `$(BUILD)/test_modbus_client` のルールを既存の `test_log` と同じ書式で追加する（依存は `tests/test_X.c tests/tcp_port_stub.c src/modbus_client.c`。research.md D9）

---

## Phase 2: Foundational（全ストーリーの前提）

**Purpose**: 公開ヘッダ、クライアントの状態、送受信と失敗分類の共通経路

**⚠️ CRITICAL**: これが終わるまでユーザーストーリーに着手しない

- [X] T006 `src/modbus_client.h` を作る。契約どおりに定数（`MB_RESPONSE_TIMEOUT_MS`=500、`MB_CONNECT_TIMEOUT_MS`=3000、`MB_UNIT_ID`、`MB_INTERVAL_MIN_MS`/`MB_INTERVAL_MAX_MS`（値と範囲は `data-model.md` `mb_interval.ms` に従う）、`MB_FRAME_MAX`）、`mb_result_t`（data-model.md「通信結果」の 7 値）、`mb_measurements_t`（各フィールドの型と単位は `data-model.md` `mb_measurements_t.voltage_dv`、`mb_measurements_t.current_ca`、`mb_measurements_t.power_w`、`mb_measurements_t.energy_cwh` に従う）、`modbus_client_t`（`data-model.md` `modbus_client_t.conn`、`modbus_client_t.state`、`modbus_client_t.next_tid`、`modbus_client_t.last_exception`）、契約にある全関数の宣言を書く。インクルードガード、日本語コメント
- [X] T007 `src/modbus_client.c` を作り、`modbus_client_init`（`state`=DISCONNECTED、`next_tid`=1、`last_exception`=0。D6）、`modbus_client_connect`（`MB_CONNECT_TIMEOUT_MS` で `tcp_port_connect`。`TCP_OK` 以外はすべて `MB_ERR_CONNECT` で未接続のまま。接続済みでの再呼び出しの扱いは先に切断する。D2/D7）、`modbus_client_disconnect`（`tcp_port_close` して DISCONNECTED）を実装する。全関数で NULL 引数は `MB_ERR_ARG`（`modbus_client.h` に依存: T006）
- [X] T008 `src/modbus_client.c` に、まず `mb_parse_header`（契約のとおり。プロトコル ID ≠ 0、長さが 2 未満またはバッファ超過は `MB_ERR_BAD_RESPONSE`）を実装し、続けて内部関数 `transact()` を追加する。`transact()` の引数は要求フレームと長さ、トランザクション ID、応答の検査関数 `mb_result_t (*check)(const uint8_t *frame, size_t len, uint16_t tid, void *ctx)` と `ctx`（`mb_parse_*` を呼ぶ側が包んで渡す）。処理は次のとおり（D2/D3/D5）。(1) DISCONNECTED なら `tcp_port_*` を呼ばず `MB_ERR_DISCONNECTED`。(2) `tcp_port_send`、`TCP_ERR_CLOSED`/`TCP_ERR_IO` は接続を閉じて `MB_ERR_DISCONNECTED`。(3) 送信完了時の `tcp_port_now_ms` を起点に、先に 9 バイトを `tcp_port_recv`（待ち時間 500 ms）、次に MBAP の長さから決まる残りを `500 - 経過時間` で受信。経過が 500 ms 以上なら `recv` せず `MB_ERR_NO_RESPONSE`。`TCP_ERR_TIMEOUT` は `MB_ERR_NO_RESPONSE`、`CLOSED`/`IO` は `MB_ERR_DISCONNECTED`。(3') 先頭 9 バイトの受信後に `mb_parse_header` が `MB_ERR_BAD_RESPONSE` を返したとき（長さがバッファに入らない場合を含む）は、残りを受信せず `tcp_port_close` して DISCONNECTED にし、`MB_ERR_BAD_RESPONSE`。(4) 無応答・切断のときは `tcp_port_close` して DISCONNECTED。遅れた応答の読み捨てはしない。受信バッファは `MB_FRAME_MAX` の固定長配列。トランザクション ID は要求ごとに 1 増やす（初期値、巻き戻しの規則は `data-model.md` `modbus_client_t.next_tid` に従う）（T007 に依存、同一ファイル）

**Checkpoint**: クライアントの通信経路ができた。ストーリーを実装できる

---

## Phase 3: User Story 1 - 計測値の読み出し (Priority: P1) 🎯 MVP

**Goal**: 電圧・電流・有効電力・積算電力量を、固定小数点の整数として読み出す

**Independent Test**: スタブに仕様書の例（電圧 100.1 V、電流 1.23 A）などの応答を仕込み、`modbus_client_read_measurements` の出力が期待値と完全に一致する

### Tests for User Story 1

> 先にテストを書き、実装前に失敗することを確認する

- [X] T009 [P] [US1] `tests/test_modbus_frame.c` を作る（`tests/test.h` のマクロを使う）。`mb_build_read_request` の全 12 バイトの一致（機能コード 0x04、アドレス 0x0000、個数 6、トランザクション ID 1）、バッファ不足・`count` 範囲外・NULL で `MB_ERR_ARG`。`mb_decode_measurements` の換算: レジスタ `0x03E9`→`mb_measurements_t.voltage_dv`=1001、`0x007B`→`mb_measurements_t.current_ca`=123、有効電力 -500 W（`0xFFFFFE0C`、`mb_measurements_t.power_w`）、積算電力量 4,294,967,295（`mb_measurements_t.energy_cwh`）。`mb_parse_read_response` の正常系（レジスタ値の取り出し）と `mb_parse_header` の正常系・プロトコル ID ≠ 0・長さ範囲外
- [X] T010 [P] [US1] `tests/test_modbus_client.c` を作る。`modbus_client_read_measurements` について、仕様書の例の応答（4 項目一致）、有効電力 -500 W、積算電力量の最大値、続けて 2 回読み出し、送信された要求フレームの内容（スタブの送信記録）、NULL 引数で `MB_ERR_ARG`（通信回数 0）を検査する。`modbus_client_init`/`connect`/`disconnect` の基本（接続成功、`TCP_ERR_CONNECT`/`TCP_ERR_TIMEOUT` で `MB_ERR_CONNECT`）も含める

### Implementation for User Story 1

- [X] T011 [US1] `src/modbus_client.c` に `mb_build_read_request`、`mb_parse_read_response`（`mb_parse_header` は T008 で実装済み）（正常応答の検査と、検査項目すべての不一致で `MB_ERR_BAD_RESPONSE`、例外応答で `MB_ERR_EXCEPTION`。D4 の全項目。失敗時 `regs` を変更しない）、`mb_decode_measurements`（2 ワードを上位ワードが先で結合し、`power_w` は `uint32_t` に結合してから `int32_t` に解釈する。型は `data-model.md` `mb_measurements_t.power_w`、`mb_measurements_t.energy_cwh` に従う）を実装する（T008 に依存）
- [X] T012 [US1] `src/modbus_client.c` に `modbus_client_read_measurements` を実装する。入力レジスタ 0x0000 から 6 個を 1 要求で読み、`transact()` と `mb_parse_read_response` で検査し、成功時だけ `mb_decode_measurements` で `out` に書く。失敗時は `out` を変更しない（FR-016）（T011 に依存）
- [X] T013 [US1] `make test` で T009・T010 が通ることを確認し、`make` が警告なしでビルドできることを確認する

**Checkpoint**: US1 だけで計測値の読み出しが動き、単独でテストできる（MVP）

---

## Phase 4: User Story 2 - 計測周期の読み書き (Priority: P2)

**Goal**: 計測周期（ms）を読み出し、範囲内の値を書き込める。範囲外の書き込みは送らない

**Independent Test**: 100・1000・10000 を書き込み、読み戻した値が一致する。99・10001 は送信回数 0 で `MB_ERR_ARG`

### Tests for User Story 2

- [X] T014 [P] [US2] `tests/test_modbus_frame.c` に追記する。`mb_build_write_request` の全 12 バイトの一致（機能コード 0x06、アドレス 0x0100）、`mb_parse_write_response` の正常系（アドレスと値の一致）、読み出し応答（機能コード 0x03、アドレス 0x0100、個数 1）で値が範囲外（50、20000）でもそのまま取り出せること（`data-model.md` `mb_interval.ms` の読み出し規則。FR-017）
- [X] T015 [P] [US2] `tests/test_modbus_client.c` に追記する。`modbus_client_read_interval`（1000 ms、範囲外の 50 と 20000 がそのまま返る）、`modbus_client_write_interval`（100/1000/10000 の書き込みと読み戻し、範囲は `data-model.md` `mb_interval.ms` に従う。99 と 10001 は `MB_ERR_ARG` で送信回数 0）、EM-300 が書き込みに例外 0x03 を返した場合は `MB_ERR_EXCEPTION`、書き込みが応答なし／切断のときその失敗が返り成功にならないこと（FR-018）、失敗時に出力が変わらないこと

### Implementation for User Story 2

- [X] T016 [US2] `src/modbus_client.c` に `mb_build_write_request` と `mb_parse_write_response`（アドレスと値の不一致を含む D4 の検査）を実装する（T011 と同一ファイルのため後に行う）
- [X] T017 [US2] `src/modbus_client.c` に `modbus_client_read_interval`（保持レジスタ 0x0100 を機能コード 0x03 で 1 個読む。値の範囲は検査しない）と `modbus_client_write_interval`（範囲は `data-model.md` `mb_interval.ms` に従って検査し、範囲外は送信せず `MB_ERR_ARG`。それ以外は機能コード 0x06 で書く）を実装する（T016 に依存）
- [X] T018 [US2] `make test` で T014・T015 が通ることを確認する

**Checkpoint**: US1 と US2 がそれぞれ単独で動く

---

## Phase 5: User Story 3 - 失敗の原因の区別 (Priority: P1)

**Goal**: 例外応答・応答なし・接続失敗・切断・不正な応答・入力の誤りを区別でき、失敗後の接続の扱いが分類どおりになる

**Independent Test**: スタブに各場面を仕込み、戻り値と接続の状態（`close` 回数、再要求時に `send`/`recv` が呼ばれないこと）が失敗の分類の表と一致する

### Tests for User Story 3

- [X] T019 [P] [US3] `tests/test_modbus_frame.c` に追記する。例外応答 0x01〜0x04 が `MB_ERR_EXCEPTION` で `*out_exception` に入ること、未定義の例外コード 0x00・0x05、およびトランザクション ID・プロトコル ID・長さ・ユニット ID・機能コード・バイト数・書き込みのアドレス・書き込みの値の各不一致が `MB_ERR_BAD_RESPONSE` になること、失敗時に `regs` が変わらないこと（SC-003、FR-015、FR-016）。あわせて、全 `mb_*` 公開関数（`mb_build_read_request`、`mb_build_write_request`、`mb_parse_header`、`mb_parse_read_response`、`mb_parse_write_response`、`mb_decode_measurements`）の NULL 引数が `MB_ERR_ARG`（`mb_decode_measurements` は戻り値がないため、クラッシュせず出力が変わらないこと）になること（憲法 III）。`mb_parse_header` の長さがバッファ超過・2 未満のケースも含める
- [X] T020 [P] [US3] `tests/test_modbus_client.c` に追記する。(a) 例外応答 4 種類を区別でき `modbus_client_last_exception` が 0x01〜0x04、それ以外の結果では 0 を返し、例外応答のあとは接続を維持して再接続なしで次の操作が成功する。(b) 応答なし: 全く届かない、ヘッダだけ届く、本体の途中まで届く。1 回目の `recv` の `timeout_ms` が 500、2 回目が `500 - 経過時間` で、各呼び出しの待ち時間の上限が送信完了からの 500 ms を超えないこと（SC-004）、経過 500 ms 以上なら `recv` せず無応答、`close` 1 回。(c) 切断: 送信中、受信前、受信の途中（`CLOSED`/`IO`）。受信済みの一部が出力に反映されない。(d) 不正な応答（各不一致と未定義の例外コード）で接続を閉じる。(e) 接続が閉じられた後の要求が `MB_ERR_DISCONNECTED` で `send`/`recv` を呼ばず、再接続後に成功する（切断・応答なし・不正な応答のそれぞれのあと）。(f) 入力の誤りのあとは再接続なしで成功する（SC-005）。(g) 全 `modbus_client_*` 公開関数（`init`、`connect`（`c`・`ip` それぞれ NULL）、`disconnect`、`read_measurements`、`read_interval`、`write_interval`、`last_exception`）の NULL 引数で `MB_ERR_ARG`（`last_exception` は 0）となり、通信回数が 0 であること（憲法 III）。(h) 応答ヘッダの長さがバッファに入らない場合は、残りを `recv` せず `MB_ERR_BAD_RESPONSE` で接続を閉じること

### Implementation for User Story 3

- [X] T021 [US3] `src/modbus_client.c` の `transact()` に、受信した応答の検査結果の扱いを実装する。`MB_ERR_EXCEPTION` は接続を維持し、例外コードを `modbus_client_t.last_exception` に保存する。`MB_ERR_BAD_RESPONSE` は `tcp_port_close` して DISCONNECTED にする。例外応答以外の結果では `last_exception` を 0 に戻す。出力引数は成功時にだけ書く（D2/D4。T012・T017 に依存）
- [X] T022 [US3] `src/modbus_client.c` に `modbus_client_last_exception` を実装する（直近が例外応答のときだけ 0x01〜0x04、それ以外は 0。NULL は 0 を返す）（T021 に依存）
- [X] T023 [US3] `make test` で T019・T020 が通ることを確認する。失敗するケースがあれば `src/modbus_client.c` の `transact()` と `mb_parse_*` を直す

**Checkpoint**: 3 つのストーリーがすべて単独で検証できる

---

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T024 `make clean && make && make test` を実行し、警告なしでビルドでき、`build/test_modbus_frame` と `build/test_modbus_client` を含む全テストが終了コード 0 で終わることを確認する（quickstart.md の手順）
- [X] T025 [P] `src/modbus_client.h` の公開関数のコメントを契約（contracts/modbus_client_api.md「振る舞いの保証」）と照合して修正する（書き込みの結果不明、スレッド非対応、失敗時に出力を変更しないこと）
- [X] T026 憲法の 5 原則の確認: `grep -n "malloc\|free" src/modbus_client.c tests/tcp_port_stub.c` が空であること、`src/modbus_client.c` が `tcp_port.h` 以外の OS 依存ヘッダを include していないこと
- [X] T027 quickstart.md の「期待する結果」の表の各場面にテストがあることを確認し、足りないものを `tests/test_modbus_frame.c` か `tests/test_modbus_client.c` に追加する

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: 依存なし。T003 → T004、T001 → T002
- **Foundational (Phase 2)**: Setup の T001 に依存（`tcp_port_now_ms` を使う）。T006 → T007 → T008（`mb_parse_header` を含む）。Makefile（T005）は `src/modbus_client.c` ができる T007 の後に行う
- **US1 (Phase 3)**: Foundational に依存。テスト（T009・T010）→ 実装（T011 → T012）→ T013
- **US2 (Phase 4)**: Foundational と T011 に依存（同じ `mb_parse_*` を使う）。US1 の関数の上に足すが、テストは単独で通る
- **US3 (Phase 5)**: US1・US2 の実装（T012、T017）に依存。`transact()` を仕上げる
- **Polish (Phase 6)**: すべてのストーリーの後

### 同一ファイルの制約

`src/modbus_client.c`、`tests/test_modbus_frame.c`、`tests/test_modbus_client.c` は複数のタスクが触るため、同一ファイルのタスクは並列にしない。[P] は別ファイルの組（`test_modbus_frame.c` と `test_modbus_client.c`）にだけ付けた。

### Parallel Opportunities

- T003（スタブヘッダ）は T001・T002 と並列にできる
- 各ストーリーのフレーム層テストとクライアント層テスト（別ファイル）は並列にできる: T009 と T010、T014 と T015、T019 と T020
- T025 は T024 の後、T026・T027 と並列にできる

## Parallel Example: User Story 1

```bash
Task: "T009 tests/test_modbus_frame.c にフレーム層のテストを書く"
Task: "T010 tests/test_modbus_client.c にクライアント層のテストを書く"
```

---

## Implementation Strategy

### MVP First（US1 のみ）

1. Phase 1: Setup
2. Phase 2: Foundational
3. Phase 3: US1
4. **停止して検証**: `make test` で US1 のテストが通ることを確認する

### Incremental Delivery

1. Setup + Foundational → 通信経路ができる
2. US1 → 計測値の読み出し（MVP）
3. US2 → 計測周期の読み書き
4. US3 → 失敗の原因の区別と、失敗後の接続の扱い
5. 各段階で `make test` を通し、前の段階を壊さない

## Notes

- 時刻・通信はすべて `tcp_port.h` 経由にする（憲法 IV）。`modbus_client.c` にソケット API を直接書かない
- 失敗時は出力引数を変更しない（FR-016）
- 各タスクまたは論理的なまとまりごとにコミットする

## Phase 7: Convergence

- [X] T028 `src/modbus_client.c` で、例外応答の後に入力の誤り（`modbus_client_write_interval` の範囲外、NULL 以外の引数エラー）や接続失敗（`modbus_client_connect` の失敗）で戻ったときも `modbus_client_t.last_exception` を 0 に戻す（現状は `transact()` を通る場合しか 0 にならず、例外コード 3 のあとに `write_interval(c, 0)` が `MB_ERR_ARG` を返しても `modbus_client_last_exception` が 3 のまま）。あわせて `tests/test_modbus_client.c` に、例外応答のあとに範囲外書き込み・接続失敗を行うと `modbus_client_last_exception` が 0 になるテストを追加する。per data-model.md `modbus_client_t.last_exception` / contracts「振る舞いの保証」(partial)
