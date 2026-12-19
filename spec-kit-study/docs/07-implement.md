# 7. tasks、implement、converge

tasks で計画をタスクに分解し、implement で実装して、converge で実装と文書の差を確認し、結果が意図と違うときは、文書に戻って直す。

## 7.1 tasks

`/speckit-tasks` は、plan.md などの設計の文書から、実装の順に並べたタスクの一覧 tasks.md を作成する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/tasks-phases-narrow.png 2x">
  <img src="img/tasks-phases.png" alt="tasks.md のフェーズ。Setup（下準備、T001〜T005）、Foundational（全体の前提、T006〜T008）、US1 計測値の読み出し（T009〜T013）、US2 計測周期の読み書き（T014〜T018）、US3 失敗の原因の区別（T019〜T023）、Polish（仕上げ、T024〜T027）の順に並ぶ。US1、US2、US3 は、ユーザーストーリーごとに1フェーズである">
</picture>

タスクには、番号、対応するユーザーストーリー、変更するファイルが書かれる。

```markdown
- [ ] T001 `src/tcp_port.h` に `uint32_t tcp_port_now_ms(void)` の宣言を追加する（単調増加のミリ秒。契約: contracts/modbus_client_api.md「抽象層への追加」）
- [ ] T012 [US1] `src/modbus_client.c` に `modbus_client_read_measurements` を実装する。入力レジスタ 0x0000 から 6 個を 1 要求で読み、`transact()` と `mb_parse_read_response` で検査し、成功時だけ `mb_decode_measurements` で `out` に書く。失敗時は `out` を変更しない（FR-016）（T011 に依存）
```

テストのタスクは、spec.md かプロンプトでテストを求めたときだけ作成され、ユーザーストーリーごとに、実装のタスクより前に置かれる[^2]。

<picture>
  <source media="(max-width: 600px)" srcset="img/test-first-narrow.png 2x">
  <img src="img/test-first.png" alt="例の US1（計測値の読み出し、T009〜T013）のフェーズの中の順序。テストのタスク T009、T010 は、先に作成し、失敗を確認する。その後に、実装のタスク T011〜T013 で実装し、テストの成功を確認する">
</picture>

implement もこの順に実行するので、テストを実装より先に作成するテスト駆動開発で進められる[^2]。常にこの順で進めたいときは、テスト駆動開発を constitution の原則にする[^3]。

## 7.2 implement

`/speckit-implement` は、tasks.md のタスクを順に実装し、完了したタスクにチェックを付ける[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/implement-result-narrow.png 2x">
  <img src="img/implement-result.png" alt="tasks.md を、AI エージェントが /speckit-implement で読み込み、コードを作成・変更する。src/modbus_client.h と src/modbus_client.c は新規、src/tcp_port.h ほか1ファイルは変更、tests/ の4ファイルは新規、Makefile は変更で、make test は成功した。tasks.md では、T001 から T027 までの完了したタスクに [X] が付く">
</picture>

大きな機能では、1回の実行で進めるフェーズを指定し、フェーズごとに分けて実装する[^4]。

## 7.3 converge

`/speckit-converge` は、コードを spec.md、plan.md、tasks.md と照合し、実装されていない点を、新しいタスクとして tasks.md に追記する[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/converge-loop-narrow.png 2x">
  <img src="img/converge-loop.png" alt="1回目は、implement が27件のタスクを実装し、converge がコードと文書を照合して、不足を1件見つけ、tasks.md に T028 を追記した。2回目は、implement が T028 を実装し、converge が照合して、Converged と報告した。不足がなくなるまで、implement と converge を繰り返す">
</picture>

例で見つかった不足は、例外応答の後に入力の誤りで失敗すると、前回の例外コードが残ったままになるというもので、単体テストは成功していた。

## 7.4 意図と違う結果

実装の結果が意図と違うときに、どの文書から直すかを判断するコマンドはないので、人が文書とコードを読んで判断する。その文書を直し、それより後は、コマンドをやり直すか、文書を同じように直す[^5]。

<picture>
  <source media="(max-width: 600px)" srcset="img/rework-narrow.png 2x">
  <img src="img/rework.png" alt="意図との違いと、人が直す文書、やり直すコマンド。作るものが違うときは、spec.md を直し、plan、tasks、implement、converge をやり直す。実現方法が違うときは、plan.md を直し、tasks、implement、converge をやり直す。タスクの分け方が違うときは、tasks.md を直し、implement、converge をやり直す。コードが文書と違うときは、文書は直さず、converge と implement を実行する">
</picture>

<div class="key-message" markdown>

tasks.md のタスクを **implement** で実装し、**converge** で実装されていない点が見つからなくなるまで、この2つを繰り返す。結果が意図と違うときは、**文書**を直して、後のコマンドをやり直す。

</div>

[^1]: [Spec-Driven Development Quickstart（Spec Kit Documentation）](https://github.github.io/spec-kit/quickstart.html)
[^2]: [tasks のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/tasks.md)と[implement のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)（github/spec-kit）
[^3]: constitution のテンプレートは、原則の例に、テスト駆動開発を必須とする Test-First を挙げている。[constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^4]: [How to implement complex features in bounded runs（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/complex-features.html)
[^5]: [How to evolve specifications in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/evolving-specs.html)
