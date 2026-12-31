# 13. テンプレート

この章を読むと、Spec Kit の5つのテンプレートからどんな文書が作成されるか、各文書のどこを確認すればよいか、テンプレートをどう変更するかがわかる。

## 13.1 種類

Spec Kit では、AI エージェント（GitHub Copilot など）がコードを書く前に、仕様や設計を文書にする。テンプレートは、その文書のひな形で、次の5つがある。VS Code のチャットか Copilot CLI でコマンドを実行すると、テンプレートをもとに文書が作成される（3.3）。

<div class="fig fig-map" markdown data-title="5つのテンプレートと、作成される文書">

| テンプレート | 実行するコマンド | 作成される文書 |
| --- | --- | --- |
| constitution | `/speckit-constitution` | **constitution.md**<br>プロジェクトの原則 |
| spec | `/speckit-specify` | **spec.md**<br>仕様（何を、なぜ作るか） |
| plan | `/speckit-plan` | **plan.md**<br>設計（どう実現するか） |
| tasks | `/speckit-tasks` | **tasks.md**<br>作業の一覧（どの順に実装するか） |
| checklist | `/speckit-checklist` | **チェックリスト**<br>要件の書き方の確認 |

</div>

constitution.md は、プロジェクトで最初に1回作成する。その後は、機能を追加するたびに、spec.md、plan.md、tasks.md の順に作成し、tasks.md に沿って AI エージェントがコードを書く。チェックリストは、必要なときに作成する。

テンプレートのファイルは、Spec Kit を導入したプロジェクトの `.specify/templates/` にある[^1]。

## 13.2 文書ができるまで

テンプレートに記入するのは、人ではなく AI エージェントである。見出しはそのまま残し、角括弧 `[ ]` の部分を、作る機能に合わせた内容に置き換える[^2]。

この章では、電力計 EM-300 から計測値を読み出す通信ドライバを、既存のファームウェアに追加した例を使う（3.1）。次は、spec のテンプレートの一部である。角括弧の中の英語は、順に「短い題名」「利用者が何をするかを、平易な言葉で説明する」という意味である。User Story（ユーザーストーリー）は、利用者がしたいことを1つずつ書いたもので、Priority は優先度で、P1 が最も高い。

```markdown
### User Story 1 - [Brief Title] (Priority: P1)

[Describe this user journey in plain language]
```

`/speckit-specify` を実行すると、作成された spec.md では、同じ部分が次のようになった。

```markdown
### User Story 1 - 計測値の読み出し (Priority: P1)

アプリケーションは、EM-300 から電圧、電流、有効電力、積算電力量を読み出し、単位の付いた値として受け取る。
```

この例の利用者は、EM-300 の値を必要とするアプリケーションである。User Story のような見出しの語は、英語のまま残るが、どの機能の文書でも同じなので、一度意味を覚えれば、読みたい箇所をすぐに見つけられる。次の節から、文書ごとに見出しの意味を示す。

テンプレートには、英語の説明や記入例も多く書かれている。主に AI エージェントに向けたものなので、読まなくても文書は作成できる。

## 13.3 constitution

constitution.md は、プロジェクトで守る原則を書いた文書である。AI エージェントは、この原則に従って、以降の文書とコードを作成する。

テンプレートにあるのは、原則を書く枠と、英語の記入例だけである。記入例の原則を採用する必要はなく、どんな原則にするかは、自分たちで決めて、コマンドを実行するときに伝える。

<div class="fig fig-map" markdown data-title="テンプレートの枠と、例の constitution.md（抜粋）">

| テンプレート | 例の constitution.md |
| --- | --- |
| `[PRINCIPLE_2_NAME]`<br>原則2の名前 | II. 動的メモリを使わない |
| `[PRINCIPLE_2_DESCRIPTION]`<br>原則2の説明 | `malloc`、`free` などの動的メモリ確保を使ってはならない |
| `[SECTION_2_NAME]`<br>自由に使える節の題名 | 現時点で原則に含めない決まり |

</div>

