# 13. テンプレート

この章を読むと、Spec Kit のコマンドがどんな文書を作成するのか、それぞれの文書に何が書かれ、人はどこを確認すればよいのかがわかる。1章から12章を読んでいなくても、この章だけで理解できる。

## 13.1 コマンドと文書

Spec Kit は、AI エージェント（GitHub Copilot など）に実装を任せる前に、何をどう作るかを文書にまとめるツールである。チャットの入力欄に `/speckit-specify` のようなコマンドを入力すると、AI エージェントが文書を作成し、人がそれを確認する。

テンプレートは、この文書のひな形である。次の5つのコマンドに、テンプレートが1つずつ用意されている[^1]。以下、コマンド名は、先頭の `/speckit-` を省いて書く。

<div class="fit-narrow" markdown>

| コマンド | 作成される文書 | 文書の役割 |
| --- | --- | --- |
| constitution | `constitution.md` | どの機能でも守る、プロジェクトの原則を決める |
| specify | `spec.md` | 仕様。何を、なぜ作るかを決める |
| plan | `plan.md` | 計画。どう作るかを決める |
| tasks | `tasks.md` | 実装の作業を、実行する順に並べる |
| checklist | `checklists/` のファイル | 仕様に、書き漏れやあいまいな点がないかを確かめる |

</div>

constitution（憲法）は、プロジェクトで最初に1回実行する。機能を追加するたびに、specify、plan、tasks の順に実行し、そのあと implement（実装）というコマンドを実行すると、AI エージェントが `tasks.md` に沿ってコードを書く。checklist は、必要なときだけ使う。

この章の例は、電力計 EM-300 から電圧や電流などの計測値を読み出す通信ドライバを、既存の C 言語のプロジェクトに追加したときの文書である[^2]。

## 13.2 テンプレートへの記入

テンプレートに記入するのは、人ではなく AI エージェントである。`[ ]` で囲まれた欄は、見出しの中にあるものも含めて、作る機能やプロジェクトに合わせた内容に置き換わる。それ以外の見出しは、英語のまま残る。

<div class="fig fig-compare" markdown data-title="spec.md の「Assumptions（前提）」の節の、記入の前と後">

| 記入の前（テンプレート） | 記入の後（例の spec.md） |
| --- | --- |
| `## Assumptions` | `## Assumptions` |
| `[Assumption about scope boundaries, e.g., "Mobile support is out of scope for v1"]`<br>（作る範囲についての前提。例：「最初の版では、モバイルに対応しない」） | 計測値の保存、表示、上位システムへの送信は範囲外とする。 |

</div>

どの機能の文書でも、主な見出しは同じなので、見出しの意味を一度知っておけば、次の機能からは、確認したい所をすぐに見つけられる。

テンプレートにもとから書かれている例には、Web やモバイルのアプリの話が多い。書き方の見本にすぎないので、組み込み機器の開発でも、同じテンプレートをそのまま使える。

ここからは、5つのテンプレートを、何のためのひな形か、見出しの一覧、記入例、人が確認する所の順に説明する。

## 13.3 constitution のテンプレート

constitution（憲法）のテンプレートは、どの機能でも守る原則を書くためのひな形である。plan などのコマンドは、実行するたびに `constitution.md` を読み込み、原則に従って文書やコードを作成する。

<div class="fit-narrow" markdown>

| 見出し | 日本語訳 | 書くこと |
| --- | --- | --- |
| `Core Principles` | 基本の原則 | どの機能でも守る決まり。1つの原則に、1つの小見出しを付ける |
| `[SECTION_2_NAME]`<br>`[SECTION_3_NAME]` | 2つ目、3つ目の節の名前 | 原則のほかに決めておくこと。見出しも自由に決める |
| `Governance` | 運用の決まり | 原則を変えるときの手順 |

</div>

<div class="fig fig-anno" markdown data-title="記入例：Core Principles の原則の1つ">

```markdown
### II. 動的メモリを使わない
`malloc`、`free` などの動的メモリ確保を使ってはならない（MUST NOT）。
`src/` と `tests/` に動的メモリの呼び出しはない。
```

`MUST NOT`
:   「してはならない」。必ず守ることには `MUST` と書く。守ったかどうかを判定できるように、言い切りの文で書く

`src/` と `tests/` に…
:   決まりではなく、今のコードの状態。すでに守れていることを示す

