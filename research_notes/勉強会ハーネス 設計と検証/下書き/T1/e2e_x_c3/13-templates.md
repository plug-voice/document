# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートについて、英語の見出しに何が書かれるかと、作成された文書のどこを確認すればよいかがわかる。

## 13.1 役割

テンプレートは、Spec Kit が作成する文書の見出しと記入欄を決めたひな形である。コマンドを実行すると、AI エージェントがテンプレートを読み込み、記入欄を埋めて文書を作成するので、人がテンプレートに書き込む必要はない[^1]。

<div class="fig fig-map" markdown data-title="spec のテンプレートの記入欄と、例の spec.md">

| テンプレート | 作成された spec.md |
| --- | --- |
| `# Feature Specification: [FEATURE NAME]`（機能の名前） | `# Feature Specification: EM-300 Modbus TCP クライアント` |
| `**FR-001**: System MUST [specific capability, …]`（システムが必ず備える機能） | `**FR-001**: アプリケーションは、EM-300 に接続し、切断できなければならない。` |

</div>

`[ ]` で囲まれた部分が記入欄で、`<!-- -->` で囲まれた部分は、AI エージェントへの指示や記入例である。

テンプレートは、初期化したときに `.specify/templates/` に追加され、次の5つがある。

| テンプレート | 埋めるコマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | constitution.md（プロジェクトの原則） |
| `spec-template.md` | `/speckit-specify` | spec.md（何を、なぜ作るか） |
| `plan-template.md` | `/speckit-plan` | plan.md（どう実現するか） |
| `tasks-template.md` | `/speckit-tasks` | tasks.md（どの順に作業するか） |
| `checklist-template.md` | `/speckit-checklist` | `checklists/` のチェックリスト（要件の書き方の確認） |

## 13.2 constitution

constitution のテンプレートは、原則の名前も内容も空欄で、何を原則にするかは、プロジェクトで決める[^2]。

| 見出し | 書かれること | 例の constitution.md |
| --- | --- | --- |
| Core Principles | プロジェクトの原則 | 「II. 動的メモリを使わない」など5つ |
| [SECTION_2_NAME] など2つ | 原則のほかに決めておくこと。見出しもプロジェクトで決める | 「現時点で原則に含めない決まり」の1節だけ |
| Governance | 原則を変えるときの手順 | 原則を追加する前に、実際に守られていることを確認する |

テンプレートには、「Test-First」（テストを先に書く）などの原則が記入例として書かれているが、Spec Kit がその原則を求めているわけではない。原則の欄は5つあるが、数を合わせる必要もない。

作成された constitution.md では、記入例をもとにした原則など、チームで決めていない原則が入っていないかを確認する。以降のコマンドは、ここに書かれた原則に従って、計画やタスクを作成するからである。

## 13.3 spec

spec のテンプレートには、正常な動作のほかに、異常時の振る舞いと、AI エージェントが置いた前提を書く欄がある[^3]。

| 見出し | 書かれること | 例の spec.md |
| --- | --- | --- |
| User Scenarios & Testing | ユーザーストーリーと受け入れシナリオ。P1、P2 は優先度で、P1 が最も高い | US1 計測値の読み出し（P1） |
| Edge Cases | 境界の値や、異常が起きたときの振る舞い | 応答なしと確定したら、接続を閉じる |
| Functional Requirements | 機能要件。FR-001 から番号が付く | FR-006 計測周期を読み出せる |
| Key Entities | 機能が扱うデータ | 計測値、計測周期、通信結果 |
| Success Criteria | 成功基準。測って確かめられる形で書く | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | プロンプトに書かれていない点について、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

作成された spec.md では、Assumptions（5.3）の次に、Edge Cases を確認する。通信の切断のように、機器で起こる異常が抜けていると、その振る舞いを決めないまま plan に進むことになる。

## 13.4 plan

plan のテンプレートには、言語やテストの方法などの技術的な前提を、1項目ずつ書く欄がある[^4]。

| 見出し | 書かれること | 例の plan.md |
| --- | --- | --- |
| Summary | 実現方法の要約 | `tcp_port.h` の上に、クライアントを実装する |
| Technical Context | 技術的な前提 | C11、動的メモリ禁止など（下の抜粋） |
| Constitution Check | 計画が原則に合っているかどうか | 原則 I〜V のすべてで合格（6.3） |
| Project Structure | 文書とソースコードのファイル構成 | `src/modbus_client.c` は新規、`src/tcp_port.h` は変更 |
| Complexity Tracking | 原則に違反する計画にするときの、その理由 | 違反なし |

テンプレートの記入例には Web やモバイルのアプリ向けのものが多いが、組み込みのプロジェクトでも、同じ項目に自分のプロジェクトの前提が書かれる。例の Technical Context では、言語、対象の環境、制約の項目が次のように埋まった。

