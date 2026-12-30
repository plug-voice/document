# 8. 検査

ここまでに決めた見出しや番号は、検査しなければ、文書を変更するうちに守られなくなる。そこで、形式は機械で検査し、内容の矛盾と不足は AI と人がレビューする。

## 8.1 古い記述

文書は、コードが変わると古くなる。指示ファイルの記述が古くなってコードと食い違うと、AI は古い記述のほうに従うことが多い。

<picture>
  <source media="(max-width: 600px)" srcset="img/stale-narrow.png 2x">
  <img src="img/stale.png" alt="指示ファイルには「出力には print を使う」と書かれているが、記述が古く、既存のコードは logging を使っている。この状態で機能の追加を依頼すると、AI は、90.1% の割合で、指示ファイルの古い記述に従った">
</picture>

<div class="supplement" markdown>

指示ファイルの決まりと既存のコードが食い違う40のプロジェクトで、Claude Code と Codex CLI に機能を追加させ、どちらに従ったかを数えた研究の結果である[^7]。

</div>

古くなる記述を減らすには、指示ファイルを短く保ち、同じ内容を2か所に書かない。それでも残る食い違いのうち、番号とメッセージの定義は、検査で見つける（8.4）。

## 8.2 形式の検査

`pump-controller` では、文書の形式も、7章のコードの決まりと同じように、`make` のコマンドで検査する。`make docs-check` は、次の4つを検査する。見出しの並びは markdownlint で、残りの3つは `pump-controller` のスクリプトで検査する。

<picture>
  <source media="(max-width: 600px)" srcset="img/check-flow-narrow.png 2x">
  <img src="img/check-flow.png" alt="make docs-check が実行する4つの検査。1：見出しの並び。spec.md の見出しが、決めた並びと一致するか。2：データ構造の一致。msg.h が、タスク間通信仕様の表と一致するか。3：番号のつながり。plan.md と tasks.md が参照する番号が spec.md にあるか、要件ごとに実装タスクがあるか、受け入れ基準ごとにテストがあるか。4：未確定の印。[要確認：] の残っている要件を一覧にする">
</picture>

実行すると、4つの検査の結果が、この順に1行ずつ出力される。1行目は、markdownlint の結果である。未確定の印が残っている要件は、実装タスクがなくてもエラーにせず、最後の行に一覧で出力する。

```text
$ make docs-check
Summary: 0 issues in 0 files
msg.h：docs/task-messaging.md の表と一致
001-dry-run-protection：要件 4 件、受け入れ基準 4 件
未確定： 001-dry-run-protection/spec.md：FR-004
```

## 8.3 見出しの検査

見出しの並びは、markdownlint の規則 MD043 で検査する。MD043 は、文書の見出しが、設定に書いた並びと一致するかどうかを検査する[^1]。`pump-controller` では、3章で決めた `spec.md` の7つの見出しを設定している。`headings` の最初の項目は、`%` に続けて正規表現を書き、機能の名前が入る見出しに一致させている。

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

`pump-controller` の `spec.md` から `## 対象外` の見出しを消して検査すると、次のエラーが出力される。

```text
specs/001-dry-run-protection/spec.md:7 error MD043/required-headings Required heading structure
[Expected: ## 対象外; Actual: ## 要件]
```

## 8.4 番号と正本の検査

番号のつながりと、正本と生成物の一致も、機械で検査できる。`pump-controller` の文書とコードをわざと食い違わせると、次のエラーが出力される。

<div class="wrap-first wrap-code" markdown>

| 食い違い | 出力 |
| --- | --- |
| `tasks.md` に、`spec.md` にない `FR-009` を書く | `エラー： 001-dry-run-protection/tasks.md：FR-009 は spec.md にない` |
| `spec.md` に、テストのない `AC-005` を足す | `エラー： tests/：AC-005 のテストがない（名前に AC005 を含むテスト）` |
| タスク間通信仕様の表だけを変更する | `エラー：src/ipc/msg.h が docs/task-messaging.md の表と一致しない。make msg を実行する` |

</div>

## 8.5 内容の検査

要件どうしの矛盾や、書くべきことの不足は、形式の検査では見つからない。内容は、AI に文書を読ませて報告させ、人が確認する。`pump-controller` の `spec.md` について、AI に次の依頼をした[^8]。

```text
specs/001-dry-run-protection/spec.md を読み、要件の矛盾、曖昧な記述、不足を報告してください。
```

`spec.md` は形式の検査に合格していたが、AI は、矛盾を2件、曖昧な記述を4件、不足を7件報告した。次は、そのうちの2件である。

<div class="wrap-first" markdown>

| 種類 | 報告 |
| --- | --- |
| 矛盾 | 「前提」の「ポンプが停止しているときは、数えた回数を 0 に戻す」と「sensor_ok が false の通知では、数えた回数を変えない」が食い違う。停止中に sensor_ok が false の通知を受けたときの扱いが決まらない |
| 不足 | 電源を入れ直したときに、空運転異常を保持するのかどうかが書かれていない |

</div>

報告を仕様に反映するかどうかは、人が決める。矛盾の報告を受けて、2つ目の文を「sensor_ok が false の通知は、受信しなかったものとして扱う」に直した。不足の報告は、復帰の方法と合わせて決めることにし、未確定箇所の FR-004 に足した。残りの報告は、`spec.md` に反映していない。

<div class="key-message" markdown>

文書の**形式は機械で検査**し、内容の矛盾と不足は **AI と人**がレビューする。コードと食い違いやすい番号と定義は、**検査できる形**にしておく。

</div>

## 8.6 もとにした実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 形式を機械で検査する | OpenAI は、文書が最新であること、相互に参照されていること、構造が正しいことを、専用の lint と CI で検査している[^4] |
| 古い記述を見つけて直す | OpenAI は、古い文書を探す AI エージェントを定期的に実行している[^4]。コードの動作と合わなくなった文書を見つけて、修正のプルリクエストを作成する |
| 内容を AI に検査させる | Spec Kit の `/speckit-analyze` は、要件、設計、実装タスクの文書を読み、重複、曖昧さ、不足、矛盾を報告する[^5]。Kiro の Analyze Requirements は、設計に進む前に、要件の矛盾、曖昧さ、抜けを報告する[^6] |

</div>


[^1]: [MD043 - Required heading structure（DavidAnson/markdownlint）](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md)。`%` で始まる項目は、見出しの文字を正規表現で指定する
[^4]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月
[^5]: [analyze.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)。2026年12月の v1.5.1
[^6]: [Analyze Requirements（Kiro Docs）](https://kiro.dev/docs/specs/analyze-requirements/)
[^7]: [Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix（arXiv 2610.30571）](https://arxiv.org/abs/2610.30571)。2026年10月。Python のプロジェクトで、320回実行した
[^8]: 2026年12月に、Claude Code（Sonnet）で1回実行した結果
