# 6. 共通の文書

機能が増えると、同じ内容を複数の機能の文書に書くことになる。たとえば、水位の通知の定義は、空運転防止のほかに、水位センサーの異常を扱う機能でも必要になる。文書によって内容が食い違うと、AI はどちらが正しいのかを判断できない。そこで、共通の内容は1か所だけに書き、機能の文書からは参照する。

## 6.1 置き場所

共通の内容は、機能のフォルダとは別の `docs/` に書く。

サンプルでは、次の文書を置いている。

<div class="fit-narrow wrap-code" markdown>

| 文書 | 内容 |
| --- | --- |
| `docs/task-messaging.md` | タスク間通信仕様。タスクの間で受け渡すメッセージの一覧と項目 |
| `docs/coding-rules.md` | コーディング規約。ツールで判定できない決まりと、その理由 |
| `docs/test-policy.md` | テスト方針。テストの種類ごとに、確認することと合格の基準 |
| `docs/glossary.md` | 用語集 |
| `docs/decisions/` | 決定記録 |

</div>

## 6.2 参照

機能の文書には、共通の文書の内容を書き写さず、メッセージや用語の名前で参照する。

サンプルの `plan.md` は、送受信するメッセージを名前だけで書き、項目の定義はタスク間通信仕様に任せている。

```markdown
## インターフェース

- 受信：MSG_LEVEL_UPDATE、MSG_PUMP_CMD
- 送信：MSG_FAULT_NOTIFY（FR-002）。`dry_run.c` の処理が作成し、ポンプ制御タスクが表示タスクへ送信する

項目の定義は `docs/task-messaging.md` に従う。この設計で、メッセージの追加と変更はない。
```

## 6.3 読み込む条件

共通の文書は、必要な作業のときだけ AI に読ませる。すべてを毎回読み込ませると、1つの大きなファイルを渡すのと変わらない。

サンプルの `AGENTS.md` は、作業の内容と、そのときに読む文書を並べている。

```markdown
## 読む文書

- タスクの間で送受信するメッセージを追加、変更するとき：`docs/task-messaging.md`
- テストの種類とカバレッジの基準を確認するとき：`docs/test-policy.md`
- C のコードを書くとき：`docs/coding-rules.md`
- 用語の意味を確認するとき：`docs/glossary.md`
- 設計で選んだことの理由を確認するとき：`docs/decisions/`
```

## 6.4 メッセージの定義の正本

メッセージの定義は、タスク間通信仕様のほかに、コードのヘッダーファイルにも必要になる。両方を手で書くと食い違うので、どちらか1つを正本に決め、もう一方は正本から生成する。

サンプルでは、タスク間通信仕様の表を正本にし、ヘッダーファイル `src/ipc/msg.h` を表から生成している。表を正本にしたのは、メッセージを変更するときに、必ず仕様書がレビューされるようにするためである。

<picture>
  <source media="(max-width: 600px)" srcset="img/msg-source-narrow.png 2x">
  <img src="img/msg-source.png" alt="docs/task-messaging.md が正本で、メッセージ一覧の表と項目の表を持つ。src/ipc/msg.h は、この表から make msg で生成し、手では編集しない。機能の spec.md と plan.md は、メッセージを MSG_LEVEL_UPDATE のように名前で参照し、項目を書き写さない。AGENTS.md は、「タスクの間で送受信するメッセージを追加、変更するとき：docs/task-messaging.md」と、読み込む条件を付けて参照する">
</picture>

次は、タスク間通信仕様の表のうち、水位の通知の部分である。`level_task` は水位監視タスク、`pump_task` はポンプ制御タスクの、コードでの名前である。

```markdown
## メッセージ一覧

| ID | 名前 | 送信 | 受信 | 契機 | 構造体 |
| --- | --- | --- | --- | --- | --- |
| 0x01 | MSG_LEVEL_UPDATE | level_task | pump_task | 100 ms 周期 | level_update_t |

### level_update_t

| 項目 | 型 | 単位 | 範囲 | 意味 |
| --- | --- | --- | --- | --- |
| level_mm | uint16_t | mm | 0〜2000 | 水位 |
| sensor_ok | bool | なし | true、false | 水位センサーの値が有効かどうか |
```

この2つの表を直して `make msg` を実行すると、`msg.h` が生成される。`make msg` は、サンプルに用意した生成のスクリプトを実行するコマンドである。生成された `msg.h` では、表の行が次の定義になる。

```c
typedef enum {
    MSG_LEVEL_UPDATE = 0x01, /**< level_task から pump_task へ。100 ms 周期 */
    ...
} msg_id_t;

typedef struct {
    uint16_t level_mm; /**< 水位。単位は mm。範囲は 0〜2000 */
    bool sensor_ok; /**< 水位センサーの値が有効かどうか */
} level_update_t;
```

<div class="key-message" markdown>

複数の機能に共通する内容は、機能の外に**1か所だけ**書き、**読み込む条件**を付けて参照する。メッセージの定義は**正本を1つ**に決め、ヘッダーファイルは正本から生成する。

</div>
