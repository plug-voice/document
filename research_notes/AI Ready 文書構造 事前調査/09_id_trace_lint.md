# 識別情報（メタデータ、ID）、トレーサビリティ、版と変更履歴、構造の機械的な検査

確認日はすべて 2026-12-28。公表日を書いていない出典は「公表日不明（確認日 2026-12-28）」。
事実の区別：〔公式仕様〕ツールや組織が定めた書式、〔ツール機能〕ツールが行うこと、〔公式見解〕組織の考え方、〔採用事例〕実際の利用、〔参考実装〕テンプレートや例。

## Q1. 文書のメタデータ（文書 ID、版、状態、責任者、関連文書、日付）の書き方の実例

### Takeaway
Markdown では、YAML frontmatter（MADR、Doorstop、Agent Skills、Kiro steering）、別ファイルの YAML（Kubernetes KEP の kep.yaml）、本文冒頭のヘッダー行や箇条書き（PEP、Rust RFC、Spec Kit）の3つの形がある。版の項目を持たず、状態、日付、責任者、置き換え関係を持つ例が多い。

### Cited Findings
- 〔参考実装〕MADR の ADR テンプレートの frontmatter（原文） — [adr-template.md](https://raw.githubusercontent.com/adr/madr/develop/template/adr-template.md)
```yaml
---
# These are optional metadata elements. Feel free to remove any of them.
status: "{proposed | rejected | accepted | deprecated | … | superseded by ADR-0123}"
date: {YYYY-MM-DD when the decision was last updated}
decision-makers: {list everyone involved in the decision}
consulted: {list everyone whose opinions are sought (typically subject-matter experts); and with whom there is a two-way communication}
informed: {list everyone who is kept up-to-date on progress; and with whom there is a one-way communication}
type: "{classification of decision, ...}"
tags:
  - "{tag 1}"
---
```
- 〔公式仕様・採用事例〕Kubernetes の KEP は、本文と別の `kep.yaml` にメタデータを持つ（抜粋、原文） — [kep.yaml テンプレート](https://raw.githubusercontent.com/kubernetes/enhancements/master/keps/NNNN-kep-template/kep.yaml)
```yaml
title: KEP Template
kep-number: NNNN
authors:
  - "@jane.doe"
owning-sig: sig-xyz
status: provisional|implementable|implemented|deferred|rejected|withdrawn|replaced
creation-date: yyyy-mm-dd
reviewers:
  - TBD
  - "@alice.doe"
approvers:
  - TBD
  - "@oscar.doe"
see-also:
  - "/keps/sig-aaa/1234-we-heard-you-like-keps"
replaces:
  - "/keps/sig-ccc/3456-replaced-kep"
```
- 〔公式仕様・採用事例〕Python の PEP は冒頭に RFC 2822 形式のヘッダーを置く。"Each PEP must begin with an :rfc:`2822` style header preamble. The headers must appear in the following order. Headers marked with "*" are optional" 項目は `PEP:`、`Title:`、`Author:`、`Status: <Draft | Active | Accepted | Provisional | Deferred | Rejected | Withdrawn | Final | Superseded>`、`Type:`、`Requires:`、`Created:` など。 — [PEP 1](https://raw.githubusercontent.com/python/peps/main/peps/pep-0001.rst)
- 〔参考実装・採用事例〕Rust の RFC テンプレートは frontmatter を使わず、冒頭の箇条書き（原文） — [0000-template.md](https://raw.githubusercontent.com/rust-lang/rfcs/master/0000-template.md)
```markdown
- Feature Name: (fill me in with a unique ident, `my_awesome_feature`)
- Start Date: (fill me in with today's date, YYYY-MM-DD)
- RFC PR: [rust-lang/rfcs#0000](https://github.com/rust-lang/rfcs/pull/0000)
- Rust Issue: [rust-lang/rust#0000](https://github.com/rust-lang/rust/issues/0000)
```
- 〔ツール機能・参考実装〕Spec Kit の spec.md は、frontmatter でなく太字の行で持つ（リポジトリ内の実行結果の原文） — [spec-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md)、実物 `/home/user/document/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md`
```markdown
# Feature Specification: EM-300 Modbus TCP クライアント

**Feature Branch**: `001-em300-modbus-client`

**Created**: 2026-12-19

**Status**: Draft
```
- 〔ツール機能〕Doorstop の要求項目は、1項目1ファイル（YAML、または frontmatter 付き Markdown）。原文 — [Item Reference](https://raw.githubusercontent.com/doorstop-dev/doorstop/develop/docs/reference/item.md)
```text
---
active: true
derived: false
level: 2.1
links: []
normative: true
ref: ''
reviewed: 9TcFUzsQWUHhoh5wsqnhL7VRtSqMaIhrCXg7mfIkxKM=
---
# Identifiers
Doorstop **shall** provide unique and permanent identifiers to linkable
sections of text.
```
- 〔公式仕様〕Agent Skills の SKILL.md は YAML frontmatter が必須。`name`（必須、64字以内、小文字・数字・ハイフン、親フォルダ名と一致）、`description`（必須、1024字以内）、`license`、`compatibility`、`metadata`（任意の key-value）、`allowed-tools`。版と作者は `metadata` の下に書く例（`author: example-org`、`version: "1.0"`） — [Specification](https://raw.githubusercontent.com/agentskills/agentskills/main/docs/specification.mdx)
- 〔ツール機能〕Kiro の steering の frontmatter は読み込み方の指定（`inclusion: always` / `fileMatch` と `fileMatchPattern: "components/**/*.tsx"` / `manual` / `auto` と `name`、`description`）で、文書の識別情報ではない — [Kiro Steering](https://kiro.dev/docs/steering/)
- 〔公式見解（参考例）〕DS-930（2026-12-17）の Office 文書のチェック項目 "文書 ID・版・責任者・承認状態・関連文書を記載している"。AI に既存文書を点検させるプロンプト例には "文書 ID・版・関連文書の記載の有無"。AI-Ready 原則②の具体例は "ファイル先頭にそのファイルの目的・位置付けを 1〜2 文、設計判断は ADR に背景ごと記録" — [DS-930 PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)（2.4 チェックリスト D、1.7.3）

### Inferences
- Word の表紙と Markdown の対応は、文書番号→ID 項目かファイル名、版→Git の履歴か `version` 項目、作成者・承認者→`authors`・`approvers`（KEP）や `decision-makers`（MADR）、状態→`status`、と整理できる。ただし、これは複数の出典を並べた本資料の整理で、1つの確立した標準ではない。
- DS-930 の文書 ID・版のチェック項目は、チェックリスト D の「② Office 文書」の区分に現れた。Markdown に同じ項目を求める記述かは、報告書作成者が区分の構成を原文で確かめてから書くこと。

### Gaps
- 仕様書・設計書向けの frontmatter 項目名の公式な標準は、確認できなかった。
- Backstage、Docusaurus の frontmatter は今回確認していない。

## Q2. 要件や項目の ID の採番の実例と規則

### Takeaway
公式が採番の規則を述べているのは、OpenFastTrace（意味が変わったら revision を上げる）、ADR の原典（連番で再利用しない）、Spec Kit のタスク（番号の振り直し禁止）、Zephyr（ツールで自動採番し、CI で重複を検査）。

### Cited Findings
- 〔参考実装〕Spec Kit の spec テンプレート：`- **FR-001**: System MUST [specific capability, ...]`、`- **SC-001**: [Measurable metric, ...]`、不明点は `[NEEDS CLARIFICATION: ...]` — [spec-template.md](https://raw.githubusercontent.com/github/spec-kit/main/templates/spec-template.md)
- 〔ツール機能〕タスク ID は "**Task ID**: Sequential number (T001, T002, T003...) in execution order"。形式は `[ID] [P?] [Story] Description` — [tasks コマンド](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/tasks.md)
- 〔ツール機能〕converge コマンド："**APPEND-ONLY, NEVER REWRITE**"、"rewrite, renumber, reorder, or delete any existing task" をしない、"Never reuse or renumber existing IDs." — [converge コマンド](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/converge.md)
- 〔公式仕様〕OpenFastTrace の ID は "consisting of artifact type, name, and revision"。revision は "Number in the specification item ID used to invalidate coverage when an item's meaning changes." — [terminology.md](https://raw.githubusercontent.com/itsallcode/openfasttrace/main/doc/terminology.md)
- 〔参考実装〕最小の要件の書き方（原文） — [Writing a Specification](https://raw.githubusercontent.com/itsallcode/openfasttrace/main/doc/user_guide/use_cases/writing_a_specification.md)
```markdown
### The Requirement Title
`req~this-is-the-id~1`

This is the description of the requirement.

Needs: dsn, uman
```
  `Status:` は `draft`、`proposed`、`approved`、`rejected` の4値で、他の値は警告。`Rationale:`、`Comment:` のキーワードもある。同ページは、見出しのタイトルは本文と重複して食い違いやすい（DRY に反する）とも述べている。
- 〔ツール機能〕Doorstop："The UID of an item is defined by its file name without the extension. An UID consists of two parts, the prefix and a number or name." "By default, the number is automatically assigned by Doorstop." 例 `REQ001`、`REQ_000.yml` — [Item Reference](https://raw.githubusercontent.com/doorstop-dev/doorstop/develop/docs/reference/item.md)
- 〔ツール機能〕Sphinx-Needs：`needs_id_required = True` で ID の手入力を必須にする。`needs_id_regex` の既定は `^[A-Z0-9_]{5,}`（先頭一致。`REQ_001` は通り、`R_1`、`req_001` は拒否） — [Configuration](https://sphinx-needs.readthedocs.io/en/latest/configuration.html)
- 〔採用事例〕Zephyr："Don't add a requirement UID and UID field for new requirements" → 書き終えてから `strictDoc manage auto-uid .` → "The CI in the PR will check if the requirements UIDs are valid or if there are duplicates in it." 要件の項目は UID、STATUS（Draft, Approved, Retired）、TYPE、COMPONENT、REFERENCE、TITLE、STATEMENT、USER_STORY。 — [safety_requirements.rst](https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/doc/safety/safety_requirements/safety_requirements.rst)（公開版 [Safety Requirements](https://docs.zephyrproject.org/latest/safety/safety_requirements/safety_requirements.html)）
- 〔公式見解・原典〕Nygard の ADR（2011-11-15）："ADRs will be numbered sequentially and monotonically. Numbers will not be reused." 覆した場合は古いものを残して superseded にする。 — [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)（古いが、MADR の現行テンプレートの `superseded by ADR-0123` と README の `nnnn-title.md` で今も使われている形を確認：[MADR README](https://raw.githubusercontent.com/adr/madr/develop/README.md)）
- 〔採用事例〕"KEPs are now prefixed with their associated tracking issue number."（番号を課題の番号にする） — [keps/README.md](https://raw.githubusercontent.com/kubernetes/enhancements/master/keps/README.md)。PEP は編集者が番号を割り当てる（"Once approved, they will assign your PEP a number."） — [PEP 1](https://raw.githubusercontent.com/python/peps/main/peps/pep-0001.rst)
- 〔ツール機能〕OpenSpec には番号の ID がなく、見出しの名前 `### Requirement: User Authentication` とその下の `#### Scenario:` で要件を表し、変更は `## ADDED Requirements` などの差分で書く — [concepts.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/concepts.md)
- 〔ツール機能〕StrictDoc は UID とは別に機械用の `MID`（32桁の16進）も持てる（自身のユーザーガイドで `ENABLE_MID: True`） — [ユーザーガイドの原稿](https://raw.githubusercontent.com/strictdoc-project/strictdoc/main/docs/strictdoc_01_user_guide.sdoc)

### Inferences
- 「欠番は埋めない、番号は振り直さない」は ADR と Spec Kit の converge（タスク）で明文化されているが、要件 ID 全般の共通規則として述べた標準は、今回は見つけていない。

### Gaps
- Spec Kit の FR 番号について、欠番や変更時の扱いを述べた記述は、spec と analyze のテンプレートでは確認できなかった。
- Kiro の要件番号と受け入れ基準の番号の書式は、公式ドキュメントでは確認できなかった（下の Q3）。
- 「要件定義と欠番」に関する Word 時代の日本の慣習との比較資料は調べていない。

## Q3. トレーサビリティをテキストで表す方法（参照、コード内の ID、対応表、組み込みの採用例）

### Takeaway
方法は、(a) 文書内のリンク項目（`Covers:`、`RELATIONS`、`links`）、(b) コードのコメントの目印（`[impl->dsn~…~1]`、`@relation(REQ-1, scope=function)`）、(c) ツールが突き合わせて対応表や欠落を出す、の組み合わせ。AI 駆動開発ツールの対応付けは、タスクの文に ID を書く形で、コードまでは届かない場合がある。

### Cited Findings
- 〔公式仕様〕OpenFastTrace の上位への参照 `Covers: feat~rubber-ducky~1` または箇条書き、下位で必要な成果物 `Needs: dsn, uman` — [Writing a Specification](https://raw.githubusercontent.com/itsallcode/openfasttrace/main/doc/user_guide/use_cases/writing_a_specification.md)
- 〔公式仕様〕コードのコメントのタグ `[ <covered-artifact-type> -> <list-of-specification-object-ids> ]`。例 `// [impl->dsn~validate-authentication-request~1]`。`.c`、`.h` も対象。Markdown では単独行の HTML コメント `<!-- [doc->req~user-guide~1] -->`。 — [Input Format Support](https://raw.githubusercontent.com/itsallcode/openfasttrace/main/doc/user_guide/reference/input_format_support.md)
- 〔ツール機能〕StrictDoc の文書側：`RELATIONS:` に `- TYPE: Parent` / `VALUE: REQ-001`、`- TYPE: File` / `PATH: …`。"Defining circular references … results in validation errors"。コード側：コメントに `@relation(REQ-1, scope=function)`。C/C++ は関数宣言のコメントに書くと定義とも結び付く。機能 `REQUIREMENT_TO_SOURCE_TRACEABILITY` を有効にする。 — [ユーザーガイドの原稿](https://raw.githubusercontent.com/strictdoc-project/strictdoc/main/docs/strictdoc_01_user_guide.sdoc)
- 〔ツール機能〕Doorstop の検査：子の文書から参照されない項目（`WARNING: REQ: REQ001: no links from document: TUT`）、不明な UID への参照（ERROR）、循環（WARNING）。親の内容が変わると、記録した指紋と合わず "suspect link" になり、`doorstop clear` で確認済みにする。 — [validation](https://raw.githubusercontent.com/doorstop-dev/doorstop/develop/docs/cli/validation.md)
- 〔採用事例〕Zephyr Project は要求を別リポジトリ reqmgmt で StrictDoc により管理。"This repository contains a preliminary work on the Zephyr Project requirements."（予備的な作業と明記）。 — [reqmgmt README](https://raw.githubusercontent.com/zephyrproject-rtos/reqmgmt/main/README.md)、PR は Zephyr Safety Manager、Chair、Architect のいずれかの承認が必要、要求はシステム要求とソフトウェア要求の2階層、構文は EARS を推奨 — [safety_requirements.rst](https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/doc/safety/safety_requirements/safety_requirements.rst)
- 〔採用事例（車載の OSS）〕Eclipse S-CORE は Sphinx-Needs を使う docs-as-code で、"To satisfy standards such as ASPICE ... documentation must provide reliable bi-directional traceability between needs, requirements, design artifacts and code." — [Bi-directional Traceability](https://eclipse-score.github.io/docs-as-code/main/concepts/bidirectional_traceability.html)。コードには要求 ID のコメント（`req-Id` / `req-traceability`）を書き、リンカー拡張で結ぶという記述は検索結果の抜粋のみで、本文は未確認 — [docs-as-code](https://eclipse-score.github.io/docs-as-code/main)
- 〔ツール機能（AI 向け）〕OpenFastTrace は AI エージェント向けの Skills（MIT）と `AGENTS.md` を公開している（中身は未確認） — [README](https://raw.githubusercontent.com/itsallcode/openfasttrace/main/README.md)、[openfasttrace-ai-skills](https://github.com/itsallcode/openfasttrace-ai-skills)
- 〔ツール機能〕Spec Kit の analyze："For each Functional Requirement (FR-###) and Success Criterion (SC-###), record a stable key."、タスクとの対応は "inference by keyword / explicit reference patterns like IDs or key phrases"。"Coverage Gaps: Requirements with zero associated tasks / Tasks with no mapped requirement/story"。出力に `| Requirement Key | Has Task? | Task IDs | Notes |` の表と "Coverage % (requirements with >=1 task)"。"**STRICTLY READ-ONLY**"。これは AI（LLM）が実行する指示で、決定的な検査ではない。 — [analyze コマンド](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md)
- 〔実物〕例のプロジェクトでは、tasks.md が `[US1]`、`FR-016`、`SC-003`、`data-model.md` の `Entity.field` を参照する（例：`- [X] T012 [US1] … 失敗時は \`out\` を変更しない（FR-016）（T011 に依存）`）。一方、`src/` と `tests/` には FR/SC/T の ID が1件もない（`grep -rnE "FR-[0-9]" src tests` が0件）。`/home/user/document/spec-kit-study/sample/meter-gateway/`
- 〔公式見解〕Kiro は EARS（`WHEN [condition/event]` / `THE SYSTEM SHALL [expected behavior]`）の利点に "Traceability: Individual requirements can be tracked through implementation" を挙げる — [Feature Specs](https://kiro.dev/docs/specs/feature-specs/)。"Analyze Requirements" で矛盾、あいまいさ、抜けを分析できる（同ページ）。
- 〔ツール機能〕Kiro は EARS の要件から性質を抽出してプロパティベーステストを生成し、"maintains a clear, traceable link between your requirements and the tests that validate them" と述べる — [Correctness](https://kiro.dev/docs/specs/correctness/)
- 〔公式見解（参考例）〕DS-930 の原則③は "要件→設計→実装→テストのつながりが追える／チケット番号・ADR 番号で成果物間を相互参照"。AGENTS.md の例に "テストの名前又はコミットに要件 ID（[例：REQ-001]）を記載し、要件とテストの対応を追えるようにする"。AI が作成した対応付けも人の確認の対象。 — [DS-930 PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)
- 〔反証・研究〕仕様駆動開発の実践の研究（arXiv 2608.25202 v5、2026-11-16、CMU と Google の著者）："Specifications are expensive to write, go stale as systems evolve, and are hard to relate to the code that satisfies them"。実践者の引用 "If you’re using [an SDD framework] for smaller changes, you’re going to have a bad time. It’s too verbose and produces too much overhead and documentation"。"Most participants reported that code and spec diverged"。CI の定期レビューや E2E テストは "can show that code and spec disagree, but not which is wrong" — [Spec-Driven Development as Prescribed and as Practiced](https://arxiv.org/abs/2608.25202)

### Inferences
- 「ID を付ける」だけでは追跡にならず、どこに ID を書き、何が欠落を検査するかまで決める必要がある。Spec Kit の例では tasks.md で止まっている（1回の実行の結果で、Spec Kit 一般の挙動とは言えない）。

### Gaps
- Kiro の tasks.md の `_Requirements: 1.1_` は、コミュニティのテンプレート（cc-sdd など）の検索結果にはあったが、公式ドキュメントでは確認できなかった。「Kiro の公式の書式」と書かないこと。
- Reqflow、ELISA は確認していない。
- AWS AI-DLC の README に監査の記録（"145-event audit trail"）の記述はあるが、要件 ID の書式は確認できなかった（[README](https://raw.githubusercontent.com/awslabs/aidlc-workflows/main/README.md)）。
- トレーサビリティの付与が AI の出力の品質を上げることを測った一次情報は、見つけていない（検索1回のみ）。

## Q4. 版と変更履歴の扱い（Git に任せる方式と、文書に持つ方式）

### Takeaway
「改訂履歴の表を文書に持つな」と述べた公式の記述は見つからなかった。実例は使い分けで、決定と理由は文書に残し（Decision Log、ADR の superseded）、版番号は特定の文書だけが持ち（Spec Kit の constitution）、承認は PR と CODEOWNERS で記録する。

### Cited Findings
- 〔ツール機能〕Spec Kit の constitution は文書内に版を持つ："`CONSTITUTION_VERSION` must increment according to semantic versioning rules: MAJOR: Backward incompatible governance/principle removals or redefinitions. MINOR: New principle/section added ... PATCH: Clarifications, wording, typo fixes" — [constitution コマンド](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/constitution.md)。実物の末尾は `**Version**: 1.0.0 | **Ratified**: 2026-12-19 | **Last Amended**: 2026-12-19`
- 〔ツール機能〕同コマンド（2026-12-28 の main）は Sync Impact Report を HTML コメントで冒頭に出すが、"This report is temporary scratch material for human review of the amendment, not governance content; it is expected to be removed before the amended constitution file is committed." と述べる。**リポジトリの例（Spec Kit 1.5.1）の constitution.md には Sync Impact Report が残っている**（`/home/user/document/spec-kit-study/sample/meter-gateway/.specify/memory/constitution.md`）。内容は `- Version change: (テンプレート未記入) → 1.0.0`、`- Modified principles:`、`- Added sections:`、`- Removed sections:`、`- Follow-up TODOs:`。
- 〔参考実装〕ExecPlan（OpenAI Cookbook）："ExecPlans are living documents." "must contain and maintain a `Progress` section, a `Surprises & Discoveries` section, a `Decision Log`, and an `Outcomes & Retrospective` section. These are not optional." "When you revise a plan, ... you must write a note at the bottom of the plan describing the change and the reason why." — [Using PLANS.md for multi-hour problem solving](https://developers.openai.com/cookbook/articles/codex_exec_plans)
- 〔公式見解〕OpenAI："execution plans with progress and decision logs that are checked into the repository. Active plans, completed plans, and known technical debt are all versioned and co-located" — [Harness engineering](https://openai.com/index/harness-engineering/)（2026-02-11）
- 〔参考実装〕Keep a Changelog 1.1.0 の指針："Changelogs are *for humans*, not machines." "There should be an entry for every single version." "The latest version comes first." "The release date of each version is displayed."。種類は Added, Changed, Deprecated, Removed, Fixed, Security。形は `## [Unreleased]`、`## [1.1.2] - 2024-09-27`、`### Added` — [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)（版は 2024 年までの記録。現行ページで確認）
- 〔ツール機能〕OpenSpec の archive は、完了した変更の差分仕様を本体の仕様にまとめ、変更を履歴として残す（"Archiving completes a change by merging its delta specs into the main specs and preserving the change for history."） — [concepts.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/concepts.md)
- 〔ツール機能〕Doorstop は `reviewed` の指紋でレビュー済みの状態を項目ごとに持つ — [Item Reference](https://raw.githubusercontent.com/doorstop-dev/doorstop/develop/docs/reference/item.md)
- 〔ツール機能〕GitHub の CODEOWNERS：置き場所は `.github/`、ルート、`docs/`。PR を開くと code owner にレビューが自動で依頼され、管理者は "require that pull requests have to be approved by code owners before they can be merged" を設定できる — [About code owners](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
- 〔公式見解（参考例）〕DS-930：Office 文書を正本にして派生物を作る場合は "変換元、版、確認者及び原本との対応関係を管理し、派生物を手作業で修正して正本と食い違わせないことが望ましい"。AI-Ready の原則②の注記は "最新ではない情報や不要になった情報を整理し、コンテキストを最新の状態に保つ"。成果物の表ではリリースの成果物に "リリースノート・変更履歴"（Markdown・監査ログ） — [DS-930 PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf)

### Inferences
- Word の改訂履歴の表のうち、「いつ、誰が、どこを」は Git の履歴と PR で残り、「なぜ」は Decision Log や ADR に書く、という対応が考えられる（本資料の整理。公式の対応表ではない）。
- DS-930 の「古い情報を整理する」は、本文内に旧版の記述を残すことを避ける根拠に使えるが、改訂履歴の表を禁じる記述ではない。

### Gaps
- 文書内の改訂履歴の表と Git の履歴のどちらを選ぶべきかを直接述べた公式の一次情報は、確認できなかった。
- 署名（コミット署名、電子署名）による文書承認の実例は調べていない。
- DS-930 1.5（成果物管理）の版管理の記述は、本文を通読していない。報告書で引用するなら 1.5 を原文で確認すること。

## Q5. Markdown の構造を検査する lint と CI の実物

### Takeaway
見出し構成（文書の型）は markdownlint の MD043、frontmatter は JSON Schema、用語と文体は textlint（prh）と Vale、リンクは lychee と `mkdocs build --strict`、Mermaid は `mermaid.parse` で検査できる。MD043 は見出しの並びだけで、節の中身は検査しない。

### Cited Findings
- 〔ツール機能〕MD043 "can be used to enforce a standard heading structure for a set of files."。`headings` に `*`（0個以上）、`+`（1個以上）、`?`（ちょうど1個）、`%` + 正規表現、`^`（繰り返し）を指定できる。`match_case` の既定は false。 — [md043.md](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/md043.md)
```json
[
    "# Heading",
    "## Item",
    "*",
    "## Foot",
    "+"
]
```
- 〔ツール機能〕MD001（見出しのレベルは1段ずつ）、MD025（H1 は1つ）、MD041（先頭行は H1。`front_matter_title` で frontmatter の title を認識）、MD051（ページ内リンクの断片が有効）。独自ルール（`customRules`）も追加できる。 — [Rules.md](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/doc/Rules.md)、[README](https://raw.githubusercontent.com/DavidAnson/markdownlint/main/README.md)
- 〔ツール機能〕CI は markdownlint-cli2-action（入力 `config`、`globs`（既定 `*.{md,markdown}`）、`fix`） — [README](https://raw.githubusercontent.com/DavidAnson/markdownlint-cli2-action/main/README.md)
- 〔ツール機能〕frontmatter の検査：remark-lint-frontmatter-schema は "Validate **Markdown** frontmatter **YAML** against an associated **JSON schema**"。frontmatter に `'$schema': content/creative-work.schema.yaml` と書くか、設定の `schemas` で glob に結び付ける。個人が公開しているプラグインで、採用状況は未確認。 — [README](https://raw.githubusercontent.com/JulianCataldo/remark-lint-frontmatter-schema/master/README.md)
- 〔ツール機能・日本語〕textlint-rule-preset-ja-technical-writing は "技術文書向けの textlint ルールプリセットです。全体的に少し厳しめの設定がデフォルト値"。`sentence-length`（`"max": 100`）、`max-ten`（3）、`max-comma`、`max-kanji-continuous-len`（6）、`no-mix-dearu-desumasu` など。設定 `.textlintrc.json` — [README](https://raw.githubusercontent.com/textlint-ja/textlint-rule-preset-ja-technical-writing/master/README.md)
```json
{
  "rules": {
    "preset-ja-technical-writing": true
  }
}
```
- 〔ツール機能〕用語の統一は textlint-rule-prh。`{"rules":{"prh":{"rulePaths":["path/to/prh.yml"]}}}`。`--fix` 対応。 — [README](https://raw.githubusercontent.com/textlint-rule/textlint-rule-prh/master/README.md)
```yaml
version: 1
rules:
  - expected: ベンダー
    pattern: /ベンダ(?!ー)/
```
- 〔ツール機能〕Vale の `substitution`（言い換えの強制）と `occurrence`（回数の上限・下限） — [substitution](https://vale.sh/docs/checks/substitution)、[occurrence](https://vale.sh/docs/checks/occurrence)
```yaml
extends: substitution
message: Consider using '%s' instead of '%s'
level: warning
ignorecase: false
# swap maps tokens in form of bad: good
swap:
  abundance: plenty
```
- 〔ツール機能〕lychee-action。README の例 — [README](https://raw.githubusercontent.com/lycheeverse/lychee-action/master/README.md)
```yml
- name: Link Checker
  uses: lycheeverse/lychee-action@v2
  with:
    # Check all markdown, html and reStructuredText files in repo (default)
    args: --root-dir "$(pwd)" --verbose --no-progress './**/*.md' './**/*.html' './**/*.rst'
```
  （同じ例に `fail: false` を指定するものがあり、その場合は壊れたリンクでも失敗しない）
- 〔ツール機能〕MkDocs の `--strict` は警告でビルドを止める。ただしリンク検査の既定は `links.not_found: warn` だが `anchors: info`、`unrecognized_links: info` で、**見出しへのリンク切れは既定では `--strict` で失敗しない**。`validation:` で `warn` に上げる必要がある。 — [Configuration](https://raw.githubusercontent.com/mkdocs/mkdocs/master/docs/user-guide/configuration.md)
- 〔ツール機能〕Mermaid の `parse(text)` は "Validate syntax and extract metadata"。`suppressErrors: true` を付けないと失敗時に `MermaidError` を投げる。 — [Usage](https://mermaid.js.org/config/usage.html)（2026-12-28 の版は v13.0.0 と表示。版で API が変わりうる）。CLI の mermaid-cli は SVG/PNG を生成し、Markdown 内の mermaid ブロックの変換に "basic support" — [mermaid-cli README](https://raw.githubusercontent.com/mermaid-js/mermaid-cli/master/README.md)
- 〔ツール機能〕OpenSpec の `openspec validate`："Validate changes and specs for structural issues"。`--all --strict --json` を CI で使える。`--archived` は archive 済みの変更の tasks.md がすべてチェック済みかを検査し、未チェックがあれば非ゼロで終了。 — [cli.md](https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/cli.md)
- 〔ツール機能〕Sphinx-Needs の `needs_warnings`、`needs_id_regex`、`needs_id_required` はビルド時の検査になる — [Configuration](https://sphinx-needs.readthedocs.io/en/latest/configuration.html)

### Inferences
- Word の「様式（章立て）」に当たる検査は MD043、「必須の表紙項目」は frontmatter の JSON Schema、と対応付けられる（本資料の整理）。
- MD043 はファイルの種類ごとに違う `headings` が必要なので、markdownlint-cli2 のディレクトリ別の設定を使う形になると考えられる（cli2 の設定の継承は今回確認していない）。

### Gaps
- 仕様書の型を MD043 や frontmatter のスキーマで CI 検査している企業の公式事例は、確認できなかった。
- textlint の GitHub Actions の公式の実行例、Vale の公式 Action は確認していない。
- `mermaid.parse` を CI で実行する公式の手順は確認できなかった。

## Q6. 文書を対象にしたカスタム lint、CI、フックの事例と、AI の検査との使い分け

### Takeaway
公式の事例で文書そのものの CI 検査を明言しているのは OpenAI の Harness engineering（鮮度、相互リンク、構造）。AI エージェントのフックは公式の例がコード向けで、決定的な検査は「必ず実行する」仕組み、指示ファイルは「守られる保証がない」と説明されている。

### Cited Findings
- 〔公式見解・自社の実践〕OpenAI（2026-02-11。半年より古いが公開中）："We enforce this mechanically. Dedicated linters and CI jobs validate that the knowledge base is up to date, cross-linked, and structured correctly. A recurring “doc-gardening” agent scans for stale or obsolete documentation that does not reflect the real code behavior and opens fix-up pull requests." 1つの巨大な指示ファイルは "It’s hard to verify. A single blob doesn’t lend itself to mechanical checks (coverage, freshness, ownership, cross-links), so drift is inevitable." コードのカスタム lint は "we write the error messages to inject remediation instructions into agent context." 設計文書は "catalogued and indexed, including verification status"。lint の実装は公開されていない（本文で確認できない）。 — [Harness engineering](https://openai.com/index/harness-engineering/)
- 〔公式見解〕Claude Code Docs："Non-deterministic: you write the instruction ... there's no *guarantee* that it'll follow your instructions." "Deterministic: you configure the instruction, and Claude Code (the harness) *has* to execute this." "If you keep adding emphasis to a `CLAUDE.md` line and Claude still misses it, that's a sign the line belongs in a hook." — [Best practices](https://code.claude.com/docs/en/best-practices.md)
- 〔ツール機能〕Claude Code の hooks は "gives you deterministic control"。判断が必要な場合は prompt-based / agent-based hooks を使う。`PostToolUse` + `Edit|Write` で Prettier を実行する公式の例（文書の構造検査の例ではない） — [Hooks guide](https://code.claude.com/docs/en/hooks-guide.md)
- 〔ツール機能〕Kiro の hooks：`.kiro/hooks/*.json`、`PostFileSave` で ESLint を実行する公式の例 — [Hooks](https://kiro.dev/docs/hooks/)
```json
{
  "version": "v1",
  "hooks": [{
    "name": "Lint on save",
    "trigger": "PostFileSave",
    "matcher": "\\.(ts|tsx)$",
    "action": { "type": "command", "command": "npx eslint --fix" }
  }]
}
```
- 〔ツール機能〕GitHub Copilot の hooks にも `preToolUse`、`postToolUse` がある — [Hooks configuration](https://docs.github.com/en/copilot/reference/hooks-configuration)
- 〔ツール機能〕Spec Kit の analyze は AI が文書間の重複、あいまいさ、矛盾、要件の未対応を読み取り専用で報告する（決定的な検査ではない） — [analyze コマンド](https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md)
- 〔採用事例〕Zephyr は UID の妥当性と重複を CI で検査し、内容の正しさは PR のレビュー（チェックリスト）で確認する — [safety_requirements.rst](https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/doc/safety/safety_requirements/safety_requirements.rst)

### Inferences
- 形（ID の書式と重複、必須の見出し、リンク、用語）は決定的な検査、中身（あいまいさ、矛盾、抜け、コードとの食い違い）は AI と人のレビュー、という分担が出典の組み合わせから言える。ただし、この分担をそのまま述べた単一の公式文書は確認できていないので、「本資料としての整理」と書くこと。

### Gaps
- Markdown の文書の構造をフックで検査する、ベンダー公式の例は確認できなかった。
- OpenAI 以外の企業の公式ブログで、文書を対象にしたカスタム lint の事例は見つけられなかった（十分に検索していない）。

## Q7. ID やメタデータの効果を疑う情報、運用の負担

### Takeaway
ID やメタデータそのものの効果を測って否定した研究は見つからなかった。仕様文書一般について、書く手間、陳腐化、コードとの対応の難しさ、小さな変更での過剰さを述べる一次情報はある。

### Cited Findings
- 〔反証・研究〕仕様は "expensive to write, go stale as systems evolve, and are hard to relate to the code"、実践者は小さな変更、不具合、使い捨てのスクリプトでは SDD を省くことが多い。"In existing systems, a spec can become larger than the code" — [arXiv 2608.25202](https://arxiv.org/abs/2608.25202)（v5、2026-11-16）
- 〔公式見解〕OpenAI："A monolithic manual turns into a graveyard of stale rules. Agents can’t tell what’s still true, humans stop maintaining it" — [Harness engineering](https://openai.com/index/harness-engineering/)
- 〔公式の注意〕OpenFastTrace：見出しのタイトルを付けると "redundancy ... tendency to become inconsistent with the content of the specification item" — [Writing a Specification](https://raw.githubusercontent.com/itsallcode/openfasttrace/main/doc/user_guide/use_cases/writing_a_specification.md)
- 〔公式の範囲の限定〕Zephyr の要求の取り組みは、実装済みの状態を反映するためのもので（"The goal is **NOT** to create new requirements"）、当初の範囲はカーネル機能のみ。reqmgmt の README は "preliminary work" と述べる — [safety_requirements.rst](https://raw.githubusercontent.com/zephyrproject-rtos/zephyr/main/doc/safety/safety_requirements/safety_requirements.rst)、[reqmgmt README](https://raw.githubusercontent.com/zephyrproject-rtos/reqmgmt/main/README.md)
- 〔公式の注意〕textlint のプリセットは "全体的に少し厳しめの設定がデフォルト値となっているため、文章に合わせて設定値を変更する必要があります" — [README](https://raw.githubusercontent.com/textlint-ja/textlint-rule-preset-ja-technical-writing/master/README.md)

### Inferences
- 資料では「ID を付けると AI の出力が良くなる」とは書けない。書けるのは「ID があると、対応の欠落を検査できる」まで。

### Gaps
- ID 採番やメタデータの保守の工数を定量的に示した一次情報は、確認できなかった。
