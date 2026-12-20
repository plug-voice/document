# 追加の調査：拡張機能、リポジトリでの共有、導入するブランチ

- 調査日：2026年12月20日
- 対象：github/spec-kit の main（コミット ef49c03、2026年12月17日。v1.5.1 の後）、公式ドキュメント（github.github.io/spec-kit）、specify CLI 1.5.1、GitHub Copilot CLI 1.0.129
- きっかけ：依頼者の3つの依頼
    - 拡張機能を1つの章で紹介してほしい。公式の拡張機能はなるべくすべて、コミュニティの拡張機能は人気なもの、信頼できるものを選ぶ。自作できるという話が本当なら、裏を取って書く
    - git init してリポジトリを作ってからインストールするのか。共有したリポジトリを使うほかの人も、インストールの操作が必要か
    - インストール先は main ブランチでないといけないか。ブランチを切って、そのブランチだけにインストールしても動くか（GitHub Actions のワークフローのような制約があるか）
- 実行は、資料の例とは別のリポジトリで行い、結果はリポジトリに入れていない

## 1. 拡張機能の仕組み

| 原文 | 出典 |
| --- | --- |
| "Extensions are modular packages that add new commands and functionality to Spec Kit without bloating the core framework." | [Extensions Overview](https://github.github.io/spec-kit/extensions/overview.html) |
| インストールの処理："4. Install to `.specify/extensions/<extension-id>/` 5. Register commands with your coding agent 6. Scaffold any declared configuration templates" | 同上 |
| "Some extensions provide hooks that execute after core commands" | 同上 |
| フックの位置：`before_specify` / `after_specify`、`before_plan` / `after_plan`、`before_tasks` / `after_tasks`、`before_implement` / `after_implement`、analyze、checklist、clarify、constitution、converge と、bug 拡張機能の3つ | [Developing extensions](https://github.github.io/spec-kit/extensions/developing.html) |

### 実行：同梱の git 拡張機能をインストール

`specify extension add git` を実行すると、次のファイルが追加された。

- `.github/skills/` に、`speckit-git-feature`、`speckit-git-validate`、`speckit-git-remote`、`speckit-git-initialize`、`speckit-git-commit` の5つのスキル
- `.specify/extensions/git/`（README.md、commands/、config-template.yml、extension.yml、git-config.yml、scripts/）
- `.specify/extensions.yml`（installed に git、hooks に before_constitution の `speckit.git.initialize`、before_specify の `speckit.git.feature`、各コマンドの前後の `speckit.git.commit` など）

`specify extension add github` では、スキル `speckit-github-taskstoissues` と、`.specify/extensions/github/`、`.specify/extensions.yml` が追加された。

## 2. 公式の拡張機能

公式のカタログ `extensions/catalog.json`（updated_at 2026-09-28）の5件は、すべて `author: spec-kit-core`、`bundled: true`。specify CLI に同梱されており、名前でインストールできる。

| ID | 名前 | バージョン | コマンド | フック |
| --- | --- | --- | --- | --- |
| git | Git Branching Workflow | 1.0.11 | feature、validate、remote、initialize、commit | before_constitution（initialize、必須）、before_specify（feature、必須）、各コマンドの前後（commit、任意） |
| github | GitHub Integration | 1.0.9 | taskstoissues（GitHub の MCP サーバーが必要） | なし |
| agent-context | Coding Agent Context | 1.0.3 | update | after_specify、after_plan（任意） |
| assess | Idea Assessment Pipeline | 1.0.3 | intake、research、define、shape、decide | なし |
| bug | Bug Triage Workflow | 1.0.2 | assess、fix、test | なし |

- "Git initialization and feature branches are optional and are managed by the **git** extension. Add it with `specify extension add git` if you want that workflow."（[How to adopt Spec Kit in an existing project](https://github.github.io/spec-kit/how-to/existing-projects.html)）
- agent-context の README："`specify init` does **not** install it."
- `extensions/` には、ほかに `selftest`（カタログの拡張機能の検証用）と `template`（自作のひな形）があるが、カタログには載っていない
- 資料の例のプロジェクト（`sample/meter-gateway`）には、拡張機能は入っていない

## 3. コミュニティの拡張機能

| 原文 | 出典 |
| --- | --- |
| "Community extensions are independently created and maintained by their respective authors. Maintainers only verify that catalog entries are complete and correctly formatted — they do **not review, audit, endorse, or support the extension code itself**." | [extensions/README.md](https://github.com/github/spec-kit/blob/main/extensions/README.md) |
| "Discovery-only catalogs (`install_allowed: false`) are searchable surfaces for finding extensions, but are not installable. The built-in `community` catalog is already active for search" | [Extension Catalogs](https://github.github.io/spec-kit/extensions/catalogs.html) |
| "Install a single vetted release directly. … `specify extension add <name> --from <archive-url>`" | 同上 |
| "Repository stars reflect the last documentation build, not a safety assessment." | [Community Extensions](https://github.github.io/spec-kit/community/extensions.html) |

- `catalog.community.json`（updated_at 2026-12-17）は219件。`verified` はすべて false。カタログの `stars` と `downloads` はすべて 0
- `specify extension add v-model` を実行すると、"'v-model' is in the 'community' catalog, which is discovery-only" と表示され、インストールされなかった。`--from` でアーカイブの URL を指定するよう案内された

### 人気：スター数

公式ドキュメントの Community Extensions のページ（2026年12月20日に確認）のスター数の上位8件。第三者のサイト（speckit-community.github.io/extensions。GitHub API のスター数で上位を表示）の Highlighted extensions も、同じ8件だった。

| 拡張機能 | スター数（公式ページ） | 作者 | 内容（カタログと README） |
| --- | --- | --- | --- |
| deja-vu session recall | 1,940 | vshulcz | 過去のコーディングエージェントのセッションを検索し、その機能で試したこと、決めたこと、失敗したことを示す。ツール deja が必要。スター数はツール deja-vu のリポジトリのもの |
| SpecKit Companion | 121 | alfredoperez | Spec Kit のコマンドの実行を記録し、進み具合、再開、確認を行う |
| Superspec | 79 | WangX0111 | obra/superpowers のブレインストーミング、TDD、コードレビューなどを、Spec Kit の流れにつなぐ |
| Brownfield Bootstrap | 76 | Quratulain-bilal | 既存のコードベースの構成を解析し、構成に合わせた constitution を作成し、既存の機能の spec.md などを作成する |
| SpecJudge | 60 | Joaquín Ruiz | tasks の後に、タスクに合うモデルを、根拠の仕様の箇所とともに推奨する。Ollama のローカルモデルで判定 |
| Superpowers Implementation Bridge | 58 | lihan3238 | Spec Kit の設計の文書と、Superpowers の実装の進め方をつなぐ |
| V-Model Extension Pack | 44 | leocamello | V字モデルの開発の仕様と試験の仕様を対で作成し、トレーサビリティを確認する |
| Spec2Cloud | 40 | Azure Samples | Azure への配置まで進める（verify、deploy のコマンド） |

### 作者

カタログの検証済みの印（verified）はないので、作者で選んだ。

- Spec Kit のメンテナー：mnriem は、github/spec-kit の `.github/CODEOWNERS` で全体のコードオーナー（`* @mnriem`）。カタログに AIDE（新しいプロジェクトを7つの手順で進める）、Extensify（拡張機能とカタログを作成、検証する）、Presetify（プリセットを作成、検証する）がある
- 製品の開発チーム：Azure Cosmos DB（作者欄 "Theo van Kraay (maintained on behalf of the Azure Cosmos DB team; hosted in the AzureCosmosDB org)"。Azure Cosmos DB のコードを、ベストプラクティスに沿って生成、レビューする。プレビュー版）

## 4. 拡張機能の自作

| 原文 | 出典 |
| --- | --- |
| Quick Start：`extension.yml` のマニフェストと `commands/` のコマンドのファイルを作成し、`specify extension add --dev /path/to/my-extension` でテストする | [Developing extensions](https://github.github.io/spec-kit/extensions/developing.html) |
| コマンドの名前："Must follow pattern: speckit.{ext-id}.{cmd}" | 同上 |
| 公開：GitHub のリリースを作成し、`specify extension add --from https://github.com/.../archive/refs/tags/v1.0.0.zip` でインストールを確かめ、コミュニティのカタログへは Issue のテンプレートで申請する | [Extension Publishing Guide](https://github.github.io/spec-kit/extensions/publishing.html) |

- 必須の項目は、`schema_version`、`extension`（id、name、version、description）、`requires.speckit_version`、`provides`（specify CLI のソース `src/specify_cli/extensions/__init__.py` の検証処理）。author、repository、license を省いた extension.yml でも、`--dev` でインストールでき、スキル `speckit-review-run` と after_implement のフックが登録された（資料の 10.4 のコードは、この形）
- フックの `optional: false` は、確認せずに必ず実行する（Developing extensions の例の "optional: false  # Always run"）
- 実行の結果は `08_followup_incremental_features_and_quality_gates.md` の「5. 実行：フックでコードレビューを追加」。`extension.yml` と `commands/run.md` の2ファイルで作成し、`--dev` で導入すると、スキル `speckit-review-run` が作成され、`/speckit-implement` の後にレビューが実行されて、`review.md`（LOW 2件）が作成された

## 5. リポジトリでの共有

- インストールガイドの前提："Git on `PATH` when installing from a `git+https://` URL or using the optional Git extension. The PyPI install does not require Git."（[Installation Guide](https://github.github.io/spec-kit/installation.html)）
- Git のリポジトリでないフォルダで `specify init --here --force --integration copilot` を実行し、成功した（`.github/` と `.specify/` が作成された）
- `.specify/.gitignore` が Git の管理から外すのは、`feature.json`、`extensions/*/local-config.yml`、`integrations/packages/`、`integrations/packages.json` だけ。初期化と拡張機能のインストールで追加されるほかのファイルは、コミットできる
- コマンドのスキルが実行するスクリプト（`.specify/scripts/bash/`）は、specify CLI を呼び出さない

### 実行：clone した人の環境

1. 新しいリポジトリ（main に既存のコードをコミット）で、ブランチ `try-speckit` を作成し、初期化してコミットした
2. このリポジトリを `git clone -b try-speckit` で別のフォルダに複製し、PATH から specify CLI を外した
3. `copilot skill list` で、9つのスキル（speckit-analyze〜speckit-tasks）が Project skills として表示された
4. スキルが使うスクリプト `resolve-template.sh` と `setup-plan.sh` は、specify CLI なしで動いた
5. 同じリポジトリで `specify extension add git` を実行してコミットし、もう一度 clone した。specify CLI のない環境で、`copilot skill list` に、標準の9つと git の拡張機能の5つ（speckit-git-commit など）が表示された

## 6. 導入するブランチ

- "Spec Kit tracks the active feature by the feature directory recorded in `.specify/feature.json` … Commands resolve the feature from that state, **not** from the checked-out Git branch."（[Quickstart](https://github.github.io/spec-kit/quickstart.html)）
- `common.sh` の `get_current_branch` は、Git を調べない（"Those helpers never inspect Git"。`docs/overview/core.md`）
- VS Code と Copilot CLI は、作業フォルダの `.github/skills/` のスキルを読み込む

### 実行：ブランチだけに導入

上の 5 のリポジトリで、`copilot skill list` の結果を比べた。

| チェックアウトしたブランチ | Spec Kit のスキル |
| --- | --- |
| try-speckit（初期化してコミットした） | 9個 |
| main（初期化していない） | なし |

既定のブランチに導入しなければ動かない、という制約は見つからなかった。導入したブランチをマージするまで、ほかのブランチでは使えない。

## 資料に書いたこと、書かなかったこと

- 3.4「リポジトリでの共有」：clone した人はインストールも初期化も不要、git init は不要、ブランチだけに導入しても使える
- 10章「拡張機能」：仕組み、公式の5つ、コミュニティの拡張機能（スター数の上位8件と、作者が明らかな3件）、自作
- 書かなかったこと：プリセット、ワークフロー、バンドル（拡張機能とは別の仕組み）、Presetify（プリセットの説明が必要になる）、拡張機能のランタイムイベント、組織のカタログの作成手順、`feature.json` が共有されないこと（11.4 に書いた）
- コミュニティの拡張機能は、インストールして実行していない
