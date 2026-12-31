# T2 最初の版への指摘

対象の選定：mcp-study は、調査の記録が1ファイルで、固有の指摘の記録がない。rag-study は材料がそろうが、指摘対応の PR が少ない。llm-study は、調査の記録（8件と報告）と最初の版がそろい、指摘の記録が多いので選んだ。

出所の区分はすべて「記録の文面（当時の AI が CLAUDE.md などに書いたもの。依頼者の発言そのままかは確かめられない）」。

## 最初の版に当たる指摘（9件）

| 番号 | PR | 指摘（引用は記録の文面） | 出所の区分 | 最初の版で当たる箇所 |
| --- | --- | --- | --- | --- |
| A1 | #144 | 「学習のタイミングと、ユーザーが使うタイミングがわかりづらかった」 | 指摘 | 1.1 の文「大量のテキストで学習し、入力されたテキストの続きを予測する」、1.3「学習した知識」と図 knowledge |
| A2 | #145 | 「章末の結論は、その章全体の総括にする」（1章と2章で、最後の節の内容だけを書いた） | 指摘 | 1章、2章の章末の結論 |
| A3 | #145 | 「見たことがない、話がややこしくなるだけ」（モデルの分類 Powerful、Versatile、Lightweight） | 指摘 | 2章の分類の表と結論、6章の表 |
| A4 | #145 | 「常識」（説明する前に語を使い、性質を述べた） | 指摘 | 記録の対象は、後の版（#143 以降）の3章冒頭「コンテキストウィンドウには上限があり」。最初の版の3章冒頭は、定義と上限を1文で書くので当たらない。同じ型として記録にある4章冒頭（圧縮、サブエージェント）、5章冒頭（ハーネス）は最初の版にある。3.1 の図の「セッション」、4.1 の表の「圧縮」は確かめていない |
| A5 | #145 | 「誰が渡すのかがわからない」（学習と入力の図） | 指摘 | 図 knowledge（最初の版の図には、渡す人の箱がないことを画像で確認した）。記録は「同じ図を描き直す前に指摘された」で、どの版の図への指摘かは確定できない |
| A6 | #146 | 「GitHub Copilot の話を出しすぎ。GitHub Copilot でないとできないのかと誤解される」 | 指摘 | 1.4「この送り直しは、人ではなく、GitHub Copilot が行っている」、5章など |
| A7 | #146 | 3.4 は「ほかと表現の仕方が違い、違和感がある」 | 指摘 | 3章の「精度も下がる。…」の節 |
| A8 | #146 | 「コンテキストウィンドウがエージェントごとにあり、分けることで大量の情報を扱える話ではないか」（要約） | 指摘 | 4.3 サブエージェントと結論 |
| A9 | #165 | 英語の語順のままの文（「LLM が返すのは、〜である」「より大きなモデル」など） | 指摘 | 5章「LLM が返すのは、回答か、ツールの呼び出しである。」など（「より大きなモデル」は、後の追加で生まれた文で、最初の版にはない） |

## 依頼による検証と追加依頼（指摘の件数に数えない）

- #143、#163、#170：依頼者の依頼で日本語を検証して直した。どの文が依頼者の指摘で、どれが AI の発見かは分けられない。#143 の記録の種類は、主語の変化、普通は組み合わせない語、「の」の連続と並列の後の読点。
- #147（パラメータの節と図）、#148（パラメータと単価）、#173（マルチモーダル LLM）：追加依頼。最初の版にないことを評価で求めない。`after_feedback/` にはこれらが入っている。

## 直した前と後の組

`feedback_pairs.jsonl`（H06_before_after.jsonl から抜き出した 59組）。`before_in_baseline` が true の 36組は、`before` の文字列が最初の版にある（脚注記号、強調、空白を除いた部分一致で機械的に判定）。false の組は、後の版で生まれた文か、表記が変わった文である。組には、依頼者の指摘でなく AI の自己点検で直したものも含まれうる（各行の `trigger` を参照）。

## 評価での使い方

- 「最初の版に当たる指摘」の表が、評価役に同じ指摘が出るかを見る対象である。
- 表にない指摘を評価役が出しても、誤りとは限らない（依頼者がすべてを指摘した記録ではない）。

## 版

- 最初の版（`baseline/`）：PR #142 の head `2e908058a2e5403d781694c9e9e852cbfc4e9497`。md 7ファイル、本文 4,451字（md 全体 17,011字）、図 16枚、画面の画像 0枚
- 現在の版（`after_feedback/`）：作業ツリーの HEAD `d59239f5dc54585c14966d5a04e7523efd5b429f`（docs は origin/main と同じ）。本文 5,129字、画像 19枚

## 当時のハーネス

- コミット：`b10b0e31a41f15a531ab8649696ca345810b9a12`（PR の base。2026-12-16 02:00:24 +0900 Merge pull request #141 from xclang-brain/claude/kind-carson-bynkkt）
- `.claude/skills/` を最後に変えたコミット：`23330443d1603326da5ac8b5e2e2219264805c2f（2026-12-14）`
- CLAUDE.md：39,229字。`.claude/` の md（assets を除く 8ファイル）：8,010字
- `.claude/settings.json`：あり
- 取り出し方：`git show b10b0e31:CLAUDE.md`、`git ls-tree -r --name-only b10b0e31 .claude`
- ファイル（assets を除く）：`reminder.md`, `settings.json`, `skills/study-material-review/SKILL.md`, `skills/study-material-review/references/review-points.md`, `skills/study-material-review/scripts/check_links.py`, `skills/study-material-review/scripts/count_ratio.py`, `skills/study-material-update/SKILL.md`, `skills/study-material-update/references/research.md`, `skills/study-material-update/scripts/list_claims.py`, `skills/study-material/SKILL.md`, `skills/study-material/references/research.md`, `skills/study-material/references/writing-rules.md`, `skills/study-material/scripts/new_material.py`
- 作成時のセッションが実際に何を読んだかは、記録からは確かめられない（T1 は事例ファイル2節に記録がある）。
