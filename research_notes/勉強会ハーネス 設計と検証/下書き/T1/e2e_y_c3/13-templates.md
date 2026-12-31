# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートがそれぞれ何の文書のひな形で、作成された文書のどこを確認すればよいかがわかる。テンプレートは、何も変えずに使い始められる。

Spec Kit は、GitHub Copilot などの AI エージェントに、仕様、計画、タスクの文書を実装の前に作成させるツールである（1章）。この章の例は、電力計 EM-300 と通信する Modbus TCP クライアントを、既存の C のプロジェクトに追加したときの文書である（3.1）。

## 13.1 テンプレートの役割

テンプレートは、AI エージェントが作成する文書のひな形で、見出しと、`[ ]` で囲んだ記入欄が書かれている。`/speckit-specify` などのコマンドを実行すると、AI エージェントが記入欄を埋めて、文書を完成させる[^1]。人がテンプレートに記入することはない。

次の例は、仕様のテンプレートの1行と、それを埋めて作成された spec.md の1行である。

<div class="fig fig-map" markdown>

| テンプレート | 作成された spec.md |
| --- | --- |
| **Given** [initial state], **When** [action], **Then** [expected outcome] | **Given** 計測周期が出荷時の 1000 ms である, **When** アプリケーションが計測周期を読み出す, **Then** 1000 ms を受け取る |

</div>

どの機能の文書も、テンプレートの見出しに沿って作成されるので、見出しの意味を一度覚えれば、次の機能でも、確認したいことがどこに書かれているかがわかる。見出しは英語なので、この章の表で、日本語の意味を示す。

## 13.2 5つのテンプレート

テンプレートは、初期化で `.specify/templates/` に追加される5つのファイルで、1つのテンプレートが1種類の文書に対応する。

| テンプレート | 使うコマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | constitution.md（プロジェクトの原則） |
| `spec-template.md` | `/speckit-specify` | spec.md（何を、なぜ作るか） |
| `plan-template.md` | `/speckit-plan` | plan.md（どう実現するか） |
| `tasks-template.md` | `/speckit-tasks` | tasks.md（どの順に作業するか） |
| `checklist-template.md` | `/speckit-checklist` | checklists/ のファイル（要件の書き方の確認項目） |

constitution.md はプロジェクトに1つ作成し、ほかの4つは機能ごとに作成する。checklist は任意のコマンドなので、最初の機能では使わなくてもよい（8章）。

13.3 から 13.7 で、この表の順に1つずつ説明する。

## 13.3 constitution

constitution のテンプレートは、プロジェクトの原則を、名前と内容の組で並べるひな形である[^2]。

```markdown title="テンプレート"
### [PRINCIPLE_2_NAME]
<!-- Example: II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
```

```markdown title="作成された constitution.md"
### II. 動的メモリを使わない
`malloc`、`free` などの動的メモリ確保を使ってはならない（MUST NOT）。
`src/` と `tests/` に動的メモリの呼び出しはない。
```

テンプレートの `Example:` は記入例で、守るべき決まりではない。上の例でも、記入例の「CLI Interface」ではなく、プロジェクトの README.md に書かれていた決まりが原則になった。原則の数も、テンプレートの5つに合わせなくてよい。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles | 原則 | II. 動的メモリを使わない |
| Governance | 原則を改訂するときの手順 | 改訂したら、バージョンと最終改訂日を更新する |

**確認すること**：Core Principles の原則が、すでに守っている決まりか、チームで採用を決めた決まりだけか。原則は、機能ごとのコマンドが実行のたびに読み込むので、守れていない決まりがあると、役に立たない指摘が増える（4.3）。

## 13.4 spec

spec のテンプレートは、機能を利用者の視点で書くひな形で、使う技術やファイル構成を書く見出しはない[^3]。それらは、次の plan で決める。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing | 利用者がすること（ユーザーストーリー）と、その受け入れシナリオ | US1 計測値の読み出し |
| Edge Cases | 境界値や異常時の振る舞い | 応答がないと確定したら、接続を閉じる |
| Requirements | 機能要件 | FR-007 計測周期（100〜10000 ms）を書き込める |
| Success Criteria | 達成したかどうかを測れる成功基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | プロンプトに書かれていない点に、AI エージェントが置いた前提 | 自動再試行は含めない |

**確認すること**：Assumptions の前提が、意図と合っているか。例の「自動再試行は含めない」は、プロンプトでは指定していない。再試行が必要なら、ここで直さないと、再試行のない計画とコードができる。

AI エージェントが前提を置かず、人に判断を残した点には、`[NEEDS CLARIFICATION]` の印が付く。この印があれば、答えを決めて伝える。

## 13.5 plan

plan のテンプレートは、技術的な前提とファイル構成を書き、計画が原則に合っているかどうかを確かめるひな形である[^4]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary | 実現方法の概要 | 既存の `tcp_port.h` の上に、クライアントを実装する |
| Technical Context | 言語、依存ライブラリ、テストの方法、制約など | C11、動的メモリ禁止 |
| Constitution Check | 原則ごとの判定と根拠 | II. 動的メモリを使わない：合格 |
| Project Structure | 作成、変更するファイル | `src/modbus_client.c` を新規に作成する |
| Complexity Tracking | 原則に違反する計画にした理由 | 違反なし |

テンプレートの記入例には、Web やモバイルの技術が多い。作成される plan.md では、プロンプトと既存のコードに合わせた内容に置き換わるので、組み込みのプロジェクトでも、このまま使える。

<div class="fig fig-map" markdown data-title="Technical Context の記入例と、作成された plan.md">

