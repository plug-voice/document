# 13. テンプレート

この章を読むと、Spec Kit が作成する文書のどこに何が書かれるかと、人が最初に確認する場所がわかる。

## 13.1 5つのテンプレート

テンプレートは、Spec Kit が作成する文書のひな形である。コマンドを実行すると、AI エージェント（GitHub Copilot）がテンプレートの空欄を埋めて、文書を作成する[^1]。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | `constitution.md`<br>プロジェクトの原則 |
| `spec-template.md` | `/speckit-specify` | `spec.md`<br>何を、なぜ作るか |
| `plan-template.md` | `/speckit-plan` | `plan.md`<br>どう実現するか |
| `tasks-template.md` | `/speckit-tasks` | `tasks.md`<br>実装の作業の一覧 |
| `checklist-template.md` | `/speckit-checklist` | `checklists/` のファイル<br>要件の書き方を確認する項目 |

</div>

テンプレートは、プロジェクトで Spec Kit を初期化する（`specify init` を実行して、Spec Kit のファイルを追加する）と、`.specify/templates/` に入る（[3章](03-setup.md)）。人がテンプレートを開いて書き込む必要はない。人がするのは、作成された文書の確認である。

## 13.2 テンプレートの書式

テンプレートは、主に、見出し、AI エージェントへの指示、空欄の3つでできている。次は、`spec-template.md` の一部である。

<div class="fig fig-anno" markdown>

```markdown
### Edge Cases

<!--
  ACTION REQUIRED: The content in this section represents placeholders.
  Fill them out with the right edge cases.
-->

- What happens when [boundary condition]?
```

`### Edge Cases`
:   見出し（境界条件や異常時）。作成された文書にも、英語のまま残る

`<!-- … -->`
:   AI エージェントへの指示。ここでは「適切な境界条件や異常時の例で埋める」と指示している

`[boundary condition]`
:   空欄。この行は「[境界条件] のとき、どうなるか」という意味で、AI エージェントが、空欄を機能に合わせた内容に置き換える

</div>

この資料の例は、電力計の計測値を集めるゲートウェイに、電力計 EM-300 と通信する機能を追加したものである。例の spec.md の Edge Cases には、空欄の行の代わりに、次のような行が書かれている。

```markdown
- 計測周期の読み出し値が 100〜10000 ms の範囲外でも、不正な応答にせず、そのまま返す。
```

見出しはどの機能でもほぼ同じなので、見出しの意味を一度覚えれば、次の機能の文書でも、読む場所がすぐに見つかる。次の節から、テンプレートごとに、見出しの意味と、最初に確認する場所を説明する。

## 13.3 constitution-template.md

constitution.md には、プロジェクトで必ず守る原則が書かれる（[4章](04-constitution.md)）。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles（中心となる原則） | 原則の名前と内容 | II. 動的メモリを使わない |
| Governance（原則の運用） | 原則を改訂するときの決まり | 改訂したら、バージョンと最終改訂日を更新する |

テンプレートには、このほかに、名前も内容も自由に決められる節が2つある。原則の空欄は5つあるが、数は増やしても減らしてもよい[^2]。

**最初に確認する場所は、Core Principles である。** それぞれの原則が、守っているかどうかを判定できる文で書かれているかを見る。`/speckit-plan` を実行すると、AI エージェントは、計画（plan.md）が原則に合っているかを、原則ごとに判定する。原則があいまいだと、この判定ができない。

<div class="fig fig-compare" markdown>

| 判定できない書き方 | 判定できる書き方（例の原則 II） |
| --- | --- |
| メモリは、なるべく節約して使う | `malloc`、`free` などの動的メモリ確保を使ってはならない（MUST NOT） |

</div>

## 13.4 spec-template.md