```markdown
**Language/Version**: C11（`-std=c11 -Wall -Wextra -Werror`、既存 Makefile のとおり）

**Target Platform**: 実機（TCP/IP スタック用の `tcp_port` 実装）と PC（`tcp_port_posix.c`）。本機能のコードは OS 非依存

**Constraints**: 動的メモリ禁止。（以下略）
```

作成された plan.md では、Technical Context が実際の開発環境と合っているかどうかを確認する。tasks は、この前提をもとにタスクを作成する。

## 13.5 tasks

tasks のテンプレートは、タスクをフェーズに分けて並べる順序と、タスク1件の書き方を決めている[^5]。書かれているタスクは見本で、実際のタスクに置き換えられる。

| 見出し | 書かれること | 例の tasks.md |
| --- | --- | --- |
| Phase 1、Phase 2、… | フェーズごとのタスク。ユーザーストーリーごとに1フェーズになる（7.1） | Phase 3: User Story 1 - 計測値の読み出し |
| Checkpoint | フェーズの終わりに置かれ、その時点でできること | US1 だけで計測値の読み出しが動き、単独でテストできる |
| Dependencies & Execution Order | フェーズやタスクの依存関係 | US3 は、US1 と US2 の実装に依存する |
| Implementation Strategy | どこまで実装したら、動作を確認するか | US1 まで実装したら、`make test` で確認する |

タスクの先頭の記号は、次のように読む。

<div class="fig fig-anno" markdown data-title="例の tasks.md のタスク（先頭の部分）">

```markdown
- [X] T010 [P] [US1] `tests/test_modbus_client.c` を作る。
```

`[X]`
:   実装が終わった。終わっていないタスクは `[ ]`

`T010`
:   タスクの番号

`[P]`
:   ほかのタスクと並列に進められる（Parallel）。変更するファイルが別で、終わっていないタスクに依存しない

`[US1]`
:   対応するユーザーストーリー

</div>

作成された tasks.md では、Checkpoint を先に読み、implement をどのフェーズで区切って動作を確認するかを決める（7.2）。

## 13.6 checklist

checklist のテンプレートには、チェックは、要件が十分に書かれていることを人が確認した印だと書かれている[^6]。tasks.md のチェックとは、付ける人も意味も違う。

<div class="fig fig-compare plain" markdown>

| tasks.md のチェック | チェックリストのチェック |
| --- | --- |
| AI エージェントが、implement で付ける | レビューする人が、要件を読んで判断する |
| タスクの実装が終わった | 要件が、もれなく、あいまいさなく書かれている |

</div>

テンプレートのチェック項目は見本で、実際の項目は、プロンプトで伝えた観点に合わせて作成される。例では、通信の異常時の要件を確認するよう伝えたので、「例外応答」「応答なし」「切断」などの見出しごとに項目が並んだ。

作成されたチェックリストでは、項目ごとに spec.md を読み、要件に抜けやあいまいな点があれば、チェックを付けずに spec.md を直す[^7]。

## 13.7 差し替え

どの機能の文書にも同じ項目を書かせたいときは、テンプレートを差し替える。プロンプトで毎回頼まなくても、記入欄として文書に入るからである。

1つのプロジェクトだけで差し替えるときは、元のテンプレートを `.specify/templates/overrides/` にコピーして、コピーを直す[^8]。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/plan-template.md .specify/templates/overrides/
```

例えば、機能ごとにメモリの上限を書かせたいときは、コピーした `plan-template.md` の Technical Context に、記入欄を1行足す。

```markdown
**メモリの上限**: [ROM と RAM の上限]
```

コマンドは、`overrides/` に同じ名前のテンプレートがあればそれを使うので、次に作成する機能の plan.md から、この欄が入る[^9]。元のテンプレートは変わらず、コピーを消せば元に戻る。

<div class="key-message" markdown>

5つのテンプレートは、文書の**見出しと記入欄**を決めていて、コマンドを実行すると AI エージェントが埋める。最初の機能追加では、テンプレートを**変えずに使い**、文書が作成されるたびに、この章の表と見比べて確認する。毎回足りない項目が見つかったら、`overrides/` にコピーして**記入欄を足す**。

</div>

[^1]: [テンプレートとコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^7]: 同じフォルダの `checklists/requirements.md` は、specify が spec.md の書き方を確認した結果で（5.1）、チェックも AI エージェントが付ける。[specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^8]: 複数のプロジェクトで同じテンプレートを使うときは、プリセットにする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^9]: 例のプロジェクトの複製で、この手順のとおりにテンプレートを差し替え、plan のコマンドが使うスクリプト `setup-plan.sh` を実行して、作成された plan.md に記入欄が入ることを確かめた