</div>

**人が確認する所**は、`Core Principles` に、すでに守っている決まりか、これから守るとチームで合意した決まりだけが書かれているかである[^3]。どちらでもない、実態に合わない決まりを原則にすると、plan などを実行したときに、AI エージェントが原則への違反を指摘し、役に立たない指摘が増える。例では、README に「公開関数には単体テストを書く」という決まりがあったが、テストのない公開関数が残っていたので、原則に入れなかった。守れるようになったら、原則に加える。

テンプレートには原則の欄が5つあるが、数を合わせる必要はない。

## 13.4 spec のテンプレート

spec（仕様）のテンプレートは、何を、なぜ作るかを、使う側から見て書くためのひな形である。使う技術やファイル構成は、ここには書かず、次の plan で決める。

<div class="fit-narrow" markdown>

| 見出し | 日本語訳 | 書くこと |
| --- | --- | --- |
| `User Scenarios & Testing` | 使い方と、その確認方法 | ユーザーストーリー（使う側から見た「何ができるか」を、1つずつ分けたもの） |
| 　`Edge Cases` | 境界値や異常の場合 | 応答がない、値が範囲外など、特別な場面での動作 |
| `Requirements` | 要件 | 次の2つの小見出しに分けて書く |
| 　`Functional Requirements` | 機能要件 | 機能が満たすこと。`FR-001` からの番号が付く |
| 　`Key Entities` | 主なデータ | 機能で扱うデータの意味。例では、計測値、計測周期、通信結果 |
| `Success Criteria` | 成功基準 | 完成したかどうかを判断するための、測れる基準。`SC-001` からの番号が付く |
| `Assumptions` | 前提 | 人の依頼（specify を実行するときに伝える、作りたい機能の説明）に書かれていなかったので、AI エージェントが補って決めたこと |

</div>

中心になるのは、最初の節のユーザーストーリーである。例では、「計測値の読み出し」「計測周期の読み書き」「失敗の原因の区別」の3つに分かれた。

<div class="fig fig-anno" markdown data-title="記入例：2つ目のユーザーストーリー（一部）">

```markdown
### User Story 2 - 計測周期の読み書き (Priority: P2)

アプリケーションは、EM-300 の計測周期（ミリ秒）を読み出し、変更できる。

**Independent Test**: 周期を書き込み、読み戻した値が書き込んだ値と一致することを確認する。

**Acceptance Scenarios**:

1. **Given** 計測周期が出荷時の 1000 ms である, **When** アプリケーションが計測周期を読み出す, **Then** 1000 ms を受け取る
```

`Priority`
:   優先度。P1 が最も高い

`Independent Test`
:   単独のテスト。このストーリーだけを実装したときに、動作を確かめる方法

`Acceptance Scenarios`
:   受け入れシナリオ。完成と認めるための具体例を、前提（Given）、操作（When）、結果（Then）の順に書く

</div>

**人が確認する所**は、`Assumptions` と、ユーザーストーリーである。ユーザーストーリーでは、作りたいものがそろっているかを見る。`Assumptions` は、特に注意して読む。ここには、人が頼んでいないのに決まったことが書かれているので、意図との違いが最も見つかりやすい。例では、依頼で再試行に触れなかったところ、「自動再試行は本機能に含めない」という前提が書かれた。ドライバに再試行させたいなら、ここで直すよう AI エージェントに依頼する。見落とすと、再試行しない前提のまま、計画もコードも作成される。

## 13.5 plan のテンプレート

plan（計画）のテンプレートは、`spec.md` に書いた機能を、どう作るかを書くためのひな形である。

<div class="fit-narrow" markdown>

| 見出し | 日本語訳 | 書くこと |
| --- | --- | --- |
| `Summary` | 要約 | 何を、どんな方法で実現するか |
| `Technical Context` | 技術的な前提 | 言語、使うライブラリ、テストの方法、動作環境、制約 |
| `Constitution Check` | 原則との照合 | `constitution.md` の原則を守った計画かどうかの判定 |
| `Project Structure` | ファイル構成 | 作成、変更する文書とコードのファイル |
| `Complexity Tracking` | 複雑さの記録 | 原則に違反する計画にするときだけ、その理由 |

</div>

<div class="fig fig-anno" markdown data-title="記入例：Technical Context（一部を省略）">