spec.md には、何を、なぜ作るかが書かれ、使う技術などの実現方法は書かれない（[5章](05-specify.md)）。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing（使い方とテスト） | 利用者から見た使い方（ユーザーストーリー）と、その優先度（P1 が最優先） | 計測値の読み出し（P1） |
| Edge Cases（境界条件や異常時） | 境界条件や異常時の振る舞い | 応答が途中までしか届かないときは、応答なしとして扱う |
| Requirements（要件） | 満たすべき要件。FR-001 のように番号が付く（FR は機能要件） | FR-004 有効電力を 1 W の分解能で、負の値を含めて読み出せる |
| Success Criteria（成功基準） | 完成したかどうかを測る基準。SC-001 のように番号が付く（SC は成功基準） | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions（前提） | 人が `/speckit-specify` で伝えた依頼に書かれていなかった点について、AI エージェントが置いた前提 | 自動再試行は、この機能に含めない |

**最初に確認する場所は、Assumptions である。** 依頼に書かれていない点があっても、AI エージェントは多くの場合、質問せずに前提を置いて先へ進む[^3]。その前提が人の意図と違っていると、後の計画とコードも、意図と違うものになる。

例では、Assumptions に、電力計の応答を待つ時間が「仕様の 200 ms に余裕を加えた固定値」（「仕様」は電力計の通信仕様書のこと）とだけ書かれ、何ミリ秒かは決まっていなかった。人がこれを 500 ms と決めてから、計画に進んだ。

AI エージェントが前提を置けなかった点には、`[NEEDS CLARIFICATION]`（確認が必要）という印が付く。この印があれば、人が答えを決める。

## 13.5 plan-template.md

plan.md には、spec.md の内容をどう実現するかが書かれる（[6章](06-plan.md)）。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary（要約） | 要件と実現方法の要約 | 既存の TCP の抽象層（`tcp_port.h`）の上に、通信の処理を実装する |
| Technical Context（技術的な前提） | 言語、依存するライブラリ、テストの方法、制約など | C11、動的メモリ禁止、`make test` でテストを実行 |
| Constitution Check（原則の確認） | 計画が原則に合っているかの判定 | II. 動的メモリを使わない：合格 |
| Project Structure（ファイル構成） | 追加、変更するファイル | `modbus_client.c` は新規、`tcp_port.h` は変更 |
| Complexity Tracking（複雑さの記録） | 原則に違反する計画を認める理由 | 違反なし |

**最初に確認する場所は、Technical Context である。** テンプレートのこの節の記入例には、FastAPI、PostgreSQL、iOS など、Web やモバイルの開発でよく使うものが多い。動的メモリの禁止のような、組み込み機器でよくある制約は、記入例にない。

そのため、自分のプロジェクトの制約が書かれているかを確かめ、足りなければ、AI エージェントに追加を依頼する。例では、constitution.md の原則にした動的メモリの禁止が、plan.md の制約の欄にも書かれた。

## 13.6 tasks-template.md

tasks.md には、実装の作業（タスク）が、実行する順に書かれる（[7章](07-implement.md)）。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Setup（準備） | 下準備 | テスト用のスタブを作る |
| Foundational（土台） | すべてのユーザーストーリーの前提になる作業 | 要求を送って応答を受け取る、共通の処理を作る |
| User Story 1、2、…（ユーザーストーリー） | ユーザーストーリーごとの作業 | 計測値を読み出す関数を実装する |
| Polish（仕上げ） | 全体の仕上げ | 文書の更新、コードの整理など（テンプレートの記入例） |

タスクは1行に1つで、決まった形で書かれる。次の例の `[P]` と `[US1]` は、当てはまるタスクにだけ付く。

<div class="fig fig-anno" markdown>

```markdown
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る（以下略）
```

`- [ ]`
:   チェック欄。実装が終わると、AI エージェントが `[X]` を付ける

`T009`
:   タスクの番号

`[P]`
:   ほかのタスクと並行して進められることを示す印（P は Parallel の頭文字で、並行の意味）。変更するファイルがほかのタスクと重ならず、先に終わらせておくべきタスクも残っていないときに付く

`[US1]`
:   対応するユーザーストーリー。US1 は、spec.md の User Story 1 を指す

</div>

**最初に確認する場所は、User Story の節にある、テストのタスクである。** テンプレートでは、テストのタスクは任意（OPTIONAL）で、人が求めたときだけ作成される。テストが必要なのにテストのタスクがなければ、次のように依頼して、tasks.md を作り直す。

