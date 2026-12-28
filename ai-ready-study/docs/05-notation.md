# 5. 記法

記法は、文や図の書き方の決まりである。要件は条件と動作を1文に書き、図はテキストで書き、不明な点は印を付けて残す。

## 5.1 要件の文

要件は、条件とシステムの動作を決まった語順で1文に書く。Kiro は、この語順を決めた記法の EARS で要件を書く[^1]。

```text
WHEN [condition/event]
THE SYSTEM SHALL [expected behavior]
```

Kiro の公式リポジトリの要件は、用語集で定義した語を主語にしている[^2]。

```markdown
## Glossary

- **Issue_Manager**: The automated system that processes GitHub issues (implemented in TypeScript)

#### Acceptance Criteria

1. WHEN a new issue is created, THE Issue_Manager SHALL analyze the issue title and body using Bedrock_Classifier
```

## 5.2 受け入れ基準

受け入れ基準は、条件と期待する結果を決まった形で書く。

| 出典 | 書き方 |
| --- | --- |
| Spec Kit[^3] | `Given [initial state]`、`When [action]`、`Then [expected outcome]` の順に書く |
| DS-930[^4] | 「〜の場合、〜となる」の形式で、確認できる条件として書く |

## 5.3 曖昧な語

曖昧な語は、誰が読んでも同じ意味になるように、具体的な条件と動作に書き直す。IPA は、文脈によって解釈が変わる表現として「速やかに」「必要に応じて」「適切に」を挙げている[^5]。

表は、IPA の書き直しの例である[^6]。

| 例 | 要件の文 |
| --- | --- |
| 悪い例 | システムは使いやすいこと。 |
| 良い例 | 申請入力画面では、必須項目が未入力の場合、保存前に未入力項目名と入力方法を表示すること。 |

## 5.4 図

図は、Mermaid で書く。Mermaid は、図をテキストで書く記法で、Markdown の中に直接書ける。

<picture>
  <source media="(max-width: 600px)" srcset="img/drawio-mermaid-narrow.png 2x">
  <img src="img/drawio-mermaid.png" alt="同じ遷移を書いた、draw.io のファイルと Mermaid の例。draw.io のファイルは XML で、座標とスタイルの情報が多い。Mermaid は「正常 --> 空運転異常」のように、要素のつながりを書く">
</picture>

JCB は、AI が draw.io の図のつながりを正しく読み取れないことがあったので、設計の図を Mermaid に移した[^7]。

## 5.5 不明な点

不明な点は、推測で埋めずに決まった印を付けて残す。

<div class="wrap-first" markdown>

| 出典 | 書き方 |
| --- | --- |
| Spec Kit[^3] | 要件の文の中に `[NEEDS CLARIFICATION: 質問]` と書く |
| アジアクエスト[^8] | 「不明な情報がある場合は `（要確認）` と記載し、推測で補完しないこと」 |
| DS-930[^9] | 決まっていないことは、未確定と書く |

</div>

```markdown
- **FR-006**: System MUST authenticate users via [NEEDS CLARIFICATION: auth method not specified - email/password, SSO, OAuth?]
```

## 5.6 本資料の整理

例の要件は、EARS と同じ語順で1文に書き、数値には単位を付けている。

<picture>
  <source media="(max-width: 600px)" srcset="img/rewrite-narrow.png 2x">
  <img src="img/rewrite.png" alt="悪い例：「水位が低いときは、速やかにポンプを停止する。」。良い例：FR-001「ポンプの運転中に、水位が水位下限値以下の状態が 3 秒続いたとき、ポンプ制御タスクは、ポンプを停止する。」、AC-001（FR-001）「ポンプの運転中に、水位 150 mm の通知が 30 回続いた場合、ポンプが停止する。」、FR-004「[要確認：空運転異常からの復帰を、水位の回復による自動の復帰にするか、操作パネルでの解除の操作にするか]」。良い例は、条件、主語、動作を書き、数値と単位で確認でき、決まっていないことに印を付けている">
</picture>

状態遷移は Mermaid で書き、遷移の条件に要件の番号を書く。

```mermaid
stateDiagram-v2
    [*] --> 正常
    正常 --> 空運転異常 : 運転中に、水位下限値以下の通知が30回続く（FR-001）
    空運転異常 --> 空運転異常 : 運転の指令を受けても運転しない（FR-003）
```

<div class="key-message" markdown>

要件は、条件と動作を**決まった語順**で1文に書き、数値と単位で確認できるようにする。図は Mermaid で書き、不明な点は**決まった印**を付けて残す。

</div>

[^1]: [Feature Specs（Kiro Docs）](https://kiro.dev/docs/specs/feature-specs/)。EARS は Easy Approach to Requirements Syntax の略
[^2]: [kirodotdev/Kiro の .kiro/specs/github-issue-automation/requirements.md（GitHub）](https://github.com/kirodotdev/Kiro/blob/main/.kiro/specs/github-issue-automation/requirements.md)。用語集と要件から、1行ずつ抜き出した
[^3]: [spec-template.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)。2026年12月の v1.5.1
[^4]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.2.3「要件定義フェーズ」の「受入基準の作成」のプロンプト例
[^5]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 4.6「言語の違いを吸収する要求定義」。2026年12月の Version 1.0.1
[^6]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 2.4「要求仕様化」
[^7]: [AI駆動開発に向けた作図ツールの見直し〜draw.ioからMermaidへの移行検証と実践〜（JCB Tech Blog）](https://tech.jcblab.jp/entry/2026/12/11/090000)。2026年12月。全体のアーキテクチャ図だけは、人が draw.io で管理している。
[^8]: [脱Excel！生成AI(Github Copilot)を活用した詳細設計の効率化術（アジアクエスト Tech Blog）](https://techblog.asia-quest.jp/202605/excel-to-markdown-detailed-design-with-githubcopilot)。2026年6月。AI に詳細設計書を作成させるフォーマットの「作成ルール」
[^9]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 1.7.3「成果物が AI-Ready（AI 可読）であること」。Office 文書の留意点として書かれている
