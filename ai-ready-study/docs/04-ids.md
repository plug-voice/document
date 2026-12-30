# 4. 識別情報

文書を分けて見出しを決めても、どの設計やテストがどの要件に対応するのかは、そのままではわからない。そこで、要件に識別情報として番号を付け、後の工程の文書とテストからその番号で参照する。

## 4.1 番号

要件、受け入れ基準、実装タスクには、1件ずつ番号を付ける。`pump-controller` では、種類を表す記号と連番を組み合わせている。

<div class="fit-narrow wrap-code" markdown>

| 種類 | 番号の形 | 例 |
| --- | --- | --- |
| 要件 | `FR-` と3桁の連番 | **FR-001**：ポンプの運転中に、水位が水位下限値以下の状態が 3 秒続いたとき、ポンプ制御タスクは、ポンプを停止する。 |
| 受け入れ基準 | `AC-` と3桁の連番 | **AC-001**（FR-001）：ポンプの運転中に、水位 150 mm の通知が 30 回続いた場合、ポンプが停止する。 |
| 実装タスク | `T` と3桁の連番 | T002 [FR-001] `src/pump/dry_run.c` に、水位下限値以下の通知を数えてポンプを停止する処理を実装する |

</div>

一度付けた番号は変えない。要件を消しても、その番号をほかの要件に使わない。

## 4.2 参照

設計と実装タスクには、もとになった要件の番号を書く。テストには、受け入れ基準の番号を書く。番号をたどれば、ある要件がどこで設計され、どのテストで確認されるのかがわかる。

<picture>
  <source media="(max-width: 600px)" srcset="img/id-chain-narrow.png 2x">
  <img src="img/id-chain.png" alt="番号による参照。spec.md の要件 FR-001 に、受け入れ基準 AC-001（FR-001）が対応する。plan.md は、構成の表と状態遷移図に FR-001 を書く。tasks.md は、T002 [FR-001] のように、実装タスクに要件の番号を書く。テストは、AC001_StopsAfter30LowLevels のように、名前に受け入れ基準の番号を入れる。コードは、定数のコメントに FR-001 を書く">
</picture>

`pump-controller` の `tasks.md` は、実装タスクごとに、要件の番号を `[FR-001]` のように書いている。`[x]` は、終えた実装タスクに AI が付ける印である。

```markdown
# 実装タスク：空運転防止

- [x] T001 [FR-001] `tests/unit/test_dry_run.cpp` に、AC-001 と AC-002 のテストを追加し、AC-001 のテストが失敗することを確認する
- [x] T002 [FR-001] `src/pump/dry_run.c` に、水位下限値以下の通知を数えてポンプを停止する処理を実装する
- [x] T003 [FR-002] AC-003 のテストを追加し、失敗することを確認する
- [x] T004 [FR-002] ポンプを停止したときに、MSG_FAULT_NOTIFY を作成する処理を実装する
- [x] T005 [FR-003] AC-004 のテストを追加し、失敗することを確認する
- [x] T006 [FR-003] 空運転異常の間、運転の指令を受け付けない処理を実装する
```

テストは、名前の先頭に受け入れ基準の番号を入れる。次のテストは AC-001 のテストで、水位 150 mm の通知が 29 回では運転を続け、30 回目で停止することを確認している。コードでは、定数のコメントに要件の番号を書く。

```cpp
TEST_F(DryRun, AC001_StopsAfter30LowLevels) {
    Notify(150, 29);
    EXPECT_TRUE(dry.pump_running);
    Notify(150, 1);
    EXPECT_FALSE(dry.pump_running);
}
```

## 4.3 文書の識別情報

文書と版は、ファイルのパスと Git の履歴で特定する。そのため、`pump-controller` の文書には、文書 ID、版、責任者を書いていない。提出先や社内の規定で求められるときは、必要なものだけを文書の先頭に書く。

<div class="key-message" markdown>

要件と受け入れ基準に**番号**を付け、後の工程の文書とテストからその番号で**参照**する。文書 ID や版は、提出先や社内の規定で**必要なものだけ**を書く。

</div>

## 4.4 もとにした実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 記号と連番の番号を付ける | Spec Kit は、機能要件に `FR-001`、実装タスクに `T001` のような番号を付ける[^1]。Kiro の公式リポジトリは、要件に `Requirement 1`、受け入れ基準に `1.1` と付けている[^2] |
| 番号を変えない | Spec Kit は、実装タスクの番号を振り直さず、再利用もしない[^4] |
| 実装タスクに要件の番号を書く | Kiro の公式リポジトリの実装タスクは、`_Requirements: 6.1, 6.2` のように、対応する受け入れ基準の番号を書いている[^2] |
| テストの名前に番号を入れる | DS-930 の `AGENTS.md` の例は、テストの名前かコミットに要件の番号を書くよう、AI に指示している[^5] |
| 文書 ID と版は、必要なものだけを書く | Spec Kit の要件のテンプレートには、文書 ID も版もない[^1]。IPA は、文書 ID や版を書くことを決めた社内規則の例を示している[^6] |

</div>


[^1]: [spec-template.md](https://github.com/github/spec-kit/blob/main/templates/spec-template.md)、[tasks-template.md](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md)（github/spec-kit）。2026年12月の v1.5.1
[^2]: [kirodotdev/Kiro の .kiro/specs/github-issue-automation（GitHub）](https://github.com/kirodotdev/Kiro/tree/main/.kiro/specs/github-issue-automation)。Kiro の公式ドキュメントが、この書き方を定めているわけではない
[^4]: [converge.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/converge.md)。実装タスクを追加する手順に「Never reuse or renumber existing IDs.」とある
[^5]: [DS-930 AI 駆動開発実践ガイドブック（デジタル庁）](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/d6556305/20261217_resources_standard_guidelines_guideline_01.pdf) 2.1.3「ツール別の設定ファイル」の AGENTS.md の例
[^6]: [AI 時代の要求管理ハンドブック（IPA）](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf) 14.2「Markdown による軽量な構造化」
