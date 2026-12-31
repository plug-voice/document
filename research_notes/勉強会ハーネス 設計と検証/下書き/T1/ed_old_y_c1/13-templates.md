# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートが、それぞれどの文書になり、作成された文書のどこを確認すればよいかがわかる。

Spec Kit は、AI エージェントに実装を任せる前に、何をどう作るかを文書にまとめるツールである。この章の例は、電力計 EM-300 の計測値を収集するファームウェア `meter-gateway` に、EM-300 と通信する Modbus TCP クライアントを追加したときの文書である（3.1）。

## 13.1 役割

テンプレートは、AI エージェントが作成する文書のひな形で、見出しと、見出しごとに書く内容を決めている[^1]。コマンドを実行すると、AI エージェントが、`[` と `]` で囲まれた部分を、プロジェクトに合わせた内容に置き換える。次の例は、言語とバージョン（Language/Version）と、データの保存先（Storage）の項目である。`if applicable` は「該当する場合」、`e.g.` の後は記入例で、`NEEDS CLARIFICATION` は「確認が必要」、`N/A` は「該当なし」を表す。

<div class="fig fig-map" markdown data-title="plan.md のテンプレートと、例の plan.md">

| テンプレート | 作成された文書 |
| --- | --- |
| **Language/Version**: [e.g., Python 3.11, Swift 5.9, Rust 1.75 or NEEDS CLARIFICATION] | **Language/Version**: C11（`-std=c11 -Wall -Wextra -Werror`、既存 Makefile のとおり） |
| **Storage**: [if applicable, e.g., PostgreSQL, CoreData, files or N/A] | **Storage**: N/A |

</div>

テンプレートの記入例には、Python や PostgreSQL など、例のプロジェクトでは使わないものが並んでいる。記入例は AI エージェントが置き換えるので、C のプロジェクトでも、テンプレートを直さずに使える。

人は、テンプレートに記入しない。英語のテンプレートを読む必要もない。人がするのは、作成された文書の確認である。どの機能の文書も同じ見出しで作成されるので、確認する場所を一度覚えれば、次の機能でも同じように確認できる。

## 13.2 テンプレートと文書の対応

テンプレートは5つあり、テンプレートごとに、使うコマンドが決まっている。コマンドは、テンプレートを読み込んで、1種類の文書を作成する[^2]。

<div class="fig fig-map" markdown>

| コマンド | テンプレート | 作成される文書 |
| --- | --- | --- |
| `/speckit-constitution` | `constitution-template.md` | **constitution.md**<br>プロジェクトの原則 |
| `/speckit-specify` | `spec-template.md` | **spec.md**<br>何を、なぜ作るか |
| `/speckit-plan` | `plan-template.md` | **plan.md**<br>どう実現するか |
| `/speckit-tasks` | `tasks-template.md` | **tasks.md**<br>どの順に作業するか |
| `/speckit-checklist` | `checklist-template.md` | **checklists/ の中のファイル**<br>要件の書き方の確認 |

</div>

constitution.md はプロジェクトに1つで、ほかの4つは機能ごとに作成される。このうちチェックリストは、必要なときだけ、任意のコマンド `/speckit-checklist` を実行して作成する（8章）。

## 13.3 constitution

constitution のテンプレートは、すべての機能で守る原則を書くためのひな形である。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles | プロジェクトの原則 | II. 動的メモリを使わない |
| 名前の決まっていない節 | 原則のほかに残したい決まり | 現時点で原則に含めない決まり |
| Governance | 原則を改訂するときの手順 | 改訂したら、バージョンと最終改訂日を更新する |

</div>

テンプレートには原則の欄が5つあるが、数は増やしても減らしてもよい。

**確認すること**：プロジェクトで実際には守っていない決まりが、原則に入っていないかを見る。機能ごとのコマンドは、この原則に照らして計画やコードを確認するので、守っていない決まりがあると、役に立たない指摘が増える。例では、README.md の決まりのうち「公開関数には単体テストを書く」を原則にしなかった。テストのない公開関数が、すでにあったからである。

## 13.4 spec

spec のテンプレートは、何を、なぜ作るかを書くためのひな形で、実現方法を書く見出しはない。次の表の例にある US1、FR-004、SC-002 は、それぞれ、ユーザーストーリー、機能要件、成功基準に付けられた番号である。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing | 利用者から見た使い方（ユーザーストーリー）と、できたと判断する条件 | US1 計測値の読み出し |
| Requirements | 機能要件 | FR-004 有効電力を 1 W の分解能で、負の値を含めて読み出せる |
| Success Criteria | 成功したかどうかを測る基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | 依頼に書かれていないので、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

</div>

**確認すること**：spec.md の最後にある Assumptions を、最初に読む。ここには、人がまだ決めていないことが書かれているからである。例では、EM-300 から応答がないと判断するまでの待ち時間が、「仕様の 200 ms に余裕を加えた固定値」とだけ書かれていた。200 ms は、EM-300 が応答を返すまでの時間の上限として、通信仕様書に書かれている値である。余裕を加えた後の値は決まっていなかったので、人が 500 ms と決め、spec.md に反映した。

AI エージェントが前提を置けなかった点には、`[NEEDS CLARIFICATION]`（確認が必要）の印が付く。この印があれば、AI エージェントが質問するので、人が答えて決める。

## 13.5 plan

