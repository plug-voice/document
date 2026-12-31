# 10. テンプレート

この章を読むと、Spec Kit の5つのテンプレートがそれぞれ何の文書になるかと、作成された文書のどこを確認すればよいかがわかる。

## 10.1 役割

テンプレートは、見出しと記入欄だけが書かれた、文書のひな形である。記入欄を埋めるのは、コマンドを実行した AI エージェントで、人は、埋められた内容を確認する[^1]。

<div class="fig fig-map" markdown>

| テンプレート | コマンド | 作成される文書 |
| --- | --- | --- |
| `constitution-template.md` | `/speckit-constitution` | `constitution.md`<br>プロジェクトの原則 |
| `spec-template.md` | `/speckit-specify` | `spec.md`<br>何を、なぜ作るか |
| `plan-template.md` | `/speckit-plan` | `plan.md`<br>どう実現するか |
| `tasks-template.md` | `/speckit-tasks` | `tasks.md`<br>どの順に作業するか |
| `checklist-template.md` | `/speckit-checklist` | `checklists/` のファイル<br>要件の書き方の確認項目 |

</div>

記入欄は `[ ]` で囲まれている。たとえば、spec.md の機能要件の欄は、次のように埋められる。

```markdown title="テンプレート"
- **FR-002**: System MUST [specific capability, e.g., "validate email addresses"]
```

```markdown title="例の spec.md"
- **FR-002**: アプリケーションは、電圧を 0.1 V の分解能で読み出せなければならない。
```

本文を日本語で書かせても、主な見出しは英語のまま残る。ただし、見出しはどの機能でもほぼ同じなので、意味を一度知っておけば、次の機能の文書も同じように読める。10.2 からは、見出しの意味と、確認するところを、テンプレートごとに説明する。

## 10.2 constitution のテンプレート

constitution のテンプレートには、原則の記入欄が5つあるが、原則の数を5つに合わせる必要はない[^2]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles<br>（原則） | 必ず守る決まり | II. 動的メモリを使わない |
| `[SECTION_2_NAME]`<br>`[SECTION_3_NAME]`<br>（追加の節） | 技術の制約や開発の進め方など、原則とは別に書いておくこと | 現時点で原則に含めない決まり |
| Governance<br>（運用の決まり） | constitution を改訂する手順 | 改訂したら、バージョンと最終改訂日を更新する |

欄を埋めるために、守れていない決まりまで原則にすると、以降の計画と分析で、役に立たない指摘が増える（4.3）。例の原則も5つだが、欄の数に合わせたのではない。README.md の決まり7項目から、コードで守られている5項目だけを選んだ結果である。追加の節も、2つのうち1つしか使っていない。

確認では、書かれた原則を1つずつ読み、今のコードで守られているか、チームで採用を決めたものかを確かめる。

## 10.3 spec のテンプレート

spec.md では、ユーザーストーリーが、1つずつ単独で動作を確かめられる単位に分かれているかを確認する。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>（利用の場面と確認） | ユーザーストーリーと、その優先度、確かめ方 | US1 計測値の読み出し（P1） |
| Edge Cases<br>（境界と異常） | 境界の値や、異常時の振る舞い | 応答の一部しか 500 ms 以内に届かないときは、無応答として扱う |
| Requirements<br>（要件） | 機能が満たすこと | FR-002 電圧を 0.1 V の分解能で読み出せる |
| Success Criteria<br>（成功基準） | 完成したかどうかを測れる基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions<br>（前提） | AI エージェントが置いた前提と、対象外のこと | 対象の EM-300 は1台 |

単独で確かめられるかどうかは、ユーザーストーリーごとにある Independent Test（単独での確かめ方）の欄でわかる。

```markdown
### User Story 1 - 計測値の読み出し (Priority: P1)

**Independent Test**: EM-300 または仕様どおりに動く模擬サーバーを相手に読み出しを実行し、返ってきた値が期待値と一致することを確認する。
```

この US1 は、ほかのストーリーがなくても、値を読み出して正しいかどうかを確かめられる。もし「要求を送る」と「応答を値に直す」の2つのストーリーに分かれていたら、両方を実装するまで、正しい値を読み出せるかどうかがわからない。

タスクはユーザーストーリーごとにまとめられるので（10.5）、ここでの分け方が、実装の途中で動作を確かめられる区切りになる。

## 10.4 plan のテンプレート

plan.md では、Technical Context（技術的な前提）が、自分のプロジェクトの実際の環境と合っているかを確認する。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary<br>（概要） | 何を、どの方法で作るか | `tcp_port.h` の上に、Modbus TCP クライアントを実装する |
| Technical Context<br>（技術的な前提） | 言語、依存するもの、テストの方法、制約など | C11、動的メモリ禁止 |
| Constitution Check<br>（原則の確認） | 計画が原則に合っているか | II. 動的メモリを使わない：合格 |
| Project Structure<br>（ファイル構成） | 追加、変更するファイル | `src/modbus_client.c` を新規に作成する |
| Complexity Tracking<br>（違反の理由） | 原則に違反する計画にするときの、その理由 | 違反なし |

