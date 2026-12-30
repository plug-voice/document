# 6. 機能横断の文書

機能が増えると、タスクの間で受け渡すメッセージの定義のように、同じ内容を複数の機能の文書に書くことになる。片方だけが変更されて食い違うと、AI はどちらが正しいのかを判断できない。そこで、共通の内容は1か所だけに書き、機能の文書からは参照する。

## 6.1 置き場所

共通の内容は、機能のフォルダとは別の `docs/` に書く。サンプルでは、次の文書を置いている。

<div class="fit-narrow wrap-code" markdown>

| 文書 | 内容 |
| --- | --- |
| `docs/task-messaging.md` | タスク間通信仕様。タスクの間で受け渡すメッセージの一覧と項目 |
| `docs/coding-rules.md` | コーディング規約。ツールで判定できない決まりと、その理由 |
| `docs/test-policy.md` | 試験方針。試験の種類ごとに、確認することと合格の基準 |
| `docs/glossary.md` | 用語集 |
| `docs/decisions/` | 決定記録 |

</div>

## 6.2 参照

機能の文書には、共通の文書の内容を書き写さず、メッセージや用語の名前で参照する。サンプルの `spec.md` は、水位を通知するメッセージを、MSG_LEVEL_UPDATE という名前で参照している。メッセージの項目の型や範囲は、`spec.md` には書いていない。

```markdown
## 前提

- 水位は、水位監視タスクが 100 ms 周期で通知する（`docs/task-messaging.md` の MSG_LEVEL_UPDATE）。
```

要件を読むのに欠かせない値は、正本の文書の名前を添えて書く。「前提」の 100 ms 周期が、これに当たる。

## 6.3 読み込む条件

共通の文書は、必要な作業のときだけ AI に読ませる。すべてを毎回読み込ませると、1つの大きなファイルを渡すのと変わらない。サンプルの `AGENTS.md` は、作業の内容と、そのときに読む文書を並べている。

```markdown
## 読む文書

- タスクの間で送受信するメッセージを追加、変更するとき：`docs/task-messaging.md`
- 試験の種類とカバレッジの基準を確認するとき：`docs/test-policy.md`
- C のコードを書くとき：`docs/coding-rules.md`
- 用語の意味を確認するとき：`docs/glossary.md`
- 設計で選んだことの理由を確認するとき：`docs/decisions/`
```

## 6.4 メッセージの定義の正本

メッセージの定義は、タスク間通信仕様のほかに、コードのヘッダーファイルにも必要になる。両方を手で書くと食い違うので、どちらか1つを正本に決め、もう一方は正本から生成する。サンプルでは、タスク間通信仕様の表を正本にし、ヘッダーファイル `src/ipc/msg.h` を表から生成している。メッセージの変更が、必ず仕様のレビューを通るようにするためである。

<picture>
  <source media="(max-width: 600px)" srcset="img/msg-source-narrow.png 2x">
  <img src="img/msg-source.png" alt="docs/task-messaging.md が正本で、メッセージ一覧の表と項目の表を持つ。src/ipc/msg.h は、この表から make msg で生成し、手では編集しない。機能の spec.md と plan.md は、メッセージを MSG_LEVEL_UPDATE のように名前で参照し、項目を書き写さない。AGENTS.md は、「タスクの間で送受信するメッセージを追加、変更するとき：docs/task-messaging.md」と、読み込む条件を付けて参照する">
</picture>

表には、メッセージの一覧と、メッセージごとの項目を書く。次は、表の一部である。`level_task` は水位監視タスク、`pump_task` はポンプ制御タスクである。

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

`make msg` を実行すると、この表から `msg.h` の構造体の定義が生成される。生成するスクリプトは、サンプルの `tools/gen_msg_h.py` である。

<div class="key-message" markdown>

複数の機能に共通する内容は、機能の外に**1か所だけ**書き、**読み込む条件**を付けて参照する。メッセージの定義は**正本を1つ**に決め、ほかは正本から生成するか参照する。

</div>
