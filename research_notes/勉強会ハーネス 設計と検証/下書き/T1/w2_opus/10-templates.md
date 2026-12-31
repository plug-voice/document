# 10. テンプレート

テンプレートは、コマンドが作成する文書のひな形である。文書の見出しは英語なので、どの見出しの下に何が書かれるかを知っておくと、確認しやすい。

## 10.1 役割

テンプレートは5つあり、初期化すると `.specify/templates/` に追加される。人が記入するのではなく、AI エージェントが、コマンドを実行したときに読み込んで文書を作成する[^1]。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | constitution | `constitution.md` |
| `spec-template.md` | specify | `spec.md` |
| `plan-template.md` | plan | `plan.md` |
| `tasks-template.md` | tasks | `tasks.md` |
| `checklist-template.md` | checklist | `checklists/` の中のファイル |

</div>

テンプレートの `[ ]` で囲まれた部分は、プロジェクトや機能の内容に置き換わる。コメント（`<!-- -->`）は、AI エージェントへの指示か記入例である。たとえば、spec.md の機能要件は、次のように変わる。

```markdown title="テンプレート"
- **FR-002**: System MUST [specific capability, e.g., "validate email addresses"]
```

```markdown title="例の spec.md"
- **FR-002**: アプリケーションは、電圧を 0.1 V の分解能で読み出せなければならない。
```

記入例には Web アプリのものが多いが、置き換わるので、組み込みのプロジェクトでもそのまま使える。以下の節では、テンプレートごとに、見出しの意味と、`meter-gateway` の例を示す。

## 10.2 constitution

constitution のテンプレートは、プロジェクトの原則と、原則を改訂するときの決まりを書く形になっている[^2]。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles | 原則の名前と内容。枠は5つあるが、数は変えられる | II. 動的メモリを使わない |
| [SECTION_2_NAME]、<br>[SECTION_3_NAME] | 技術的な制約や開発の手順など、原則のほかに決めておくこと。見出しも自由に付ける | 現時点で原則に含めない決まり |
| Governance | constitution を改訂する手順。最後の行に、版と日付が入る | 原則は、実際に守られていることを確認してから追加する |

</div>

テンプレートには、Library-First や Test-First などの原則が記入例として書かれている。例なので、書いてあるだけでは原則にならない。

## 10.3 spec

spec のテンプレートは、何を、なぜ作るかを書く形になっていて、実現方法を書く節はない[^3]。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing | ユーザーストーリーと、受け入れシナリオ。優先度は P1 が最も高い | US1 計測値の読み出し（P1） |
| Edge Cases | 境界の値や、異常が起きたときの扱い | 応答が途中までしか届かないときは、応答なしとして扱う |
| Functional Requirements | 機能要件。FR-001 から番号が付く | FR-007 計測周期（100〜10000 ms）を書き込める |
| Key Entities | 扱うデータとその意味。データを扱う機能のときだけ書く | 計測値、計測周期、通信結果 |
| Success Criteria | 達成したかどうかを測れる成功基準。SC-001 から番号が付く | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | プロンプトに書かれていないので、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

</div>

冒頭には、作成日や、人が渡したプロンプト（Input）が記録される。

`[NEEDS CLARIFICATION: …]` は、AI エージェントが決められなかった点に付ける印である。spec.md に残っていたら、人が決めて伝える（5.3）。

## 10.4 plan

plan のテンプレートは、実現方法と、それが constitution の原則に合うかどうかを書く形になっている[^4]。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary | 主な要件と、実現方法の要約 | tcp_port.h の上に、クライアントを実装する |
| Technical Context | 技術的な前提。言語、依存ライブラリ、データの保存先、テスト、動作環境、プロジェクトの種類、性能の目標、制約、規模の9項目 | C11。テストは `make test`。動的メモリは禁止 |
| Constitution Check | 原則ごとの、計画が合っているかどうかの判定 | 5つの原則は、すべて合格 |
| Project Structure | 機能の文書と、ソースコードのファイル構成 | `modbus_client.c` は新規、`tcp_port.h` は変更 |
| Complexity Tracking | 原則に違反するときだけ、その理由と、より単純な方法を採らなかった理由 | 違反なし |