テンプレートの記入例は、FastAPI や iOS など、Web やモバイルのものが多い。組み込みのプロジェクトでは、例の plan.md のように、自分たちの環境に置き換わっている必要がある。

<div class="fig fig-anno" markdown>

```markdown title="例の plan.md（抜粋）"
**Language/Version**: C11（`-std=c11 -Wall -Wextra -Werror`、既存 Makefile のとおり）
**Primary Dependencies**: `src/tcp_port.h` のみ
**Testing**: `tests/test.h` の最小マクロ。`make test` で `tests/test_*.c` を実行
**Constraints**: 動的メモリ禁止
```

`Language/Version`
:   言語とその版。コンパイラのオプションも、今の Makefile と合っているか

`Primary Dependencies`
:   使うライブラリやモジュール。使えないものが入っていないか

`Testing`
:   テストの方法。今あるテストの仕組みを使っているか

`Constraints`
:   制約。メモリや応答時間など、機器の制約が抜けていないか

</div>

後のタスクとコードは、この前提をもとに作成される。たとえば Testing が実機でのテストだけになっていると、PC で実行できる単体テストが、タスクに入らないおそれがある。違いを見つけたら、tasks に進む前に修正を依頼する。

## 10.5 tasks のテンプレート

tasks.md では、ユーザーストーリーのフェーズごとに、動作を確かめられる区切りがあるかを確認する。

| フェーズ | 書かれること | 例 |
| --- | --- | --- |
| Setup<br>（下準備） | プロジェクトの準備 | テスト用のスタブを作る |
| Foundational<br>（全体の前提） | どのストーリーを実装するにも、先に必要なもの | 接続と送受信の共通処理を作る |
| User Story<br>（ストーリーの実装） | ストーリーごとに1フェーズ | US1 計測値の読み出し |
| Polish<br>（仕上げ） | 複数のストーリーにまたがる確認と整理 | 警告なしでビルドでき、全テストが通ることを確かめる |

区切りは、フェーズの終わりの Checkpoint に書かれている。例の US1 のフェーズは、次のように終わる。

```markdown
**Checkpoint**: US1 だけで計測値の読み出しが動き、単独でテストできる（MVP）
```

MVP は、それだけで役に立つ最小の機能のことである。例では、US2 の計測周期の読み書きも、US1 で作った応答の解析処理を使う。US1 の Checkpoint で止まって確かめれば、解析処理の誤りを US2 に持ち込まずに直せる。

それぞれのタスクが、どのストーリーのために、どのファイルを変えるのかは、タスクの行の記号でわかる。

<div class="fig fig-anno" markdown>

```markdown title="例の tasks.md（抜粋）"
- [ ] T009 [P] [US1] `tests/test_modbus_frame.c` を作る
```

`T009`
:   タスクの番号

`[P]`
:   ほかのタスクと並行して進められる（Parallel）。変更するファイルが別で、終わっていないタスクに依存しない

`[US1]`
:   対応するユーザーストーリー。US1 は、spec.md の User Story 1

</div>

## 10.6 checklist のテンプレート

チェックリストの `[x]` は、要件が十分に書けていると、人が判断した印である。実装が終わった印ではない。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Purpose<br>（目的） | 何を確認するためのチェックリストか | 通信の異常時の要件が、もれなく、あいまいさなく書かれているかを確認する |
| `[Category 1]` など<br>（分類） | 確認項目のまとまり | 応答なし |
| Notes<br>（注意） | 印の付け方 | 基準を満たしていると確認できたときだけ `[x]` にする |

tasks.md にも同じ形のチェック欄があるので、混同しやすい。

<div class="fig fig-compare" markdown>

| tasks.md の `[X]` | チェックリストの `[x]` |
| --- | --- |
| タスクの実装が終わった | 要件が十分に書けている |
| AI エージェントが、implement で付ける | 人が、要件を読んで付ける |
| T012 `modbus_client_read_measurements` を実装する | CHK011 500 ms の起点と終点が定義されているか |

</div>

implement は、未チェックの項目があると、続行するかどうかを尋ねる（8.3）。要件を読まずに印を付けると、この確認が働かず、待ち時間をいつから数えるかが決まっていないような要件のまま、実装に進んでしまう。

<div class="key-message" markdown>

テンプレートの記入欄は AI エージェントが埋め、人は、文書ごとに決まった**確認するところ**を見る。

最初に、例の [spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、10.3 の表の見出しを探して読む。次に、自分のプロジェクトで `/speckit-specify` を実行し、作成された spec.md の **Independent Test** で、単独で確かめられるストーリーになっているかを確認する。

</div>

[^1]: テンプレートは、初期化で `.specify/templates/` に追加される。原文は [templates（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)にある。最初は変更せずに使い、見出しなどを変えたくなったら、[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)を読む
[^2]: [constitution のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/constitution.md)
