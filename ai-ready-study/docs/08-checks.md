# 8. 検査

ここまでに決めた見出しや番号は、検査しなければ、文書を変更するうちに守られなくなる。そこで、形式は機械で検査し、内容の矛盾と不足は AI と人がレビューする。

## 8.1 古い記述

文書は、コードが変わると古くなる。指示ファイルの記述が古くなってコードと食い違うと、AI は古い記述のほうに従うことが多い。

<picture>
  <source media="(max-width: 600px)" srcset="img/stale-narrow.png 2x">
  <img src="img/stale.png" alt="指示ファイルには「出力には print を使う」と書かれているが、記述が古く、既存のコードは logging を使っている。この状態で機能の追加を依頼すると、AI の選択の 90.1% は、指示ファイルの古い記述に従った">
</picture>

<div class="supplement" markdown>

決まりとコードが食い違う40のプロジェクトで、Claude Code と Codex CLI に機能を追加させた研究の結果である[^7]。

</div>

例では、メッセージの定義について、文書とコードの食い違いを検査で見つけている。

## 8.2 形式の検査

例では、文書の形式も、7章のコードの決まりと同じように、`make` のコマンドで検査する。`make docs-check` は、次の4つを検査する。見出しの並びは markdownlint で、残りの3つは例のプロジェクトのスクリプトで検査する。

<picture>
  <source media="(max-width: 600px)" srcset="img/check-flow-narrow.png 2x">
  <img src="img/check-flow.png" alt="make docs-check が実行する4つの検査。1：見出しの並び。spec.md の見出しが、決めた並びと一致するか。2：データ構造の一致。msg.h が、タスク間通信仕様の表と一致するか。3：番号のつながり。plan.md と tasks.md が参照する番号が spec.md にあるか、要件ごとに実装タスクがあるか、受け入れ基準ごとにテストがあるか。4：未確定の印。[要確認：] の残っている要件を一覧にする">
</picture>

実行すると、4つの検査の結果が、この順に1行ずつ出力される。未確定の印が残っている要件は、エラーにせず、最後の行に一覧で出力する。未確定の要件には、実装タスクがなくてもエラーにしない。

```text
$ make docs-check
Summary: 0 issues
msg.h：docs/task-messaging.md の表と一致
001-dry-run-protection：要件 4 件、受け入れ基準 4 件
未確定： 001-dry-run-protection/spec.md：FR-004
```

## 8.3 見出しの検査

見出しの並びは、markdownlint の規則 MD043 で検査する。MD043 は、文書の見出しが、設定に書いた並びと一致するかどうかを検査する[^1]。例では、3章で決めた `spec.md` の7つの見出しを設定している。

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

`## 対象外` の章のない `spec.md` を検査すると、次のエラーが出力される。

```text
specs/002-x/spec.md:11 error MD043/required-headings Required heading structure
[Expected: ## 対象外; Actual: ## 要件]
```

## 8.4 番号と正本の検査

番号のつながりと、正本と生成物の一致も、機械で検査できる。例の文書とコードをわざと食い違わせると、次のエラーが出力される。

<div class="wrap-first wrap-code" markdown>

| 食い違い | 出力 |
| --- | --- |
| `tasks.md` に、`spec.md` にない `FR-009` を書く | `エラー： 001-dry-run-protection/tasks.md：FR-009 は spec.md にない` |
| `spec.md` に、テストのない `AC-005` を足す | `エラー： tests/：AC-005 のテストがない（名前に AC005 を含むテスト）` |
| タスク間通信仕様の表だけを変更する | `エラー：src/ipc/msg.h が docs/task-messaging.md の表と一致しない。make msg を実行する` |

</div>

## 8.5 内容の検査

要件どうしの矛盾や、書くべきことの不足は、形式の検査では見つからない。内容は、AI に文書を読ませて報告させ、人が確認する。例では、AI に報告させた後に、`spec.md` と決定記録を、人が全文を読んで承認する。

<div class="key-message" markdown>

文書の**形式は機械で検査**し、内容の矛盾と不足は **AI と人**がレビューする。コードと食い違った古い記述は、見つけて直す。

</div>

## 8.6 各社の実例

この章で決めたことは、次の実例をもとにしている。

<div class="wrap-first wrap-code" markdown>

| 決めたこと | もとにした実例 |
| --- | --- |
| 形式を機械で検査する | OpenAI は、文書が最新であること、相互に参照されていること、構造が正しいことを、専用の lint と CI で検査している[^4] |
| 古い記述を見つけて直す | OpenAI は、古い文書を探す AI エージェントを定期的に実行している[^4]。コードの動作と合わなくなった文書を見つけて、修正のプルリクエストを作成する |
| 内容を AI に検査させる | Spec Kit の `/speckit-analyze` は、要件、設計、実装タスクの文書を読み、重複、曖昧さ、不足、矛盾を報告する[^5]。Kiro の Analyze Requirements は、設計に進む前に、要件の矛盾、曖昧さ、抜けを報告する[^6] |

</div>

<div class="supplement" markdown>

例で使っていない検査のツールには、用語の表記を検査する textlint-rule-prh[^2]と、リンク切れをエラーにする `mkdocs build --strict`[^3]がある。

</div>

[^1]: [MD043 - Required heading structure（DavidAnson/markdownlint）](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md)。`%` で始まる項目は、見出しの文字を正規表現で指定する
[^2]: [textlint-rule-prh（GitHub）](https://github.com/textlint-rule/textlint-rule-prh)。`prh.yml` に書いた表記と違う語を指摘する
[^3]: [Configuration（MkDocs）](https://www.mkdocs.org/user-guide/configuration/#strict)。リンク先のファイルがないなどの警告を、エラーにする
[^4]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月
[^5]: [analyze.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)。2026年12月の v1.5.1
[^6]: [Analyze Requirements（Kiro Docs）](https://kiro.dev/docs/specs/analyze-requirements/)
[^7]: [Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix（arXiv 2610.30571）](https://arxiv.org/abs/2610.30571)。2026年10月。Python のプロジェクトで、320回実行した
