# 公開の後の質問の調査（TDD、日本語化、意図と違ったときの分析）

- 調査日：2026年12月19日
- 対象：github/spec-kit の main（コミット ef49c03、2026年12月17日。v1.5.1）と、公式ドキュメント（github.github.io/spec-kit）
- 依頼者の質問：(1) TDD をサポートしているか。(2) 生成物（spec.md など）を日本語にする方法。(3) 生成したソースコードなどの生成物が、人にとって意図どおりでなかった場合に、プロセスを分析させる方法はあるか
- 資料には、3点とも説明がなかった（4.2 のプロンプトと図に「文書は日本語で書く」が出ているだけだった）

## 1. TDD

対応している。ただし、テストのタスクは任意で、求めたときだけ作成される。

| 原文 | 出典 |
| --- | --- |
| "**Tests are OPTIONAL**: Only generate test tasks if explicitly requested in the feature specification or if user requests TDD approach." | [templates/commands/tasks.md](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md) |
| "### Tests for User Story 1 (OPTIONAL - only if tests requested)" "> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**"（この後に "### Implementation for User Story 1" が続く） | [templates/tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md) |
| "**Follow TDD approach**: Execute test tasks before their corresponding implementation tasks" | [templates/commands/implement.md](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md) |
| "<!-- Example: III. Test-First (NON-NEGOTIABLE) -->" "<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->" | [templates/constitution-template.md](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md) |
| "/speckit.constitution This project follows a \"Library-First\" approach. ... We use TDD strictly." | docs/reference/agentic-sdd.md |
| "Use a preset to require regulatory traceability, enforce test-first task ordering, add security review gates to plans, or localize a workflow." | [How to adapt Spec Kit to your way of working](https://github.github.io/spec-kit/how-to/customization.html) |

- 例のプロジェクト（`spec-kit-study/sample/meter-gateway`）では、plan のプロンプトで単体テストを求めた。tasks.md は「Tests: 含める。…各ストーリーの中で、実装より先にテストを書き、失敗を確認する。」とし、US1 では、テストの T009、T010 が、実装の T011〜T013 より前に置かれた
- 実行の記録（implement の出力）には、テストが実装の前に失敗したことの記述がない。例で失敗を確認した、とは言えない
- コミュニティの拡張機能に TDD Extension（d0whc3r/spec-kit-tdd、v1.1.2）がある。中身は確かめていない

## 2. 生成物の日本語化

文書の言語を指定する設定はない。

- `specify` CLI のソース（src/specify_cli、308ファイル）と公式ドキュメントを検索し、言語やロケールを指定するオプションや設定の項目がないことを確かめた
- 公式ドキュメントは、ローカライズの手段にプリセットを挙げている（上の表の最後の行）。プリセットは、テンプレートとコマンドを差し替える（"Presets override templates and commands supplied by the core and by installed extensions."）。1つのプロジェクトだけなら、`.specify/templates/overrides/` にテンプレートを置く方法もある
- コミュニティのプリセットのカタログ（presets/catalog.community.json）にあるローカライズのプリセットは、簡体字中国語（zh-cn、lin52025iq/spec-kit-preset-zh-cn、v0.0.4）だけで、日本語のものはない
- specify、clarify、plan、checklist、tasks、analyze、implement、converge は、どれも constitution.md を読み込む（各コマンドの定義に "Load `/memory/constitution.md` for project principles and governance constraints" などの記述がある）
- 例のプロジェクトでは、constitution に原則 V「コメントと文書は日本語で書く（MUST）」を定め、プロンプトも日本語で書いた。spec.md、plan.md、tasks.md などは、本文が日本語で作成された（テンプレートの見出しは英語のまま）。plan.md の Constitution Check は、原則 V を「合格｜コメント、文書とも日本語」と判定した
- 英語のプロンプトと原則 V の組み合わせでは、試していない

## 3. 意図と違ったときの分析

原因のある段階を分析する専用のコマンドは、コアにはない。

| 原文 | 出典 |
| --- | --- |
| "Distinguish a defect against agreed intent from a proposed change to that intent. The implementation is evidence for the discussion, not a replacement source of requirements." | [How to evolve specifications in an existing project](https://github.github.io/spec-kit/how-to/evolving-specs.html) |
| "Decide whether the discovery changes intended behavior, implementation strategy, task breakdown, or only code. A discovery may originate in a spec, plan, task list, or the implementation, including during delivery. Its origin does not determine which artifact is authoritative." | 同上 |
| "1. Write the intended contract in `spec.md`. Use `/speckit.specify` to create a new feature directory under `specs/`, or revise an existing spec. 2. Run `/speckit.plan` or revise `plan.md` ... 3. Run `/speckit.tasks` or revise `tasks.md` ... 4. Run `/speckit.analyze` ..." | 同上 |
| "Core has no dedicated command that automatically reconciles differences among `spec.md`, `plan.md`, and `tasks.md`. Analyze reports inconsistencies without editing artifacts." | 同上 |
| "If the team accepts a discovery that changes intent, reflect that agreement in the affected artifacts. Do not leave a lower-level change in tasks or code contradicting a spec that is meant to remain trustworthy." | 同上 |
| "Converge is append-only: its only possible write is adding remaining work to `tasks.md`. It does not rewrite artifacts to accept code as a replacement for documented intent." | 同上 |
| converge は、コードと文書の差を `missing`、`partial`、`contradicts`、`unrequested` に分類し、もとになった要件などの番号を付けて報告する | [templates/commands/converge.md](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md) |

- コミュニティの拡張機能に Retrospective Extension（emi-dm/spec-kit-retrospective、v1.0.0、カタログへの登録は2026年2月24日）がある。README によると、`/speckit.retrospective.analyze` が、実装を spec.md、plan.md と比べ、仕様への適合度を点数にし、逸脱と、constitution、spec、チェックリストの更新の提案を retrospective.md に書き出す。実行して確かめてはいない
- コミュニティの拡張機能は、Spec Kit のメンテナーが中身を審査していない（"Maintainers only verify that catalog entries are complete and correctly formatted — they do **not review, audit, endorse, or support the extension code itself**."、docs/community/extensions.md）
- 既存の振る舞いが壊れているときの手順は、別にある（bug 拡張機能の assess → fix → test。[Bug Fixing Quickstart](https://github.github.io/spec-kit/guides/bugfix.html)）。資料では扱っていない
