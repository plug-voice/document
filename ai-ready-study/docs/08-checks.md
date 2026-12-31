# 8. 検査

ここまでに決めた見出しや番号は、検査しなければ、文書を変更するうちに守られなくなる。そこで、機械で判定できることは機械で検査し、内容の矛盾や不足は AI に読ませて人が確認する。

## 8.1 機械による検査

文書も、7章のコードの決まりと同じように、`make` のコマンドで検査する。検査のスクリプトは、サンプルの `tools/` フォルダにある。

サンプルの `make docs-check` は、次の4つを検査する。

<picture>
  <source media="(max-width: 600px)" srcset="img/check-flow-narrow.png 2x">
  <img src="img/check-flow.png" alt="make docs-check が実行する4つの検査。1：見出しの並び。文書の見出しが、決めた並びと一致するか。2：メッセージの定義の一致。msg.h が、タスク間通信仕様の表と一致するか。3：番号のつながり。plan.md と tasks.md が参照する番号が spec.md にあるか、要件ごとに実装タスクがあるか、受け入れ基準ごとにテストがあるか。4：未確定の印。[要確認：] の残っている要件を一覧にする">
</picture>

実行すると、次のように出力される。最初の9行は見出しの並びの検査で、`spec.md`、`plan.md`、決定記録の順に、違反が 0 件だったことを示している。続く3行は、メッセージの定義の一致、番号のつながり、未確定の印の結果である。未確定の FR-004 は、実装タスクとテストがなくてもエラーにしない。

```text
$ make docs-check
Finding: specs/*/spec.md
Linting: 1 file
Summary: 0 issues in 0 files
Finding: specs/*/plan.md
Linting: 1 file
Summary: 0 issues in 0 files
Finding: docs/decisions/*.md
Linting: 1 file
Summary: 0 issues in 0 files
msg.h：docs/task-messaging.md の表と一致
001-dry-run-protection：要件 6 件、受け入れ基準 6 件
未確定： 001-dry-run-protection/spec.md：FR-004
```

## 8.2 見出しの検査

見出しの並びは、markdownlint の規則 MD043 で検査できる。MD043 は、文書の見出しが、設定ファイルに書いた並びと一致するかどうかを検査する[^1]。

サンプルでは、3章で決めた見出しの並びを、文書の種類ごとの設定ファイルに書いている。サンプルの `spec.md` から `## 対象外` の見出しを消して検査すると、次のエラーが出力される。

```text
specs/001-dry-run-protection/spec.md:7 error MD043/required-headings Required heading structure
[Expected: ## 対象外; Actual: ## 要件]
```

## 8.3 番号と正本の検査

番号のつながりと、正本と生成物の一致も、機械で検査する。

サンプルの文書とコードをわざと食い違わせると、次のエラーが出力される。

<div class="wrap-first wrap-code" markdown>

| 食い違い | 出力 |
| --- | --- |
| `tasks.md` に、`spec.md` にない `FR-009` を書く | `エラー： 001-dry-run-protection/tasks.md：FR-009 は spec.md にない` |
| `spec.md` に、テストのない `AC-007` を足す | `エラー： tests/：AC-007 のテストがない（名前に AC007 を含むテスト）` |
| タスク間通信仕様の表だけを変更する | `エラー：src/ipc/msg.h が docs/task-messaging.md の表と一致しない。make msg を実行する` |

</div>

## 8.4 内容の検査

要件どうしの矛盾や、書くべきことの不足は、機械による検査では見つからない。内容は、AI に文書を読ませて報告させ、人が確認する。

機械による検査に合格しても、内容の問題は残る。

サンプルの `spec.md` も、最初の版は `make docs-check` に合格していたが、問題があった。この版の「前提」には、次の2つの文があった。

```markdown
- 水位下限値を上回る水位の通知を受けたときと、ポンプが停止しているときは、数えた回数を 0 に戻す。
- sensor_ok が false の通知では、数えた回数を変えない。
```

この版を AI に読ませ、次の依頼をした[^2]。

```text
specs/001-dry-run-protection/spec.md を読み、要件の矛盾、曖昧な記述、不足を報告してください。
```

AI は、矛盾を2件、曖昧な記述を4件、不足を7件報告した。報告を仕様に反映するかどうかは、人が1件ずつ決める。次は、主な報告と、その対応である。

<div class="wrap-first" markdown>

| 報告 | 対応 |
| --- | --- |
| 矛盾：「前提」の2つの文が食い違う。ポンプの停止中に sensor_ok が false の通知を受けたときに、数えた回数を 0 に戻すのか、変えないのかが決まらない | 2つの文を、要件 FR-005 と FR-006 に書き直した |
| 不足：電源を入れ直したときに、空運転異常を保持するのかどうかが書かれていない | まだ決まっていないので、「未確定箇所」に足した |
| 不足：水位の通知が届かなくなったときの動作が書かれていない | この機能では扱わないので、「対象外」に書いた |

</div>

ほかの10件も1件ずつ確かめ、「対象外」に書くか、仕様を変えないと決めた。

「前提」の2つの文は、装置の動作を決める文で、前提ではなく要件に書くべきものだった。要件に書き直し、受け入れ基準 AC-005 と AC-006 を付けた。水位が水位下限値を上回ったときに数え直すことは、FR-001 の「続いた」に含まれるので、AC-002 で確認している。

```markdown
- **FR-005**：水位センサーの値が無効な通知を受けたとき、ポンプ制御タスクは、その通知を受信しなかったものとして扱う。
- **FR-006**：ポンプが停止したとき、ポンプ制御タスクは、水位が水位下限値以下の状態が続いた時間を、0 から数え直す。
```

<div class="key-message" markdown>

見出しの並びや番号のつながりは**機械で検査**し、内容の矛盾と不足は **AI に報告させて、人が確認**する。

</div>

[^1]: [MD043 - Required heading structure（DavidAnson/markdownlint）](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md)
[^2]: 2026年12月に、Claude Code（Sonnet）で1回実行した結果
