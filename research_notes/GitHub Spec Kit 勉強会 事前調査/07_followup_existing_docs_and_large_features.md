# 追加の調査：既存の文書・AGENTS.md との関係、仕様案のファイル、要件が多いとき

- 調査日：2026年12月20日
- 対象：github/spec-kit の main（コミット ef49c03、2026年12月17日。v1.5.1 の後）と、公式ドキュメント（github.github.io/spec-kit）
- きっかけ：資料の公開後の、依頼者の2つの質問
    - Spec Kit の文書と、既存の文書や AGENTS.md との関係がわからない
    - 実際の製品では要件が多く、コマンドの後に書くプロンプトが大量になる。仕様案をファイルにまとめて渡し、要件に落とし込めないか

## 1. 既存の文書との関係

Spec Kit の文書は、機能追加ごとに変更する内容を書いたもので、既存のシステムの仕様を書き起こすものではない。既存の文書は、インプットとして使う。

| 原文 | 出典 |
| --- | --- |
| "You do not need to recreate an existing system from specifications before using Spec Kit." | [How to adopt Spec Kit in an existing project](https://github.github.io/spec-kit/how-to/existing-projects.html) |
| "It does not rewrite your application or infer specifications for existing behavior." | 同上 |
| "Use the repository's README, architecture decisions, contribution guide, and CI configuration as evidence. Do not invent standards merely to fill the constitution template." | 同上 |
| "The codebase remains implementation context. The new `spec.md` defines the change you intend to make, not a retroactive specification of every existing behavior." | 同上 |
| "Do not make "document the entire existing system" your first feature unless that inventory is itself the intended deliverable." | 同上 |
| "Preserve any enduring knowledge in an agreed home, such as maintained product documentation, design records, or an issue tracker, before retiring artifacts." | [How to persist specifications after delivery](https://github.github.io/spec-kit/how-to/persisting-specs.html)（Constitution-only の節） |

## 2. AGENTS.md との関係

Spec Kit は、標準では、AI エージェントの指示ファイル（AGENTS.md、.github/copilot-instructions.md など）を作成も変更もしない。

| 原文 | 出典 |
| --- | --- |
| "This bundled extension manages the **coding agent context/instruction file** (e.g. `CLAUDE.md`, `.github/copilot-instructions.md`, `AGENTS.md`, `GEMINI.md`, …) for the active integration." | [Coding Agent Context Extension](https://github.com/github/spec-kit/blob/main/extensions/agent-context/README.md) |
| "NOTE: Spec Kit itself never touches your agent context file. This extension is the only thing that does, and it's opt-in" | 同上 |
| "`specify init` does **not** install it. Add it explicitly when you want Spec Kit to manage the agent context file; when it is absent, the file is never modified" | 同上 |
| "Refresh the managed section in the agent context file with the current plan path."（`speckit.agent-context.update` の説明） | 同上 |
| "Project-wide: The harness includes guidance from its project instruction files." | [Use custom instructions in VS Code](https://code.visualstudio.com/docs/agent-customization/custom-instructions)（2026年12月20日に確認。`/docs/copilot/customization/custom-instructions` から転送される） |

- Copilot 用の初期化の実装（src/specify_cli/integrations/copilot/）に、AGENTS.md や copilot-instructions.md を書く処理はない。例のプロジェクトにも、どちらのファイルも作成されていない
- constitution.md は、Spec Kit の9つのコマンドの定義（templates/commands/）が読み込むファイルで、AI エージェントの指示ファイルではない
- constitution と AGENTS.md に何を書き分けるかを述べた公式の記述は、見つかっていない。資料には、どの依頼で読み込まれるかだけを書いた

## 3. 仕様案のファイルを渡す

specify のプロンプトに、仕様案のファイルのパスを書けば渡せる。実行して確かめた。

- コマンドの定義は、コマンドの後に書いた文を、機能の説明として扱う（"The text the user typed after `__SPECKIT_COMMAND_SPECIFY__` in the triggering message **is** the feature description."、[templates/commands/specify.md](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)）。ファイルを機能の説明として渡す公式の例は、見つかっていない
- 実行の方法：例のプロジェクトの、constitution を作成した時点（コミット 91bda8a）を複製し、仕様案のファイル `docs/em300-client-draft.md` を追加して、Claude Code（Spec Kit 1.5.1 のスキル）で次のプロンプトを実行した

```text
/speckit-specify docs/em300-client-draft.md の仕様案をもとに、仕様を作成する。
```

仕様案のファイル：

```markdown
# EM-300 対応の仕様案

## 目的

電力計 EM-300 の計測値を、ゲートウェイで収集できるようにする。EM-300 は Modbus TCP のサーバーなので、ゲートウェイに Modbus TCP クライアントを追加する。

## やりたいこと

- EM-300 から、電圧、電流、有効電力、積算電力量を読み出す
- EM-300 の計測周期を読み出し、変更する
- EM-300 が例外応答を返したときと、応答がないときに、アプリケーションが原因を区別できるようにする

## 対象外

- 複数台の EM-300 との同時通信
- 失敗したときの自動再試行

## 参照する文書

- EM-300 の通信仕様：docs/em300-modbus-tcp.md
```

- 結果：`specs/001-em300-client/spec.md`（113行）と `checklists/requirements.md` が作成された。`[NEEDS CLARIFICATION]` は0件
- spec.md の Input の行は、プロンプトの文のまま（`**Input**: User description: "docs/em300-client-draft.md の仕様案をもとに、仕様を作成する。"`）
- 仕様案の項目と spec.md の対応

| 仕様案 | spec.md |
| --- | --- |
| やりたいこと：計測値を読み出す | User Story 1 計測値の読み出し（P1）、FR-002、FR-003 |
| やりたいこと：計測周期を読み出し、変更する | User Story 2 計測周期の読み出しと変更（P2）、FR-004、FR-005 |
| やりたいこと：例外応答と無応答を区別する | User Story 3 失敗原因の区別（P1）、FR-006〜FR-008 |
| 対象外：複数台との同時通信 | FR-012「同時に通信する EM-300 を1台とする」、Assumptions |
| 対象外：自動再試行 | FR-011「失敗した操作を自動で再試行してはならない」、Assumptions |

- 機能要件は FR-001〜FR-012 の12件。仕様案にない点（60秒の無通信での切断、応答の不整合、範囲外の計測周期の拒否）は、通信仕様書から補われ、Edge Cases と Assumptions に書かれた
- この実行は、資料の例（`spec-kit-study/sample/meter-gateway/`）とは別の実行で、結果は sample に入れていない

## 4. 要件が多いとき

公式ドキュメントは、大きな機能を小さな単位に分ける方法（spec of specs）を案内している。ただし、最も負担の大きい方法とし、ほかの方法で足りないときに限っている。

| 原文 | 出典 |
| --- | --- |
| "Large or complex features often run smoothly through `/speckit.specify`, `/speckit.plan`, and `/speckit.tasks`, then degrade during implementation." | [How to implement complex features in bounded runs](https://github.github.io/spec-kit/how-to/complex-features.html) |
| "For most cases, limiting task scope per run is the simplest fix. Reach for sub-agent delegation when your agent supports it and you want parallelism, and decompose into smaller specs only when a single phase is still too large to handle in one run." | 同上 |
| "When a feature is too large to run through a single `/speckit.specify` → `/speckit.plan` → `/speckit.tasks` → `/speckit.implement` cycle without the model losing track mid-implementation, you can break it into a **roadmap** of smaller, independently-specified sub-features." | [How to break a large feature into smaller specifications](https://github.github.io/spec-kit/how-to/spec-of-specs.html) |
| "Decomposition adds the most overhead of any strategy in Handling Complex Features. Use it **only when the lighter options there are insufficient**" | 同上 |
| "The roadmap is an ordinary Markdown file you author and keep under version control — there is no special tooling behind it." 置き場所は `specs/<epic-slug>/roadmap.md` か、ルートの `ROADMAP.md` | 同上 |
| roadmap の表の列は ID、Sub-feature、Intent、Scope boundary、Depends on、Status、Sub-spec | 同上 |
| "Run `/speckit.specify` for just that slice, describing only its intent and scope from the roadmap entry." | 同上 |

- roadmap の作成とチェックを自動化する Spec Roadmap は、コミュニティの拡張機能（"It is a third-party extension and is not required"）。資料には書いていない
- 資料の 5.5 の図の roadmap（R1 Modbus TCP クライアント、R2 計測値の定期収集、R3 通信異常の通知）は、説明のために作成した例で、実行したものではない
