# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートが、それぞれどの文書のひな形なのか、見出しごとに何が書かれるのかがわかる。テンプレートをいつ、どう変更するのかもわかる。

## 13.1 役割

Spec Kit は、コマンドを使って、AI エージェントに仕様や計画の文書を作成させ、その後に実装させるツールである（1章）。テンプレートはその文書のひな形で、見出しと、見出しごとに何を書くかが英語で書かれている。

人がテンプレートに記入することはない。コマンドを実行すると、AI エージェントがテンプレートを読み込み、`[ ]` で囲まれた部分を、プロジェクトの内容に置き換える[^1]。次の図は、仕様のテンプレートの `[ ]` の部分が、どう置き換えられたかを示す。例のプロジェクト（電力計の計測値を収集するゲートウェイのファームウェア。3.1）に、電力計 EM-300 と通信するクライアントを追加したときのものである。

<div class="fig fig-map" markdown>

| テンプレート（spec-template.md） | 作成された文書（spec.md） |
| --- | --- |
| `# Feature Specification: [FEATURE NAME]` | `# Feature Specification: EM-300 Modbus TCP クライアント` |
| `### User Story 1 - [Brief Title] (Priority: P1)` | `### User Story 1 - 計測値の読み出し (Priority: P1)` |
| `- **FR-001**: System MUST [specific capability, …]` | `- **FR-001**: アプリケーションは、EM-300 に接続し、切断できなければならない。` |

</div>

Feature Specification は、機能の仕様という意味である。User Story はユーザーストーリー（利用者が機能をどう使うかを書いたもの）、Priority は優先度で、P1 が最も高い。FR-001 は要件の番号で、MUST は「〜しなければならない」という意味である。

どの機能の文書も同じ見出しで作成されるので、見出しの意味を一度覚えれば、次の機能でも、確認したい内容がどこにあるかがわかる。

## 13.2 5つのテンプレート

テンプレートは5つあり、それぞれ使うコマンドが決まっている。Spec Kit を導入すると、プロジェクトの `.specify/templates/` に置かれる。

| テンプレート | 使うコマンド | 作成される文書（リンク先は例の実物） |
| --- | --- | --- |
| constitution-template.md | `/speckit-constitution` | [constitution.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/.specify/memory/constitution.md)：プロジェクトの原則 |
| spec-template.md | `/speckit-specify` | [spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md)：機能の仕様 |
| plan-template.md | `/speckit-plan` | [plan.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/plan.md)：実現方法 |
| tasks-template.md | `/speckit-tasks` | [tasks.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/tasks.md)：実装のタスク |
| checklist-template.md | `/speckit-checklist` | [チェックリスト](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/checklists/communication-errors.md)：要件の書き方の確認項目 |

コマンドのうち、constitution は、プロジェクトで最初に1回実行する。specify、plan、tasks は、機能ごとに、この順で実行する（2章）。checklist は、必要なときだけ使う任意のコマンドである（8章）。

## 13.3 constitution-template.md

プロジェクトの原則を書く constitution.md のひな形である[^2]。機能ごとに実行するコマンドは、ここに書かれた原則に従って文書とコードを作成する。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles | 守る原則の名前と内容 | II. 動的メモリを使わない |
| [SECTION_2_NAME]、[SECTION_3_NAME] | 原則のほかに決めておくこと。見出しもプロジェクトで決める | 現時点で原則に含めない決まり |
| Governance | 原則を改訂するときの手順 | 改訂したら、バージョンと最終改訂日を更新する |

テンプレートには、原則の例として「Library-First」（どの機能も独立したライブラリとして作り始める）や「Test-First」（テストを先に書く）が挙がっているが、**例に合わせる必要はない**。原則にするのは、すでに守っている決まりか、チームで採用を決めた決まりだけにする。守れていない決まりを原則にすると、以降の計画で、AI エージェントが出す役に立たない指摘が増えるからである（4.3）。例のプロジェクトでも、README.md に書かれている開発の決まりのうち、すでに守っている5つだけを原則にした。

## 13.4 spec-template.md

機能の仕様を書く spec.md のひな形である[^3]。何を、なぜ作るかを利用者の視点で書き、実現方法は書かない。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing | 利用者が機能をどう使うか（ユーザーストーリー）と、その受け入れシナリオ | US1 計測値の読み出し |
| Edge Cases | 境界の値や、異常が起きたときの扱い | 応答が途中までしか届かないときは、無応答として扱う |
| Requirements | 機能が満たす要件 | FR-004 有効電力を、負の値を含めて読み出せる |
| Success Criteria | 達成したかどうかを測れる基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | AI エージェントが置いた前提 | 対象の EM-300 は1台 |

表の例にある US1、FR-004、SC-002 は、それぞれ、ユーザーストーリー、要件、達成の基準に付いた番号である。受け入れシナリオは、どの状態で、何をすると、どうなるかを書いたものである。

作成された spec.md は、**Assumptions から確認する**。プロンプトに書かなかったことを AI エージェントが補って書くので、意図と違う前提が入りやすいからである。例では、EM-300 から応答がないと判断するまでの待ち時間が、値を決めないまま、ここに書かれていた（5.3）。

## 13.5 plan-template.md