| テンプレートの記入例 | 作成された plan.md |
| --- | --- |
| **Language/Version**：Python 3.11, Swift 5.9, Rust 1.75 | C11 |
| **Primary Dependencies**：FastAPI, UIKit, LLVM | `src/tcp_port.h` のみ |
| **Testing**：pytest, XCTest, cargo test | `make test` で `tests/test_*.c` を実行 |

</div>

**確認すること**：Technical Context が、既存のプロジェクトと合っているか。tasks は plan.md をもとにタスクを作成するので、たとえばテストの方法が違っていると、使わない方法のテストがタスクになる。

## 13.6 tasks

tasks のテンプレートは、タスクを4種類のフェーズに分けて、実装の順に並べるひな形である[^5]。

<div class="fig fig-flow" markdown data-title="フェーズの順序と、例のタスク">

1. **Setup**：下準備。例は、テスト用スタブの作成
2. **Foundational**：全体の前提。例は、送受信の共通の処理
3. **User Story**：1つのユーザーストーリーに1フェーズ。例は、US1 計測値の読み出し
4. **Polish**：仕上げ。例は、全体のビルドとテスト

</div>

ユーザーストーリーごとにフェーズを分けるのは、1つ終わるたびに、動作を確認できるようにするためである。例では、US1 のフェーズが終わった時点で、計測値の読み出しだけを単独でテストできる。

タスクの1行は、決まった形で書かれる。

<div class="fig fig-anno" markdown>

```markdown
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る（後略）
```

`T009`
:   タスクの番号。実行する順に付く

`[P]`
:   ほかのタスクと並列に進められる印。変更するファイルが別で、終わっていないタスクに依存しないときに付く

`[US1]`
:   対応するユーザーストーリー。spec.md の User Story 1 を指す

`tests/test_modbus_frame.c`
:   作成、変更するファイル

</div>

**確認すること**：必要なテストのタスクがあるか。テンプレートでは、テストのタスクは任意で、テストを求めなければ作成されない。足りないときは、テストを書くことをプロンプトに加えて、`/speckit-tasks` をやり直す（9.2）。

## 13.7 checklist

checklist のテンプレートは、要件の書き方に、抜けやあいまいな点がないかを確認する項目を並べるひな形である[^6]。テンプレートの項目は見本で、実際の項目は、プロンプトで指定した観点と spec.md などから作成される。

例では、通信の異常時の要件を確認するよう指定して、次のような項目が作成された。

```markdown
- [x] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。[Clarity, Spec §Edge Cases, Clarifications]
- [ ] CHK023 接続済みの状態で接続操作を呼んだ場合、および未接続で切断操作を呼んだ場合の結果が定義されているか。[Gap, Spec §FR-001]
```

`[x]` は、要件が十分に書かれていると、人が判断した印である。tasks.md の `[X]` と違い、実装が終わったことを表すのではない。CHK011 は、起点を「要求の送信完了」と spec.md に書いたので、`[x]` になっている。

**確認すること**：`[ ]` の項目について、spec.md に書き足すか、書かずに進めるかを決める。決まっていない振る舞いを spec.md に残すと、計画や実装のときに AI エージェントが決めることになる。

## 13.8 テンプレートの差し替え

どの機能の文書にも足したい項目があるときは、テンプレートをコピーして編集し、元のテンプレートの代わりに使わせる[^7]。毎回プロンプトに書かなくても、その項目の見出しが入る。

たとえば、どの計画にもメモリの使用量の見積もりを書かせたいときは、plan のテンプレートを `.specify/templates/overrides/` に、同じ名前でコピーする。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/plan-template.md .specify/templates/overrides/
```

コピーしたファイルの Technical Context の節の後に、見出しと記入欄を足す。

```markdown
## ROM と RAM の見積もり

[この機能で増える ROM と RAM の量と、その根拠を書く]
```

`overrides/` のファイルは元のテンプレートより優先されるので、次に作成する plan.md から、この見出しが入る[^8]。`overrides/` のファイルを削除すれば、元のテンプレートに戻る。

元からある見出しは、消したり名前を変えたりせずに残す。コマンドの手順に「Constitution Check の節を埋める」のように見出しの名前が書かれていて、見出しがないと、手順と文書が合わなくなるためである。

## 13.9 最初にすること

最初の機能では、テンプレートを差し替えずに、作成された文書を確認することから始める。足りない項目は、実際の文書を見てからのほうが判断しやすい。

1. Spec Kit を導入していなければ、自分のプロジェクトを初期化する（3.2）。
2. `/speckit-constitution` で、すでに守っている決まりを原則にする（4.3）。
3. ほかの変更と切り離してレビューできる機能を1つ選び（12.2）、何を、なぜ作るかを書いて、`/speckit-specify` を実行する（5.1）。
4. 作成された spec.md を開き、Assumptions の前提が意図と合っているかを確認する。

導入する前に完成した文書を見たいときは、[例の文書](https://github.com/plug-voice/document/tree/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client)の spec.md を、13.4 の表と並べて読む。

<div class="key-message" markdown>

テンプレートは、AI エージェントが埋める**文書のひな形**で、人は、作成された文書を確認する。まず、テンプレートを変えずに `/speckit-specify` を実行し、spec.md の **Assumptions** を確認する。

</div>

[^1]: [テンプレートとコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^7]: 複数のプロジェクトで同じテンプレートを使うときは、プリセットにする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^8]: 例のプロジェクトの複製で、`/speckit-plan` が最初に実行するスクリプト `setup-plan.sh` を実行し、足した見出しが plan.md に入ることを確かめた。AI エージェントが記入欄を埋めるところは、確かめていない
