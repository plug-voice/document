# 6. 機能横断の文書

機能をまたぐ共通の仕様は、機能のフォルダの外に1か所だけ置き、読む条件を付けて参照する。

## 6.1 置き場所

各社は、どの機能にも共通する決まりを、機能のフォルダの外に置いている。

<div class="wrap-first fit-narrow wrap-code" markdown>

| 出どころ | 置き場所 |
| --- | --- |
| Spec Kit[^1] | `.specify/memory/constitution.md` |
| Kiro[^2] | `.kiro/steering/` のファイル |
| OpenAI[^3] | `docs/` の `DESIGN.md`、`RELIABILITY.md`、`SECURITY.md` など |
| DS-930[^4] | 設計標準などは、組織が管理するリポジトリで正本として管理し、指示ファイルから参照させる |

</div>

## 6.2 読む条件

共通の文書は、毎回読み込ませるものと、条件に合うときだけ読み込ませるものに分ける。

Kiro は、共通の決まりを書いたファイルの先頭に、読み込む条件を `inclusion` で指定する[^2]。

| `inclusion` | 読み込まれるとき |
| --- | --- |
| `always` | 毎回 |
| `fileMatch` | `fileMatchPattern` に一致するファイルを扱うとき |
| `auto` | 依頼の内容が `description` に合うとき |
| `manual` | 人がチャットで指定したとき |

```yaml
---
inclusion: fileMatch
fileMatchPattern: "components/**/*.tsx"
---
```

<picture>
  <source media="(max-width: 600px)" srcset="img/load-conditions-narrow.png 2x">
  <img src="img/load-conditions.png" alt="共通の文書の例と読み込む条件。AI が components/Button.tsx を編集するとき、always の product.md と、fileMatch で components/**/*.tsx を指定した ui-components.md は読み込まれる。manual の troubleshooting.md は、人が指定していないので読み込まれない">
</picture>

GitHub Copilot は、`*.instructions.md` の先頭の `applyTo` に、対象にするファイルのパターンを書く[^11]。

Visual Studio Code のドキュメントは、指示ファイルにリンクを書いても、リンク先の内容が AI に渡るとは限らないとしている[^5]。

## 6.3 参照

機能の文書は、共通の文書の内容を写さずに、参照する。

<div class="wrap-first" markdown>

| 出どころ | 参照のしかた |
| --- | --- |
| Spec Kit[^6] | `plan.md` に `## Constitution Check` の章があり、設計が共通の決まりに合っているかを確認する |
| Kiro[^2] | `#[[file:api/openapi.yaml]]` と書いて、ほかのファイルを参照する |
| フューチャー[^7] | API は `openapi.yaml` に定義し、設計書には、重複する項目を書かない |

</div>

DS-930 は、同じ内容を複数の文書に手作業で重ねて書くことを避ける、としている[^8]。

## 6.4 データ構造の正本

データ構造の定義は、正本を1つに決める。

<div class="wrap-first" markdown>

| 正本 | 実例 |
| --- | --- |
| 専用の定義ファイル | ROS 2 は、`.msg` ファイルにメッセージの項目を書き、各言語のコードを生成する[^9] |
| C のコード | Zephyr の zbus は、チャネルの名前、メッセージの型、受け取る側を、C のマクロで定義する[^10] |
| API の定義ファイル | フューチャーの規約は、API を `openapi.yaml` に定義する[^7] |
| Markdown の表 | フューチャーの規約は、ファイル連携の項目を、名前、型、桁数の列を持つ表で定義する[^7] |

</div>

<div class="supplement" markdown>

文書、コード、定義ファイルのどれを正本にするのがよいかを述べた公式の記述は、見つかっていない。

</div>

## 6.5 本資料の整理

例では、タスク間通信仕様を `docs/task-messaging.md` に置き、メッセージの一覧と項目の表を正本にしている。

<picture>
  <source media="(max-width: 600px)" srcset="img/msg-source-narrow.png 2x">
  <img src="img/msg-source.png" alt="docs/task-messaging.md が正本で、メッセージ一覧の表と項目の表を持つ。src/ipc/msg.h は、この表から make msg で生成し、手では編集しない。機能の spec.md と plan.md は、メッセージを MSG_LEVEL_UPDATE のように名前で参照し、項目を書き写さない。AGENTS.md は、「タスクの間で送受信するメッセージを追加、変更するとき：docs/task-messaging.md」と、読む条件を付けて参照する">
</picture>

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

```c
typedef struct {
    uint16_t level_mm; /**< 水位。単位は mm。範囲は 0〜2000 */
    bool sensor_ok; /**< 水位センサーの値が有効かどうか */
} level_update_t;
```

表を正本にしたのは、メッセージの変更が仕様のレビューを通るようにするためで、この理由を決定記録に残している。

<div class="key-message" markdown>

共通の仕様は、機能の外に**1か所だけ**置き、**読む条件**を付けて参照する。データ構造の定義は、正本を1つに決め、ほかは正本から生成するか、正本を参照する。

</div>

[^1]: [Spec Kit のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。2026年12月の v1.5.1
[^2]: [Steering（Kiro Docs）](https://kiro.dev/docs/steering/)
[^3]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.6.3「品質保証の方法」。DS-930 は、指示ファイルを「AI エージェント設定ファイル」と呼んでいる
[^5]: [Use custom instructions in VS Code（Visual Studio Code Docs）](https://code.visualstudio.com/docs/agent-customization/custom-instructions)。「A link doesn't guarantee that the document's contents reach the model.」
[^6]: [plan-template.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^7]: [Markdown設計ドキュメント規約（フューチャー株式会社）](https://future-architect.github.io/arch-guidelines/documents/forMarkdown/markdown_design_document.html)
[^8]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」
[^9]: [Interface specifications（ROS 2 Documentation）](https://docs.ros.org/en/lyrical/ROS-Framework/interfaces/Working-with-interfaces/Interface-specifications.html)
[^10]: [Zephyr bus (zbus)（Zephyr Project Documentation）](https://docs.zephyrproject.org/latest/services/zbus/index.html)
[^11]: [GitHub Copilot用のリポジトリカスタム命令の追加（GitHub Docs）](https://docs.github.com/ja/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