実現方法を書く plan.md のひな形である[^4]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary | 何を、どう実現するかの要約 | 既存の `tcp_port.h` の上に実装する |
| Technical Context | 言語、依存ライブラリ、テストの方法、制約 | C11、動的メモリ禁止 |
| Constitution Check | 計画が constitution の原則に合っているか | II. 動的メモリを使わない：合格 |
| Project Structure | 作成、変更するファイル | `src/modbus_client.c` は新規 |
| Complexity Tracking | 原則に違反するときの、その理由 | 違反なし |

テンプレートに挙がっている例は、Web やモバイルのものが多い。それでも、テンプレートは、**組み込みの開発でもそのまま使える**。例の部分は、AI エージェントがプロジェクトの内容に置き換えるからである。次の図は、Technical Context（技術的な前提）の例が置き換えられた結果である。

<div class="fig fig-map" markdown>

| テンプレートの例 | 例のプロジェクトの plan.md |
| --- | --- |
| Language/Version（言語）：Python 3.11、Swift 5.9 など | C11 |
| Testing（テストの方法）：pytest、XCTest など | `make test` で、`tests/` の単体テストを実行 |
| Target Platform（動かす環境）：Linux server、iOS 15+ など | 実機と PC |

</div>

作成された plan.md を確認するときは、Technical Context の内容が、実際に使っているコンパイラやテストの方法と合っているかどうかを見る。ここが間違っていると、後で作成されるタスクとコードも間違ったものになる。

## 13.6 tasks-template.md

実装のタスクを順に並べた tasks.md のひな形である[^5]。タスクは、次のフェーズに分けて並べられる。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Setup | 下準備 | テスト用のスタブを作る |
| Foundational | すべてのユーザーストーリーの前提になる実装 | 公開ヘッダ `src/modbus_client.h` を作る |
| User Story 1、2、… | ユーザーストーリーごとの実装。テストを求めたときは、テストも書かれる | US1 計測値の読み出し |
| Polish | 仕上げ | 全体をビルドし、すべてのテストを実行する |

ユーザーストーリーごとに分けるのは、**1つ終わるたびに、動作を確認できる**ようにするためである。例では、US1 が終わった時点で、計測周期の読み書き（US2）がなくても、計測値の読み出しを単独でテストできる。

タスクの行からは、どのファイルを、どのユーザーストーリーのために変更するかがわかる。次の図は、例のタスクから、細かい説明を省いたものである。

<div class="fig fig-anno" markdown>

```markdown
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る
```

`T009`
:   タスクの番号

`[P]`
:   ほかのタスクと並行して進められることを示す印

`[US1]`
:   対応するユーザーストーリー

`tests/test_modbus_frame.c`
:   作成、変更するファイル

</div>

## 13.7 checklist-template.md

要件の書き方を確認するチェックリストのひな形である[^6]。分類の見出しの下に、CHK001 から始まる番号の付いた項目が並ぶ。

チェックリストで確認するのは、実装した動作ではなく、**要件が、抜けもあいまいな点もなく書かれているか**である。例では、通信の異常時の要件について、次の項目が作成された。

```markdown
- [ ] CHK008 例外応答を受けた後の接続の状態（維持するか閉じるか）が、要件として書かれているか。
```

例外応答は、EM-300 が要求を拒否したことを知らせる応答である。この項目を確認したところ、例外応答の後に接続をどうするかが、spec.md に書かれていないことがわかった。そこで、「例外応答の後は接続を維持する」という要件を spec.md に足した。実装の前に見つけたので、直すのは文書だけで済んだ。

項目にチェックを付けるのは、確認する人である。要件が十分に書かれていると判断したときだけ、`[x]` にする。

## 13.8 テンプレートの変更

テンプレートは、変更せずに使い始められる。変更するのは、**どの機能の文書にも、同じ項目を書き足している**と気づいたときである。

たとえば、対象の機器とファームウェアの版を、どの spec.md にも書き足しているなら、それを書くための見出しを、仕様のテンプレートに足す。ただし、元の spec-template.md は直接変更せず、コピーしたファイルに足す。まず、spec-template.md を `.specify/templates/overrides/` にコピーする[^7]。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/spec-template.md .specify/templates/overrides/
```

次に、コピーしたファイルに見出しを足す。

```markdown
## 対象の機器

- [対象の機器の型名と、ファームウェアの版]
```

この後で `/speckit-specify` を実行すると、元のテンプレートの代わりに、`overrides/` のファイルが使われる。元のファイルを直接変更しないのは、Spec Kit を初期化し直すと、変更したファイルが上書きされることがあるからである。

「文書を日本語で書く」のような、書き方の決まりを加えたいだけなら、テンプレートは変更せず、その決まりを constitution の原則にする（4.3）。

<div class="key-message" markdown>

テンプレートは文書のひな形で、記入するのは AI エージェントである。まず、自分のプロジェクトに Spec Kit を導入し（3章）、**テンプレートを変更せずに** `/speckit-constitution` と `/speckit-specify` を実行する。spec.md が作成されたら、**Assumptions** を読み、意図と違う前提を直す。

</div>

[^1]: [specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [チェックリストのテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^7]: 複数のプロジェクトで同じテンプレートを使うときは、プリセット（テンプレートやコマンドを差し替えるための、再利用できる部品）にする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
