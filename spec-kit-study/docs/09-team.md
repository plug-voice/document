# 9. チームでの運用

Spec Kit で作成した文書は、コードと合わせてレビューし、機能の完了後の扱いをチームで決める。

## 9.1 リポジトリでの管理

文書は、プロジェクトのフォルダに作成されるので、コードと同じブランチにコミットして共有する。例では、コマンドを実行するたびにコミットし、文書とコードがどの順に変更されたかを、履歴でたどれるようにした。

<picture>
  <source media="(max-width: 600px)" srcset="img/commits-narrow.png 2x">
  <img src="img/commits.png" alt="例のコミットの履歴と、変更されたファイル。Spec Kit を導入（.github/skills/、.specify/）、constitution を作成（constitution.md）、spec を作成（spec.md、checklists/requirements.md）、clarify の回答を spec に反映（spec.md）、plan を作成（plan.md、research.md など5ファイル）、checklist を作成（checklists/communication-errors.md）、checklist の指摘を spec と plan に反映（spec.md、plan.md など7ファイル）、tasks を作成（tasks.md）、analyze の指摘を反映（tasks.md、plan.md など5ファイル）、Modbus TCP クライアントを実装（src/、tests/、Makefile、tasks.md）、converge が T028 を追記（tasks.md）、T028 を実装（src/、tests/、tasks.md）。コードの変更は「Modbus TCP クライアントを実装」と「T028 を実装」の2件で、ほかの10件は文書の変更である">
</picture>

## 9.2 プルリクエストでのレビュー

プルリクエストには、文書とコードの両方を含め、レビュアーは、文書で意図と設計を、コードで実装を確認する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/pr-review-narrow.png 2x">
  <img src="img/pr-review.png" alt="レビュアーは、プルリクエストに含まれる文書（spec.md、plan.md、tasks.md など）で意図と設計を確認し、コード（src/、tests/、Makefile）で実装を確認する">
</picture>

## 9.3 完了後の扱い

機能の完了後に文書をどう扱うかは、Spec Kit では決められておらず、チームで決める[^2]。公式ドキュメントは、4つのモデルを挙げ、どれも既定ではないとしている。

| モデル | 完了後の文書 |
| --- | --- |
| Flow-back spec | 実装で判明したことを、spec.md、plan.md、tasks.md のどれにも反映する |
| Flow-forward spec | 完了した文書は変更せず、要件の変更は、新しい機能のフォルダに書く |
| Living spec | spec.md を先に更新し、plan.md と tasks.md は作成し直す |
| Constitution-only | constitution だけを残し、完了した機能の文書は、リポジトリで管理しない |

決めたモデルは、constitution か、チームの手引きに書いておく[^2]。

<div class="key-message" markdown>

文書は、コードと合わせて**プルリクエスト**でレビューする。完了後の文書の扱いは、Spec Kit では決められていないので、**チームで決める**。

</div>

[^1]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
[^2]: [How to persist specifications after delivery（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/persisting-specs.html)
