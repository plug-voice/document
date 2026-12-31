# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートがそれぞれどの文書になるかと、作成された文書のどこを確認すればよいかがわかる。

Spec Kit は、GitHub Copilot などの AI エージェントに実装を任せる前に、何をどう作るかを文書にまとめるツールである。この章の例は、電力計 EM-300 の計測値を収集するファームウェア `meter-gateway` に、EM-300 と通信する Modbus TCP クライアントを追加したときの文書である（3.1）。

## 13.1 役割

テンプレートは、AI エージェントが作成する文書のひな形で、見出しと、見出しごとに書く内容を決めている[^1]。Spec Kit のコマンド（`/speckit-plan` など）を実行すると、AI エージェントが、`[ ]` で囲まれた部分を、プロジェクトに合わせた内容に置き換える。

<div class="fig fig-map" markdown data-title="plan.md（どう実現するかを書く文書）のテンプレートと、例の plan.md">

| テンプレート | 作成された文書 |
| --- | --- |
| **Language/Version**: [e.g., Python 3.11, Swift 5.9, Rust 1.75 or NEEDS CLARIFICATION]<br>言語とバージョン：[例：Python 3.11、Swift 5.9、Rust 1.75、または「確認が必要」] | **Language/Version**: C11（`-std=c11 -Wall -Wextra -Werror`、既存 Makefile のとおり） |
| **Storage**: [if applicable, e.g., PostgreSQL, CoreData, files or N/A]<br>データの保存先：[必要な場合に書く。例：PostgreSQL、CoreData、ファイル、または「該当なし」] | **Storage**: N/A（該当なし） |

</div>

テンプレートの記入例には、Python や PostgreSQL など、例のプロジェクトでは使わないものが並んでいる。記入例は置き換えられるので、C のプロジェクトでも、テンプレートを直さずに使える。

人がテンプレートに記入することはない。英語のテンプレートを読む必要もなく、作成された文書を確認すればよい。どの機能の文書も同じ見出しで作成されるので、確認する場所を一度覚えれば、次の機能でも同じように確認できる。

## 13.2 テンプレートと文書の対応

テンプレートは5つあり、テンプレートごとに、それを使うコマンドと、作成される文書の種類が1つずつ決まっている[^2]。

<div class="fig fig-map" markdown>

| コマンド | テンプレート | 作成される文書 |
| --- | --- | --- |
| `/speckit-constitution` | `constitution-template.md` | **constitution.md**<br>プロジェクトの原則 |
| `/speckit-specify` | `spec-template.md` | **spec.md**<br>何を、なぜ作るか |
| `/speckit-plan` | `plan-template.md` | **plan.md**<br>どう実現するか |
| `/speckit-tasks` | `tasks-template.md` | **tasks.md**<br>どの順に作業するか |
| `/speckit-checklist` | `checklist-template.md` | **checklists/ の中のファイル**<br>要件の書き方を確認する項目 |

</div>

constitution.md はプロジェクトに1つで、ほかの4つは機能ごとに作成される。`/speckit-checklist` は、必要なときだけ実行する任意のコマンドである（8章）。

## 13.3 constitution

constitution のテンプレートは、すべての機能で守る原則を書くためのひな形である。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles<br>中心となる原則 | プロジェクトの原則 | 原則 II「動的メモリを使わない」 |
| テンプレートでは<br>名前が決まっていない見出し | 原則のほかに書き残したい決まり | 「現時点で原則に含めない決まり」という見出し |
| Governance<br>原則の管理 | 原則を改訂するときの手順 | 改訂したら、バージョンと最終改訂日を更新する |

</div>

テンプレートには原則の欄が5つあるが、数は増やしても減らしてもよい。

**確認すること**：プロジェクトで実際には守っていない決まりが、原則になっていないかを見る。機能ごとに実行するコマンド（`/speckit-plan` など）は、この原則に照らして計画やコードを確認するので、守っていない決まりが原則に入っていると、役に立たない指摘が増える。例では、README.md の「開発の決まり」のうち「公開関数には単体テストを書く」を原則にしなかった。テストのない公開関数が、すでにあったからである。

## 13.4 spec

