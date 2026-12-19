# 1. 仕様駆動開発と Spec Kit

AI エージェントに実装を任せる前に、何を作るかと、どう作るかをファイルにまとめる進め方があり、Spec Kit はその手順を提供する。

## 1.1 仕様駆動開発

仕様駆動開発は、実装の前に、仕様、計画、タスクをファイルとして作成し、それをもとに AI エージェントが実装する進め方である[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/sdd-compare-narrow.png 2x">
  <img src="img/sdd-compare.png" alt="プロンプトから直接実装する場合は、人のプロンプトから、AI エージェントがコードを作成する。仕様駆動開発では、人のプロンプトから、AI エージェントが、仕様（何を、なぜ）、計画（実現方法）、タスク（作業の分解）を、実装の前にファイルとして作成し、人が確認する。その後に、コードを作成する">
</picture>

プロンプトから直接実装させると、AI エージェントがプロンプトをどう解釈したのかは、完成したコードから読み取ることになる。仕様駆動開発では、その解釈が仕様と計画に書かれるので、実装の前に確認して直せる。

## 1.2 Spec Kit

Spec Kit は、仕様駆動開発の手順を、AI エージェントのコマンドとテンプレートとして提供する、GitHub のオープンソースのツールキットである[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/speckit-parts-narrow.png 2x">
  <img src="img/speckit-parts.png" alt="Spec Kit は、specify CLI（プロジェクトに導入する）、コマンド（AI エージェントが実行する手順）、テンプレート（作成する文書のひな形）で構成される。人がコマンドを実行すると、GitHub Copilot などの AI エージェントが、コマンドとテンプレートを読み込み、仕様、計画、タスクを作成する">
</picture>

Spec Kit 自体に AI は含まれず、文書とコードを作成するのは、すでに使っている GitHub Copilot などの AI エージェントである。

## 1.3 従来の文書との対応

Spec Kit で作成する spec.md、plan.md、tasks.md は、従来の開発の要件、設計、実装タスクに当たる。

<picture>
  <source media="(max-width: 600px)" srcset="img/artifacts-narrow.png 2x">
  <img src="img/artifacts.png" alt="従来の開発の要件は spec.md（何を、なぜ作るか）に、設計は plan.md（どう実現するか）に、実装タスクは tasks.md（どの順に作業するか）に対応する。Spec Kit では、機能追加ごとに、この1組を作成する">
</picture>

<div class="key-message" markdown>

**仕様駆動開発**では、実装の前に、従来の要件、設計、実装タスクに当たる文書を作成し、人が確認する。**Spec Kit** は、その手順を、AI エージェントのコマンドとテンプレートとして提供する。

</div>

[^1]: [How to understand Spec-Driven Development（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/sdd.html)
[^2]: [github/spec-kit（GitHub）](https://github.com/github/spec-kit)。この資料は、2026年12月時点の v1.5.1 による
