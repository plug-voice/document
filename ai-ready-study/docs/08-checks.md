# 8. 検査

ここまでに決めた見出しや番号は、検査しなければ、文書を変更するうちに守られなくなる。そこで、形式は機械で検査し、内容は AI に読ませて人が確認する。

## 8.1 形式の検査

文書の形式は、`make` のコマンドで機械的に検査する。サンプルの `make docs-check` は、次の4つを検査する。

<picture>
  <source media="(max-width: 600px)" srcset="img/check-flow-narrow.png 2x">
  <img src="img/check-flow.png" alt="make docs-check が実行する4つの検査。1：見出しの並び。spec.md の見出しが、決めた並びと一致するか。2：メッセージの定義の一致。msg.h が、タスク間通信仕様の表と一致するか。3：番号のつながり。plan.md と tasks.md が参照する番号が spec.md にあるか、要件ごとに実装タスクがあるか、受け入れ基準ごとにテストがあるか。4：未確定の印。[要確認：] の残っている要件を一覧にする">
</picture>

実行すると、4つの検査の結果が、この順に出力される。`Summary: 0 issues` の行は、`spec.md` の見出しの並びに問題がないことを示している。最後の行は、未確定の印が残っている要件の一覧である。

```text
$ make docs-check
Linting: 1 file
Summary: 0 issues in 0 files
msg.h：docs/task-messaging.md の表と一致
001-dry-run-protection：要件 6 件、受け入れ基準 6 件
未確定： 001-dry-run-protection/spec.md：FR-004
```

## 8.2 見出しの検査

見出しの並びは、markdownlint の規則 MD043 で検査する。MD043 は、文書の見出しが、設定に書いた並びと一致するかどうかを検査する[^1]。サンプルでは、3.1 の `spec.md` の7つの見出しを、markdownlint の設定ファイルに書いている。`plan.md` と決定記録の見出しも、同じ方法で検査できる。

```json
"MD043": {
  "headings": [
    "% ^機能仕様：.+$",
    "## 目的",
    "## 対象外",
    "## 要件",
    "## 受け入れ基準",
    "## 前提",
    "## 未確定箇所",
    "## 関連文書"
  ]
}
```

サンプルの `spec.md` から `## 対象外` の見出しを消して検査すると、次のエラーが出力される。

```text
specs/001-dry-run-protection/spec.md:7 error MD043/required-headings Required heading structure
[Expected: ## 対象外; Actual: ## 要件]
```

## 8.3 番号と正本の検査

番号のつながりと、正本と生成物の一致は、スクリプトで検査する。サンプルの文書とコードをわざと食い違わせると、次のエラーが出力される。

<div class="wrap-first wrap-code" markdown>

| 食い違い | 出力 |
| --- | --- |
| `tasks.md` に、`spec.md` にない `FR-009` を書く | `エラー： 001-dry-run-protection/tasks.md：FR-009 は spec.md にない` |
| `spec.md` に、テストのない `AC-007` を足す | `エラー： tests/：AC-007 のテストがない（名前に AC007 を含むテスト）` |
| タスク間通信仕様の表だけを変更する | `エラー：src/ipc/msg.h が docs/task-messaging.md の表と一致しない。make msg を実行する` |

</div>

## 8.4 内容の検査

内容の矛盾や不足は、AI に文書を読ませて報告させ、人が確認する。形式の検査では、要件どうしの矛盾は見つからない。

サンプルの `spec.md` は、この方法で直したものである。最初の版は、形式の検査には合格していた。この版の「前提」には、次の2つの文があった。

```markdown
- 水位下限値を上回る水位の通知を受けたときと、ポンプが停止しているときは、数えた回数を 0 に戻す。
- sensor_ok が false の通知では、数えた回数を変えない。
```

この版を AI に読ませ、次の依頼をした[^8]。

```text
specs/001-dry-run-protection/spec.md を読み、要件の矛盾、曖昧な記述、不足を報告してください。
```

AI は、矛盾を2件、曖昧な記述を4件、不足を7件報告した。次は、そのうちの2件である。

<div class="wrap-first" markdown>

| 種類 | 報告 |
| --- | --- |
| 矛盾 | 「前提」の2つの文が食い違う。ポンプの停止中に sensor_ok が false の通知を受けたときに、数えた回数を 0 に戻すのか、変えないのかが決まらない |
| 不足 | 電源を入れ直したときに、空運転異常を保持するのかどうかが書かれていない |

</div>

報告を仕様に反映するかどうかは、人が決める。サンプルでは、次のように決めた。

<div class="wrap-first" markdown>

| 報告 | 人が決めたこと |
| --- | --- |
| 「前提」の2つの文の矛盾 | sensor_ok の扱いを FR-005 に、ポンプが停止したときの扱いを FR-006 に書き直す。水位が戻ったときの扱いは、FR-001 と AC-002 で決まっているので書かない |
| 電源を入れ直したときの扱い | 復帰の方法と合わせて決めることにし、未確定箇所の FR-004 に足す |
| そのほかの報告 | この機能で扱わないと決めたものは「対象外」に書き、残りは反映しない |

</div>

書き直した後の要件は、次のとおりである。

```markdown
- **FR-005**：水位センサーの値が無効な通知を受けたとき、ポンプ制御タスクは、その通知を受信しなかったものとして扱う。
- **FR-006**：ポンプが停止したとき、ポンプ制御タスクは、水位が水位下限値以下の状態が続いた時間を、0 から数え直す。
```

<div class="key-message" markdown>

文書の**形式は機械で検査**し、内容の矛盾と不足は **AI に報告させて、人が確認**する。文書とコードの食い違いは、番号と定義を**機械で照らし合わせて**見つける。

</div>

[^1]: [MD043 - Required heading structure（DavidAnson/markdownlint）](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md)。`%` で始まる項目は、見出しの文字を正規表現で指定する
[^8]: 2026年12月に、Claude Code（Sonnet）で1回実行した結果
