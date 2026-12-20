# 11. チームでの運用

Spec Kit で作成した文書は、コードと合わせてレビューし、完了後の扱いをチームで決めて、仕様の変更もその決まりに従って進める。

## 11.1 リポジトリでの管理

文書はプロジェクトのフォルダに作成されるので、コードと同じブランチにコミットして共有する。例では、文書やコードが変わるたびにコミットし、文書とコードがどの順に変更されたかを、履歴でたどれるようにした。

<picture>
  <source media="(max-width: 600px)" srcset="img/commits-narrow.png 2x">
  <img src="img/commits.png" alt="例のコミットの履歴と、変更されたファイル。Spec Kit を導入（.github/skills/、.specify/）、constitution を作成（constitution.md）、spec を作成（spec.md、checklists/requirements.md）、clarify の回答を spec に反映（spec.md）、plan を作成（plan.md、research.md など5ファイル）、checklist を作成（checklists/communication-errors.md）、checklist の指摘を spec と plan に反映（spec.md、plan.md など7ファイル）、tasks を作成（tasks.md）、analyze の指摘を反映（tasks.md、plan.md など5ファイル）、Modbus TCP クライアントを実装（src/、tests/、Makefile、tasks.md）、converge が T028 を追記（tasks.md）、T028 を実装（src/、tests/、tasks.md）。コードの変更は「Modbus TCP クライアントを実装」と「T028 を実装」の2件で、ほかの10件は文書の変更である">
</picture>

## 11.2 プルリクエストでのレビュー

プルリクエストに文書とコードの両方を含めると、レビュアーは、文書で意図と設計を、コードで実装を確認できる[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/pr-review-narrow.png 2x">
  <img src="img/pr-review.png" alt="レビュアーは、プルリクエストに含まれる文書（spec.md、plan.md、tasks.md など）で意図と設計を確認し、コード（src/、tests/、Makefile）で実装を確認する">
</picture>

## 11.3 完了後の扱い

機能の完了後に文書をどう扱うかは、Spec Kit では決められておらず、チームで決める[^2]。公式ドキュメントは、4つの運用モデルを挙げている。

| 運用モデル | 完了後の文書 |
| --- | --- |
| Flow-back spec | 実装で判明したことを、spec.md、plan.md、tasks.md に反映する |
| Flow-forward spec | 完了した文書は変更せず、要件の変更は、新しい機能のフォルダに書く |
| Living spec | spec.md を先に更新し、それに合わせて plan.md と tasks.md を更新する |
| Constitution-only | constitution だけを残し、完了した機能の文書は、リポジトリで管理しない |

決めた運用モデルは、constitution かチームの手引きに書いておく[^2]。

## 11.4 仕様の変更

リリース後に仕様を変更するときは、決めた運用モデルに従って、変更を新しい機能のフォルダか既存の spec.md に書き、その後は機能の追加と同じ順にコマンドを実行する[^3]。例では、応答がないと判断するまでの待ち時間を、固定値から、アプリケーションが指定できる値に変更した。

<picture>
  <source media="(max-width: 600px)" srcset="img/spec-change-narrow.png 2x">
  <img src="img/spec-change.png" alt="リリース後に仕様を変更する2つの進め方と、例で実行した結果。新しい機能のフォルダに書く進め方（Flow-forward spec）では、specify、plan、tasks、implement、converge を順に実行する。specs/001-em300-modbus-client/ は変更されず、specs/002-configurable-response-timeout/ が新しく作成される（8ファイル、タスク16件）。変更後の仕様は、001 と 002 の spec.md に分かれる。既存の文書を直す進め方（Living spec）では、spec.md を直してから、plan、tasks、implement、converge を順に実行する。specs/001-em300-modbus-client/ の spec.md の要件が変更されて FR-019 が追加され、plan.md など5ファイルが更新され、tasks.md に T029〜T035 が追記される。変更後の仕様は、001 の spec.md にまとまる">
</picture>

新しい機能のフォルダに書くときは、specify のプロンプトに、変更の内容と既存の spec.md のパスを書く。

```text
/speckit-specify EM-300 が応答しないと判断するまでの待ち時間を、アプリケーションが指定できるように変更したい。リリース済みの Modbus TCP クライアントの仕様は specs/001-em300-modbus-client/spec.md にあり、待ち時間は 500 ms の固定値である。通信の遅い回線では 500 ms では足りないことがわかったので、アプリケーションが、待ち時間を 100〜5000 ms の範囲で指定できるようにする。指定しないときは、これまでと同じ 500 ms とする。待ち時間のほかの振る舞いは変えない。
```

既存の文書を直すときは、コマンドが読み書きするフォルダを `.specify/feature.json` に書いてから、spec.md を直し、`/speckit-plan` 以降を実行する[^4]。

```json
{ "feature_directory": "specs/001-em300-modbus-client" }
```

<div class="key-message" markdown>

文書は、コードと同じブランチにコミットし、**プルリクエスト**で合わせてレビューする。完了後の扱いは**チームで決め**、仕様の変更は、その決まりに従って、新しい機能のフォルダか既存の spec.md に書いてから実装する。

</div>

[^1]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
[^2]: [How to persist specifications after delivery（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/persisting-specs.html)
[^3]: [How to evolve specifications in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/evolving-specs.html)
[^4]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