```markdown
**Language/Version**: C11（…）

**Primary Dependencies**: `src/tcp_port.h` のみ（…）

**Testing**: … `make test` で `tests/test_*.c` を実行。通信は `tests/tcp_port_stub.c` で差し替える

**Constraints**: 動的メモリ禁止。…
```

`Language/Version`
:   言語と、そのバージョン

`Primary Dependencies`
:   主な依存先。`tcp_port.h` は、このプロジェクトにもとからある、TCP 通信の関数のヘッダ

`Testing`
:   テストの方法。例では、通信の関数をテスト用のスタブに差し替え、EM-300 がなくても PC でテストできるようにする

`Constraints`
:   制約。設計と実装で守る条件

</div>

**人が確認する所**は、`Technical Context` である。ファイル構成もタスクも、ここに書かれた前提に合わせて作成されるので、前提が1つでも意図と違うと、後の文書もまとめて意図と違うものになる。たとえば、テストは実機で行うと決めているチームなら、例の `Testing` は意図と違う。気づかずに進むと、使わないスタブを作るタスクが並ぶ。

## 13.6 tasks のテンプレート

tasks（タスク）のテンプレートは、実装の作業を、実行する順に並べるためのひな形である。作業はフェーズ（Phase、段階）に分かれ、ユーザーストーリー1つが、1つのフェーズになる。

<div class="fit-narrow" markdown>

| 見出し | 日本語訳 | 書くこと |
| --- | --- | --- |
| `Format` | 書式 | タスクに付く番号と記号の意味 |
| `Path Conventions` | パスの決まり | コードとテストを置くフォルダ |
| `Phase 1: Setup` | 準備 | ビルドの設定など、最初の準備 |
| `Phase 2: Foundational` | 土台 | どのユーザーストーリーにも必要な、共通の部分 |
| `Phase 3: User Story 1` から | ユーザーストーリーごとの実装 | そのストーリーのテストと実装 |
| `Phase N: Polish & Cross-Cutting Concerns` | 仕上げと、全体に関わる作業 | 全体のテスト、文書の見直しなど |
| `Dependencies & Execution Order` | 依存関係と実行の順序 | どのタスクを先に終える必要があるか |
| `Parallel Example` | 並列実行の例 | 同時に進められるタスクの組 |
| `Implementation Strategy` | 実装の進め方 | どこまで実装したら、動作を確かめるか |
| `Notes` | 注意事項 | 実装のときに守ること |

</div>

<div class="fig fig-anno" markdown data-title="記入例：1つ目のユーザーストーリーのフェーズ（一部を省略）">

```markdown
## Phase 3: User Story 1 - 計測値の読み出し (Priority: P1) 🎯 MVP

- [X] T009 [P] [US1] `tests/test_modbus_frame.c` を作る（…）
- [X] T010 [P] [US1] `tests/test_modbus_client.c` を作る。…
- [X] T012 [US1] `src/modbus_client.c` に `modbus_client_read_measurements` を実装する。…
- [X] T013 [US1] `make test` で T009・T010 が通ることを確認し、…

**Checkpoint**: US1 だけで計測値の読み出しが動き、単独でテストできる（MVP）
```

`MVP`
:   それだけで役に立つ、最小の機能（Minimum Viable Product の略）

`[X]`
:   実装が終わった印。implement を実行した AI エージェントが付ける

`[P]`
:   ほかのタスクと並列に（Parallel）進められる

`[US1]`
:   ユーザーストーリー1（User Story 1）のタスク

`Checkpoint`
:   確認の区切り。このフェーズが終わったときに、できているはずのこと

</div>

**人が確認する所**は、`Checkpoint` である。実装の前に、`spec.md` のユーザーストーリーごとにフェーズがあり、その `Checkpoint` に、何が動けばよいのかが具体的に書かれているかを見る。

`Checkpoint` は、実装を区切る所としても使う。implement を実行するときに、どのフェーズを実装するかを AI エージェントに伝えて、`Checkpoint` で実装を止める[^4]。例なら、Phase 3 が終わった所で `make test` を実行し、計測値の読み出しが動くことを確かめてから、次のフェーズの「計測周期の読み書き」に進む。最後にまとめて確かめるより、問題が起きたときに調べる範囲が狭くて済む。

## 13.7 checklist のテンプレート

