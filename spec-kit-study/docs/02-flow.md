# 2. 全体の流れ

Spec Kit では、コマンドを決まった順に1つずつ実行し、そのたびに人が結果を確認する。

## 2.1 コマンドの順序

プロジェクトの原則を定める constitution を最初に1回実行し、その後は機能ごとに、specify、plan、tasks、implement、converge の順に実行する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/flow-narrow.png 2x">
  <img src="img/flow.png" alt="constitution（プロジェクトの原則）は、プロジェクトごとに1回実行し、constitution.md を作成する。機能ごとに繰り返すのは、specify（何を、なぜ）、plan（実現方法）、tasks（タスクに分解）、implement（タスクを実装）、converge（仕様との差分）の5つである。specify は spec.md、plan は plan.md、tasks は tasks.md、implement はコードを作成し、converge は不足のタスクを tasks.md に追記する">
</picture>

この6つのほかに、文書の問題を見つけるための任意のコマンドが3つある（8章）。

## 2.2 人の確認

コマンドは続けて実行せず、作成された文書を人が確認し、必要な修正を依頼してから、次のコマンドに進む[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/review-narrow.png 2x">
  <img src="img/review.png" alt="人が specify を実行すると、AI エージェントが spec.md を作成する。人は spec.md を確認して修正を依頼し、AI エージェントが spec.md を修正する。その後に、人が plan を実行し、AI エージェントが plan.md を作成する">
</picture>

前のコマンドで作成された文書が、次のコマンドの入力になるので、誤りを残したまま進むと、後の文書とコードに引き継がれる。

## 2.3 ファイルの置き場所

作成される文書は、プロジェクトのフォルダの中に、constitution はプロジェクトに1つ、そのほかは機能ごとのフォルダに分かれて保存される。

<picture>
  <source media="(max-width: 600px)" srcset="img/feature-tree-narrow.png 2x">
  <img src="img/feature-tree.png" alt="プロジェクトのルートの .specify/memory/ に constitution.md があり、プロジェクトに1つである。specs/ の下に、001-機能の名前、002-機能の名前のように、機能ごとに1フォルダが作成され、その中に spec.md、plan.md、tasks.md がある。コードは、src/、tests/ などにある">
</picture>

<div class="key-message" markdown>

**constitution** を最初に1回作成し、機能ごとに、specify から converge までを順に実行する。コマンドごとに、作成された文書を**人が確認**してから、次に進む。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
