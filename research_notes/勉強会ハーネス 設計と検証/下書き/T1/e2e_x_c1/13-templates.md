# 13. テンプレート

この章を読むと、5つのテンプレートがそれぞれ何を書かせるものか、作成された文書のどこを確認すればよいか、テンプレートをいつ、どう差し替えるかがわかる。

## 13.1 役割

テンプレートは、作成する文書のひな形で、文書の見出しと、そこに書く項目を決めている。`.specify/templates/` に5つあり、それぞれ1つのコマンドが使う[^1]。

<div class="fig fig-map" markdown data-title="テンプレートと、作成される文書">

| テンプレート | 使うコマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | constitution.md（プロジェクトの原則） |
| `spec-template.md` | `/speckit-specify` | spec.md（何を、なぜ作るか） |
| `plan-template.md` | `/speckit-plan` | plan.md（どう実現するか） |
| `tasks-template.md` | `/speckit-tasks` | tasks.md（どの順に作業するか） |
| `checklist-template.md` | `/speckit-checklist` | checklists/ の文書（要件の抜けの確認） |

</div>

テンプレートの項目を埋めて文書にするのは AI エージェントで、人が開いて埋める必要はない。どの機能の文書も同じ見出しで作成されるので、人は、見出しの意味を一度知っておけば、確認したいところをすぐに探せる。

## 13.2 読み方

テンプレートは英語だが、見出し、角括弧、コメントの3つを見分ければ読める。次は、spec.md のテンプレートの、成功基準の部分である。

<div class="fig fig-anno" markdown>

```markdown title="spec-template.md（抜粋）"
## Success Criteria *(mandatory)*

<!--
  ACTION REQUIRED: Define measurable success criteria.
  These must be technology-agnostic and measurable.
-->

### Measurable Outcomes

- **SC-001**: [Measurable metric, e.g., "Users can complete account creation in under 2 minutes"]
```

`##`、`###`（見出し）
:   作成される文書の見出しになる。`(mandatory)` は、必ず書く節の印

`<!-- -->`（コメント）
:   AI エージェントへの指示。ここでは「測定できる成功基準を、特定の技術によらない形で書く」

`[ ]`（角括弧）
:   機能に合わせた内容に置き換わる。`e.g.` の後は、記入の見本

</div>

例の spec.md では、角括弧が次の内容に置き換わり、コメントは残っていない。

```markdown title="spec.md（抜粋）"
- **SC-001**: 4 項目の計測値が、仕様書の例（電圧 100.1 V、電流 1.23 A）を含む全てのテスト値で、期待値と完全に一致して読み出せる。
```

見本には、アカウントの作成など Web アプリケーションの話が多いが、置き換わるので、組み込みのプロジェクトでもそのまま使える。

## 13.3 constitution

constitution のテンプレートは、原則、補足の節、改訂の決まりを書かせる[^2]。

| テンプレートの項目 | 書かれること | 例 |
| --- | --- | --- |
| Core Principles | 原則の名前と内容 | II. 動的メモリを使わない |
| `[SECTION_2_NAME]` など | 原則のほかに書いておくこと | 現時点で原則に含めない決まり |
| Governance | constitution を改訂するときの決まり | 変更内容を文書に残し、バージョンを更新する |

原則の欄は5つあるが、数を合わせる必要はない。欄を埋めるために守っていない決まりを足すと、以降の計画と分析で役に立たない指摘が増える（4.3）。例でも、新しい決まりを足さないように、テンプレートにある節の1つを作成していない。

確認では、伝えた覚えのない原則が足されていないかを見る。テンプレートのコメントには、テスト駆動開発を必須にする Test-First などの見本があるが、採用を決めていなければ要らない。

## 13.4 spec

spec のテンプレートは、機能をユーザーストーリーに分け、それぞれを単独で確認できるように書かせる[^3]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing | ユーザーストーリーと、受け入れシナリオ | US1 計測値の読み出し |
| Edge Cases | 境界の値や異常時の振る舞い | ヘッダだけ届いて、残りが届かないときは、無応答とする |
| Requirements | 機能要件 | FR-007 計測周期（100〜10000 ms）を書き込める |
| Success Criteria | 成功基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | AI エージェントが置いた前提 | 対象の EM-300 は1台 |

ユーザーストーリーには、優先度（Priority）、その理由（Why this priority）、単独で確認する方法（Independent Test）の欄がある。

```markdown title="spec.md（抜粋）"
### User Story 1 - 計測値の読み出し (Priority: P1)

**Why this priority**: 計測値を得ることがこの機能の目的であり、これだけで価値を持つ最小の機能である。

**Independent Test**: EM-300 または仕様どおりに動く模擬サーバーを相手に読み出しを実行し、返ってきた値が期待値と一致することを確認する。
```

tasks は、このユーザーストーリーごとにタスクをまとめる。単独で確認できる分け方になっていれば、すべての実装が終わるのを待たずに、1つ実装するごとに動作を確認できる。

確認では、前提（5.3）に加えて、Independent Test を読み、そのストーリーだけを実装した状態で実行できるかを見る。

## 13.5 plan

plan のテンプレートは、設計を始める前に、言語、テスト、制約などの技術的な前提を書かせる[^4]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary | 要件と実現方法の要約 | 通信しない関数と、通信する関数に分ける |
| Technical Context | 技術的な前提 | C11、動的メモリ禁止 |
| Constitution Check | 原則に合っているかの判定 | 5つの原則とも合格（6.3） |
| Project Structure | 文書とソースコードの置き場所 | `src/modbus_client.c` を新しく作成する |
| Complexity Tracking | 原則に違反するときの、その理由 | 違反なし |

