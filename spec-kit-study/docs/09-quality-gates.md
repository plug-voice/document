# 9. 品質ゲート

Spec Kit の標準のコマンドが確認するのは文書が中心なので、テストは種類を plan で決めてタスクにし、静的解析とコードレビューは constitution の原則とプルリクエストで補う。

## 9.1 標準の確認

品質ゲートは、文書やコードを次へ進める前に、テスト、静的解析、レビューなどで確認する仕組みである。Spec Kit の標準のコマンドが確認するのは、文書と、コードが文書どおりかどうかである[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/gate-support-narrow.png 2x">
  <img src="img/gate-support.png" alt="標準のコマンドが確認するもの。文書のあいまいな点、抜け、矛盾は、clarify、checklist、analyze が確認する。計画が原則に合っているかは、plan の Constitution Check が確認する。コードが文書どおりかは、converge が確認する。追加が必要なもの。テストは、求めたときだけ、タスクになる。ビルド確認、lint、静的解析と、コードレビューは、実行するコマンドがない">
</picture>

converge が照合するのは、文書と constitution に書かれたことだけである[^2]。

## 9.2 テストのタスク

テストのタスクは、spec.md かプロンプトでテストを求めたときだけ作成される[^3]。テストの種類は Spec Kit では決められておらず、単体テスト、結合テスト、E2E テストのうち、plan で決めた種類のテストがタスクになる[^4]。

<picture>
  <source media="(max-width: 600px)" srcset="img/test-kinds-narrow.png 2x">
  <img src="img/test-kinds.png" alt="plan で決めたテストと、tasks.md に作成されたテストのタスク（US1）。plan で単体テスト（tcp_port.h のスタブを使う）と決めた例では、単体テストのタスク T009、T010 が作成された。plan で単体テストと結合テスト（結合テストは、模擬サーバーと実際に通信する）と決めた実行では、単体テストのタスク T006、T007 と、結合テストのタスク T008 が作成された。plan で単体テストと E2E テスト（E2E テストは、実行ファイルを起動して確認する）と決めた実行では、単体テストのタスク T009、T010 と、E2E テストのタスク T011 が作成された">
</picture>

## 9.3 テストの順序

テストのタスクは、ユーザーストーリーごとに、実装のタスクより前に置かれる[^3]。

<picture>
  <source media="(max-width: 600px)" srcset="img/test-first-narrow.png 2x">
  <img src="img/test-first.png" alt="例の US1（計測値の読み出し、T009〜T013）のフェーズの中の順序。テストのタスク T009、T010 は、先に作成し、失敗を確認する。その後に、実装のタスク T011〜T013 で実装し、テストの成功を確認する">
</picture>

テストの失敗を確認してから実装するこの順序は、テスト駆動開発の Red と Green に当たる。Refactor の段階はない[^5]。

AI エージェントは、implement でテストのタスクを先に実行するよう指示されるが、順序が守られたことを確認するコマンドはない[^3]。

<div class="supplement" markdown>

例のドライバを3つの機能に分けて追加したとき（5.5）、テストを先に作成して失敗を確認したのは、3つの機能のうち1つだった。

</div>

## 9.4 constitution の原則

テスト駆動開発や静的解析を、どの機能でも行うと決めたときは、constitution の原則にする[^6]。例のプロジェクトに、テストを先に書く原則と、単体テストと静的解析を実行する原則を追加した。

```markdown
### VI. テストを先に書く
公開関数を追加、変更するときは、テストを先に書き、そのテストが失敗することを確認してから実装する（MUST）。

### VII. 変更を終える前に make test と make lint
変更を終える前に、`make test` と `make lint` を実行し、エラーと警告がないことを確認する（MUST）。
```

<picture>
  <source media="(max-width: 600px)" srcset="img/gate-constitution-narrow.png 2x">
  <img src="img/gate-constitution.png" alt="例のプロジェクトで、constitution に原則を追加してから、計測値の読み出しの機能を追加した結果。constitution.md には、原則 VI「テストを先に書く」と、VII「変更を終える前に make test と make lint」を追加した。plan.md では、Constitution Check に、VI と VII をタスクで守ると書かれた。tasks.md では、テストのタスクが実装のタスクの前に置かれ、最後に make test（T024）と make lint（T025）のタスクが入った。implement では、テストを先に作成し、92件の失敗を確認してから実装した。make test と make lint は成功した。converge では、原則 I〜VII への適合を確認した">
</picture>

## 9.5 CI とコードレビュー

converge で不足がなくなったら、プルリクエストを作成し[^2]、CI とコードレビューをプルリクエストで行う。

<picture>
  <source media="(max-width: 600px)" srcset="img/gate-pr-narrow.png 2x">
  <img src="img/gate-pr.png" alt="Spec Kit のコマンドの implement と converge の後に、プルリクエストを作成する。プルリクエストで、CI（ビルド、テスト、静的解析）と、人や AI によるコードレビューを行う">
</picture>

<div class="supplement" markdown>

Spec Kit の開発でも、テスト、lint、コードスキャンは GitHub Actions で実行しており、converge は、これらの確認を補うものとされている[^7]。

</div>

コードレビューを implement の直後に実行したいときは、拡張機能のフックを使うと、コマンドの前後に別のコマンドを実行できる（10章）[^8]。

<div class="key-message" markdown>

Spec Kit の標準のコマンドが確認するのは、**文書**と、コードが文書どおりかどうかである。テストの種類は plan で決め、テストを先に書くことと静的解析は **constitution** の原則にし、CI とコードレビューは**プルリクエスト**で行う。

</div>

[^1]: [Agentic SDD（Spec Kit Documentation）](https://github.github.io/spec-kit/reference/agentic-sdd.html)
[^2]: [converge のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md)
[^3]: [tasks のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)と[implement のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)（github/spec-kit）
[^4]: テストの方法は、plan.md の Testing の項目に書かれる。tasks.md のテンプレートのテストのタスクは例で、実際のタスクは、spec.md と plan.md から作成される。[plan.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)と[tasks.md のテンプレート](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)（github/spec-kit）
[^5]: tasks.md のテンプレートは、リファクタリングを、最後のフェーズのタスクの例に挙げている。[tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: constitution のテンプレートは、原則の例に、テスト駆動開発を必須とする Test-First を挙げている。[constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^7]: [How Spec Kit Develops Spec Kit: An Agentic SDLC（Spec Kit Documentation）](https://github.github.io/spec-kit/guides/agentic-sdlc.html)
[^8]: [Extensions Overview（Spec Kit Documentation）](https://github.github.io/spec-kit/extensions/overview.html)
