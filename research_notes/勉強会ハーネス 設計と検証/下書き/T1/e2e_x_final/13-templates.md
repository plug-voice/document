# 13. テンプレート

この章を読むと、5つのテンプレートがそれぞれどの文書のひな形なのか、作成された文書のどこを読めばよいのか、ひな形を変えたいときにどうするのかがわかる。

## 13.1 5つのテンプレート

テンプレートは、コマンドが作成する文書のひな形である。初期化で `.specify/templates/` に5つ追加され、どのコマンドがどのテンプレートを使うかは決まっている[^1]。

<div class="fig fig-map" markdown data-title="コマンドが読み込むテンプレートと、作成する文書">

| コマンド | テンプレート | 作成する文書 |
| --- | --- | --- |
| constitution | `constitution-template.md` | `constitution.md` |
| specify | `spec-template.md` | `spec.md` |
| plan | `plan-template.md` | `plan.md` |
| tasks | `tasks-template.md` | `tasks.md` |
| checklist | `checklist-template.md` | `checklists/` のファイル |

</div>

どの機能の文書も同じ見出しで作成されるのは、このひな形があるからである。見出しの意味を一度覚えれば、次の機能からは、読みたい箇所をすぐに開ける。

## 13.2 テンプレートへの記入

テンプレートに記入するのは AI エージェントで、人が直接書き込む必要はない。主な見出しはそのまま残り、角かっこ `[ ]` で囲まれた欄が、機能に合わせた内容に置き換わる[^2]。

<div class="fig fig-compare" markdown data-title="Assumptions（前提）の節の、記入の前と後">

| spec-template.md | 例の spec.md |
| --- | --- |
| `## Assumptions` | `## Assumptions` |
| `<!-- ACTION REQUIRED: … -->` | （残らない） |
| `[Assumption about scope boundaries, e.g., "Mobile support is out of scope for v1"]` | 計測値の保存、表示、上位システムへの送信は範囲外とする。 |

</div>

`<!-- -->` の中の英語は、AI エージェントに向けた書き方の指示である。`[ ]` の中の `Assumption about scope boundaries` は「範囲についての前提」という意味で、`e.g.` の後は記入例である。指示と記入例は、読み飛ばしてよい。

## 13.3 constitution のテンプレート

constitution のテンプレートには、プロジェクトの原則と、原則を改訂する手順を書く欄がある。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例の constitution.md |
| --- | --- | --- |
| Core Principles | 原則 | 「II. 動的メモリを使わない」など5つ |
| [SECTION_2_NAME] など | 原則のほかに決めておくこと。見出しも自由に決める | 「現時点で原則に含めない決まり」 |
| Governance | 原則を改訂する手順 | 「改訂は変更内容を文書に残し、バージョンと最終改訂日を更新する」 |

</div>

原則の欄は5つあるが、数を合わせる必要はない[^3]。記入例の「Test-First」（テストを先に書く）なども、採用を勧めているわけではない。欄を埋めるために原則を増やすと、守れていない決まりが混ざり、以降の計画と分析で役に立たない指摘が増える（4.3）。

## 13.4 spec のテンプレート

spec のテンプレートは、機能をユーザーストーリーに分けて書くことを、AI エージェントに求める。ストーリーは、そのうちの1つだけを実装しても動作を確認できるように分ける[^4]。spec.md の4つの節の内容は 5.2 で説明したので、ここではユーザーストーリーの中の項目を見る。

<div class="fig fig-anno" markdown data-title="例の spec.md のユーザーストーリー（一部）">

```markdown
### User Story 2 - 計測周期の読み書き (Priority: P2)

**Why this priority**: 計測値の読み出しに比べると使う頻度が低いが、運用で周期を調整するために必要である。

**Independent Test**: 周期を書き込み、読み戻した値が書き込んだ値と一致することを確認する。

**Acceptance Scenarios**:

1. **Given** 計測周期が出荷時の 1000 ms である, **When** アプリケーションが計測周期を読み出す, **Then** 1000 ms を受け取る
```

`Priority` と `Why this priority`
:   優先度と、その理由。P1 が最も重要である

`Independent Test`
:   このストーリーだけを実装したときに、動作を確認する方法

`Acceptance Scenarios`
:   受け入れシナリオ。前提（Given）、操作（When）、結果（Then）の順に書く

</div>

spec.md の確認では、Independent Test を読み、そのストーリーだけで動作を確認できるかどうかを見る。tasks は、ユーザーストーリーごとに実装のフェーズを作る（7.1）ので、単独で確認できないストーリーがあると、そのフェーズを実装し終えても動作を確かめられない。そのようなストーリーがあれば、分け方を直すよう AI エージェントに依頼する。

## 13.5 plan のテンプレート

plan のテンプレートには、使う技術、原則との照合、ファイル構成を書く欄がある。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例の plan.md |
| --- | --- | --- |
| Summary | 実現方法の要約 | 通信しない関数と、通信する関数の2層に分ける |
| Technical Context | 言語、依存ライブラリ、テスト、動作環境、制約 | C11、`tcp_port.h` のみ、`make test`、実機と PC、動的メモリ禁止 |
| Constitution Check | 原則ごとの判定（6.3） | 5つの原則とも合格 |
| Project Structure | 文書とコードのファイル構成 | `src/modbus_client.c` は新規、`src/tcp_port.h` は変更 |
| Complexity Tracking | 原則に違反するときの理由 | 違反なし |