```text
/speckit-tasks 各ユーザーストーリーに、単体テストのタスクを含める。
```

## 13.7 checklist-template.md

`/speckit-checklist` は、使うかどうかを選べるコマンドで、要件の書き方に抜けやあいまいな点がないかを確認する項目を作成する（[8章](08-quality.md)）。実装したコードの動作を確認する項目ではない。

<div class="fig fig-anno" markdown>

```markdown
- [ ] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。[Clarity, Spec §Edge Cases, Clarifications]
```

`- [ ]`
:   チェック欄。要件が十分に書かれていると判断したら、人が `[x]` を付ける

`CHK011`
:   項目の番号

`500 ms の起点…定義されているか。`
:   要件の書き方についての問い。500 ms は、13.4 の例で決めた、電力計の応答を待つ時間

`[Clarity, Spec §Edge Cases, …]`
:   確認する観点（Clarity は明確さ）と、対象の文書の節（Spec §Edge Cases は spec.md の Edge Cases の節、Clarifications は、同じ spec.md にある、AI エージェントの質問と人の回答を記録した節）

</div>

**最初に確認する場所は、チェックの付いていない項目である。** 項目を1つずつ spec.md と見比べ、問いの答えが書かれていなければ、spec.md を直してからチェックを付ける。例では、上の CHK011 から、500 ms をいつから数えるかが決まっていないとわかり、「要求の送信完了から」と spec.md に書き足した。

このチェックは、実装へ進んでよいかの判断に使われる。チェックの付いていない項目が残っていると、実装のコマンド `/speckit-implement` は、このまま実装に進むかどうかを人に尋ねる[^4]。

## 13.8 テンプレートの差し替え

テンプレートは、最初は標準のまま使う。文書を作成するたびに同じ項目の追加を依頼していると気づいたら、その項目を加えたテンプレートに差し替える。

差し替えるには、元のテンプレートを `.specify/templates/overrides/` に同じ名前でコピーし、コピーしたほうを直す。コマンドは、このフォルダのテンプレートを優先して使う[^5]。

<div class="fig fig-map" markdown>

| 元のファイル（変えない） | コピーして直すファイル（優先される） |
| --- | --- |
| `.specify/templates/`<br>`plan-template.md` | `.specify/templates/overrides/`<br>`plan-template.md` |

</div>

例えば、どの機能でもメモリの使用量の上限を決めておきたいときは、コピーした `plan-template.md` の Technical Context に、次の Memory Budget（メモリの使用量の上限）の行を加える。

```markdown
**Memory Budget**: [RAM と ROM の使用量の上限、または NEEDS CLARIFICATION]
```

元のファイルを直接変えないのは、もう一度初期化したときに、標準の内容に戻されることがあるためである[^6]。`overrides/` のファイルをコミットすれば、チームの全員が同じテンプレートを使える。

## 13.9 最初にすること

まず例の文書で読み方に慣れ、それから自分のプロジェクトで文書を作成する。

<div class="fig fig-flow vertical" markdown>

1. **例の spec.md を読む**：[例の spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、13.4 の表を見ながら Assumptions を読む
2. **原則を作成する**：自分のプロジェクトで Spec Kit を初期化し（[3章](03-setup.md)）、すでに守っている決まりを `/speckit-constitution` で原則にする
3. **spec.md を作成する**：追加したい機能を1つ選び、`/speckit-specify` で、何を、なぜ作るかを伝える
4. **前提を確認する**：作成された spec.md の Assumptions を読み、意図と違う前提があれば修正を依頼する

</div>

<div class="key-message" markdown>

テンプレートの空欄は AI エージェントが埋めるので、人は**作成された文書**を確認する。まず spec.md を1つ作成し、**Assumptions** から読む。

</div>

[^1]: [テンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates) ／ [コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands)
[^2]: [constitution のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
[^3]: [specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^4]: [implement のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)
[^5]: 複数のプロジェクトで同じテンプレートを使うときは、プリセット（テンプレートやコマンドの差し替えをまとめ、ほかのプロジェクトにもインストールできるようにしたもの）にする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^6]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
