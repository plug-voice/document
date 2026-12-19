# データモデル

## 計測値 `mb_measurements_t`

| フィールド | 型 | 単位 | 元のレジスタ |
| --- | --- | --- | --- |
| `voltage_dv` | `uint16_t` | 0.1 V | 0x0000 |
| `current_ca` | `uint16_t` | 0.01 A | 0x0001 |
| `power_w` | `int32_t` | 1 W（負あり） | 0x0002〜0x0003（上位ワードが先） |
| `energy_cwh` | `uint32_t` | 0.01 kWh | 0x0004〜0x0005（上位ワードが先） |

例: 電圧レジスタ `0x03E9` → `voltage_dv = 1001`（100.1 V）。電流 `0x007B` → `current_ca = 123`（1.23 A）。
有効電力は 2 ワードを `uint32_t` に結合してから `int32_t` に解釈する（-500 W → `0xFFFFFE0C`）。

## 計測周期 `mb_interval`（論理エンティティ。構造体は作らず、`uint16_t` の値として扱う）

| フィールド | 型 | 単位 | 制約 |
| --- | --- | --- | --- |
| `ms` | `uint16_t` | ms | 書き込みは 100〜10000。読み出しは範囲を検査しない |

`mb_interval.ms` は `uint16_t`（ms）。有効範囲 `MB_INTERVAL_MIN_MS`（100）〜`MB_INTERVAL_MAX_MS`（10000）。範囲外の書き込みは送信せず `MB_ERR_ARG`。読み出した値は範囲外でも検査せず、そのまま返す。

## 通信結果 `mb_result_t`

`MB_OK` / `MB_ERR_ARG` / `MB_ERR_CONNECT` / `MB_ERR_DISCONNECTED` / `MB_ERR_EXCEPTION` / `MB_ERR_NO_RESPONSE` / `MB_ERR_BAD_RESPONSE`。対応は [research.md](./research.md) D2。

## クライアント `modbus_client_t`（呼び出し側が確保）

| フィールド | 型 | 内容 |
| --- | --- | --- |
| `conn` | `tcp_conn_t` | 抽象層の接続 |
| `state` | 列挙 | `MB_STATE_DISCONNECTED`（初期）／`MB_STATE_CONNECTED` |
| `next_tid` | `uint16_t` | 次の要求のトランザクション ID。初期値は 1。要求ごとに 1 増やし、0xFFFF の次は 0（research.md D6） |
| `last_exception` | `uint8_t` | 直近の例外コード（例外応答のとき有効。それ以外の結果では 0） |

### 状態遷移

```text
DISCONNECTED --connect 成功--> CONNECTED
DISCONNECTED --connect 失敗--> DISCONNECTED（MB_ERR_CONNECT）
CONNECTED --disconnect--> DISCONNECTED
CONNECTED --送受信で CLOSED/IO（切断）、応答なし（500 ms）、不正な応答（ID 不一致を含む）--> DISCONNECTED（接続を閉じる）
CONNECTED --例外応答（例外コード 0x01〜0x04）、入力の誤り（通信しない）--> CONNECTED
DISCONNECTED --読み書き要求--> DISCONNECTED（MB_ERR_DISCONNECTED、通信しない。呼び出し側が再接続するまで）
```

## フレーム

要求（`mb_build_*` が書き出す）:

| 種類 | 長さ | 内容 |
| --- | --- | --- |
| 読み出し（0x03 / 0x04） | 12 バイト | MBAP 7 + 機能コード + 開始アドレス 2 + レジスタ数 2 |
| 書き込み（0x06） | 12 バイト | MBAP 7 + 機能コード + アドレス 2 + 値 2 |

応答（`mb_parse_*` が検査する）: 正常は読み出しで 9 + 2n バイト、書き込みで 12 バイト。例外応答は 9 バイト。トランザクション ID、プロトコル ID、長さ、ユニット ID、機能コード、バイト数、書き込みのアドレスと値のいずれかが要求と合わない場合と、未定義の例外コードは `MB_ERR_BAD_RESPONSE`（research.md D4）。
