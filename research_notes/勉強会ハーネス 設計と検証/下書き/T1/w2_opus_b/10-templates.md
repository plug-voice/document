# 10. テンプレート

テンプレートは、Spec Kit で作成する文書のひな形である。作成された文書でも、見出しの多くは英語のまま残るので、この章では、それぞれの見出しに何が書かれるかを説明する。

## 10.1 5つのテンプレート

テンプレートは5つあり、初期化すると `.specify/templates/` に追加される。人が書き込むのではなく、コマンドを実行すると、AI エージェントがテンプレートに沿って文書を作成する[^1]。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | **constitution.md**<br>プロジェクトの原則 |
| `spec-template.md` | `/speckit-specify` | **spec.md**<br>何を、なぜ作るか |
| `plan-template.md` | `/speckit-plan` | **plan.md**<br>どう実現するか |
| `tasks-template.md` | `/speckit-tasks` | **tasks.md**<br>どの順に作業するか |
| `checklist-template.md` | `/speckit-checklist`（任意） | **checklists/ のファイル**<br>要件の書き方の確認項目 |

</div>

plan が作成する research.md などのほかの文書（6.2）には、テンプレートのファイルがない。何を書くかは、plan のコマンドの定義で決められている[^2]。

この章は、文書を確認するときに、見出しの意味を調べる表としても使える。

## 10.2 テンプレートの読み方

テンプレートは、見出しと、AI エージェントへの指示と、内容を書き込む場所でできている。次は、spec.md のテンプレートの一部である。

<div class="fig fig-anno" markdown>

```markdown title="spec-template.md（一部）"
## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: [Measurable metric, e.g., "Users can complete account creation in under 2 minutes"]
```

`## Success Criteria`
:   見出し。例では、作成された文書にも英語のまま残った

`*(mandatory)*`
:   必ず書く節の印

`<!-- … -->`
:   AI エージェントへの指示。ここでは「測定できる成功基準を、技術に依存しない形で書く」と指示している

`[ … ]`
:   内容を書き込む場所。`e.g.` の後は記入例で、機能に合わせた内容に置き換えられる

</div>

例のプロジェクトでは、この部分が次のようになった。

```markdown title="作成された spec.md（一部）"
## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 4 項目の計測値が、仕様書の例（電圧 100.1 V、電流 1.23 A）を含む全てのテスト値で、期待値と完全に一致して読み出せる。
```

作成された spec.md に `[NEEDS CLARIFICATION: …]` があれば、AI エージェントが決められずに残した点なので、人が決める（5.3）。

## 10.3 constitution

[constitution のテンプレート](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)は、原則と、その改訂の手順を書く形になっている。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles | プロジェクトの原則。1つずつ、名前と内容を書く | 「II. 動的メモリを使わない」など5つ |
| [SECTION_2_NAME]<br>[SECTION_3_NAME] | 原則のほかに決めておくこと。技術の制約や、レビューの進め方など。節の名前も決める | 「現時点で原則に含めない決まり」の1節だけ |
| Governance | constitution を改訂するときの手順 | 「原則の追加は、実際に守られていることを確認してから行う」など |
| Version<br>Ratified<br>Last Amended | 版、制定した日、最後に改訂した日 | 版は 1.0.0、日付はどちらも 2026-12-19 |

原則を書く場所は5つあるが、数は増減できる[^3]。5つに合わせて原則を増やす必要はない。

## 10.4 spec

[spec.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)は、機能を利用者の視点で書く形になっている。「必須」は、mandatory の印がある節である。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>（必須） | ユーザーストーリー。Priority は優先度で、P1 が最も高い | US1 計測値の読み出し（P1） |
| Why this priority | その優先度にした理由 | 計測値を得ることが、この機能の目的である |
| Independent Test | そのストーリーだけで動作を確かめる方法 | 模擬サーバーから読み出し、期待値と比べる |
| Acceptance Scenarios | 受け入れシナリオ。Given（前提）、When（操作）、Then（結果）の形で書く | 有効電力が -500 W のとき、読み出すと、-500 W を受け取る |
| Edge Cases | 境界の値や、異常時の振る舞い | 無応答と確定したら、接続を閉じる |
| Requirements<br>（必須） | 機能要件。FR-001 からの番号が付く | FR-006 計測周期を読み出せる |
| Key Entities | 扱うデータ。データを扱う機能だけに書く | 計測値、計測周期、通信結果 |
| Success Criteria<br>（必須） | 測定できる成功基準。SC-001 からの番号が付く | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | プロンプトにない点について、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

FR や SC の番号は、後の文書で、もとの要件を示すのに使われる。例の tasks.md では、T012 に「失敗時は `out` を変更しない（FR-016）」と書かれている。

clarify を実行すると、テンプレートにない Clarifications の節が追加され、質問と回答が記録される。

## 10.5 plan

[plan.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)は、技術的な前提を決め、原則に合うかどうかを確認し、ファイルの構成を決める形になっている。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary | 何を、どう実現するかの要約 | `tcp_port.h` の上に、`modbus_client.h` と `modbus_client.c` として実装する |
| Technical Context | 言語やテストの方法など、技術的な前提 | 次の表 |
| Constitution Check | 計画が constitution の原則に合うかどうか（6.3） | 原則 I〜V は、すべて合格 |
| Project Structure | 文書とソースコードのファイル構成。Structure Decision は、その構成にした理由 | `src/` に2ファイル、`tests/` に4ファイルを追加する |
| Complexity Tracking | 原則に違反するときだけ、必要な理由と、より簡単な方法を採らない理由 | 違反なし |

Technical Context の記入例は `FastAPI` や `iOS 15+` などで、組み込みの例はないが、次のように組み込みの開発でも使える。