spec のテンプレートは、何を、なぜ作るかを書くためのひな形で、実現方法を書く見出しはない。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>使い方とテスト | 利用者から見た使い方（ユーザーストーリー）と、それを実装できたと判断する条件 | US1（ユーザーストーリー1）計測値の読み出し |
| Requirements<br>要件 | 機能要件 | FR-004（機能要件の4番）有効電力を 1 W の分解能で、負の値を含めて読み出せる |
| Success Criteria<br>成功基準 | 機能の追加が成功したかどうかを測る基準 | SC-002（成功基準の2番）書き込んだ計測周期を読み戻すと一致する |
| Assumptions<br>前提 | 人が `/speckit-specify` に書いた依頼にない点を補うために、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

</div>

**確認すること**：最後の Assumptions から読む。ここには、人がまだ決めていないことが書かれているからである。例では、EM-300 から応答がないと判断するまでの待ち時間が、EM-300 の通信仕様書にある 200 ms をもとに、「仕様の 200 ms に余裕を加えた固定値」とだけ書かれ、値が決まっていなかった。そこで人が 500 ms と決め、spec.md に反映した。

AI エージェントが前提を置けなかった点には、`[NEEDS CLARIFICATION]`（確認が必要）の印が付く。この印があれば、AI エージェントの質問に人が答えて決める。

## 13.5 plan

plan のテンプレートは、spec.md の内容をどう実現するかを書くためのひな形である。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary<br>要約 | 実現方法の要約 | 既存の TCP の抽象層 `tcp_port.h` の上に実装する |
| Technical Context<br>技術的な前提 | 言語、依存するライブラリ、テストの方法、制約 | C11、動的メモリ禁止 |
| Constitution Check<br>原則との照合 | constitution の原則に合っているか | 5つの原則すべてで合格 |
| Project Structure<br>ファイル構成 | 作成、変更するファイル | `src/modbus_client.c` を新しく作成する |
| Complexity Tracking<br>複雑さの記録 | 計画が原則に違反するときの、違反が必要な理由 | 違反なし |

</div>

**確認すること**：Technical Context と Project Structure が、既存のコードに合っているかを見る。タスクとコードはこの2つをもとに作成されるので、この2つが既存のコードに合っていないと、既存の構成に合わないコードができる。例では、ソケット API を直接使わず `tcp_port.h` を通すことと、新しいファイルを既存の `src/` と `tests/` に置くことを、ここで確認できる。

## 13.6 tasks

tasks のテンプレートは、作業を、ユーザーストーリーごとのフェーズに分けて並べるためのひな形である。

<div class="fig fig-flow" markdown data-title="フェーズの順序と、例のタスクの番号">

1. **Setup**：下準備<br>T001〜T005
2. **Foundational**：全体の前提になる実装<br>T006〜T008
3. **User Story**：US1、US2、US3（ユーザーストーリー）の順に1フェーズずつ<br>T009〜T023
4. **Polish**：仕上げ<br>T024〜T027

</div>

ユーザーストーリーごとに分けるのは、ユーザーストーリーを1つ実装し終えるたびに作業を止めて、動作を確かめられるようにするためである。例の US1 のフェーズは、次のように書かれている。

<div class="fig fig-anno" markdown>

```markdown title="tasks.md（タスクは抜粋し、文を途中で省略した）"
## Phase 3: User Story 1 - 計測値の読み出し (Priority: P1) 🎯 MVP

**Goal**: 電圧・電流・有効電力・積算電力量を、固定小数点の整数として読み出す

**Independent Test**: スタブに仕様書の例（電圧 100.1 V、電流 1.23 A）などの応答を仕込み、`modbus_client_read_measurements` の出力が期待値と完全に一致する

- [X] T009 [P] [US1] `tests/test_modbus_frame.c` を作る…
- [X] T012 [US1] `src/modbus_client.c` に `modbus_client_read_measurements` を実装する…
```

`Priority: P1`
:   優先度。P1 が最も高い

`MVP`
:   それだけで価値を持つ、最小の機能

`Goal`
:   このフェーズの目標

`Independent Test`
:   このユーザーストーリーだけで、動作を確かめる方法

