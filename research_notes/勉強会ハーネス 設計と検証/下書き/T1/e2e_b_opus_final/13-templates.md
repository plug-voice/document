# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートから、それぞれどの文書が作成され、そこに何が書かれ、人が何をすればよいかがわかる。

## 13.1 役割

Spec Kit は、AI エージェントに実装を任せる前に、仕様や計画を文書にまとめるためのツールである（[1章](01-sdd.md)）。テンプレートは、その文書のひな形で、見出しと、内容を入れる角かっこ `[ ]` が書かれている。

GitHub Copilot のチャットで `/speckit-specify` などのコマンドを実行すると、AI エージェントが角かっこを内容に置き換えて、文書を作成する。人がテンプレートに記入することはない。

<div class="fig fig-map" markdown data-title="テンプレートと、例のプロジェクトで作成された文書">

| テンプレート | 作成された文書 |
| --- | --- |
| `# [PROJECT_NAME] Constitution` | `# meter-gateway Constitution` |
| `### User Story 1 - [Brief Title] (Priority: P1)` | `### User Story 1 - 計測値の読み出し (Priority: P1)` |
| `**Language/Version**: [e.g., Python 3.11, Swift 5.9, Rust 1.75 or NEEDS CLARIFICATION]` | `**Language/Version**: C11（以下略）` |

</div>

`Constitution` はプロジェクトの原則、`User Story` は機能を使う場面、`Priority` は優先度のことである。`NEEDS CLARIFICATION` は、決まっていないことの印である。

どの機能を追加するときも、同じ見出しの文書が作成されるので、見出しの意味を一度覚えれば、次の機能でも同じ所を確認すればよい。

この章の例は、電力計 EM-300 と通信する Modbus TCP クライアントを、既存の C のプロジェクト `meter-gateway` に追加したときの文書である（[3.1](03-setup.md)）。

## 13.2 5つのテンプレート

テンプレートは5つあり、それぞれを使うコマンドが決まっている[^1]。

<div class="fit-narrow" markdown>

| テンプレート | 使うコマンド | 作成される文書 |
| --- | --- | --- |
| constitution-template.md | `/speckit-constitution` | constitution.md：プロジェクトの原則 |
| spec-template.md | `/speckit-specify` | spec.md：何を、なぜ作るか |
| plan-template.md | `/speckit-plan` | plan.md：どう実現するか |
| tasks-template.md | `/speckit-tasks` | tasks.md：どの順に作業するか |
| checklist-template.md | `/speckit-checklist` | checklists/ のファイル：要件の書き方の確認項目 |

</div>

constitution は最初に1回、spec、plan、tasks は機能ごとに作成する。checklist は、必要なときだけ作成する。

テンプレートは、Spec Kit を導入すると `.specify/templates/` に入る。

## 13.3 constitution のテンプレート

constitution.md は、コードの書き方やテストの方針など、どの機能でも守る原則を書く文書である[^2]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Core Principles | 守る原則 | II. 動的メモリを使わない |
| Governance | 原則を変えるときの手順 | 変更したら、バージョンと最終改訂日を更新する |

テンプレートには原則を書く枠があるだけなので、**何を原則にするかは、人がコマンドで伝える**。伝えないと、AI エージェントが README などから推測して書く。

```text
/speckit-constitution README.md の「開発の決まり」に書かれている、このプロジェクトですでに守っている決まりだけを原則にする。新しい決まりは足さない。文書は日本語で書く。
```

例のように「文書は日本語で書く」も原則にすると、以降の文書の本文が日本語になる。見出しの多くは、テンプレートの英語のまま残る。

## 13.4 spec のテンプレート

spec.md は、何を、なぜ作るかを、使う側から見て書く文書である[^3]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing | 使う場面（User Story）と、できたことを確かめる条件 | US1 計測値の読み出し |
| Requirements | 機能の要件 | FR-002 電圧を 0.1 V の分解能で読み出せる |
| Success Criteria | 達成したかどうかを測る基準 | SC-002 書き込んだ計測周期を読み戻すと一致する |
| Assumptions | AI エージェントが置いた前提 | 対象の EM-300 は1台 |

例の US1、FR-002、SC-002 は、それぞれ User Story、要件、基準に付く番号である。

最初に確認するのは、**Assumptions** である。コマンドで伝えなかったことについて、AI エージェントが決めた前提がここに書かれるので、意図と違う内容が入ることがある。

例の Assumptions には、「電力計から応答がない」と判断するまでの待ち時間が、値を決めないまま書かれていた。そこで、人が 500 ms と決めた（[8.2](08-quality.md)）。

## 13.5 plan のテンプレート

plan.md は、spec.md の内容を、どの技術とファイル構成で実現するかを書く文書である[^4]。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary | 実現方法の要約 | `tcp_port.h` の上に、通信する層としない層を作る |
| Technical Context | 言語、依存ライブラリ、テストの方法、制約 | C11、動的メモリは禁止 |
| Constitution Check | 原則に合っているかどうかの判定 | II. 動的メモリを使わない：合格 |
| Project Structure | 作成、変更するファイル | `src/modbus_client.c` を新しく作る |
| Complexity Tracking | 原則に違反するときの、その理由 | 違反なし |

