# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートについて、それぞれにどんな欄があり、作成された文書のどこから確認すればよいかがわかる。

Spec Kit は、AI エージェントに実装を任せる前に、仕様や計画を文書にまとめるためのツールである。人が `/speckit-specify` などのコマンドを実行すると、AI エージェントが文書を作成する（[2章](02-flow.md)）。この章の例は、ゲートウェイのファームウェアに、電力計 EM-300 と通信する Modbus TCP クライアントを追加したときの文書である（[3.1](03-setup.md#31)）。

## 13.1 テンプレートの役割

テンプレートは、AI エージェントが作成する文書のひな形で、文書の見出しと、書く内容を決めている。空欄は `[ ]` で囲まれていて、コマンドを実行すると、人の代わりに AI エージェントが埋める。

例えば、仕様のテンプレートには、機能が満たすべき動作を書くための、次の行がある。

```markdown title="spec-template.md"
1. **Given** [initial state], **When** [action], **Then** [expected outcome]
```

例のプロジェクトでは、3つの空欄が次のように埋まった。

<div class="fig fig-map" markdown>

| テンプレートの空欄 | 作成された spec.md |
| --- | --- |
| Given（前提）の `[initial state]`（最初の状態） | EM-300 が有効電力 -500 W（負の値）を保持している |
| When（きっかけ）の `[action]`（操作） | アプリケーションが有効電力を読み出す |
| Then（結果）の `[expected outcome]`（期待する結果） | -500 W を受け取る |

</div>

どの機能の文書も、主な見出しは共通なので、確認する場所を一度覚えれば、次の機能でも同じように確認できる。

## 13.2 5つのテンプレート

テンプレートは5つあり、どのコマンドがどのテンプレートを使うかは決まっている。Spec Kit を導入すると、テンプレートはプロジェクトの `.specify/templates/` に置かれる。

<div class="fit-narrow" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| [constitution](#133-constitution) | `/speckit-constitution` | constitution.md：プロジェクトの原則 |
| [spec](#134-spec) | `/speckit-specify` | spec.md：何を、なぜ作るか |
| [plan](#135-plan) | `/speckit-plan` | plan.md：どう実現するか |
| [tasks](#136-tasks) | `/speckit-tasks` | tasks.md：どの順に作業するか |
| [checklist](#137-checklist) | `/speckit-checklist`（任意） | checklists/ フォルダのファイル：要件の書き方を確認する項目 |

</div>

テンプレートのファイル名は、spec-template.md のように、名前の後に `-template.md` が付く[^1]。

## 13.3 constitution のテンプレート

constitution-template.md には、プロジェクトの原則を書く欄がある。原則の欄は5つあるが、5つにそろえる必要はなく、自分のプロジェクトの決まりに合わせて、増やしたり減らしたりしてよい[^2]。

<div class="fit-narrow" markdown>

| 欄 | 書かれる内容 | 例 |
| --- | --- | --- |
| Core Principles<br>（中心となる原則） | 原則の名前と、守る内容 | II. 動的メモリを使わない |
| 追加の節（2つ） | 原則のほかに決めておくこと。技術の制約、レビューの手順など | 「現時点で原則に含めない決まり」という節 |
| Governance<br>（原則の管理） | 原則を変更するときの手順 | 原則の追加は、実際に守られていることを確認してから行う |
| Version<br>（版） | 版と、制定日、最終改訂日 | 1.0.0 |

</div>

テンプレートには、Test-First（テストを先に書く）などの原則がコメントで書かれているが、これは記入例で、Spec Kit が決めた原則ではない。

**最初に確認する場所**は、Core Principles である。すでに守っている決まりか、チームで採用を決めた決まりだけが入っているかどうかを見る。守れていない決まりが入っていると、以降の計画（`/speckit-plan`）と、文書間の矛盾の分析（`/speckit-analyze`）で、役に立たない指摘が増える（[4.3](04-constitution.md#43)）。

## 13.4 spec のテンプレート

spec-template.md にあるのは、何を、なぜ作るかを書く欄だけである。使う技術などの実現方法は、次の plan.md に書かれる。

<div class="fit-narrow" markdown>

| 欄 | 書かれる内容 | 例 |
| --- | --- | --- |
| User Story | ユーザーストーリー（利用者ができるようになること）。優先度と、13.1 の Given、When、Then の行も書かれる | 計測値の読み出し（優先度は、最も高い P1） |
| Edge Cases<br>（境界や異常の場合） | 境界の値や、異常が起きたときの扱い | EM-300 から読み出した計測周期が範囲外でも、その値をそのままアプリケーションに返す |
| Functional Requirements | 機能要件 | FR-002（要件の番号）電圧を 0.1 V の分解能で読み出せる |
| Key Entities<br>（主なデータ） | 機能が扱うデータ | 計測周期（ms）。範囲は 100〜10000 ms |
| Success Criteria<br>（成功基準） | 成功したかどうかを測る基準 | SC-002（基準の番号）計測周期に境界値を書き込んで読み戻すと、書き込んだ値と一致する |
| Assumptions<br>（前提） | AI エージェントが置いた前提 | 自動再試行は含めない |

</div>

**最初に確認する場所**は、Assumptions である。プロンプトに書かなかった点を AI エージェントがどう決めたかが、ここに書かれる。例の「自動再試行は含めない」も、プロンプトでは伝えていない。意図と違えば、plan に進む前に、AI エージェントに修正を依頼する（[5.3](05-specify.md#53)）。

## 13.5 plan のテンプレート

plan-template.md には、spec.md の内容をどう実現するかを書く欄がある。

<div class="fit-narrow" markdown>

| 欄 | 書かれる内容 | 例 |
| --- | --- | --- |
| Summary<br>（要約） | 実現方法の要約 | 既存の TCP の抽象層 tcp_port.h の上に実装する |
| Technical Context<br>（技術的な前提） | 言語、依存ライブラリ、テストの方法、動作環境、制約など | C11、動的メモリ禁止、テストは PC 上で `make test` |
| Constitution Check<br>（原則の確認） | constitution の原則に合っているかどうかの判定 | II. 動的メモリを使わない：合格 |
| Project Structure<br>（ファイル構成） | 作成、変更するファイルの配置 | src/modbus_client.c を新規に作成する |
| Complexity Tracking<br>（複雑さの記録） | 原則に違反する計画にする場合の、違反する理由 | 違反なし |

</div>

**最初に確認する場所**は、Technical Context である。テンプレートの記入例は、Python、PostgreSQL、iOS など、多くがサーバーやスマートフォンのアプリのものなので、作成された plan.md のこの欄が、組み込み機器の条件と合っているかどうかを確かめる。ここが誤っていると、その誤りが後のタスクとコードにも引き継がれる。

## 13.6 tasks のテンプレート

tasks-template.md は、タスクをユーザーストーリーごとのフェーズ（作業の段階）に分ける。1つのユーザーストーリーの実装が終わるたびに、残りのユーザーストーリーの実装を待たずに、動作を確認できるようにするためである。

<div class="fit-narrow" markdown>

| 欄 | 書かれる内容 | 例 |
| --- | --- | --- |
| Setup | 下準備 | T003 テスト用スタブのヘッダを作る |
| Foundational<br>（全体の前提） | すべてのユーザーストーリーの前提になる作業 | T006 公開ヘッダを作る |
| User Story 1、2、…<br>（US1、US2 と略す） | ユーザーストーリーを1つ実現する作業。テストのタスクは、spec.md かプロンプトでテストを求めたときだけ入る（[9.2](09-quality-gates.md#92)） | T009〜T013 計測値の読み出し |
| Polish<br>（仕上げ） | 全体の仕上げ | T024 すべてのテストを実行する |
| Dependencies<br>（依存関係） | フェーズとタスクの前後関係 | US1 は、Foundational の後に行う |
| Implementation Strategy<br>（実装の進め方） | 実装を進め、動作を確認する順序 | US1 まで実装したら、次の実装に進む前に、動作を検証する |

</div>

タスクは、1行に1つ、次の形で書かれる。

<div class="fig fig-anno" markdown>

```markdown title="tasks.md（実装の前。説明の後半を省略）"
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る
```

`- [ ]`
:   チェック欄。実装が終わると `[X]` になる

`T009`
:   タスクの番号

`[P]`
:   ほかのタスクと並行して進められる

`[US1]`
:   対応するユーザーストーリー

`tests/test_modbus_frame.c`
:   作成、変更するファイル

</div>

**最初に確認する場所**は、各ユーザーストーリーのフェーズの最後にある Checkpoint（動作を確認する区切り）である。そこに書かれた動作を、そのフェーズまでのタスクだけで確認できるかどうかを見る。

## 13.7 checklist のテンプレート

checklist-template.md は、要件の書き方を確認する項目を並べるためのもので、実装のテスト項目を書くものではない。例のチェックリストの項目を、実装のテストと比べると、次の違いがある。

<div class="fig fig-compare" markdown>

| 実装のテストで確認すること | チェックリストで確認すること |
| --- | --- |
| 例外応答（要求を処理できないときに EM-300 が返す応答）を受けた後も、接続が維持されるか | 例外応答を受けた後に、接続を維持するか閉じるかが、要件に書かれているか（例の項目 CHK008） |

</div>

要件に書かれていなければ、実装の動作が正しいかどうかを判断できない。そのため、実装の前に、要件の抜けをチェックリストの項目で見つける。

テンプレートの欄は、分類の見出しと、CHK001 から番号を付けた項目で、どちらもプロンプトで伝えた観点に沿って埋まる。例では「通信の異常時」を観点として伝え、「例外応答」「応答なし」「切断」などの分類ができた。

**最初に確認する場所**は、未チェックの項目である。項目はすべて未チェックで作成され、要件が十分に書かれていると人が判断したものだけを `[x]` にする（[8.3](08-quality.md#83-checklist)）。

## 13.8 テンプレートの変更

どの機能の文書にも同じ欄を足したいときは、テンプレートを変更する。例えば、ROM と RAM の使用量をすべての計画に書かせたいときは、plan-template.md の Technical Context に、その欄を足す。

<div class="fig fig-flow vertical" markdown>

1. **複製する**：`.specify/templates/` のテンプレートを、同じ名前で、上書き用のフォルダ `.specify/templates/overrides/` に置く
2. **編集する**：複製したファイルに、欄を足す
3. **コマンドを実行する**：次に作成する文書から、複製したファイルが使われる

</div>

コマンドは overrides フォルダのファイルを先に探し、あれば元のテンプレートの代わりに使う[^3]。元のファイルを直接編集しないのは、Spec Kit を初期化し直すと、置き換えられることがあるためである[^4]。

欄を足すのではなく、「動的メモリを使わない」のように、開発で守る決まりを足したいときは、テンプレートではなく constitution に書く（[4章](04-constitution.md)）。

<div class="key-message" markdown>

最初は、テンプレートを**変更せずに**使い、次の順に進める。

1. 例の [spec-template.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/.specify/templates/spec-template.md) と [spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を並べて開き、空欄がどう埋まったかを見る。
2. 自分のプロジェクトで機能追加を1つ選び、`/speckit-specify` を実行する。導入と constitution の作成がまだなら、先に[3章](03-setup.md)と[4章](04-constitution.md)の手順を行う。
3. 作成された spec.md を、**Assumptions** から確認する。

</div>

[^1]: テンプレートの原文は、[templates（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)にある。この章は、Spec Kit v1.5.1 のテンプレートをもとにしている。`/speckit-plan` が plan.md と一緒に作成する research.md（設計の判断とその理由）などには、テンプレートがなく、書く内容は[plan のコマンドの定義](https://github.com/github/spec-kit/blob/main/templates/commands/plan.md)で決められている
[^2]: [constitution のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
[^3]: 複数のプロジェクトで同じ変更を使うときは、プリセット（テンプレートとコマンドの内容を上書きする仕組み）にする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^4]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