`[US1]`
:   対応するユーザーストーリー

`[P]`
:   ほかのタスクと並行して進められる

`[X]`
:   実装が終わった（作成した直後は `[ ]`）

</div>

**確認すること**：各フェーズの Independent Test を読み、そのフェーズが終わった時点で実際に確かめられる内容かを見る。例の US1 は、EM-300 の代わりになるスタブを使うので、実機がなくても PC 上で確かめられる。

## 13.7 checklist

checklist のテンプレートは、要件がもれなく、あいまいさなく書かれているかを確認する項目を並べるためのひな形である。実装の動作を確かめるテストの項目ではない。

<div class="fig fig-compare" markdown data-title="応答の待ち時間について、確かめることの違い">

| テスト | checklist |
| --- | --- |
| コードを確かめる | spec.md などの文書を確かめる |
| 500 ms 以内に応答がないとき、「応答なし」が返るか | 500 ms を、いつから数えるかが書かれているか |

</div>

例では、表の checklist の項目（番号は CHK011）を確認すると、500 ms を数え始める時点が spec.md に書かれていないことがわかった。そこで、spec.md に「要求の送信完了から」と書き足した。実装の前に決めておかないと、数え始める時点を AI エージェントがコードの中で決めることになる。

**確認すること**：項目を1つずつ読み、要件が十分に書かれていると判断したら、人が `[x]` を付ける。例では、35項目のうち31項目に `[x]` が付き、4項目が残った。`[x]` のない項目が残っていると、`/speckit-implement`（tasks.md のタスクを実装するコマンド）が、実装に進んでよいかを尋ねる。

## 13.8 テンプレートの変更

最初は標準のテンプレートをそのまま使う。どの機能の文書にも書いてほしいのに、標準のテンプレートにはない内容があるとわかったときに、テンプレートを変更する。

変更するときは、標準のテンプレートのファイルを直さずに、それと同じ名前のファイルを `.specify/templates/overrides/` に置く。このフォルダのファイルは、標準のテンプレートより優先して使われる[^3]。元のファイルが残るので、置いたファイルを消せば標準に戻せる。

たとえば、RAM と ROM の使用量を毎回 plan.md に書かせたいときは、plan のテンプレートをコピーする。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/plan-template.md .specify/templates/overrides/
```

コピーしたファイルに、見出しと、書いてほしい内容を足す。

```markdown
## メモリ使用量

[この機能で増える RAM と ROM の見積もりと、その根拠]
```

次の機能から、`/speckit-plan` は、この見出しのある plan.md を作成する。

複数のプロジェクトで同じ変更を使うときは、変更したテンプレートをプリセット（テンプレートなどの変更をまとめ、ほかのプロジェクトにもインストールできるようにしたもの）にする。

## 13.9 最初にすること

例の文書を1つ読んでから、自分のプロジェクトで、最初の2つの文書（constitution.md と spec.md）を作成する。

<div class="fig fig-flow vertical" markdown>

1. **例を読む**：[例の spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、13.4 の表の4つの見出しを探す
2. **導入する**：自分のプロジェクトで Spec Kit の初期化を実行し、コマンドとテンプレートを追加する（3章）
3. **原則を作成する**：`/speckit-constitution` を実行し、プロジェクトで守っていない決まりが、原則になっていないかを見る（4章）
4. **機能を1つ選ぶ**：ほかの変更と切り離してレビューできる機能にする
5. **仕様を作成する**：`/speckit-specify` を実行し、Assumptions を読んで、自分の意図と違う前提を直す（5章）

</div>

<div class="key-message" markdown>

テンプレートは AI エージェントが埋めるので、人は**作成された文書**を確認する。まず `/speckit-constitution` と `/speckit-specify` を実行し、constitution.md では**守っていない決まり**が原則になっていないか、spec.md では **Assumptions** の前提が正しいかを確認する。

</div>

[^1]: [テンプレートの原文（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。Spec Kit を初期化すると、テンプレートがプロジェクトの `.specify/templates/` に追加される
[^2]: [コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^3]: [How to adapt Spec Kit to your way of working（Spec Kit を自分たちの進め方に合わせる方法。Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
