# 10. テンプレート

テンプレートは、コマンドが作成する文書のひな形で、どの見出しに何を書くかを決めている。

## 10.1 5つのテンプレート

テンプレートは、初期化で `.specify/templates/` に追加される。書き込むのは AI エージェントで、人は、完成した文書を読んで確認する。

<div class="fit-narrow" markdown>

| テンプレート | 使うコマンド | 作成される文書 |
| --- | --- | --- |
| constitution-template.md | constitution | constitution.md（プロジェクトの原則） |
| spec-template.md | specify | spec.md（何を、なぜ作るか） |
| plan-template.md | plan | plan.md（どう実現するか） |
| tasks-template.md | tasks | tasks.md（どの順に作業するか） |
| checklist-template.md | checklist | checklists/ のファイル（要件の書き方の確認項目） |

</div>

テンプレートは、見出し、AI エージェントへの指示や例、書き込む場所でできている。次は、spec-template.md の一部である。

<div class="fig fig-anno" markdown>

```markdown
## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: [Measurable metric, e.g., "Users can complete account creation in under 2 minutes"]
```

`## Success Criteria`
:   見出し。作成された文書にも、英語のまま残る。`(mandatory)` は、必ず書く節を表す

`<!-- … -->`
:   AI エージェントへの指示。ここでは「測定できる成功基準を、特定の技術に依存しない形で書く」と指示している

`[ … ]`
:   書き込む場所。`e.g.` の後は記入例で、実際の内容に置き換えられる

</div>

例のプロジェクトでは、この節に次の内容が書かれた。

```markdown
- **SC-002**: 計測周期に書き込んだ値を読み戻すと、100〜10000 ms の境界値（100、1000、10000）で全て一致する。
```

見出しは英語のまま残るので、10.2 からは、英語の見出しごとに、書かれる内容と例を示す[^1]。

## 10.2 constitution

constitution-template.md は、原則を1つずつ、名前と内容の組で書く形になっている[^2]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Core Principles | プロジェクトの原則 | II. 動的メモリを使わない |
| [SECTION_2_NAME] など | 原則のほかに決めておくこと。節の名前も、プロジェクトで決める | 現時点で原則に含めない決まり |
| Governance | constitution を改訂するときの手順 | 改訂したら、バージョンと最終改訂日を更新する |

テンプレートには原則の欄が5つあるが、数は増やしても減らしてもよい。

## 10.3 spec

spec-template.md は、機能を利用者の視点で書く形になっていて、実現方法を書く節はない[^3]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| User Scenarios & Testing | ユーザーストーリーと受け入れシナリオ | US1 計測値の読み出し |
| Edge Cases | 境界の値や、異常時の振る舞い | 計測周期の読み出し値が範囲外でも、そのまま返す |
| Requirements | 機能要件（Functional Requirements）と、扱うデータ（Key Entities） | FR-004 有効電力を、負の値を含めて読み出せる |
| Success Criteria | 測定できる成功基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | AI エージェントが置いた前提 | 対象の EM-300 は1台 |

ユーザーストーリーは、それだけを実装しても使えて、動作を確認できる単位で書かれる。次は、例の US2 の一部である。

<div class="fig fig-anno" markdown>

```markdown
### User Story 2 - 計測周期の読み書き (Priority: P2)

**Why this priority**: 計測値の読み出しに比べると使う頻度が低いが、運用で周期を調整するために必要である。

**Independent Test**: 周期を書き込み、読み戻した値が書き込んだ値と一致することを確認する。

**Acceptance Scenarios**:

1. **Given** 計測周期が出荷時の 1000 ms である, **When** アプリケーションが計測周期を読み出す, **Then** 1000 ms を受け取る
```

`Priority`、`Why this priority`
:   優先度と、その理由。P1 が最も高い

`Independent Test`
:   このストーリーだけで動作を確認する方法

`Given`、`When`、`Then`
:   前提、操作、期待する結果

</div>

判断を人に残した箇所には、`[NEEDS CLARIFICATION: 質問]` の印が付く。この印は「確認が必要」という意味で、plan.md でも使われる。

## 10.4 plan

plan-template.md は、技術的な前提を先に書き、原則に合うことを確かめてから、ファイル構成を決める形になっている[^4]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Summary | 主な要件と、実現方法の要約 | `tcp_port.h` の上に、クライアントを実装する |
| Technical Context | 技術的な前提 | 下の表 |
| Constitution Check | 計画が原則に合っているかどうか | II. 動的メモリを使わない：合格 |
| Project Structure | 文書とソースコードの構成と、その構成にした理由 | `src/modbus_client.c` を新規に作成する |
| Complexity Tracking | 原則に違反するときだけ、その理由を書く | 違反なし |

Technical Context の記入例は FastAPI や PostgreSQL などだが、組み込みのプロジェクトでも、同じ項目に書き込める。