例の `tcp_port.h` は、`meter-gateway` にもとからある、TCP の抽象層のヘッダである（[3.1](03-setup.md)）。

最初に確認するのは、**Technical Context** である。次に実行する `/speckit-tasks` は、ここに書かれた技術をもとにタスクを作る。そのため、書かれた技術が実際の開発環境と違うと、タスクも実際の開発環境に合わないものになる。

テンプレートの記入例は Python や Web サーバーだが、組み込みの開発でも、そのまま使える。例のプロジェクトでは、実装する場所とテストの方法を、人が `/speckit-plan` で伝えた。C11 を使うことは、既存の Makefile に書かれていた。その結果、Technical Context には、C11 を使うことと、通信をスタブに差し替えて `make test` でテストすることが書かれた。

## 13.6 tasks のテンプレート

tasks.md は、実装の作業を、実行する順に並べた文書である[^5]。タスクは、フェーズに分けて書かれる。

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Setup | 下準備 | T003 テスト用のスタブのヘッダを作る |
| Foundational | どの User Story にも必要な土台 | T006 `src/modbus_client.h` を作る |
| User Story 1、2、… | spec.md の User Story ごとの、テストと実装 | T012 計測値を読み出す関数を実装する |
| Polish | 仕上げ | T024 全体をビルドし、すべてのテストを実行する |

最初に確認するのは、**テストのタスクがあるかどうか**である。テンプレートには、テストは任意（OPTIONAL）で、人が求めたときだけタスクにすると書かれているからである。

例では、`/speckit-plan` で単体テストを書くことを伝え、README にも単体テストを書く決まりがあった。作成された tasks.md では、User Story 1 の実装の前に、単体テストのタスクが2件ある。

## 13.7 checklist のテンプレート

checklist は、spec.md の要件に、抜けやあいまいな点がないかを確認するための文書である[^6]。確認する観点が見出しになり、その下に、番号の付いた項目が並ぶ。

```markdown
## 応答なし

- [ ] CHK011 500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか。
```

チェックは、**人が spec.md を読んで付ける**。tasks.md と同じ形のチェックボックスだが、付ける人も意味も違う。

<div class="fig fig-compare" markdown>

| tasks.md のチェック | checklist のチェック |
| --- | --- |
| AI エージェントが付ける | 人が付ける |
| 実装が終わった | 要件が、抜けもあいまいさもなく書かれている |

</div>

チェックのない項目が残っていると、実装を行うコマンド `/speckit-implement` が、実装に進んでよいかどうかを人に尋ねる[^7]。

## 13.8 差し替え

見出しに日本語を添えたいときや、自分のチームに必要な節を足したいときは、テンプレートを差し替える。`.specify/templates/overrides/` に同じ名前のファイルを置くと、標準のテンプレートの代わりに使われる[^8]。

```sh
mkdir -p .specify/templates/overrides
cp .specify/templates/spec-template.md .specify/templates/overrides/
```

コピーしたファイルの見出しを、次のように書き換える。

<div class="fig fig-map" markdown>

| 標準 | 差し替え |
| --- | --- |
| `## Assumptions` | `## Assumptions（前提）` |

</div>

標準のテンプレートは変更しないので、置いたファイルを消せば、元に戻る[^9]。

## 13.9 最初の一歩

テンプレートは、標準のまま使い始める。文書を1つ作成すると、どの見出しが読みにくいか、どの節が足りないかがわかり、差し替えるかどうかを判断できる。

<div class="fig fig-flow vertical" markdown>

1. **例を見る**：[例の spec.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client/spec.md) を開き、13.4 の表と見比べる
2. **導入する**：自分のプロジェクトで、初期化のコマンド `specify init` を実行し、Spec Kit を使えるようにする（[3.2](03-setup.md)）
3. **原則を作る**：`/speckit-constitution` で、すでに守っている決まりと、文書を日本語で書くことを伝える
4. **仕様を作る**：`/speckit-specify` で、追加したい機能を1つ伝える
5. **前提を読む**：作成された spec.md の Assumptions を読み、意図と違う所の修正を AI エージェントに依頼する

</div>

<div class="key-message" markdown>

テンプレートに記入するのは AI エージェントで、人は作成された文書を確認する。まず**標準のテンプレート**のまま `/speckit-specify` を実行し、spec.md の **Assumptions** を読む。

</div>

[^1]: [テンプレートの一覧（github/spec-kit）](https://github.com/github/spec-kit/tree/main/templates)。この章は、v1.5.1 のテンプレートによる
[^2]: [constitution のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/constitution-template.md)
[^3]: [spec.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)
[^4]: [plan.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/plan-template.md)
[^5]: [tasks.md のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)
[^6]: [checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^7]: `/speckit-specify` が作成する `checklists/requirements.md` だけは、AI エージェントがチェックを付ける。[implement のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/implement.md)
[^8]: 複数のプロジェクトで同じテンプレートを使うときは、プリセット（差し替え用のテンプレートやコマンドをまとめて、再利用できるようにしたもの）にする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^9]: 例のプロジェクトをコピーし、`/speckit-specify` がテンプレートを読み込むときに使うスクリプトだけを、そこで実行して確かめた。ファイルを置くと、書き換えた見出しが出力され、消すと、標準の見出しに戻った。AI エージェントで `/speckit-specify` そのものを実行することは、試していない