</div>

plan.md の確認では、Technical Context を先に読む。設計の前提がここに集まっていて、その前提が誤っていると、以降の設計とタスクも誤った前提で作成されるからである。

テンプレートの記入例は、Python、PostgreSQL、iOS などで、組み込み機器の例はない。目標とする応答時間や、実機なしでテストする方法など、既存のコードや文書から読み取れないことは、`/speckit-plan` のプロンプトに書いて伝える。

## 13.6 tasks のテンプレート

tasks のテンプレートは、タスクをフェーズに分け、ユーザーストーリーのフェーズの終わりに、動作を確かめる区切り（Checkpoint）を置く。

<div class="fig fig-anno" markdown data-title="例の tasks.md の US1 のフェーズ（一部を省略）">

```markdown
## Phase 3: User Story 1 - 計測値の読み出し (Priority: P1) 🎯 MVP

- [X] T009 [P] [US1] `tests/test_modbus_frame.c` を作る（…）
- [X] T010 [P] [US1] `tests/test_modbus_client.c` を作る。…
- [X] T013 [US1] `make test` で T009・T010 が通ることを確認し、`make` が警告なしでビルドできることを確認する

**Checkpoint**: US1 だけで計測値の読み出しが動き、単独でテストできる（MVP）
```

`MVP`
:   単独で役に立つ、最小の機能。最初に完成させる範囲を示す

`[P]`
:   並列に実行できるタスク。変更するファイルが別で、互いに依存しない

`Checkpoint`
:   このフェーズが終わったときに、できているはずのこと

</div>

タスクが多い機能を数回に分けて実装するときは（7.2）、Checkpoint で実装を止める。Checkpoint に書かれていることを確かめてから次のフェーズに進めば、問題が起きたときに、調べる範囲をそのフェーズに絞れる。

テンプレートに並んでいる、データベースや認証などのタスクは見本で、作成される tasks.md には残らない[^5]。

## 13.7 checklist のテンプレート

checklist のテンプレートは、番号の付いたチェック項目を、分類ごとに並べる。tasks.md と同じチェックボックスを使うが、チェックの意味と、付ける人が違う[^6]。

| | tasks.md | チェックリスト |
| --- | --- | --- |
| チェックの意味 | タスクの実装が終わった | 要件が、もれなく、あいまいさなく書かれている |
| 付ける人 | AI エージェント（implement） | レビューする人 |
| 例 | T013 `make test` が通ることを確認する | CHK011 500 ms の起点と終点が定義されているか |

チェックリストの項目は、コードを動かしても判定できない。spec.md を読み、項目で問われている内容が書かれていれば `[x]` を付け、書かれていなければ、チェックを付ける前に spec.md の修正を依頼する。

例では、35項目のうち4項目が未チェックで残っている。その1つは、接続済みの状態でもう一度接続したときの結果が、spec.md に定義されているかどうかを問う項目である（CHK023）。

## 13.8 テンプレートの差し替え

文書の見出しや項目を変えたいときは、テンプレートを `.specify/templates/overrides/` に同じファイル名でコピーし、コピーしたほうを直す。コマンドは、ここにあるファイルを標準のテンプレートより優先して使う[^7]。

<div class="fig fig-map" markdown data-title="spec.md の見出しに日本語を足す例">

| 標準（変更しない） | コピーして直す |
| --- | --- |
| `.specify/templates/spec-template.md` | `.specify/templates/overrides/spec-template.md` |
| `## Assumptions` | `## Assumptions（前提）` |

</div>

コマンドの手順は、「Assumptions の節に前提を書く」のように、見出しを英語の名前で指している。そのため、見出しを日本語に置き換えるより、英語を残して日本語を足すほうが、手順との対応がわかりやすい。

差し替えたファイルをコミットすると、チームの全員が同じひな形を使う。標準に戻したいときは、コピーしたファイルを削除する。

<div class="key-message" markdown>

最初の機能追加は、**標準のテンプレートのまま**進める。作成された文書では、spec.md の **Independent Test**、plan.md の **Technical Context**、tasks.md の **Checkpoint** を確認する。読みにくい見出しや足りない項目が見つかったら、そのテンプレートだけを `.specify/templates/overrides/` にコピーして直す。

</div>

[^1]: [テンプレートの原文（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。plan が作成する research.md などの、ほかの文書にはテンプレートがなく、書く内容はコマンドの定義で決められている
[^2]: [specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^3]: [constitution のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
[^4]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)。同じ `checklists/` フォルダの `requirements.md` は specify が作成する別のもので（5.1）、チェックも AI エージェントが付ける
[^7]: コマンドが使うスクリプトを例のプロジェクトで実行し、5つのテンプレートとも、`overrides/` のファイルが使われることを確かめた。複数のプロジェクトで同じテンプレートを使うときは、プリセット（テンプレートやコマンドを差し替えるためにインストールするもの）にする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
