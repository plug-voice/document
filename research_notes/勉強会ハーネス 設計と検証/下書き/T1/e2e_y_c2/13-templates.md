# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートが、それぞれどの文書のひな形で、作成された文書のどこを確認すればよいかがわかる。

## 13.1 役割

Spec Kit は、AI エージェントに実装を任せる前に、仕様や計画を文書にまとめるツールである（1章）。テンプレートはその文書のひな形で、書く項目と順序を決めている。

空欄を埋めるのは、人ではなく AI エージェントである。人がコマンドを実行すると、AI エージェントがテンプレートを読み込み、プロジェクトの内容で空欄を埋めて、文書を作成する[^1]。

<div class="fig fig-map" markdown data-title="5つのテンプレートと、作成される文書">

| テンプレート | 実行するコマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | **constitution.md**<br>プロジェクトの原則 |
| `spec-template.md` | `/speckit-specify` | **spec.md**<br>何を、なぜ作るか |
| `plan-template.md` | `/speckit-plan` | **plan.md**<br>どう実現するか |
| `tasks-template.md` | `/speckit-tasks` | **tasks.md**<br>どの順に作業するか |
| `checklist-template.md` | `/speckit-checklist` | **checklists/ の中のファイル**<br>要件の書き方の確認項目 |

</div>

どの機能の文書も同じ項目が同じ順に並ぶので、読む人は、確認したい内容をいつも同じ見出しの下で探せる。

テンプレートはこの5つがすべてで、Spec Kit を初期化すると、`.specify/templates/` に追加される。

## 13.2 読み方

テンプレートは英語で書かれているが、空欄と説明の2つを見分ければ読める。次は、constitution のテンプレートの一部である。

<div class="fig fig-anno" markdown>

```markdown
### [PRINCIPLE_2_NAME]
<!-- Example: II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
```

`[PRINCIPLE_2_NAME]`、`[PRINCIPLE_2_DESCRIPTION]`
:   空欄。`[ ]` の中の語は、ここに書く内容を表す。この例では、2つ目の原則の名前と説明

`<!-- Example: … -->`
:   AI エージェントに向けた例や指示。文書に残す必要はない

</div>

この部分から、例のプロジェクトでは、次の原則が作成された。例は、電力計のゲートウェイ `meter-gateway` に、電力計 EM-300 と通信する Modbus TCP クライアントを追加するプロジェクトである（3.1）。

```markdown
### II. 動的メモリを使わない
`malloc`、`free` などの動的メモリ確保を使ってはならない（MUST NOT）。
`src/` と `tests/` に動的メモリの呼び出しはない。
```

テンプレートの例は、機能をコマンドラインから使えるようにするという原則だが、例のプロジェクトでは README.md の「開発の決まり」をもとに原則を作成したので、残っていない。13.3 からは、テンプレートを1つずつ、この例で説明する。

## 13.3 constitution

constitution のテンプレートは、どの機能でも守る原則と、その原則を改訂する手順を書くためのひな形である[^2]。

| 見出し | 書かれること | 例のプロジェクトの内容 |
| --- | --- | --- |
| Core Principles | 守る原則 | 動的メモリを使わない、エラーは戻り値で返す、など5つ |
| [SECTION_2_NAME]<br>[SECTION_3_NAME] | 原則のほかに決めておくこと。見出しもプロジェクトで決める | 現時点で原則に含めない決まり |
| Governance | 原則を改訂する手順 | 実際に守られていることを確認してから、原則を追加する |

原則の空欄は5つあるが、5つに合わせる必要はない。空欄を埋めるために守れない原則を足すと、後の計画と分析で、役に立たない指摘が増える[^3]。例のプロジェクトでも、新しい決まりを足さないために、[SECTION_3_NAME] の節を設けなかった。

作成された constitution.md では、守っていない原則や、採用を決めていない原則が入っていないかを確認する。

## 13.4 spec