</div>

Technical Context は、実装の前提になるので、使う言語や制約が実際のプロジェクトと合っているかを確認する。

plan が作成するほかの文書（research.md、data-model.md、contracts/、quickstart.md）にはテンプレートがなく、書く内容はコマンドの手順で決められている[^4]。

## 10.5 tasks

tasks のテンプレートは、タスクを、実装する順のフェーズに分けて書く形になっている[^5]。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Setup | 下準備のタスク | テスト用のスタブを作成する |
| Foundational | どのユーザーストーリーにも必要な、共通の部分のタスク | 送受信の共通の処理を実装する |
| User Story 1、2、… | ユーザーストーリーごとのタスク。1つのストーリーが1つのフェーズになる | US1 計測値の読み出し |
| Polish &<br>Cross-Cutting Concerns | 全体に関わる仕上げのタスク | 全テストが成功することを確認する |
| Dependencies &<br>Execution Order | フェーズとタスクの依存関係。並列に進められるタスクも書かれる | T006 → T007 → T008 |
| Implementation Strategy | 実装の進め方。どこで止めて動作を確認するか | US1 まで実装したら、`make test` で確認する |

</div>

このほかに、タスクの書き方（Format）、フォルダの決まり（Path Conventions）、並列に進めるタスクの例（Parallel Example）、注意（Notes）がある。

タスクは、1つずつ、決まった形で書かれる。

<div class="fig fig-anno" markdown>

```markdown
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る（以下略）
```

`[ ]`
:   implement が、タスクを完了すると `[X]` に変える

`T009`
:   タスクの番号

`[P]`
:   ほかのタスクと並列に進められる（Parallel）。変更するファイルが別で、終わっていないタスクに依存しない

`[US1]`
:   対応するユーザーストーリー

</div>

テンプレートにはテストのタスクも書かれているが、作成されるのは、テストを求めたときだけである（9.2）。

## 10.6 checklist

checklist のテンプレートは、要件の書き方を確認する項目を、分類ごとに並べる形になっている[^6]。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| 冒頭の Purpose など | 確認の目的と、チェックを付ける条件 | 通信の異常時の要件が、もれなく書かれているかを確認する |
| [Category 1]、<br>[Category 2] | 確認する項目。CHK001 から番号が付く | CHK011 500 ms の起点と終点が定義されているか |
| Notes | チェックの付け方などの注意 | 満たしていない項目は、チェックを付けずに残す |

</div>

チェックの意味は、tasks.md と違う。tasks.md のチェックは実装が終わったことを、checklist のチェックは、要件の書き方に問題がないと人が判断したことを表す。

<div class="supplement" markdown>

`checklists/requirements.md` は、specify が spec.md と一緒に作成する、別のチェックリストである。項目はコマンドの手順で決められていて、AI エージェントがチェックを付ける[^3]。

</div>

## 10.7 変更

最初はテンプレートを変更せずに使い、毎回同じ修正を頼むようになったら、変更を考える。たとえば、plan.md に RAM と ROM の使用量をいつも書かせたいときは、`plan-template.md` に項目を足す。

変更するときは、元のファイルを `.specify/templates/overrides/` に同じ名前でコピーし、コピーのほうを直す。コマンドは、`overrides/` にあるファイルを、元のファイルの代わりに使う[^7]。

<div class="key-message" markdown>

テンプレートは、AI エージェントが文書を作成するときの**ひな形**で、人は記入しない。人は、**見出しの意味**を手がかりに、作成された文書を確認する。

</div>

[^1]: テンプレートの原文は、[templates（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)にある
[^2]: [constitution のテンプレート](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)と[コマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)（github/spec-kit）
[^3]: [spec.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)と[specify のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)（github/spec-kit）
[^4]: [plan.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)と[plan のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)（github/spec-kit）
[^5]: [tasks.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)と[tasks のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)（github/spec-kit）
[^6]: [checklist のテンプレート](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)と[checklist のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md)（github/spec-kit）
[^7]: 複数のプロジェクトで同じ変更を使うときは、プリセットにする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
