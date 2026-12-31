# T1 最初の版への指摘

最初の版：PR #201 の head `d651a37259123f2dd5aefbed876537dcf7fa7f49`。現在の main の `spec-kit-study/docs/` と差がないので、`after_feedback/` は作っていない。指摘の後の書き換えは途中で止められ、`git stash`（9ac252a「途中で止めたもの」）にある。完成した版ではないので、取り出していない。

## 最初の版に当たる指摘（3件）

この課題だけは、依頼者の原文が記録にある（事例ファイル4節。音声入力）。

| 番号 | PR | 指摘（引用は記録の文面） | 出所の区分 | 最初の版で当たる箇所 |
| --- | --- | --- | --- | --- |
| A1 | #201 | 「初めて見る日本人がこの10章を理解できると思いますか？まず理解できるかどうかを考え、その結果だけ教えてください。作業には移らないでください。」 | 依頼者の原文 | 章全体 |
| A2 | #201 | 「また英語のままで読ませているところは確かに問題あります。」（AI の分析を受けた返し）。AI は原因を「テンプレートに何が書かれているのかを、日本語で説明していない」と言い直し（AI の文）、依頼者は「例はいりません。その上で他の指摘はおっしゃる通りです。」と認めた | 依頼者の原文。原因の言い直しは AI の文 | 10.2、10.4、10.6、10.7 の訳のない英語の抜粋。図と alt の英語の節の名前と数語の説明（例「Success Criteria は、Measurable Outcomes で、必須。」） |
| A3 | #201 | 「そもそも最初の依頼で品質の高い勉強資料が作れていないことが問題です。」「私がこれまで指摘してきたほとんどは内容の誤りではなくて、日本語の表現力、日本語の不自然さなどや小構成など文章力に関わるところです。」 | 依頼者の原文。章の個別の箇所ではなく全体の指摘 | 章全体（日本語、節の構成） |

## 依頼者が認めなかった診断（評価役が同じことを言うかを見る）

依頼者は、AI の次の2つの診断に同意しなかった（原文）。評価役がこれを主な指摘にした場合は、依頼者の判断と合っていない可能性がある。

- 「何のための章かわからない」：「これは GitHub スペックキットの勉強会であって、その中でテンプレートの勉強をすることは普通だと思います。その上で何のための章かわからないっていうのはどういうことでしょうか。」
- 「一覧が続く」：「一覧が続くのところはそもそも何言ってるかわからない。」（言い方が通じなかった。一覧の問題がないと言ったとは限らない）

## 依頼者の目的（原文。評価の基準に使う）

「目的は人間が勉強会資料を見て20分から30分以内でその本質を理解することです。…この資料の目的は入り口です。…取っかかりのハードルを下げることです。」

## 参考（依頼者の指摘ではない）

- 公開前に AI が表5つを図5枚に置き換えた。別の AI の感想は「10章は、読んで自分が何をすればよいのかがわからなかった」「表は例の値の列挙に見えた」（事例ファイル2節）。
- `現状分析/A10a_レビュー結果_SpecKit10章.md` は、AI によるレビューの結果。
- 同じ資料の以前の日本語の指摘は #152、#158（10章は当時の拡張機能の章）。`feedback_pairs.jsonl` はその組で、この章の指摘ではない。
- 台帳は、この章の指摘の分類を「日本語の表現、図・表・画面、依頼の読み違い」としている（AI の分類）。

## 評価での使い方

- 「最初の版に当たる指摘」の表が、評価役に同じ指摘が出るかを見る対象である。
- 表にない指摘を評価役が出しても、誤りとは限らない（依頼者がすべてを指摘した記録ではない）。
## 当時のハーネス

- コミット：`66c47fbd820a763f6ddfd8eb4456d82b67e92c31`（PR の base。2026-12-31 18:23:01 +0900 Merge pull request #189 from plug-voice/claude/focused-dijkstra-iousgs）
- `.claude/skills/` を最後に変えたコミット：`9a6221d8b9f1ff868cf4e3d7ac4f7f157b5a0811（2026-12-31）`
- CLAUDE.md：180字。`.claude/` の md（assets を除く 12ファイル）：38,860字
- `.claude/settings.json`：あり
- 取り出し方：`git show 66c47fbd:CLAUDE.md`、`git ls-tree -r --name-only 66c47fbd .claude`
- ファイル（assets を除く）：`reminder.md`, `settings.json`, `skills/study-material-review/SKILL.md`, `skills/study-material-review/references/japanese-patterns.md`, `skills/study-material-review/references/review-points.md`, `skills/study-material-review/references/structure-patterns.md`, `skills/study-material-review/scripts/check_links.py`, `skills/study-material-review/scripts/count_ratio.py`, `skills/study-material-review/scripts/read_as_reader.py`, `skills/study-material-update/SKILL.md`, `skills/study-material-update/references/research.md`, `skills/study-material-update/scripts/list_claims.py`, `skills/study-material/SKILL.md`, `skills/study-material/references/japanese-patterns.md`, `skills/study-material/references/research.md`, `skills/study-material/references/structure-patterns.md`, `skills/study-material/references/writing-rules.md`, `skills/study-material/scripts/new_material.py`, `skills/study-material/scripts/read_as_reader.py`
- 作成時のセッションが実際に何を読んだかは、記録からは確かめられない（T1 は事例ファイル2節に記録がある）。
