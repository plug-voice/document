# 5. 記法

見出しと番号を決めても、要件の文そのものが曖昧なら、AI は推測で補う。要件と受け入れ基準の文、図、決まっていないことの書き方を決めておく。

## 5.1 要件の文

要件は、どの条件で、何が、どう動くのかを、1文に書く。「速やかに」「低いとき」のような曖昧な語は、数値と単位に書き直す。

<picture>
  <source media="(max-width: 600px)" srcset="img/rewrite-narrow.png 2x">
  <img src="img/rewrite.png" alt="悪い例：「水位が低いときは、速やかにポンプを停止する。」。良い例：FR-001「ポンプの運転中に、水位が水位下限値以下の状態が 3 秒続いたとき、ポンプ制御タスクは、ポンプを停止する。」、AC-001（FR-001）「ポンプの運転中に、水位 150 mm の通知が 30 回続いた場合、ポンプが停止する。」、FR-004「[要確認：空運転異常からの復帰を、水位の回復による自動の復帰にするか、操作パネルでの解除の操作にするか]」。良い例は、条件、主語、動作を書き、数値と単位で確認でき、決まっていないことに印を付けている">
</picture>

FR-001 は、条件、主語、動作の順に書いている。

| 部分 | FR-001 の記述 |
| --- | --- |
| 条件 | ポンプの運転中に、水位が水位下限値以下の状態が 3 秒続いたとき、 |
| 主語 | ポンプ制御タスクは、 |
| 動作 | ポンプを停止する。 |

「水位下限値」と「ポンプ制御タスク」は、用語集 `docs/glossary.md` で定義した語である。要件には、用語集の語をそのまま使う。

```markdown
| 用語 | 意味 | コードでの名前 |
| --- | --- | --- |
| 水位下限値 | 空運転の判定に使う水位のしきい値。150 mm | `LEVEL_LOW_MM` |
| ポンプ制御タスク | ポンプの運転と停止を決めるタスク | `pump_task` |
```

## 5.2 受け入れ基準

受け入れ基準は、テストで確認できるように、入力と結果を数値で書く。AC-001 は、ポンプが停止する場合である。AC-002 は、30 回に届く前に水位が戻り、停止しない場合である。

```markdown
- **AC-001**（FR-001）：ポンプの運転中に、水位 150 mm の通知が 30 回続いた場合、ポンプが停止する。
- **AC-002**（FR-001）：水位 150 mm の通知が 29 回続いた後に、水位 151 mm の通知があった場合、ポンプは停止しない。
```

水位は 100 ms 周期で通知されるので、30 回続いたことを、要件の 3 秒とみなす。この対応は、`spec.md` の「前提」に書いている。

## 5.3 図

図は、Mermaid で書く。Mermaid は、図をテキストで書く記法で、Markdown の中に直接書ける。作図ツールのファイルは、座標やスタイルの情報が多く、AI が要素のつながりを読み取りにくい。Mermaid には、要素とそのつながりだけを書く。

<picture>
  <source media="(max-width: 600px)" srcset="img/drawio-mermaid-narrow.png 2x">
  <img src="img/drawio-mermaid.png" alt="同じ遷移を書いた、draw.io のファイルと Mermaid の例。draw.io のファイルは XML で、座標とスタイルの情報が多い。Mermaid は「正常 --> 空運転異常」のように、要素のつながりを書く">
</picture>

`pump-controller` の `plan.md` は、状態遷移を次のように書き、遷移の条件に要件の番号を添えている。

```text
stateDiagram-v2
    [*] --> 正常
    正常 --> 空運転異常 : 運転中に、水位下限値以下の通知が30回続く（FR-001）
    空運転異常 --> 空運転異常 : 運転の指令を受けても運転しない（FR-003）
```

レンダリングすると、次の図になる。

```mermaid
stateDiagram-v2
    [*] --> 正常
    正常 --> 空運転異常 : 運転中に、水位下限値以下の通知が30回続く（FR-001）
    空運転異常 --> 空運転異常 : 運転の指令を受けても運転しない（FR-003）
```

