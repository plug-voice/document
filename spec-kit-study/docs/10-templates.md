# 10. テンプレート

9章までに見た spec.md や tasks.md の見出しと項目は、5つのテンプレートで決まっている。

## 10.1 役割

テンプレートは、コマンドが作成する文書のひな形で、初期化すると `.specify/templates/` に5つ追加される[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/templates-map-narrow.png 2x">
  <img src="img/templates-map.png" alt=".specify/templates/ の5つのテンプレートと、それをひな形にするコマンド、作成される文書の対応。constitution-template.md から、constitution が constitution.md を作成する。spec-template.md から、specify が spec.md を作成する。plan-template.md から、plan が plan.md を作成する。tasks-template.md から、tasks が tasks.md を作成する。checklist-template.md から、checklist が checklists/ のチェックリストを作成する">
</picture>

plan が作成する research.md、data-model.md、quickstart.md、contracts/ には、テンプレートがない。この4つの構成は、plan のコマンドの手順で決まる[^2]。

## 10.2 構成要素

テンプレートには、見出し、プレースホルダー、コメントの3つが書かれている。spec.md のテンプレートの Edge Cases は、次のとおりである。

```markdown
### Edge Cases

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right edge cases.
-->

- What happens when [boundary condition]?
- How does system handle [error scenario]?
```

<div class="fit-narrow" markdown>

| 構成要素 | 上の例 | 例の spec.md |
| --- | --- | --- |
| 見出し | `### Edge Cases` | そのまま残っている |
| プレースホルダー | `[boundary condition]` | 機能の内容に置き換わっている |
| コメント | `<!--` から `-->` まで | 残っていない |

</div>

コメントは AI エージェントへの指示で、その節に何をどう書くかが書かれている。

## 10.3 constitution のテンプレート

constitution のテンプレートは、原則を並べる Core Principles と、改訂の決まりを書く Governance を中心にできている[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/tpl-constitution-narrow.png 2x">
  <img src="img/tpl-constitution.png" alt="constitution-template.md の節と、書かれる内容。Core Principles は、原則の名前と説明で、5つ分ある。名前を自由に付ける節は2つ分あり、追加の制約、開発の進め方などを書く。Governance は、改訂の手順など、constitution の扱い。Version の行は、バージョン、制定日、最終改訂日">
</picture>

原則の数は5つでなくてもよく、名前を自由に付ける節は使わなくてもよい[^4]。例では、原則が5つになり、名前を自由に付ける節の1つに、原則にしなかった2項目とその理由が書かれた（4.3）。

## 10.4 spec.md のテンプレート

spec.md のテンプレートは4つの節でできており、そのうち3つは、どの機能でも必ず書く節である[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/tpl-spec-narrow.png 2x">
  <img src="img/tpl-spec.png" alt="spec-template.md の節と、書かれる内容。User Scenarios &amp; Testing は、ユーザーストーリーと Edge Cases で、必須。Requirements は、Functional Requirements と Key Entities で、必須。Success Criteria は、Measurable Outcomes で、必須。Assumptions は、AI エージェントが置いた前提">
</picture>

ユーザーストーリーのひな形には、優先度、その理由、単独でテストする方法、受け入れシナリオの4項目がある。

```markdown
### User Story 1 - [Brief Title] (Priority: P1)

[Describe this user journey in plain language]

**Why this priority**: [Explain the value and why it has this priority level]

**Independent Test**: [Describe how this can be tested independently - e.g., "Can be fully tested by [specific action] and delivers [specific value]"]

**Acceptance Scenarios**:

1. **Given** [initial state], **When** [action], **Then** [expected outcome]
2. **Given** [initial state], **When** [action], **Then** [expected outcome]
```

受け入れシナリオが Given、When、Then の形で書かれる（5.2）のは、このひな形による。

## 10.5 plan.md のテンプレート

plan.md のテンプレートは、技術的な前提や Constitution Check（6.3）など、5つの節でできている[^6]。

<picture>
  <source media="(max-width: 600px)" srcset="img/tpl-plan-narrow.png 2x">
  <img src="img/tpl-plan.png" alt="plan-template.md の節と、書かれる内容。Summary は、主な要件と実現方法の要約。Technical Context は、言語、依存ライブラリ、テストなどの技術的な前提。Constitution Check は、constitution の原則ごとの確認結果。Project Structure は、機能の文書の一覧と、ソースコードのフォルダ構成。Complexity Tracking は、原則に違反する点とその理由で、違反があるときだけ書く">
</picture>

Technical Context は9項目で、例の plan.md には次のように書かれた。

<div class="fit-narrow" markdown>

| 項目 | 例の plan.md（要約） |
| --- | --- |
| Language/Version | C11 |
| Primary Dependencies | `src/tcp_port.h` だけ |
| Storage | N/A |
| Testing | `make test` で `tests/test_*.c` を実行する |
| Target Platform | 実機と PC |
| Project Type | 組み込みファームウェアのライブラリ |
| Performance Goals | 無応答の待ち時間は 500 ms |
| Constraints | 動的メモリは使わない |
| Scale/Scope | EM-300 は1台 |

</div>

Testing に書かれたテストの方法が、tasks.md のテストのタスクの種類になる（9.2）。

## 10.6 tasks.md のテンプレート

tasks.md のテンプレートは、タスクの書式とフェーズの並びを決めている[^7]。

```markdown
## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions
```

<picture>
  <source media="(max-width: 600px)" srcset="img/tpl-tasks-narrow.png 2x">
  <img src="img/tpl-tasks.png" alt="tasks-template.md の節と、書かれる内容。Format は、タスクの書式。Path Conventions は、フォルダ構成ごとのパスの書き方。Phase 1: Setup は、下準備のタスク。Phase 2: Foundational は、すべてのユーザーストーリーの前提になるタスク。Phase 3 以降の User Story は、ユーザーストーリーごとの、テストのタスクと実装のタスク。最後の Phase の Polish は、複数のユーザーストーリーにまたがる仕上げのタスク。Dependencies &amp; Execution Order は、フェーズとタスクの依存関係。Parallel Example は、並行して実行できるタスクの例。Implementation Strategy は、ユーザーストーリーを実装する順序。Notes は、書式の補足">
</picture>

テンプレートに書かれているタスクはサンプルで、tasks が、spec.md と plan.md などから作成したタスクに置き換える。テストのタスクが任意であること（9.2）と、実装のタスクより前に置くこと（9.3）も、このテンプレートに書かれている。

## 10.7 checklist のテンプレート

checklist のテンプレートは、チェック項目を分類ごとに並べる形と、チェックの印の意味を決めている[^8]。

<picture>
  <source media="(max-width: 600px)" srcset="img/tpl-checklist-narrow.png 2x">
  <img src="img/tpl-checklist.png" alt="checklist-template.md の構成と、書かれる内容。冒頭は、チェックリストの目的、作成日、対象の機能。Review Ownership と Marker Semantics は、チェックを付ける人と、印の意味。分類ごとの節は、CHK001 から番号を付けたチェック項目。Notes は、チェックの付け方の補足">
</picture>

`[x]` は、レビューする人が要件の書き方を確認し、基準を満たしていると判断した印で、実装が完了した印ではない。

```markdown
**Marker Semantics**: `[x]` means the criterion has been reviewed and satisfied for requirements quality. It does not mean implementation work is complete.
```

specify が作成する checklists/requirements.md（5.1）も、このテンプレートの構成で作成される[^9]。

<div class="key-message" markdown>

コマンドが作成する文書の**見出しと項目**は、5つのテンプレートで決まっている。受け入れシナリオの Given、When、Then や、フェーズに分けたタスクなど、9章までに見た文書の形は、**テンプレート**に書かれている。

</div>

[^1]: [テンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。例のプロジェクトのテンプレートは、[リポジトリ](https://github.com/plug-voice/document/tree/main/spec-kit-study/sample/meter-gateway/.specify/templates)で公開している
[^2]: [plan のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)
[^3]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^4]: [constitution のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
[^5]: 必須の節は、見出しに `(mandatory)` と書かれている。[spec.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)と[specify のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)（github/spec-kit）
[^6]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^7]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^8]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^9]: [specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