spec のテンプレートは、機能の仕様を、利用者から見た動作で書くためのひな形である[^4]。

| 見出し | 書かれること | 例のプロジェクトの内容 |
| --- | --- | --- |
| User Scenarios & Testing | 利用者がしたいこと（ユーザーストーリー）と、異常時などの動作 | 計測値の読み出し、計測周期の読み書き、失敗の原因の区別 |
| Requirements | 機能が満たす要件 | 500 ms 以内に応答の全体を受信できないときは、「応答なし」であることを知らせる |
| Success Criteria | 完成したと判断するための、測れる基準 | 計測周期に書き込んだ値を読み戻すと、境界値（100、1000、10000）で一致する |
| Assumptions | プロンプトに書かれていない点について、AI エージェントが置いた前提 | 対象の EM-300 は1台 |

このテンプレートは、ユーザーストーリーに P1、P2 のような優先度を付け、1つだけ実装しても役に立ち、単独でテストできる大きさに分けるよう求めている。こう分けておくと、重要なものから1つずつ実装し、動作を確認しながら進められる。

例では、「計測値の読み出し」が P1 である。計測周期を変更できなくても、計測値を読み出せれば、それだけで役に立つ。

作成された spec.md では、Assumptions の前提が意図と合っているかを最初に確認し、次に、ユーザーストーリーの分け方と優先度を見る。

## 13.5 plan

plan のテンプレートは、仕様をどう実現するかと、その前提になる技術や制約を書くためのひな形である[^5]。

| 見出し | 書かれること | 例のプロジェクトの内容 |
| --- | --- | --- |
| Summary | 実現方法の要約 | 既存の抽象層 `tcp_port.h` の上に実装する |
| Technical Context | 言語、動作環境、制約などの前提 | C11、動的メモリ禁止 |
| Constitution Check | 計画が原則に合っているかどうか | 5つの原則すべてに合格 |
| Project Structure | 作成、変更するファイルの配置 | `src/modbus_client.c` を新しく作成する |
| Complexity Tracking | 原則に違反するときの、その理由 | 違反なし |

テンプレートの例は Web やモバイルのものが多いが、Technical Context の項目は、組み込みの開発でもそのまま使える。

<div class="fig fig-compare" markdown data-title="Technical Context の項目の例">

| 項目 | テンプレートの例 | 例のプロジェクトの内容 |
| --- | --- | --- |
| Language/Version（言語） | Python 3.11 | C11 |
| Target Platform（動作環境） | Linux server | 実機と PC |
| Constraints（制約） | 100 MB 未満のメモリ | 動的メモリ禁止、応答の待ち時間は 500 ms |

</div>

タスクとコードは、この前提をもとに作成される。作成された plan.md では、Technical Context が実際の開発環境や製品の制約と合っているかを最初に確認する。

## 13.6 tasks

tasks のテンプレートは、作業を、ユーザーストーリーごとのフェーズに分けて並べるためのひな形である[^6]。

<div class="fig fig-flow" markdown data-title="tasks.md のフェーズの順序">

1. **Setup**：下準備
2. **Foundational**：全部のストーリーの前提になる作業
3. **User Story**：1つのストーリーに1フェーズ
4. **Polish**：仕上げ

</div>

作業を「ヘッダーを全部」「実装を全部」のように種類で分けると、最後まで終わらないと動作を確認できない。ストーリーごとに分ければ、1つのフェーズが終わるたびに、動作を確認できる。例では、最初のストーリー「計測値の読み出し」のフェーズが終わった時点で、計測値の読み出しだけをテストできる。

タスクの書き方も、テンプレートで決まっている。次は、例の tasks.md のタスクの、最初の部分である。

<div class="fig fig-anno" markdown>

```markdown
- [X] T009 [P] [US1] `tests/test_modbus_frame.c` を作る
```

`[X]`
:   実装が終わった印。作成された時点では `[ ]` で、implement が終わったタスクに付ける

`T009`
:   タスクの番号