## 5.4 未確定箇所

決まっていないことには、未確定の印を付ける。何も書かずにおくと、AI は推測で埋める。`pump-controller` では、要件の文の代わりに `[要確認：…]` と書き、「未確定箇所」の表に、決める人と期限を書いている。

```markdown
- **FR-004**：[要確認：空運転異常からの復帰を、水位の回復による自動の復帰にするか、操作パネルでの解除の操作にするか]

## 未確定箇所

| 番号 | 内容 | 決める人 | 期限 |
| --- | --- | --- | --- |
| FR-004 | 空運転異常からの復帰の方法。電源を入れ直したときの扱いを含む | 製品企画の担当 | 設計レビューまで |
```

印の残っている要件を推測で実装することは、`pump-controller` の `AGENTS.md` で禁止している。

<div class="key-message" markdown>

要件は、条件と動作を決まった**順**で1文に書き、数値と単位で確認できるようにする。図は Mermaid で書き、決まっていないことは**印**を付けて残す。

</div>

## 5.5 もとにした実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 条件、主語、動作を1文に書く | Kiro は、EARS という記法で要件を書く[^1]。`WHEN 条件 THE SYSTEM SHALL 動作` の形で、条件と動作を1文に書く |
| 主語に用語集の語を使う | Kiro の公式リポジトリの要件は、用語集で定義した `Issue_Manager` を主語にしている[^2] |
| 受け入れ基準を、確認できる条件として書く | Spec Kit は、前提、操作、結果を、`Given`、`When`、`Then` の順に書く[^3]。DS-930 は、「〜の場合、〜となる」の形式で書くとしている[^4] |
| 曖昧な語を書き直す | IPA は、文脈によって解釈が変わる表現として、「速やかに」「必要に応じて」「適切に」を挙げている[^5]。「システムは使いやすいこと。」を、画面、条件、表示する内容を書いた文に直す例も示している[^6] |
| 図を Mermaid で書く | JCB は、AI が draw.io の図のつながりを正しく読み取れないことがあったので、設計の図を Mermaid に移した[^7] |
| 決まっていないことに印を付ける | Spec Kit は、要件の文の中に `[NEEDS CLARIFICATION: 質問]` と書く[^3]。アジアクエストは、AI への指示に、不明な情報には `（要確認）` と書き、推測で補わないことを入れている[^8]。DS-930 も、決まっていないことは未確定と書くとしている[^9] |

</div>

[^1]: [Feature Specs（Kiro Docs）](https://kiro.dev/docs/specs/feature-specs/)。EARS は Easy Approach to Requirements Syntax の略
[^2]: [kirodotdev/Kiro の .kiro/specs/github-issue-automation/requirements.md（GitHub）](https://github.com/kirodotdev/Kiro/blob/main/.kiro/specs/github-issue-automation/requirements.md)
[^3]: [spec-template.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)。2026年12月の v1.5.1
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.2.3「要件定義フェーズ」の「受入基準の作成」のプロンプト例
[^5]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 4.6「言語の違いを吸収する要求定義」。2026年12月の Version 1.0.1
[^6]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 2.4「要求仕様化」
[^7]: [AI駆動開発に向けた作図ツールの見直し〜draw.ioからMermaidへの移行検証と実践〜（JCB Tech Blog）](https://tech.jcblab.jp/entry/2026/12/11/090000)。2026年12月。全体のアーキテクチャ図だけは、人が draw.io で管理している。
[^8]: [脱Excel！生成AI(Github Copilot)を活用した詳細設計の効率化術（アジアクエスト Tech Blog）](https://techblog.asia-quest.jp/202605/excel-to-markdown-detailed-design-with-githubcopilot)。2026年6月。AI に詳細設計書を作成させるフォーマットの「作成ルール」
[^9]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」。Office 文書の留意点として書かれている