| 項目 | 意味 | 例 |
| --- | --- | --- |
| Language/Version | 言語とバージョン | C11 |
| Primary Dependencies | 主に依存するもの | `src/tcp_port.h` のみ |
| Storage | データの保存先 | N/A（該当なし） |
| Testing | テストの方法 | `make test`。通信はスタブに差し替える |
| Target Platform | 動かす環境 | 実機と PC |
| Project Type | プロジェクトの種類 | 組み込みファームウェアのライブラリ |
| Performance Goals | 性能の目標 | 応答を待つ時間は 500 ms |
| Constraints | 制約 | 動的メモリ禁止、固定長バッファ |
| Scale/Scope | 規模と範囲 | EM-300 1台、機能コード3種類 |

## 10.5 tasks

tasks-template.md は、タスクを、ユーザーストーリーごとのフェーズに分けて並べる形になっている[^5]。

| 見出し | 書かれる内容 | 例 |
| --- | --- | --- |
| Setup | 下準備 | T001〜T005 |
| Foundational | どのストーリーにも必要な、共通の土台 | T006〜T008 |
| User Story 1、2、3… | ストーリーごとのテストと実装 | US1 は T009〜T013 |
| Polish & Cross-Cutting Concerns | 全体の仕上げ | T024〜T027 |
| Dependencies & Execution Order | フェーズとタスクの依存関係 | US1 は Foundational に依存 |
| Parallel Example | 並列に実行できるタスクの例 | T009 と T010 |
| Implementation Strategy | 実装を進める順序 | US1 まで実装したら、止めて検証する |

各タスクは、同じ書式の1行で書かれる。

<div class="fig fig-anno" markdown>

```markdown
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る（以下略）
```

`- [ ]`
:   チェック欄。完了すると、implement が `[X]` にする

`T009`
:   タスクの番号

`[P]`
:   並列に実行できる印（Parallel）。別のファイルを変更し、終わっていないタスクに依存しない

`[US1]`
:   対応するユーザーストーリー。Setup、Foundational、Polish のタスクには付かない

`tests/test_modbus_frame.c`
:   変更するファイル

</div>

テンプレートに書かれているタスクは見本なので、実際のタスクに置き換えられる。テストのタスクには OPTIONAL（任意）と書かれていて、求めたときだけ作成される（9.2）。

## 10.6 checklist

checklist-template.md は、要件の書き方についての確認項目を、分類ごとに並べる形になっている[^6]。

<div class="fig fig-anno" markdown>

```markdown
## 例外応答

- [x] CHK008 例外応答を受けた後の接続の状態（維持するか閉じるか）が、要件として書かれているか。[Gap, Spec §FR-014]
  - 解決: 例外応答の後は接続を維持（失敗の分類の表、FR-014）。
```

`## 例外応答`
:   確認項目の分類。テンプレートでは `[Category 1]` と書かれている

`[x]`
:   要件の書き方を確認し、満たしていると人が判断した印。実装が終わった印ではない

`CHK008`
:   確認項目の番号

`[Gap, Spec §FR-014]`
:   確認の観点と、spec.md の該当箇所。Gap は「要件の抜け」を表す

</div>

tasks.md の `[X]` は AI エージェントが付けるが、このチェックリストの `[x]` は、付けるかどうかを人が判断する。

## 10.7 テンプレートの変更

文書の項目を増やしたいときは、テンプレートを `.specify/templates/overrides/` に同じ名前でコピーして、コピーを編集する。コマンドは、コピーがあれば、元のテンプレートの代わりに使う[^7]。

```text
.specify/templates/
├── plan-template.md        元のテンプレート（変更しない）
└── overrides/
    └── plan-template.md    コピーして編集したもの（こちらが使われる）
```

たとえば、どの機能でも RAM と ROM の上限を計画に書きたいときは、コピーした plan-template.md の Technical Context に、次の1行を足す。

```markdown
**Memory Budget**: [RAM と ROM の上限、または NEEDS CLARIFICATION]
```

最初は標準のまま使い、足りない項目がわかってから変更する。

<div class="key-message" markdown>

テンプレートは、**AI エージェントが書き込む**文書のひな形で、constitution、spec、plan、tasks、checklist の5つがある。人は、**英語の見出しの意味**を知っておけば、作成された文書を読んで確認できる。項目を増やしたいときは、`overrides/` に**コピーして編集**する。

</div>

[^1]: 例は、この資料の例のプロジェクトで作成された文書から、短くまとめて引用した。plan が作成する research.md などと、specify が作成する checklists/requirements.md には、専用のテンプレートがなく、書く内容はコマンドの定義で決められている。[コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^2]: [constitution のテンプレート](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)と[constitution のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)（github/spec-kit）
[^3]: 例の spec.md にある Clarifications の節は、テンプレートにはなく、clarify が追加したものである（8.2）。[spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: 例の tasks.md の最後にある Convergence のフェーズは、テンプレートにはなく、converge が追加したものである（7.3）。テンプレートには、このほかに、書式の説明（Format、Path Conventions）と注意（Notes）の節がある。[tasks.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)と[tasks のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)（github/spec-kit）
[^6]: [checklist のテンプレート](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)と[checklist のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md)（github/spec-kit）
[^7]: 例のプロジェクトの複製で、コピーに足した行が、plan のスクリプトが用意する plan.md に入ることを確かめた。AI エージェントがその項目に書き込むところまでは、確かめていない。複数のプロジェクトで同じ変更を使うときは、プリセットにする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