Technical Context は項目が決まっているので、プロンプトに書かなかった前提も、文書に書かれて確認できる。例では、プロンプトで指定していない言語の版が、既存の Makefile のとおり C11 と書かれた。関係のない項目は、例の Storage（データの保存先）のように N/A（該当なし）になる。

```markdown title="plan.md（抜粋）"
**Language/Version**: C11（`-std=c11 -Wall -Wextra -Werror`、既存 Makefile のとおり）

**Storage**: N/A

**Testing**: `tests/test.h` の最小マクロ。`make test` で `tests/test_*.c` を実行。通信は `tests/tcp_port_stub.c` で差し替える
```

確認では、Technical Context を最初に読み、実際のプロジェクトと合っているかを見る。tasks は plan.md の技術とファイル構成をもとにタスクを作成するので、ここが違うと、タスクも違ってしまう。

## 13.6 tasks

tasks のテンプレートは、タスクをユーザーストーリーごとのフェーズにまとめ、フェーズの終わりに動作を確認する区切りを置く[^5]。フェーズ全体の順序は、7.1 の図のとおりである。

| フェーズの中の項目 | 書かれること | US1 の例 |
| --- | --- | --- |
| Goal | できるようになること | 電圧、電流などを読み出す |
| Independent Test | 単独で確認する方法 | スタブに応答を仕込み、出力が期待値と一致する |
| Tests | テストのタスク（求めたときだけ。9.2） | T009、T010 |
| Implementation | 実装のタスク | T011〜T013 |
| Checkpoint | ここまでで動くこと | US1 だけで計測値の読み出しが動く |

Checkpoint は、実装をいったん止めて、動作を確かめる場所である。例では、US1 のフェーズの最後に、次のように書かれた。

```markdown title="tasks.md（抜粋）"
**Checkpoint**: US1 だけで計測値の読み出しが動き、単独でテストできる（MVP）
```

MVP は、それだけで価値のある最小の機能のことである。ここで止めて確認すれば、問題が見つかっても、US2 以降を実装する前に直せる。

確認では、各フェーズの Checkpoint を読み、implement をどこで止めて動作を確かめるかを決める。フェーズを指定すれば、そこまでの実装を依頼できる（7.2）。

## 13.7 checklist

checklist のテンプレートは、要件の書き方を問う項目を並べ、満たしているかどうかの判断を人に残す[^6]。tasks.md と同じチェックボックスでも、意味が違う。

<div class="fig fig-compare" markdown>

| | tasks.md | checklists/ の文書 |
| --- | --- | --- |
| チェックの意味 | タスクの実装が終わった | 要件の書き方が、基準を満たしている |
| チェックを付けるのは | implement を実行した AI エージェント | 仕様をレビューする人 |

</div>

次の例では、CHK008 は、要件を書き足してからチェックを付けた。CHK009 は、まだ要件が決まっていないので、チェックがない。

```markdown title="communication-errors.md（抜粋）"
- [x] CHK008 例外応答を受けた後の接続の状態（維持するか閉じるか）が、要件として書かれているか。[Gap, Spec §FR-014]
  - 解決: 例外応答の後は接続を維持（失敗の分類の表、FR-014）。
- [ ] CHK009 例外コードをアプリケーションが受け取る方法（結果と一緒に返すか、別に取得するか）と、例外応答以外の結果のときの例外コードの値が、要件として決まっているか。[Clarity, Spec §FR-009]
```

確認では、項目ごとに spec.md を読み、書かれていればチェックを付け、書かれていなければ spec.md の修正を依頼する。

## 13.8 差し替え

最初は標準のテンプレートのまま使い、どの機能の文書にも同じ項目を書き足していると気づいたら、テンプレートを差し替える。変えたいことによって、変えるものが違う[^7]。

| 変えたいこと | 変えるもの |
| --- | --- |
| コードやテストで守る決まり | constitution（4章） |
| 1つのプロジェクトの、文書の見出しや項目 | `.specify/templates/overrides/` に置くテンプレート |
| 複数のプロジェクトの、文書の見出しや項目 | プリセット（テンプレートなどをまとめて配布する仕組み） |

例の spec.md には、失敗の種類ごとに、起きる場面と失敗後の接続の状態をまとめた表がある。標準のテンプレートにはない項目なので、通信の機能で毎回必要なら、テンプレートに足しておく。

まず、標準のテンプレートを、同じ名前で `overrides/` にコピーする。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/spec-template.md .specify/templates/overrides/
```

次に、コピーしたファイルの Requirements の節に、必要な項目を書き足す。

```markdown title=".specify/templates/overrides/spec-template.md（書き足す部分）"
### 失敗の分類

| 分類 | どの場面か | 失敗後の接続 |
| --- | --- | --- |
| [分類の名前] | [この分類になる場面] | [維持する、閉じる] |
```

`overrides/` のファイルは標準のテンプレートより優先され、次に `/speckit-specify` を実行したときから使われる[^8]。標準の内容に足されるのではなく、ファイル全体が置き換わるので、書き足す部分だけのファイルにはしない。差し替えたファイルをコミットすれば、チームの全員が同じテンプレートを使える。

<div class="key-message" markdown>

テンプレートは、文書の**見出しと項目**を決めるひな形で、AI エージェントが埋める。まず**標準のまま**1つの機能を進め、spec.md は Independent Test、plan.md は Technical Context、tasks.md は Checkpoint を確認する。毎回書き足す項目が見つかったら、テンプレートを `overrides/` に**コピーして**足す。

</div>

[^1]: [テンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md) ／ [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^7]: [How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^8]: 例のプロジェクトを複製し、この手順で差し替えたテンプレートが読み込まれることを、コマンドが使うスクリプト `resolve-template.sh` で確かめた。差し替えた後の `/speckit-specify` は実行していない