`[P]`
:   ほかのタスクと並行して進められる印（Parallel）

`[US1]`
:   対応するユーザーストーリー。US1 は「計測値の読み出し」

`tests/test_modbus_frame.c`
:   変更するファイル

</div>

作成された tasks.md では、どのユーザーストーリーにもフェーズがあり、フェーズが終わるごとに動作を確認できるかを見る。

## 13.7 checklist

checklist のテンプレートは、spec.md などの要件が、もれなく、あいまいさなく書かれているかを確認する項目のひな形である[^7]。コードの動作を確認するテスト項目ではない。

次は、「通信の異常時の要件」を確認するために作成した、例の項目である。

<div class="fig fig-anno" markdown>

```markdown
- [x] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。[Clarity, Spec §Edge Cases, Clarifications]
  - 解決: 起点は要求の送信完了（FR-010）。終点は応答の全体の受信完了。
```

`[x]`
:   要件の書き方に問題がないと、人が判断した印。作成された時点では `[ ]`

`CHK011`
:   項目の番号

`[Clarity, Spec §Edge Cases, Clarifications]`
:   確認の観点と、確認する箇所。Clarity は、明確に書かれているかどうか

`解決`
:   確認の結果、要件をどう直したかの記録

</div>

500 ms をいつから数えるかが決まっていないと、実装のしかたによって待ち時間が変わる。この項目で、起点が書かれていないことが実装の前にわかり、要件を直せた。

同じチェックの印でも、tasks.md では「実装が終わった」、checklist では「要件を確認した」を表す。checklist では、人が項目ごとに要件を読み、問題がなければ `[x]` を付け、問題があれば要件を直す。

## 13.8 差し替え

最初は、標準のテンプレートのまま使う。何度か使って、同じ内容を毎回書き足していることに気づいたら、テンプレートを差し替える。

例えば、plan.md に、メモリの使用量の上限を毎回書きたいとする。plan のテンプレートを、差し替え用のフォルダ `.specify/templates/overrides/` にコピーする。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/plan-template.md .specify/templates/overrides/
```

コピーしたファイルの Technical Context に、項目を1行足す。

```markdown
**Memory Budget**: [RAM と ROM の使用量の上限]
```

同じ名前のファイルが `overrides/` にあると、元のテンプレートの代わりに使われるので、次に作成する plan.md から、この項目が入る[^8]。元のファイルは標準のまま残るので、`overrides/` のファイルを削除すれば、標準に戻せる。

複数のプロジェクトで同じ形にそろえたいときは、テンプレートをまとめて配布できるプリセットを使う[^9]。

## 13.9 最初にすること

標準のテンプレートのまま、次の順に試す。

1. 公開している例で、[spec のテンプレート](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/.specify/templates/spec-template.md)と、[作成された spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を並べて開き、空欄がどう埋まったかを見る。インストールは要らない。
2. 自分のプロジェクトに Spec Kit を導入し（[3章](03-setup.md)）、`/speckit-constitution` で原則を作成する（[4章](04-constitution.md)）。
3. ほかの変更と切り離してレビューできる機能追加を1つ選んで `/speckit-specify` を実行し（[5章](05-specify.md)）、作成された spec.md を、Assumptions から確認する。

<div class="key-message" markdown>

テンプレートは文書の**ひな形**で、AI エージェントが空欄を埋める。人は、テンプレートを**標準のまま**使って最初の spec.md を作成し、**Assumptions** の前提が意図と合っているかを確認する。

</div>

[^1]: [コマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates/commands) ／ [テンプレート（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [How to adopt Spec Kit in an existing project（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/existing-projects.html)
[^4]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^5]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^6]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^7]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^8]: 例のプロジェクトのコピーで、この項目を足したテンプレートを `overrides/` に置き、`/speckit-plan` が使うスクリプト `setup-plan.sh` を実行して、作成された plan.md に項目が入ることを確かめた
[^9]: [How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