図の最後の行は、原則のほかに書いておきたいことがあるときに使う節である。例のプロジェクトには、「整数は固定幅の型を使う」という決まりがあったが、既存のコードには `int` が残っていた。守れていない決まりなので原則にはせず、「現時点で原則に含めない決まり」という題名の節を作り、この決まりと、原則にしない理由を書いた。

このように、題名も内容も自分たちで決める節が、テンプレートには2つある。書くことがなければ、省いてよい。例でも、もう1つの節は省いた。この節も含めて、constitution.md の全体は、次の見出しの節でできている。

<div class="fit-narrow" markdown>

| 見出し | 書かれること |
| --- | --- |
| Core Principles（原則） | プロジェクトで守る原則。例では5つ |
| 自分たちで題名を決める節 | 原則のほかに、書いておきたいこと |
| Governance（運用の決まり） | 原則を追加、変更するときの手順 |

</div>

作成された constitution.md では、守れていない決まりが原則に入っていないかを確認する。入っていると、この後に AI エージェントが設計（`/speckit-plan`）や、文書間の矛盾と抜けの分析（`/speckit-analyze`）をするときに、役に立たない指摘が増える（4.3）。

## 13.4 spec

spec.md は、機能の仕様を書いた文書である。何を、なぜ作るかを利用者の視点で書き、どう実現するかは書かない。全体は、次の4つの節でできている。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| User Scenarios & Testing<br>（使い方と確認の方法） | ユーザーストーリー（利用者がしたいことを、1つずつ書いたもの） | 計測値の読み出し |
| Requirements<br>（要件） | 機能が満たすべきこと | 有効電力を、負の値を含めて読み出せる |
| Success Criteria<br>（成功基準） | 目的を達成したと判断する基準 | 書き込んだ計測周期を読み戻すと、一致する |
| Assumptions<br>（前提） | 人が伝えていない点について、AI エージェントが置いた前提 | 対象の電力計は1台 |

</div>

中心になるのは、ユーザーストーリーである。例では、「計測値の読み出し」「計測周期の読み書き」「失敗の原因の区別」の3つに分かれた。1つ目のストーリーには、次の内容が書かれた。EM-300 は、通信ではサーバーとして動作する。図の中の「模擬サーバー」は、EM-300 の代わりに使うサーバーで、EM-300 の仕様どおりに動く。

<div class="fig fig-map" markdown data-title="ユーザーストーリーの項目と、例の spec.md（要約）">

| テンプレート | 例の「計測値の読み出し」 |
| --- | --- |
| **Priority**<br>優先度 | P1（最も高い） |
| **Why this priority**<br>その優先度にした理由 | 計測値を得ることが、この機能の目的である |
| **Independent Test**<br>単独で動作を確認する方法 | 模擬サーバーから値を読み出し、期待値と一致することを確認する |
| **Acceptance Scenarios**<br>受け入れシナリオ（前提、操作、結果） | 電力計の電圧が 100.1 V のとき、電圧を読み出すと、100.1 V を受け取る |

</div>

テンプレートは、ストーリーを1つ実装するたびに動作を確認できるように、機能をストーリーに分けることを求めている。そこで、作成された spec.md では、Independent Test（単独で動作を確認する方法）を読み、ほかのストーリーを実装していなくても、その方法で確認できるかを見る。例えば、計測値の読み出しを確認するのに、計測周期の書き込みも必要だと書かれていたら、ストーリーの分け方を直すよう AI エージェントに依頼する。

## 13.5 plan

plan.md は、spec.md の機能をどう実現するかを書いた、設計の文書である。次の表の「例」の列にある `tcp_port.h` は、既存のコードにある、TCP 通信の抽象層のヘッダファイルである。「クライアント」は、この例で追加する通信ドライバのことで、EM-300 と Modbus TCP で通信する。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Summary<br>（要約） | 実現方法の要約 | 既存の `tcp_port.h` の上に、クライアントを実装する |
| Technical Context<br>（技術的な前提） | 言語、テストの方法、動作環境、制約など | C11 で書く |
| Constitution Check<br>（原則の確認） | 設計が、constitution.md の原則に合っているか | 5つの原則は、すべて合格 |
| Project Structure<br>（ファイルの構成） | 追加、変更するファイル | `modbus_client.c` を追加する |
| Complexity Tracking<br>（原則に違反する理由） | 原則に違反する設計にするときの、その理由 | 違反がないので、記載なし |

