# 10. テンプレート

この章を読むと、Spec Kit の5つのテンプレートから、どの文書が作成され、英語の見出しの下に何が書かれるのかがわかる。

## 10.1 テンプレートの役割

テンプレートは、AI エージェントが文書を作成するときに使うひな形で、文書ごとに1つ、合わせて5つある[^1]。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | `constitution.md`（プロジェクトの原則） |
| `spec-template.md` | `/speckit-specify` | `spec.md`（何を、なぜ作るか） |
| `plan-template.md` | `/speckit-plan` | `plan.md`（どう実現するか） |
| `tasks-template.md` | `/speckit-tasks` | `tasks.md`（どの順に作業するか） |
| `checklist-template.md` | `/speckit-checklist`（任意） | `checklists/` のファイル（要件の書き方の確認） |

</div>

テンプレートには、見出しと、`[ ]` で囲んだ記入欄が英語で書かれている。人が記入する必要はなく、コマンドを実行すると、AI エージェントが記入欄を埋める。

```markdown title="spec-template.md（テンプレート）"
### User Story 1 - [Brief Title] (Priority: P1)

[Describe this user journey in plain language]
```

```markdown title="spec.md（作成された文書）"
### User Story 1 - 計測値の読み出し (Priority: P1)

アプリケーションは、EM-300 から電圧、電流、有効電力、積算電力量を読み出し、単位の付いた値として受け取る。
```

例のように、本文を日本語で作成しても、見出しの多くは英語のまま残る。見出しの意味を知っておくと、作成された文書のどこに何が書かれているかがわかる。次の節から、テンプレートを1つずつ説明する。

## 10.2 constitution のテンプレート

constitution のテンプレートは、プロジェクトの原則と、その改訂の手順を書くひな形である[^2]。

| 見出し | 書かれること |
| --- | --- |
| Core Principles | プロジェクトで守る原則。原則ごとに、名前と内容を書く |
| [SECTION_2_NAME]、[SECTION_3_NAME] | 原則のほかに決めておくこと。見出しも自分たちで決める |
| Governance | constitution を改訂するときの手順 |

原則の記入欄は5つあるが、欄の数に合わせて原則を増やさない。守れていない原則を書くと、計画のたびに、役に立たない指摘が増えるからである（4.3）。

使わない欄は、なくしてよい。例では、新しい決まりを足さない方針だったので、[SECTION_3_NAME] の節を作らなかった。

## 10.3 spec のテンプレート

spec のテンプレートは、機能を、利用者から見た動きとして書くひな形である[^3]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing | 利用者ができるようになること（ユーザーストーリー）と、受け入れシナリオ | 計測値の読み出し |
| Edge Cases | 境界の値や、異常が起きたときの動き | 応答が途中までしか届かないときは、無応答として扱う |
| Requirements | 機能が満たす要件と、扱うデータ（Key Entities） | 計測周期（100〜10000 ms）を書き込める |
| Success Criteria | できあがりを判定する、測定できる基準 | 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | プロンプトにない点を補うために、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

利用者は、人とは限らない。例では、電力計の値を必要とする、ゲートウェイのアプリケーションを利用者としている。

このテンプレートの特徴は、ユーザーストーリーを、それだけで動作を確認できる大きさに分けることである。そのために、優先度（Priority）と、単独で確認する方法（Independent Test）の欄がある。

```markdown title="spec.md"
### User Story 1 - 計測値の読み出し (Priority: P1)

**Independent Test**: EM-300 または仕様どおりに動く模擬サーバーを相手に読み出しを実行し、返ってきた値が期待値と一致することを確認する。
```

このように分かれていれば、優先度の高いストーリーだけを先に実装して、動作を確かめられる。spec.md を確認するときは、Independent Test を読み、ほかのストーリーが完成していなくても確認できる内容かどうかを見る。

## 10.4 plan のテンプレート

plan のテンプレートは、機能の実現方法を書くひな形である[^4]。

| 見出し | 書かれること |
| --- | --- |
| Summary | 何を、どう実現するかの要約 |
| Technical Context | 言語、依存するライブラリ、テストの方法、制約などの、技術的な前提 |
| Constitution Check | 計画が constitution の原則に合っているかを、確認した結果 |
| Project Structure | 作成、変更するファイルの構成 |
| Complexity Tracking | 原則に違反する計画にするときの、その理由 |

