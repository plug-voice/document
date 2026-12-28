# 4. 識別情報

識別情報は、要件や文書を特定するための番号と ID である。要件と受け入れ基準には番号を付け、後の工程の文書とテストからその番号で参照する。

## 4.1 番号

要件や実装タスクには、1件ずつ番号を付ける。Spec Kit の番号は、種類を表す記号と連番の組み合わせである[^1]。

<picture>
  <source media="(max-width: 600px)" srcset="img/id-format-narrow.png 2x">
  <img src="img/id-format.png" alt="Spec Kit の番号 FR-001 は、種類を表す記号 FR と、連番 001 の組み合わせである。記号は、FR が機能要件、SC が成功基準、T が実装タスクを表す">
</picture>

| 出典 | 番号の例 |
| --- | --- |
| Kiro の公式リポジトリ[^2] | 要件 `Requirement 1`、受け入れ基準 `1.1` |
| IPA のハンドブック[^3] | 要求 `R-001`、関連する要件 `FR-001`、`NFR-008` |

Spec Kit は、実装タスクの番号を、一度付けたら振り直しも再利用もしない[^4]。

## 4.2 参照

後の工程の文書には、もとになった要件の番号を書く。

Kiro の公式リポジトリの実装タスクは、`_Requirements:` の後に受け入れ基準の番号を書いている[^2]。

```markdown
- [ ] 2. Implement core data models
  - [x] 2.1 Create data models module (`data_models.ts`)
    - Implement `ClassificationResult` interface
    - _Requirements: 6.1, 6.2, 6.3, 6.4, 6.5_
```

DS-930 の `AGENTS.md` の例は、テストの名前かコミットに要件の番号を書くよう指示している[^5]。

IPA は、要求から検証方法までの対応を表にする例を示し、重要な要求から始めればよいとしている[^3]。

<div class="fit-narrow" markdown>

| 要求 ID | 要求 | 関連要件 | 関連機能 | 検証方法 |
| --- | --- | --- | --- | --- |
| R-001 | 利用者本人を確認する | FR-001 | ログイン機能 | 認証テスト |

</div>

## 4.3 文書の識別情報

文書そのものの識別情報には、文書 ID、版、責任者などがある。これらを書く例は社内規則と Office 文書のもので、Spec Kit の要件のテンプレートには文書 ID と版の項目がない。

<div class="wrap-first" markdown>

| 出典 | 対象 | 文書に書く識別情報 |
| --- | --- | --- |
| IPA のハンドブック[^6] | 社内規則の文書の例 | `document_id`、`title`、`owner`、`version`、`effective_date`、`related_rules` |
| DS-930[^7] | Office 文書の点検項目 | 文書 ID、版、責任者、承認状態、関連文書 |
| Spec Kit[^1] | 要件の文書 | `Feature Branch`、`Created`、`Status`、`Input` |

</div>

IPA の例は、識別情報を文書の先頭に書いている。

```yaml
---
document_id: AI-GUIDE-001
title: 生成 AI 利用ガイドライン
owner: DX 推進部
version: 1.2
effective_date: 2026-07-01
related_rules:
    - 情報管理規程
    - 個人情報取扱規程
---
```

## 4.4 本資料の整理

例の文書とテストは、番号でつながっている。AC は、受け入れ基準の番号である。

<picture>
  <source media="(max-width: 600px)" srcset="img/id-chain-narrow.png 2x">
  <img src="img/id-chain.png" alt="番号による参照。spec.md の要件 FR-001 に、受け入れ基準 AC-001（FR-001）が対応する。plan.md は、構成の表と状態遷移図に FR-001 を書く。tasks.md は、T002 [FR-001] のように、実装タスクに要件の番号を書く。テストは、AC001_StopsAfter30LowLevels のように、名前に受け入れ基準の番号を入れる。コードは、定数のコメントに FR-001 を書く">
</picture>

文書 ID や版は、提出先や社内の規定で必要なものだけを文書の先頭に書く。例では、ファイルのパスと Git の履歴で文書と版を特定できるので、どれも書いていない。

<div class="key-message" markdown>

要件と受け入れ基準に**番号**を付け、後の工程の文書とテストからその番号で**参照**する。文書 ID や版は、**必要なものだけ**を書く。

</div>

[^1]: [spec-template.md](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)、[tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)（github/spec-kit）。2026年12月の v1.5.1
[^2]: [kirodotdev/Kiro の .kiro/specs/github-issue-automation（GitHub）](https://github.com/kirodotdev/Kiro/tree/main/.kiro/specs/github-issue-automation)。Kiro の公式ドキュメントが、この書き方を定めているわけではない
[^3]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 11.4 の表41「トレーサビリティマトリクスの例」。2026年12月の Version 1.0.1。表は、1行目の一部の列を抜き出した
[^4]: [converge.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md)。実装タスクを追加する手順に「Never reuse or renumber existing IDs.」とある
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」の AGENTS.md の例
[^6]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 14.2「Markdown による軽量な構造化」
[^7]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.4「チェックリスト」の D「AI 可読ドキュメントチェックリスト」
