# 10. テンプレート

この章を読むと、Spec Kit の5つのテンプレートについて、英語の見出しの意味と、作成された文書のどこを確認すればよいかがわかる。

## 10.1 テンプレートの役割

テンプレートは、Spec Kit が作成する文書のひな形で、`.specify/templates/` に5つある[^1]。コマンドを実行すると、AI エージェントがテンプレートの空欄を埋めて、文書を作成する。

| テンプレート | 使うコマンド | 文書でわかること |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | プロジェクトで守る原則は何か |
| `spec-template.md` | `/speckit-specify` | 何を、なぜ作るか |
| `plan-template.md` | `/speckit-plan` | どう実現するか |
| `tasks-template.md` | `/speckit-tasks` | どの順に作業するか |
| `checklist-template.md` | `/speckit-checklist` | 要件の書き方はよいか |

空欄は `[ ]` で囲まれ、`e.g.`（例えば）の後に記入例が付いている。例えば、spec.md の要件の空欄は、次のように埋められた。

```markdown title="テンプレート"
- **FR-002**: System MUST [specific capability, e.g., "validate email addresses"]
```

```markdown title="例の spec.md"
- **FR-002**: アプリケーションは、電圧を 0.1 V の分解能で読み出せなければならない。
```

空欄を埋めるのは AI エージェントなので、人がテンプレートに書き込む必要はない。人は、作成された文書を読んで確認する。日本語で作成しても、主な見出しは英語のまま残るので、次の節から、見出しの意味を文書ごとに説明する。

## 10.2 constitution のテンプレート

constitution.md は、プロジェクトの原則を書く文書である。

| 見出し | 意味 | 書かれること |
| --- | --- | --- |
| Core Principles | 中心となる原則 | 守る原則を1つずつ。例は「動的メモリを使わない」 |
| `[SECTION_2_NAME]` など | 名前が空欄の節 | 原則のほかに決めておくこと。不要なら設けない |
| Governance | 運用の決まり | 原則を変えるときの手順 |

確認するのは、**どの原則も、自分のプロジェクトのものか**である。テンプレートに書かれている原則は記入例で、Spec Kit が勧める決まりではない。例のプロジェクトでは、3つ目の原則が次のように埋められた。

```markdown title="テンプレート"
### [PRINCIPLE_3_NAME]
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
```

```markdown title="例の constitution.md"
### III. エラーは戻り値で返す
```

記入例の Test-First は、テストを先に書くという原則である。例のプロジェクトにはその決まりがないので、すでに守っている、エラーの返し方の決まりが原則になった。守っていない決まりが混ざると、後のコマンドがそれを基準に計画を判定してしまう（4.3）。

## 10.3 spec のテンプレート

spec.md は、作る機能の仕様を、利用者の視点で書く文書である。

| 見出し | 意味 | 書かれること |
| --- | --- | --- |
| User Scenarios & Testing | 使う場面とテスト | ユーザーストーリーと、受け入れシナリオ |
| Edge Cases | 境界や異常の場合 | 例は「応答が途中までしか届かない」 |
| Requirements | 要件 | 機能要件。FR-001 からの番号が付く |
| Key Entities | 扱うデータ | 例は「計測値」「計測周期」 |
| Success Criteria | 成功基準 | 達成したと判断する基準。SC-001 からの番号が付く |
| Assumptions | 前提 | プロンプトにないことを、AI エージェントが補った内容 |

確認するのは、**ユーザーストーリーが、1つずつ単独で動作を確かめられるか**である。例の2つ目のユーザーストーリーは、次のように書かれている。

<div class="fig fig-anno" markdown>

```markdown title="例の spec.md（抜粋）"
### User Story 2 - 計測周期の読み書き (Priority: P2)

**Why this priority**: 計測値の読み出しに比べると使う頻度が低いが、運用で周期を調整するために必要である。

**Independent Test**: 周期を書き込み、読み戻した値が書き込んだ値と一致することを確認する。
```

`Priority`
:   優先度。P1 が最も重要で、P2、P3 と続く

`Why this priority`
:   その優先度にした理由

`Independent Test`
:   このユーザーストーリーだけで、動作を確かめる方法

</div>

タスクは、ユーザーストーリーごとにまとめて作成される。単独で確かめられる単位になっていれば、実装の途中でも、1つ終わるたびに動作を確認できる。前提の確認のしかたは、5.3 で説明した。

## 10.4 plan のテンプレート

plan.md は、spec.md の機能をどう実現するかを書く文書である。

| 見出し | 意味 | 書かれること |
| --- | --- | --- |
| Summary | 要約 | 作るものと、実現方法のまとめ |
| Technical Context | 技術的な前提 | 言語、ライブラリ、テスト、制約など |
| Constitution Check | 原則との照合 | 原則ごとの判定と根拠（6.3） |
| Project Structure | ファイル構成 | 追加、変更するファイル |
| Complexity Tracking | 複雑さの記録 | 原則に違反する計画にした理由。違反があるときだけ書く |

確認するのは、**Technical Context が、自分の機器の条件に合っているか**である。テンプレートの記入例は、Python、iOS、「毎秒1000件の要求」など、Web やスマートフォンのアプリのものが多い。組み込み機器の条件は記入例にほとんどないので、抜けていないかを人が確かめる。例では、次のように書かれた。

<div class="fig fig-anno" markdown>

