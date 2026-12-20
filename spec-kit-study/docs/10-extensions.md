# 10. 拡張機能

Spec Kit には、コマンドを追加する拡張機能があり、公式のもの、コミュニティが公開したもの、自作したもののいずれも、`specify extension add` でインストールできる。

## 10.1 仕組み

拡張機能をインストールすると、コマンドがスキルとして追加され、フックが `.specify/extensions.yml` に登録される[^1]。フックに登録されたコマンドは、specify や implement などの前後に実行される[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-install-narrow.png 2x">
  <img src="img/ext-install.png" alt="specify extension add git を実行すると、meter-gateway に次のファイルが追加される。.github/skills/ に、拡張機能のコマンドが5個（speckit-git-feature、speckit-git-commit など。/speckit-git-feature のように呼び出す）。.specify/extensions/git/ に、拡張機能のファイル。.specify/extensions.yml に、フックの登録（specify の前にブランチを作成する、など）。speckit-specify などの標準のスキルは変更されない">
</picture>

追加されたファイルをコミットすれば、clone した人もインストールせずに使える（3.4）[^3]。

## 10.2 公式の拡張機能

公式の拡張機能は5つあり、specify CLI に同梱されている[^4]。初期化では追加されないので、必要なものを名前で指定してインストールする。

```sh
specify extension add git
```

<div class="fit-narrow" markdown>

| 拡張機能 | コマンド | 内容 |
| --- | --- | --- |
| git | feature、commit など5個 | specify の前に、機能ごとのブランチを作成する。設定すれば、各コマンドの前後に自動でコミットする |
| github | taskstoissues | tasks.md のタスクを、GitHub の Issue として登録する |
| agent-context | update | specify と plan の後に、plan.md の場所をカスタム指示のファイルに書き込む |
| assess | intake、decide など5個 | 仕様を作成する前にアイデアを評価し、specify に進むかどうかを決める |
| bug | assess、fix、test | 不具合の報告をもとにコードを調べ、修正して、直ったことを確認する |

</div>

## 10.3 コミュニティの拡張機能

コミュニティの拡張機能は、Spec Kit のメンテナーがコードを審査していない[^5]。使う前にコードを確認し、アーカイブの URL を指定してインストールする。

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-catalogs-narrow.png 2x">
  <img src="img/ext-catalogs.png" alt="公式のカタログには、specify CLI に同梱された5件があり、specify extension add git のように名前でインストールする。コミュニティのカタログには219件があり、コードは審査されていない。人がコードを確認してから、specify extension add v-model --from アーカイブの URL のように、URL を指定してインストールする">
</picture>

公式ドキュメントの一覧のうち、GitHub のスター数が多いのは次の8つである[^6]。

<div class="fit-narrow" markdown>

| 拡張機能 | スター数 | 内容 |
| --- | --- | --- |
| deja-vu session recall | 1,940 | 過去の AI エージェントとの会話から、開発中の機能について試したこと、決めたこと、失敗したことを探す |
| SpecKit Companion | 121 | コマンドの実行を記録し、進み具合を表示する。中断したところから再開できる |
| Superspec | 79 | Superpowers のスキル（ブレインストーミング、テスト駆動開発、コードレビューなど）を、Spec Kit の手順の中で使えるようにする |
| Brownfield Bootstrap | 76 | 既存のコードを解析して、その構成に合った constitution や、実装済みの機能の spec.md などを作成する |
| SpecJudge | 60 | tasks の後に、実装に使う AI のモデルを提案し、根拠にした仕様の箇所を示す |
| Superpowers Implementation Bridge | 58 | Spec Kit で作成した文書をもとに、Superpowers のやり方で実装する |
| V-Model Extension Pack | 44 | V 字モデルに沿って、仕様書と試験仕様書を対にして作成し、トレーサビリティを確認する |
| Spec2Cloud | 40 | implement の後に、Azure へのデプロイまで行う |

</div>

Spec Kit のメンテナーや製品の開発チームが作成したものには、次の3つがある[^7]。

<div class="fit-narrow" markdown>

| 拡張機能 | 作者 | 内容 |
| --- | --- | --- |
| AIDE | Spec Kit のメンテナー | 新しいプロジェクトを、構想から実装まで7つの手順で進める |
| Extensify | Spec Kit のメンテナー | 拡張機能やカタログを作成し、検証する |
| Azure Cosmos DB | Azure Cosmos DB の開発チーム | Azure Cosmos DB を使うコードを、ベストプラクティスに沿って生成し、レビューする |

</div>

## 10.4 自作

拡張機能は、extension.yml と、コマンドの手順を書いた Markdown ファイルを用意すれば自作できる[^8]。例として、implement の後にコードをレビューする拡張機能を作成した。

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

作成した拡張機能は、`--dev` を付けると、手元のフォルダからインストールできる。

```sh
specify extension add --dev ./review
```

<picture>
  <source media="(max-width: 600px)" srcset="img/ext-own-narrow.png 2x">
  <img src="img/ext-own.png" alt="作成した拡張機能 review/ は、コマンドとフックを定義する extension.yml と、レビューの手順を書いた commands/run.md の2つのファイルでできている。--dev でインストールしてから /speckit-implement を実行すると、after_implement のフックで拡張機能のコマンド /speckit-review-run が実行され、review.md（指摘 LOW 2件）が作成された">
</picture>

ほかのプロジェクトでも使うときは、GitHub のリリースにアーカイブを公開し、その URL を `--from` で指定してインストールする[^9]。

<div class="key-message" markdown>

拡張機能で、Spec Kit に**コマンドを追加**できる。拡張機能には、公式のもの、コミュニティが公開したもの、**自作**したものがあり、コミュニティのものは**コードを確認**してから使う。

</div>

[^1]: [Extensions Overview（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/overview.html)
[^2]: フックは、specify、plan、tasks、implement、converge などの前後に登録できる。[Developing extensions（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/developing.html)
[^3]: git の拡張機能をインストールしてコミットしたリポジトリを、specify CLI のない別の環境に clone して確かめた。GitHub Copilot CLI の `copilot skill list` に、拡張機能の5つのスキルが表示された
[^4]: [Extension Catalogs（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/catalogs.html) ／ [公式のカタログ（github/spec-kit）](https://github.com/github/spec-kit/blob/main/extensions/catalog.json)
[^5]: コミュニティのカタログの件数は、2026年12月20日に確認した値である。[Extension Catalogs（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/catalogs.html) ／ [Spec Kit Extensions（github/spec-kit）](https://github.com/github/spec-kit/blob/main/extensions/README.md)
[^6]: スター数は2026年12月20日に確認した値で、安全性の評価ではない。deja-vu session recall はツールの deja-vu を呼び出す拡張機能で、スター数は deja-vu のリポジトリのものである。[Community Extensions（Spec Kit Documentation）](https://github.github.io/spec-kit/community/extensions.html)
[^7]: 作者は、コミュニティのカタログの記載による。Spec Kit のメンテナーとしたのは、github/spec-kit の [CODEOWNERS](https://github.com/github/spec-kit/blob/main/.github/CODEOWNERS) でリポジトリ全体のコードオーナーに指定されている人である
[^8]: [Developing extensions（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/developing.html)
[^9]: [Extension Publishing Guide（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/publishing.html)
