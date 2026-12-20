# 10. 拡張機能

拡張機能は、Spec Kit にコマンドとフックを追加するもので、公式、コミュニティ、自作のどれも、`specify extension add` でプロジェクトに追加できる。

## 10.1 仕組み

拡張機能をインストールすると、コマンドはスキルとして追加され、フックは `.specify/extensions.yml` に登録される[^1]。フックに登録したコマンドは、標準のコマンドの前後に実行される[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-install-narrow.png 2x">
  <img src="img/ext-install.png" alt="specify extension add git を実行すると、meter-gateway に、次のファイルが追加される。.github/skills/ に、拡張機能のコマンド5個（speckit-git-feature、speckit-git-commit など。/speckit-git-feature のように呼び出す）。.specify/extensions/git/ に、拡張機能のファイル。.specify/extensions.yml に、フックの登録（specify の前にブランチを作成する、など）。speckit-specify などの標準のスキルは変更されない">
</picture>

追加されたファイルをコミットすれば、clone した人は、拡張機能をインストールせずに使える（3.4）[^3]。

## 10.2 公式の拡張機能

公式の拡張機能は、Spec Kit のリポジトリで管理され、specify CLI に同梱された5つである[^4]。初期化では追加されないので、使うものを名前で指定してインストールする。

```sh
specify extension add git
```

<div class="fit-narrow" markdown>

| 拡張機能 | コマンド | 内容 |
| --- | --- | --- |
| git | feature、commit など5個 | specify の前に、機能ごとのブランチを作成する。設定すれば、コマンドの前後に変更をコミットする |
| github | taskstoissues | tasks.md のタスクから、GitHub の Issue を作成する |
| agent-context | update | specify と plan の後に、カスタム指示のファイルに plan.md の場所を書く |
| assess | intake、decide など5個 | 仕様を作成する前に、アイデアを評価し、specify に進めるかどうかを判断する |
| bug | assess、fix、test | 不具合の報告をコードと照らし合わせて評価し、修正し、解消を確認する |

</div>

## 10.3 コミュニティの拡張機能

コミュニティの拡張機能は、Spec Kit のメンテナーが中身を審査していないので、中身を確認してから、アーカイブの URL を指定してインストールする[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-catalogs-narrow.png 2x">
  <img src="img/ext-catalogs.png" alt="公式のカタログには、specify CLI に同梱された5件があり、specify extension add git のように、名前でインストールする。コミュニティのカタログには219件があり、中身は審査されていない。人が中身を確認してから、specify extension add v-model --from アーカイブの URL のように、URL を指定してインストールする">
</picture>

公式ドキュメントの一覧で、リポジトリのスター数が多いのは、次の8つである[^6]。

<div class="fit-narrow" markdown>

| 拡張機能 | スター数 | 内容 |
| --- | --- | --- |
| deja-vu session recall | 1,940 | 過去の AI エージェントとの会話から、その機能で試したこと、決めたこと、失敗したことを検索する |
| SpecKit Companion | 121 | Spec Kit のコマンドの実行を記録し、進み具合の表示、途中からの再開、実際に行われたことの確認を行う |
| Superspec | 79 | Spec Kit の流れの中で、Superpowers のスキル（ブレインストーミング、テスト駆動開発、コードレビューなど）を使う |
| Brownfield Bootstrap | 76 | 既存のコードを解析し、構成に合った constitution と、既存の機能の spec.md などを作成する |
| SpecJudge | 60 | tasks の後に、タスクに合うモデルを、根拠となる仕様の箇所とともに推奨する |
| Superpowers Implementation Bridge | 58 | Spec Kit の文書をもとに、Superpowers の進め方で実装する |
| V-Model Extension Pack | 44 | V 字モデルに沿って、開発の仕様と試験の仕様を対で作成し、トレーサビリティを確認する |
| Spec2Cloud | 40 | Spec Kit の流れの後に、Azure への配置を行う |

</div>

Spec Kit のメンテナーや製品の開発チームが作成したものには、次の3つがある[^7]。

<div class="fit-narrow" markdown>

| 拡張機能 | 作者 | 内容 |
| --- | --- | --- |
| AIDE | Spec Kit のメンテナー | 新しいプロジェクトを、構想から実装まで、7つの手順で進める |
| Extensify | Spec Kit のメンテナー | 拡張機能とカタログを作成し、検証する |
| Azure Cosmos DB | Azure Cosmos DB のチーム | Azure Cosmos DB を使うコードを、推奨の書き方で生成し、レビューする |

</div>

## 10.4 自作

拡張機能は、extension.yml とコマンドの Markdown ファイルで自作でき、`--dev` を付けると、手元のフォルダからインストールできる[^8]。例では、implement の後に、変更されたコードをレビューする拡張機能を作成した。

```yaml
schema_version: "1.0"

extension:
  id: "review"
  name: "Code Review"
  version: "0.1.0"
  description: "実装の後に、変更されたコードをレビューする"

requires:
  speckit_version: ">=1.5.0"

provides:
  commands:
    - name: "speckit.review.run"
      file: "commands/run.md"
      description: "変更されたコードをレビューする"

hooks:
  after_implement:
    command: "speckit.review.run"
    optional: false  # implement の後に必ず実行する
```

```sh
specify extension add --dev ./review
```

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-own-narrow.png 2x">
  <img src="img/ext-own.png" alt="作成した拡張機能 review/ は、コマンドとフックを定義する extension.yml と、レビューの手順を書いた commands/run.md の2つのファイルからなる。--dev でインストールし、/speckit-implement を実行すると、after_implement のフックで、拡張機能のコマンド /speckit-review-run が実行され、review.md（指摘 LOW 2件）が作成された">
</picture>

ほかのプロジェクトで使うときは、GitHub のリリースにアーカイブを置き、`--from` で URL を指定してインストールする[^9]。

<div class="key-message" markdown>

拡張機能は、Spec Kit に**コマンドとフック**を追加する。公式の5つは名前で、コミュニティのものは**中身を確認**してから URL でインストールし、extension.yml とコマンドのファイルで**自作**もできる。

</div>

[^1]: [Extensions Overview（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/overview.html)
[^2]: フックは、specify、plan、tasks、implement、converge などの前と後に登録できる。[Developing extensions（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/developing.html)
[^3]: git の拡張機能をインストールしてコミットしたリポジトリを、specify CLI のない別の環境に clone して確かめた。GitHub Copilot CLI の `copilot skill list` に、拡張機能の5つのスキルが表示された
[^4]: [Extension Catalogs（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/catalogs.html) ／ [公式のカタログ（github/spec-kit）](https://github.com/github/spec-kit/blob/main/extensions/catalog.json)
[^5]: [Extension Catalogs（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/catalogs.html) ／ [Spec Kit Extensions（github/spec-kit）](https://github.com/github/spec-kit/blob/main/extensions/README.md)
[^6]: スター数は2026年12月20日に確認した値で、安全性の評価ではない。deja-vu session recall のスター数は、拡張機能が使うツール deja-vu のリポジトリのものである。[Community Extensions（Spec Kit Documentation）](https://github.github.io/spec-kit/community/extensions.html)
[^7]: 作者は、コミュニティのカタログの作者欄による。Spec Kit のメンテナーは、github/spec-kit の [CODEOWNERS](https://github.com/github/spec-kit/blob/main/.github/CODEOWNERS) で、全体のコードオーナーに指定されている
[^8]: [Developing extensions（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/developing.html)
[^9]: [Extension Publishing Guide（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/publishing.html)