</div>

このうち Technical Context は、設計の土台になる。テンプレートの記入例には Python や iOS などが並んでいるが、例の plan.md では、組み込みのプロジェクトに合わせた内容になった。

<div class="fig fig-map" markdown data-title="Technical Context の項目と、例の plan.md（要約）">

| テンプレートの項目と記入例 | 例の plan.md |
| --- | --- |
| **Language/Version**<br>言語と版<br>記入例：Python 3.11 | C11 |
| **Testing**<br>テストの方法<br>記入例：pytest | `make test` で、単体テストを実行する |
| **Target Platform**<br>動作環境<br>記入例：Linux server | 実機と PC |
| **Constraints**<br>制約<br>記入例：<100MB memory | 動的メモリは禁止。応答を待つ時間は 500 ms |

</div>

作成された plan.md では、まず Technical Context を読み、実際のプロジェクトと合っているかを確認する。ここが違っていると、その前提で作られた設計も、それをもとに作成する tasks.md の作業も、実際のプロジェクトに合わなくなる。

## 13.6 tasks

tasks.md は、plan.md の設計を、1つずつ実装できる作業（タスク）に分け、実装する順に並べた文書である。タスクは、フェーズという単位にまとめられる。

<div class="fit-narrow" markdown>

| 見出し | 書かれること | 例 |
| --- | --- | --- |
| Setup<br>（下準備） | 最初に用意するもの | テスト用のスタブを作る |
| Foundational<br>（共通の土台） | どのストーリーにも必要な処理 | 送受信の共通の処理を実装する |
| User Story 1、2、3<br>（ユーザーストーリー） | ストーリーごとの、テストと実装 | 計測値の読み出しを実装する |
| Polish<br>（仕上げ） | 全体の確認と手直し | すべてのテストを実行する |

</div>

ユーザーストーリーは、1つが1フェーズになる。「計測値の読み出し」のフェーズは、次のようになった。図の中の T009 などは、タスクの番号である。

<div class="fig fig-map" markdown data-title="ストーリーのフェーズの項目と、例の tasks.md（要約）">

| テンプレート | 例の「計測値の読み出し」 |
| --- | --- |
| **Goal**<br>このフェーズの目標 | 電圧、電流、有効電力、積算電力量を読み出す |
| **Tests**<br>テストのタスク（求めたときだけ作成される） | T009、T010：単体テストを作る |
| **Implementation**<br>実装のタスク | T011〜T013：読み出しの処理を実装し、テストが通ることを確認する |
| **Checkpoint**<br>フェーズが終わったときの状態 | 計測値の読み出しだけで動き、単独でテストできる |

</div>

Checkpoint は、実装をいったん止めて確認する区切りになる。タスクが多いときは、実装を一度に終わらせず、実装のコマンド `/speckit-implement` にフェーズを指定して、数回に分ける（7.2）。フェーズが終わるたびに、Checkpoint に書かれた状態になったかを確かめてから、次に進む。

## 13.7 checklist

チェックリストは、spec.md などに書かれた要件に、抜けやあいまいな点がないかを、人が確認するための文書である。

例では、電力計から応答がないと判断する条件について、チェックリストを次のように使った。

<div class="fig fig-flow vertical" markdown data-title="チェックが付くまで">

1. **もとの spec.md**：待ち時間は 500 ms と決めていたが、要件には「応答が待ち時間内に得られないときは、『応答なし』であることを知らせる」とだけ書かれていた
2. **チェックリストの項目**：項目は「500 ms の起点（要求の送信完了か、送信開始か）と終点が定義されているか」である。起点が書かれていないので、まだチェックを付けられない
3. **直した spec.md**：起点と終点を加え、「要求の送信完了から 500 ms 以内に応答の全体を受信できないときは、『応答なし』であることを知らせる」とした
4. **チェックを付ける**：起点と終点が、spec.md を読めばわかるようになった

