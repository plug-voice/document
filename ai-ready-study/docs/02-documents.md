# 2. 文書の種類と置き場所

文書は、書く内容の種類ごとに分け、機能ごとの文書は機能のフォルダに置く。

## 2.1 文書の種類

GitHub Spec Kit と Kiro は、仕様を文書にしてから、その文書をもとに AI に実装させるためのツールである。どちらも、要件、設計、実装タスクを別のファイルに分け、どの機能にも共通する決まりを別の場所に置く[^1][^2]。

<div class="fit-narrow" markdown>

| 種類 | Spec Kit | Kiro |
| --- | --- | --- |
| 要件 | `spec.md` | `requirements.md` |
| 設計 | `plan.md` | `design.md` |
| 実装タスク | `tasks.md` | `tasks.md` |
| 共通の決まり | `constitution.md` | `.kiro/steering/` のファイル |

</div>

実装タスクは、実装の作業を進める順に並べたものである。設計で何を選び、なぜ選んだかは、決定記録に書く。決定記録は ADR とも呼び、決定1件を1ファイルにする[^3][^4]。

## 2.2 機能ごとのフォルダ

要件、設計、実装タスクは、機能ごとのフォルダにまとめる。

<picture>
  <source media="(max-width: 600px)" srcset="img/feature-folders-narrow.png 2x">
  <img src="img/feature-folders.png" alt="Spec Kit は、specs フォルダの下に、003-user-auth のように番号と名前を付けた機能ごとのフォルダを作成し、spec.md、plan.md、tasks.md を置く。Kiro は、.kiro/specs フォルダの下に、github-issue-automation のように機能ごとのフォルダを作成し、requirements.md、design.md、tasks.md を置く">
</picture>

Kiro は、コードベース全体を1つの仕様にまとめず、機能ごとに分けることを勧めている[^5]。

## 2.3 目次と正本

AI ツールが作業の最初に読み込む、プロジェクトの決まりを書いたファイルを、指示ファイルと呼ぶ。`AGENTS.md` は、複数の AI ツールが読み込む指示ファイルである。

OpenAI は、`AGENTS.md` を約100行の目次にし、詳しい内容を `docs/` の文書に分けた[^6]。

<picture>
  <source media="(max-width: 600px)" srcset="img/openai-docs-narrow.png 2x">
  <img src="img/openai-docs.png" alt="OpenAI の例。AGENTS.md は約100行の目次で、AI が毎回読み込む。詳しい内容は docs フォルダに分け、AI は必要な文書だけを読む。docs フォルダには、design-docs（設計の文書）、exec-plans（実行計画）、generated（生成した文書）、product-specs（製品の仕様）、references（参考資料）のフォルダと、DESIGN.md、FRONTEND.md、PLANS.md、PRODUCT_SENSE.md、QUALITY_SCORE.md、RELIABILITY.md、SECURITY.md がある">
</picture>

内容を変更するときに直すただ1つの文書を、正本と呼ぶ。OpenAI の正本は、`docs/` の文書である。

## 2.4 本資料の整理

例のプロジェクト `pump-controller` は、給水ポンプ制御装置のファームウェアである[^7]。機能ごとの文書を `specs/` に、機能をまたぐ文書を `docs/` に置く。

<picture>
  <source media="(max-width: 600px)" srcset="img/example-tree-narrow.png 2x">
  <img src="img/example-tree.png" alt="pump-controller のフォルダ構成。AGENTS.md は指示ファイルで、目次の役割を持つ。specs フォルダの 001-dry-run-protection フォルダに、空運転防止の機能の spec.md（要件）、plan.md（設計）、tasks.md（実装タスク）を置く。docs フォルダに、機能をまたぐ文書として、task-messaging.md（タスク間通信仕様）、coding-rules.md（コーディング規約）、test-policy.md（試験方針）、glossary.md（用語集）と、decisions フォルダ（決定記録）を置く。src と tests は、コードとテストである">
</picture>

空運転防止は、水位が下がったままポンプが運転を続けないように、ポンプを自動で停止する機能である。

<div class="key-message" markdown>

文書は、要件、設計、実装タスク、決定記録、共通の決まりに分け、機能ごとの文書を**機能のフォルダ**に置く。AI が毎回読み込む指示ファイルは**目次**にし、詳しい内容は分けた文書に書く。

</div>

[^1]: [Spec Kit のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。2026年12月の v1.5.1。`constitution.md` は `.specify/memory/` に置かれる
[^2]: [Specs（Kiro Docs）](https://kiro.dev/docs/specs/)、[Steering（Kiro Docs）](https://kiro.dev/docs/steering/)
[^3]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.2「各工程の成果物」の表19。設計の成果物に、ADR（設計決定記録）を挙げている
[^4]: [Markdown Architectural Decision Records（MADR）](https://adr.github.io/madr/)。決定記録を `docs/decisions/` に、`NNNN-title-with-dashes.md` の名前で置く
[^5]: [Best practices（Kiro Docs）](https://kiro.dev/docs/specs/best-practices/)
[^6]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月。1つの製品の開発での報告
[^7]: [ai-ready-study/sample/pump-controller（GitHub）](https://github.com/plug-voice/document/tree/main/ai-ready-study/sample/pump-controller)。この資料のために作成した。文書の検査、単体試験、カバレッジの判定は、実際に実行して確認した