| 項目 | 意味 | 例 |
| --- | --- | --- |
| Language/Version | 言語と版 | C11 |
| Primary Dependencies | 主に依存するもの | `src/tcp_port.h` だけ |
| Storage | データの保存先 | N/A（該当なし） |
| Testing | テストの方法 | `make test`。通信はスタブに差し替える |
| Target Platform | 動作する環境 | 実機と PC |
| Project Type | プロジェクトの種類 | 組み込みファームウェアのライブラリ |
| Performance Goals | 性能の目標 | 応答を待つ時間は、応答全体で 500 ms |
| Constraints | 制約 | 動的メモリは禁止。フレームは固定長のバッファに置く |
| Scale/Scope | 規模と範囲 | EM-300 は1台。機能コードは 0x03、0x04、0x06 |

この9項目のうち、すでに決まっていることは `/speckit-plan` のプロンプトに書く。わからない項目は、plan が調べて決め、理由を research.md に残す[^2]。

## 10.6 tasks

[tasks.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)は、タスクをフェーズに分けて、実装の順に並べる形になっている。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Format<br>Path Conventions | タスクの記号と、ファイルのパスの書き方 | `src/` と `tests/` を使う |
| Phase 1: Setup | 下準備 | T001〜T005 スタブの作成など |
| Phase 2: Foundational | すべてのユーザーストーリーの前提になる部分 | T006〜T008 送受信の共通の処理など |
| Phase 3〜: User Story | ユーザーストーリーごとに1フェーズ | T009〜T023 US1〜US3 |
| Phase N: Polish &<br>Cross-Cutting Concerns | 全体の仕上げ。最後のフェーズになる | T024〜T027 全テストの実行など |
| Dependencies &<br>Execution Order | フェーズとタスクの依存関係 | US3 は、US1 と US2 の実装に依存する |
| Parallel Example | 同時に進められるタスクの例 | T009 と T010 |
| Implementation Strategy | どこまで実装したら止めて確認するか | US1 まで実装したら、`make test` で確認する |
| Notes | 実装するときの注意 | 失敗したときは、出力引数を変更しない |

フェーズの終わりの Checkpoint は、そこまでの動作を確認する区切りである。`MVP` は、それだけで価値のある最小の機能のことで、テンプレートでは US1 に付いている。

タスクの1行は、次のように読む。

<div class="fig fig-anno" markdown>

```markdown title="tasks.md のタスク（説明の後半は省略）"
- [ ] T010 [P] [US1] `tests/test_modbus_client.c` を作る。
```

`[ ]`
:   未完了の印。implement が、完了したタスクを `[X]` に変える

`T010`
:   タスクの番号。実行する順に付く

`[P]`
:   ほかのタスクと同時に進められる印（Parallel）。別のファイルを変更し、未完了のタスクに依存しない

`[US1]`
:   対応するユーザーストーリー。下準備、前提、仕上げのタスクには付かない

</div>

テンプレートにはテストのタスクも載っているが、`OPTIONAL`（任意）と書かれていて、テストを求めたときだけ作成される（9.2）。

converge が不足を見つけると、テンプレートにない Convergence のフェーズが最後に追加される。例では T028 が入った。

## 10.7 checklist

[checklist のテンプレート](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)は、要件の書き方を確認する項目を、分類ごとに並べる形になっている。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Purpose<br>Created<br>Feature | 確認の目的、作成した日、対象の spec.md | 通信の異常時の要件が、もれなく、あいまいさなく書かれているかを確認する |
| [Category 1]<br>[Category 2] | 確認項目の分類。CHK001 からの番号が付く | 「例外応答」「応答なし」「切断」など |
| Notes | チェックの付け方などの注意 | 確認して基準を満たした項目だけを `[x]` にする |

チェックの `[x]` は、**要件の書き方に問題がない**という印で、実装が終わったという印ではない。tasks.md の `[X]` とは意味が違う。

`checklists/` には、specify が作成する requirements.md もある。形は似ているが、チェックを付けるのは、requirements.md では AI エージェント、checklist で作成したファイルでは人である[^4]。

| ファイル | 作成するコマンド | 確認項目 | チェックを付ける |
| --- | --- | --- | --- |
| requirements.md | specify | どの機能でも同じ16項目 | AI エージェント |
| communication-errors.md など | checklist | プロンプトで伝えた観点の項目（例では35項目） | 人 |

## 10.8 テンプレートの変更

テンプレートは、最初は変更せずに使える。節を足したいときや、見出しを日本語にしたいときは、変更するテンプレートを `.specify/templates/overrides/` に同じ名前でコピーし、コピーのほうを直す。コマンドは、もとのテンプレートの代わりにコピーを使う[^5]。

<div class="fig fig-map" markdown>

| もとのファイル（変更しない） | コピーして直すファイル（優先して使われる） |
| --- | --- |
| `.specify/templates/spec-template.md` | `.specify/templates/overrides/spec-template.md` |

</div>

<div class="key-message" markdown>

テンプレートは**5つ**あり、コマンドを実行すると、AI エージェントが内容を書き込んで文書にする。人は、**見出しの意味**を知っておき、作成された内容を確認する。

</div>

[^1]: [How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html) ／ [コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^2]: [plan のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
[^3]: [constitution のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
[^4]: requirements.md は、clarify を実行したときにも確認し直される。[specify のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)と[checklist のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md)（github/spec-kit）
[^5]: コピーが優先されることは、例のプロジェクトの `.specify/` を複製し、テンプレートを読み込むスクリプト `resolve-template.sh` を実行して確かめた。複数のプロジェクトで同じ変更を使うときは、プリセットにする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