初めて読むときは、Technical Context から確認する。ここに書かれた前提をもとに、設計とタスクが作成されるので、前提が実際のプロジェクトと違うと、その後の文書とコードもずれるからである。

例では、次のように書かれた。自分のプロジェクトの Makefile や規約と見比べて、違うところがあれば、修正を依頼する。

| 項目 | 意味 | 例 |
| --- | --- | --- |
| Language/Version | 言語と版 | C11 |
| Primary Dependencies | 依存先 | `src/tcp_port.h` のみ |
| Testing | テスト方法 | `make test` で実行し、通信はスタブで差し替える |
| Constraints | 制約 | 動的メモリ禁止、エラーはすべて戻り値 |

## 10.5 tasks のテンプレート

tasks のテンプレートは、作業を、実装する順に並べるひな形である[^5]。

| 見出し | 書かれること |
| --- | --- |
| Phase 1: Setup | 下準備 |
| Phase 2: Foundational | どのユーザーストーリーの実装にも必要な、共通の部分 |
| Phase 3 以降: User Story | ユーザーストーリーごとの実装。テストを求めたときは、テストも含む（9.2） |
| Phase N: Polish | 全体の仕上げと確認 |
| Dependencies & Execution Order | フェーズやタスクの間の、依存関係 |
| Implementation Strategy | どこまで実装したら、動作を確認するか |

タスクは、1行に1つ、決まった形で書かれる。

<div class="fig fig-anno" markdown>

```markdown title="tasks.md（作成された直後の状態。説明は途中まで）"
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る
```

`- [ ]`
:   未完了。implement が、完了したタスクを `[X]` に変える

`T009`
:   タスクの番号

`[P]`
:   Parallel（並列）の略。ほかのタスクと並行して進められる

`[US1]`
:   User Story の略。spec.md の User Story 1 を実現するタスク

`tests/test_modbus_frame.c`
:   作成、変更するファイル

</div>

tasks.md を確認するときは、1行ごとに、どのファイルで何をするかがわかるかどうかを見る。implement はこの行を読んで実装するので、作業があいまいだと、意図と違うコードになりやすいからである。

## 10.6 checklist のテンプレート

checklist のテンプレートは、要件が十分に書かれているかを、レビューする人が確認するためのひな形である[^6]。見出しには確認の観点が、その下に確認する項目が書かれる。

```markdown title="checklists/communication-errors.md"
## 応答なし

- [ ] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。
```

tasks.md と同じチェックボックスを使うが、チェックの意味は違う。

| ファイル | チェックの意味 | 付けるのは |
| --- | --- | --- |
| `tasks.md` | タスクの実装が終わった | AI エージェント |
| `/speckit-checklist` で作成したファイル | 要件が十分に書かれていると判断した | レビューする人[^7] |

CHK011 にチェックを付けるのは、待ち時間の処理を実装したときではなく、spec.md を読んで、500 ms をいつから数えるかが書かれていると確かめたときである。書かれていなければ、チェックを付けずに、spec.md の修正を依頼する。

## 10.7 テンプレートの変更

最初の機能では、テンプレートを変更せずに使う。どの見出しが足りないか、どの見出しが要らないかは、自分のプロジェクトで作成された文書を読んでから判断するほうが、確実だからである。

使ってみて、見出しを日本語にしたい、チームで決めた項目を足したいと思ったら、テンプレートを `.specify/templates/overrides/` に同じ名前で複製し、複製したほうを変更する。次にコマンドを実行したときから、変更したテンプレートが使われる[^8]。

<div class="key-message" markdown>

まず、[例の spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、10.3 の表と見比べて、**どこに何が書かれているか**を確かめる。次に、自分のプロジェクトで、ほかの変更と切り離せる機能を1つ選び、**テンプレートを変更せず**に `/speckit-specify` を実行する。

</div>

[^1]: 初期化すると、`.specify/templates/` に追加される（3.2）。[テンプレートのフォルダ（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^7]: specify が作成する `checklists/requirements.md` だけは、AI エージェントが spec.md を確認して、チェックを付ける。[specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^8]: [How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