```markdown title="例の plan.md（抜粋）"
**Language/Version**: C11（`-std=c11 -Wall -Wextra -Werror`、既存 Makefile のとおり）

**Testing**: `tests/test.h` の最小マクロ。`make test` で `tests/test_*.c` を実行。（略）

**Target Platform**: 実機（TCP/IP スタック用の `tcp_port` 実装）と PC（`tcp_port_posix.c`）。（略）

**Constraints**: 動的メモリ禁止。（略）
```

`Language/Version`
:   言語と版。コンパイラのオプションが、今のビルドと同じか

`Testing`
:   テストの方法。実機なしで実行できるか

`Target Platform`
:   動かす環境。実機と PC の両方が書かれているか

`Constraints`
:   制約。メモリや応答時間の上限が書かれているか

</div>

足りない条件があれば、plan.md に加えるよう AI エージェントに依頼してから、tasks に進む。タスクは plan.md をもとに作成されるので、ここで抜けた条件は、タスクにもコードにも反映されないおそれがある。

## 10.5 tasks のテンプレート

tasks.md は、実装の作業を、実行する順に並べた文書である。

| 見出し | 意味 | 書かれること |
| --- | --- | --- |
| Phase 1: Setup | 下準備 | ビルドの設定や、テスト用のファイルなど |
| Phase 2: Foundational | 全体の前提 | 以降の実装のすべてに必要な、共通の処理 |
| Phase 3 以降: User Story | 本体の実装 | 1つのフェーズに、1つのユーザーストーリー |
| 最後: Polish | 仕上げ | 全体のテスト、文書の見直しなど |
| Dependencies & Execution Order | 依存関係と実行順 | どのタスクを先に終える必要があるか |

確認するのは、**どのタスクにも、変更するファイルが書かれているか**である。タスクの1行は、次のように読む。

<div class="fig fig-anno" markdown>

```markdown title="例の tasks.md（抜粋）"
- [X] T010 [P] [US1] `tests/test_modbus_client.c` を作る。（略）
```

`[X]`
:   実装が終わった印。作成されたときは `[ ]` で、implement が付ける

`T010`
:   タスクの番号

`[P]`
:   Parallel（並行）の略。別のファイルを変更するので、ほかのタスクと並行して進められる

`[US1]`
:   対応するユーザーストーリー。US1 は User Story 1

</div>

ファイルが書かれていれば、変更が及ぶ範囲を、実装の前に確かめられる。変更したくないファイルが含まれていたら、この時点で修正を依頼する。

## 10.6 checklist のテンプレート

checklist は、要件が、もれなく、あいまいさなく書かれているかを確認する文書で、`checklists/` に作成される。

| 見出し | 意味 | 書かれること |
| --- | --- | --- |
| Purpose | 目的 | 何を確認するチェックリストか |
| Review Ownership | 確認の担当 | 印を付けるのはレビュー担当者であること |
| Marker Semantics | 印の意味 | `[x]` が表すこと |
| `[Category 1]` など | 確認項目の分類 | CHK001 からの番号が付いた確認項目 |
| Notes | 注意 | 印の付け方など |

注意するのは、**`[x]` の意味が、tasks.md と違う**ことである。

| 文書 | 印を付けるのは | `[x]` の意味 |
| --- | --- | --- |
| tasks.md | AI エージェント | 実装が終わった |
| checklist | レビュー担当者[^2] | 要件の書き方に問題がない |

例えば、次の項目に印を付けてよいのは、500 ms をいつから数えるかが、spec.md に書かれているときである。プログラムが 500 ms で動くかどうかは、この項目では確認しない。

```markdown title="例の checklists/communication-errors.md（抜粋）"
- [x] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。
```

書かれていなければ、印を付けずに、spec.md の修正を依頼する。決まっていない要件を、実装の前に見つけるための文書だからである。

## 10.7 テンプレートの変更

**最初の機能では、テンプレートを変更せず、標準のまま使う**。変更したテンプレートは、Spec Kit を更新しても標準の改良が反映されず、自分たちで手入れを続けることになる。何が足りないかは、文書を一度作成すると具体的にわかる。

どの機能でも同じ項目が足りないとわかったら、テンプレートに加える。例えば、計画のたびにメモリの上限を書き足しているなら、plan のテンプレートを `overrides/` に複製し、複製したほうに項目を加える[^3]。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/plan-template.md .specify/templates/overrides/
```

```markdown title=".specify/templates/overrides/plan-template.md に加える行"
**Memory Budget**: [ROM と RAM の上限]
```

次に `/speckit-plan` を実行すると、標準のテンプレートの代わりに、複製したほうが使われる[^4]。元のファイルは残るので、複製を消せば標準に戻る。

<div class="key-message" markdown>

テンプレートは文書の**ひな形**で、埋めるのは AI エージェント、確認するのは人である。まず[例の spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、10.3 の表と並べて読む。次に、自分のプロジェクトの小さな機能で `/speckit-specify` を実行し、作成された spec.md を**同じ表で確認**する。

</div>

[^1]: テンプレートの原文：[constitution](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)、[spec](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)、[plan](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)、[tasks](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)、[checklist](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)（github/spec-kit）
[^2]: 同じフォルダの `requirements.md` は、`/speckit-specify` が作成して自分で確認するもので、AI エージェントが印を付ける（5.1）
[^3]: [How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^4]: 例のプロジェクトの複製で、`/speckit-plan` が使うスクリプト `setup-plan.sh` を実行し、加えた行が plan.md に入ることを確かめた。AI エージェントがその項目を埋めるところまでは、実行していない
