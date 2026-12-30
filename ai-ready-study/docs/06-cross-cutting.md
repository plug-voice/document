# 6. 機能横断の文書

機能が増えると、タスクの間で受け渡すメッセージの定義のように、同じ内容を複数の機能の文書に書くことになる。片方だけが変更されて食い違うと、AI はどちらが正しいのかを判断できない。そこで、共通の内容は1か所だけに書き、機能の文書からは参照する。

## 6.1 置き場所

共通の内容は、機能のフォルダとは別の `docs/` に書く。`pump-controller` では、次の文書を `docs/` に置いている。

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

機能の文書には、共通の文書の内容を書き写さず、名前で参照する。`pump-controller` の `spec.md` は、水位を通知するメッセージを、MSG_LEVEL_UPDATE という名前で参照している。項目の型や範囲は、`spec.md` には書いていない。100 ms の周期のように、要件の判定に使う値は、出どころの文書を添えて書く。

```markdown
## 前提

- 水位は、水位監視タスクが 100 ms 周期で通知する（`docs/task-messaging.md` の MSG_LEVEL_UPDATE）。水位下限値以下の通知が 30 回続いたことを、3 秒続いたとみなす。
```

## 6.3 読み込む条件

共通の文書は、必要な作業のときだけ AI に読ませる。すべてを毎回読み込ませると、1つの大きなファイルと同じ見落としが起こる。`pump-controller` の `AGENTS.md` は、作業の内容と、そのときに読む文書を並べている。

```markdown
## 読む文書

- タスクの間で送受信するメッセージを追加、変更するとき：`docs/task-messaging.md`
- 試験の種類とカバレッジの基準を確認するとき：`docs/test-policy.md`
- C のコードを書くとき：`docs/coding-rules.md`
- 用語の意味を確認するとき：`docs/glossary.md`
- 設計で選んだことの理由を確認するとき：`docs/decisions/`
```

## 6.4 データ構造の正本

メッセージの定義は、仕様書のほかに、コードのヘッダーファイルにも必要になる。両方を手で書くと食い違うので、どちらか1つを正本に決め、もう一方は正本から生成する。`pump-controller` では、タスク間通信仕様の表を正本にし、`src/ipc/msg.h` を `make msg` で表から生成している。

<picture>
  <source media="(max-width: 600px)" srcset="img/msg-source-narrow.png 2x">
  <img src="img/msg-source.png" alt="docs/task-messaging.md が正本で、メッセージ一覧の表と項目の表を持つ。src/ipc/msg.h は、この表から make msg で生成し、手では編集しない。機能の spec.md と plan.md は、メッセージを MSG_LEVEL_UPDATE のように名前で参照し、項目を書き写さない。AGENTS.md は、「タスクの間で送受信するメッセージを追加、変更するとき：docs/task-messaging.md」と、読み込む条件を付けて参照する">
</picture>

表には、メッセージの一覧と、メッセージごとの項目を書く。次は、表の一部である。`level_task` は水位監視タスク、`pump_task` はポンプ制御タスクである。

```markdown
## メッセージ一覧
| ID | 名前 | 送信 | 受信 | 契機 | 項目 |
| --- | --- | --- | --- | --- | --- |
| 0x01 | MSG_LEVEL_UPDATE | level_task | pump_task | 100 ms 周期 | level_update_t |
### level_update_t
| 項目 | 型 | 単位 | 範囲 | 意味 |
| --- | --- | --- | --- | --- |
| level_mm | uint16_t | mm | 0〜2000 | 水位 |
| sensor_ok | bool | なし | true、false | 水位センサーの値が有効かどうか |
```

この表から、次の定義が `msg.h` に生成される。

```c
typedef struct {
    uint16_t level_mm; /**< 水位。単位は mm。範囲は 0〜2000 */
    bool sensor_ok; /**< 水位センサーの値が有効かどうか */
} level_update_t;
```

表を正本にしたのは、メッセージの変更が必ず仕様のレビューを通るようにするためである。この理由は、3.3 の決定記録に残している。

<div class="key-message" markdown>

複数の機能に共通する内容は、機能の外に**1か所だけ**書き、**読み込む条件**を付けて参照する。データ構造の定義は**正本を1つ**に決め、ほかは正本から生成するか参照する。

</div>

## 6.5 もとにした実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 共通の文書を、機能のフォルダの外に置く | Spec Kit は `.specify/memory/constitution.md` に[^1]、Kiro は `.kiro/steering/` に[^2]、OpenAI は `docs/` に[^3]、共通の決まりを置く。DS-930 は、設計標準などを正本として管理し、指示ファイルから参照させるとしている[^4] |
| 内容を書き写さずに参照する | Kiro は、`#[[file:api/openapi.yaml]]` と書いてほかのファイルを参照する[^2]。DS-930 は、同じ内容を複数の文書に手作業で書かないよう求めている[^7] |
| 読み込む条件を付ける | Kiro は、ファイルの先頭の `inclusion` で、毎回読み込むのか、特定のファイルを扱うときだけ読み込むのかを指定する[^2]。GitHub Copilot は、`*.instructions.md` の `applyTo` に、対象のファイルのパターンを書く[^10] |
| データ構造の正本を1つに決める | 正本にするものは、実例によって違う。ロボット向けのソフトウェア基盤 ROS 2 は、専用の `.msg` ファイルを正本にする[^8]。RTOS の Zephyr は、C のマクロを正本にする[^9]。フューチャーの設計書の規約は、API の定義ファイルを正本にする[^6] |

</div>

<div class="supplement" markdown>

文書、コード、定義ファイルのどれを正本にするのがよいかを比べた資料は、見つかっていない。`pump-controller` では、仕様のレビューを通すことを優先して、Markdown の表を選んだ。

</div>

[^1]: [Spec Kit のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。2026年12月の v1.5.1
[^2]: [Steering（Kiro Docs）](https://kiro.dev/docs/steering/)
[^3]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」。DS-930 は、指示ファイルを「AI エージェント設定ファイル」と呼んでいる
[^6]: [Markdown設計ドキュメント規約（フューチャー株式会社）](https://future-architect.github.io/arch-guidelines/documents/forMarkdown/markdown_design_document.html)
[^7]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」
[^8]: [Interface specifications（ROS 2 Documentation）](https://docs.ros.org/en/lyrical/ROS-Framework/interfaces/Working-with-interfaces/Interface-specifications.html)
[^9]: [Zephyr bus (zbus)（Zephyr Project Documentation）](https://docs.zephyrproject.org/latest/services/zbus/index.html)
[^10]: [GitHub Copilot用のリポジトリカスタム命令の追加（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