</div>

もとの文のまま実装に進むと、500 ms をいつから数えるかが、実装する人や AI エージェントの解釈で変わってしまう。そのようなあいまいな点を、コードを書く前に見つけるのが、チェックリストの役割である。

チェックを付けるときに見るのは、コードではなく spec.md である。tasks.md にも同じ形のチェックボックスがあるが、チェックの意味は違う。

<div class="fig fig-compare plain" markdown data-title="チェックの意味の違い">

| チェックリスト | tasks.md |
| --- | --- |
| 要件が、はっきり書かれている | タスクの実装が終わった |
| レビューする人が付ける[^3] | 実装した AI エージェントが付ける |
| 例：500 ms の起点と終点が定義されているか | 例：時刻を返す関数の宣言を追加する |

</div>

チェックリストのチェックがすべて付いても、実装が終わったことにはならない。要件を確認し終えて、実装に進めるという意味である。

## 13.8 変更

どの機能の文書にも同じ項目を書かせたいときは、テンプレートを変更する。元のファイルを `.specify/templates/overrides/` に同じ名前でコピーし、コピーしたファイルを変更すると、コマンドは、元のファイルよりも、コピーしたファイルを優先して使う[^4]。元のファイルは Spec Kit が管理しているので、直接は変更しない。

例えば、plan.md に、メモリの使用量の見積もりを毎回書かせたいときは、plan のテンプレートをコピーする。

```text
.specify/templates/
├── plan-template.md        # 元のテンプレート（変更しない）
└── overrides/
    └── plan-template.md    # コピーして、項目を追加する
```

コピーしたファイルの Technical Context に、次の1行を追加する。Memory Budget（メモリの見積もり）が項目の名前で、角括弧の中には、書いてほしい内容を書く。

```markdown
**Memory Budget**: [追加で使う ROM と RAM の見積もり]
```

この後に `/speckit-plan` で新しく作成する plan.md には、この項目が入る[^5]。`overrides/` もコミットすれば、チーム全員が同じテンプレートを使える。

<div class="key-message" markdown>

まず、Spec Kit を導入し（3章）、テンプレートは**変更せず**に、`/speckit-constitution` を実行してから、機能を1つ追加してみる。文書が作成されるたびに、この章の図と表で**見出しの意味**を確かめながら読む。どの機能でも書き足している項目が見つかったら、`overrides/` にコピーしたテンプレートに追加する。

</div>

[^1]: 原文は、[例のプロジェクトのテンプレート](https://github.com/plug-voice/document/tree/main/spec-kit-study/sample/meter-gateway/.specify/templates)で読める。例の文書は、同じプロジェクトの [constitution.md](https://github.com/plug-voice/document/blob/main/spec-kit-study/sample/meter-gateway/.specify/memory/constitution.md) と[機能のフォルダ](https://github.com/plug-voice/document/tree/main/spec-kit-study/sample/meter-gateway/specs/001-em300-modbus-client)にある
[^2]: [specify のコマンドの定義（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/specify.md)
[^3]: `/speckit-specify` が spec.md と一緒に作成する checklists/requirements.md だけは、AI エージェントがチェックを付ける。[checklist のテンプレート（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/checklist-template.md)
[^4]: 複数のプロジェクトで同じ変更を使うときは、プリセット（テンプレートやコマンドを差し替えるために、インストールして使うもの）にする。[How to adapt Spec Kit to your way of working（Spec Kit Documentation）](https://github.github.io/spec-kit/how-to/customization.html)
[^5]: 例のプロジェクトの複製で、`/speckit-plan` が最初に実行するスクリプト `setup-plan.sh` を実行し、作成された plan.md にこの項目が入ることを確かめた。AI エージェントが見積もりを書き込むところまでは、確かめていない