plan のテンプレートは、spec.md の内容をどう実現するかを書くためのひな形である。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary | 実現方法の要約 | 既存の抽象層 `tcp_port.h` の上に実装する |
| Technical Context | 言語、依存するライブラリ、テストの方法、制約 | C11、動的メモリ禁止 |
| Constitution Check | constitution の原則に合っているか | 5つの原則とも合格 |
| Project Structure | 作成、変更するファイル | `src/modbus_client.c` を新しく作成する |
| Complexity Tracking | 原則に違反するときの、その理由 | 違反なし |

</div>

**確認すること**：Technical Context と Project Structure が、既存のコードに合っているかを見る。タスクとコードはこの2つをもとに作成されるので、この2つが既存のコードに合っていないと、既存の構成に合わないコードができる。例では、ソケット API を直接使わず、TCP の抽象層 `tcp_port.h` を通して通信することと、新しいファイルを既存の `src/` と `tests/` に置くことを、ここで確認できる。

## 13.6 tasks

tasks のテンプレートは、作業を、ユーザーストーリーごとのフェーズに分けて並べるためのひな形である。

<div class="fig fig-flow" markdown data-title="フェーズの順序と、例のタスクの番号">

1. **Setup**：下準備<br>T001〜T005
2. **Foundational**：全体の前提になる実装<br>T006〜T008
3. **User Story**：US1、US2、US3 の順に1フェーズずつ<br>T009〜T023
4. **Polish**：仕上げ<br>T024〜T027

</div>

ユーザーストーリーごとに分けるのは、1つ終わるたびに実装を止めて、動作を確かめられるようにするためである。例の US1 のフェーズは、次のように書かれている。Priority は優先度で、P1 が最も高い。MVP はそれだけで価値を持つ最小の機能、Goal はこのフェーズで実現することを表す。

<div class="fig fig-anno" markdown>

```markdown title="tasks.md（タスクは抜粋し、文を途中で省略した）"
## Phase 3: User Story 1 - 計測値の読み出し (Priority: P1) 🎯 MVP

**Goal**: 電圧・電流・有効電力・積算電力量を、固定小数点の整数として読み出す

**Independent Test**: スタブに仕様書の例（電圧 100.1 V、電流 1.23 A）などの応答を仕込み、`modbus_client_read_measurements` の出力が期待値と完全に一致する

- [X] T009 [P] [US1] `tests/test_modbus_frame.c` を作る…
- [X] T012 [US1] `src/modbus_client.c` に `modbus_client_read_measurements` を実装する…
```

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

checklist のテンプレートは、要件にもれやあいまいな点がないかを確認する項目を並べるためのひな形である。実装の動作を確かめるテストの項目ではない。

<div class="fig fig-compare" markdown data-title="応答の待ち時間について、確かめることの違い">

| テスト | checklist |
| --- | --- |
| コードを確かめる | spec.md などの文書を確かめる |
| 500 ms 以内に応答がないとき、「応答なし」が返るか | 500 ms を、いつから数えるかが書かれているか |

</div>

例では、上の表の checklist の項目（番号は CHK011）を確かめて、500 ms を数え始める時点が spec.md に書かれていないことがわかった。そこで、spec.md に「要求の送信完了から」と書き足した。実装の前に決めておかないと、数え始める時点を AI エージェントがコードの中で決めることになる。

**確認すること**：項目を1つずつ読み、要件が十分に書かれていると判断したら、人が `[x]` を付ける。例では、35項目のうち31項目に `[x]` が付き、4項目が残った。`[x]` のない項目が残っていると、タスクを実装するコマンド `/speckit-implement` が、実装に進んでよいかを尋ねる。

## 13.8 テンプレートの変更

最初は標準のテンプレートをそのまま使い、どの機能の文書にも書いてほしい内容が、標準のテンプレートにないとわかったときに変更する。

変更するときは、元のファイルを直さずに、`.specify/templates/overrides/` に同じ名前のファイルを置く。このフォルダのファイルは、標準のテンプレートより優先して使われる[^3]。元のファイルが残るので、置いたファイルを消せば標準に戻せる。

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

複数のプロジェクトで同じ変更を使うときは、変更したテンプレートをプリセットにまとめる。プリセットは、ほかのプロジェクトにもインストールできる。

## 13.9 最初にすること

例の文書を1つ読んでから、自分のプロジェクトで、最初の2つの文書（constitution.md と spec.md）を作成する。

<div class="fig fig-flow vertical" markdown>

1. **例を読む**：[例の spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、13.4 の表の4つの見出しを探す
2. **導入する**：自分のプロジェクトで Spec Kit を初期化する（3章）
3. **原則を作成する**：`/speckit-constitution` を実行し、守っていない決まりが、原則になっていないかを見る（4章）
4. **機能を1つ選ぶ**：ほかの変更と切り離してレビューできる機能にする
5. **仕様を作成する**：`/speckit-specify` を実行し、Assumptions を読んで、違う前提を直す（5章）

</div>

<div class="key-message" markdown>

テンプレートは AI エージェントが埋めるので、人は**作成された文書**を確認する。まず `/speckit-constitution` と `/speckit-specify` を実行し、constitution.md には**守っていない決まり**が入っていないか、spec.md では **Assumptions**（AI エージェントが置いた前提）が正しいかを確認する。

</div>

[^1]: [テンプレートの原文（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。Spec Kit を初期化すると、テンプレートがプロジェクトの `.specify/templates/` に追加される
[^2]: [コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^3]: [How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