checklist（チェックリスト）のテンプレートは、`spec.md` に、書き漏れやあいまいな点がないかを、人が確かめるためのひな形である。コードのテスト項目ではない。例では、通信の異常時の要件（応答を 500 ms 待っても届かないときの動作など）を確かめるために作成した。

<div class="fit-narrow" markdown>

| 見出し | 日本語訳 | 書くこと |
| --- | --- | --- |
| `[Category 1]`<br>`[Category 2]` | 分類 | 確かめる項目を、分類ごとに並べる。例では「例外応答」（EM-300 が、要求を処理できないときに返す応答）、「応答なし」「切断」など |
| `Notes` | 注意事項 | チェックの付け方 |

</div>

<div class="fig fig-anno" markdown data-title="記入例：2つの分類から、1項目ずつ">

```markdown
## 応答なし

- [x] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。[Clarity, …]
  - 解決: 起点は要求の送信完了（FR-010）。終点は応答の全体の受信完了。

## 切断

- [ ] CHK023 接続済みの状態で接続操作を呼んだ場合、および未接続で切断操作を呼んだ場合の結果が定義されているか。[Gap, …]
```

`[Clarity]`
:   明確さ。あいまいでないかを問う項目

`[Gap]`
:   抜け。書かれていない要件がないかを問う項目

</div>

**人が確認する所**は、チェックの付いていない項目である。`spec.md` を読み、問われていることが書かれていれば `[x]` を付ける。書かれていなければ、先に `spec.md` を直すよう AI エージェントに依頼する。例の CHK011 では、応答を待つ時間の 500 ms をいつから数えるのかが決まっていないとわかり、「要求の送信完了から」と仕様に書き足した。CHK023 は、接続済みで接続操作を呼んだ場合と、未接続で切断操作を呼んだ場合の結果が、仕様にまだ書かれていないので、チェックが付いていない。

`tasks.md` にも同じ形のチェックがあるが、意味は違う。`tasks.md` では「実装が終わった」、チェックリストでは「仕様に、はっきり書かれている」という印である。

## 13.8 テンプレートの差し替え

見出しや項目を変えたいときは、もとのテンプレートは残し、`.specify/templates/overrides/` に同じ名前でコピーして、コピーのほうを直す。コマンドは、このフォルダにあるテンプレートを優先して使う[^5]。

<div class="fig fig-map" markdown data-title="spec.md の見出しに、日本語訳を付ける例">

| もとのテンプレート（変えない） | コピーして直すテンプレート |
| --- | --- |
| `.specify/templates/spec-template.md` | `.specify/templates/overrides/spec-template.md` |
| `## Assumptions` | `## Assumptions（前提）` |

</div>

英語の見出しは消さずに、日本語訳を書き足す。AI エージェントは、コマンドごとに用意された手順書に従って文書を作成する。手順書では「Assumptions の節に前提を書く」のように、節が英語の見出しで指定されているので、英語を残しておけば、どの節のことかがはっきりする。

<div class="key-message" markdown>

まず、例の [spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、13.4 の表と見比べて、**Assumptions** を読む。次に、自分のプロジェクトに Spec Kit を導入し（[3章](03-setup.md)）、**標準のテンプレートのまま**、constitution で原則を決め、小さめの機能を1つ選んで specify を実行する。作成された `spec.md` でも、**Assumptions** から確認する。

</div>

[^1]: テンプレートは、Spec Kit をプロジェクトに導入するときの初期化（`specify init` の実行）で、`.specify/templates/` に追加される。ファイル名は、`spec.md` のテンプレートなら `spec-template.md` である。[テンプレートの原文（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)
[^2]: 5つの文書の全文は、[例のプロジェクト](https://github.com/plug-voice/document/tree/main/spec-kit-study/sample/meter-gateway)の `.specify/memory/constitution.md` と `specs/001-em300-modbus-client/` にある。EM-300 は、資料のために作成した架空の電力計である
[^3]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)：既存のプロジェクトに Spec Kit を導入する方法
[^4]: [How to implement complex features in bounded runs（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/complex-features.html)：複雑な機能を、数回に分けて実装する方法
[^5]: コマンドは、付属のスクリプトを使ってテンプレートを読み込む。このスクリプトを例のプロジェクトの複製で実行し、5つのテンプレートとも、`overrides/` のファイルが使われることを確かめた。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)：自分たちの進め方に合わせて Spec Kit を調整する方法
