# 8. 検査

文書の形は機械で検査し、内容の矛盾と不足は AI と人がレビューする。

## 8.1 形の検査

見出しの並びや用語の表記などの文書の形は、ツールで検査できる。

| 検査すること | ツール |
| --- | --- |
| 見出しの並び | markdownlint の MD043[^1] |
| 用語の表記 | textlint-rule-prh[^2] |
| リンク切れ | `mkdocs build --strict`[^3] |

OpenAI は、文書の次の点を専用の lint と CI で検査している[^4]。

- 最新であること
- 相互に参照されていること
- 構造が正しいこと

## 8.2 見出しの検査

見出しの並びは、markdownlint の MD043 で検査する。MD043 は、文書の見出しが設定に書いた並びと一致するかどうかを検査する規則である[^1]。

例の `spec.md` は、次の設定で検査している。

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

`## 対象外` の章を消すと、次のエラーが出力される。

```text
specs/002-x/spec.md:11 error MD043/required-headings Required heading structure
[Expected: ## 対象外; Actual: ## 要件]
```

## 8.3 内容の検査

内容の矛盾や不足は、形の検査では見つからないので、AI に検査させて人が確認する。

<div class="wrap-first" markdown>

| 出典 | 検査 |
| --- | --- |
| Spec Kit の `/speckit-analyze`[^5] | 要件、設計、実装タスクの文書を読み、重複、曖昧さ、不足、矛盾を報告する。文書は変更しない |
| Kiro の Analyze Requirements[^6] | 設計に進む前に要件の全体を読み、矛盾、曖昧さ、抜けを報告する |

</div>

## 8.4 古い記述

指示ファイルの記述が古くなってコードと食い違うと、AI は古い記述に従う。

<picture>
  <source media="(max-width: 600px)" srcset="img/stale-narrow.png 2x">
  <img src="img/stale.png" alt="指示ファイルには「出力には print を使う」と書かれているが、記述が古く、既存のコードは logging を使っている。この状態で機能の追加を依頼すると、AI の選択の 90.1% は、指示ファイルの古い記述に従った">
</picture>

<div class="supplement" markdown>

決まりとコードが食い違う40のプロジェクトで、Claude Code と Codex CLI に機能を追加させた研究の結果である[^7]。

</div>

OpenAI は、古い文書を探す AI エージェントを定期的に実行している[^4]。この AI エージェントは、コードの動作と合わなくなった文書を見つけて、修正のプルリクエストを作成する。

## 8.5 本資料の整理

例では、`make docs-check` で文書の4つの検査を実行する。

<picture>
  <source media="(max-width: 600px)" srcset="img/check-flow-narrow.png 2x">
  <img src="img/check-flow.png" alt="make docs-check が実行する4つの検査。1：見出しの並び。spec.md の見出しが、決めた並びと一致するか。2：データ構造の一致。msg.h が、タスク間通信仕様の表と一致するか。3：番号のつながり。plan.md と tasks.md が参照する番号が spec.md にあるか、要件ごとに実装タスクがあるか、受け入れ基準ごとにテストがあるか。4：未確定の印。[要確認：] の残っている要件を一覧にする">
</picture>

```text
$ make docs-check
Summary: 0 issues
msg.h：docs/task-messaging.md の表と一致
001-dry-run-protection：要件 4 件、受け入れ基準 4 件
未確定： 001-dry-run-protection/spec.md：FR-004
```

文書とコードを食い違わせると、次のエラーが出力される。

<div class="wrap-first wrap-code" markdown>

| 食い違い | 出力 |
| --- | --- |
| `tasks.md` に、`spec.md` にない `FR-009` を書く | `エラー： 001-dry-run-protection/tasks.md：FR-009 は spec.md にない` |
| `spec.md` に、テストのない `AC-005` を足す | `エラー： tests/：AC-005 のテストがない（名前に AC005 を含むテスト）` |
| タスク間通信仕様の表だけを変更する | `エラー：src/ipc/msg.h が docs/task-messaging.md の表と一致しない。make msg を実行する` |

</div>

<div class="key-message" markdown>

文書の**形は機械で検査**し、内容の矛盾と不足は **AI と人**がレビューする。コードと食い違った古い記述は、見つけて直す。

</div>

[^1]: [MD043 - Required heading structure（DavidAnson/markdownlint）](https://github.com/DavidAnson/markdownlint/blob/main/doc/md043.md)。`%` で始まる項目は、見出しの文字を正規表現で指定する
[^2]: [textlint-rule-prh（GitHub）](https://github.com/textlint-rule/textlint-rule-prh)。`prh.yml` に書いた表記と違う語を指摘する
[^3]: [Configuration（MkDocs）](https://www.mkdocs.org/user-guide/configuration/#strict)。リンク先のファイルがないなどの警告を、エラーにする
[^4]: [Harness engineering: leveraging Codex in an agent-first world（OpenAI）](https://openai.com/index/harness-engineering/)。2026年2月
[^5]: [analyze.md（github/spec-kit）](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md)。2026年12月の v1.5.1
[^6]: [Analyze Requirements（Kiro Docs）](https://kiro.dev/docs/specs/analyze-requirements/)
[^7]: [Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix（arXiv 2610.30571）](https://arxiv.org/abs/2610.30571)。2026年10月。Python のプロジェクトで、320回実行した
