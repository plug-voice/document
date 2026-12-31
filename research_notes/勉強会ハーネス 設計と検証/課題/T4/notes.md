# T4 最初の版への指摘

出所の区分はすべて「記録の文面（当時の AI が CLAUDE.md などに書いたもの。依頼者の発言そのままかは確かめられない）」。

注意：「まだ全然日本語が不自然」は、最初の版（#167）そのものではなく、#168 で全章を日本語と無駄の観点で書き直し、#171 を経た版への指摘である（2026-12-28）。最初の版はそれより前の文なので、同じ指摘が当たると扱うが、これは推定である。

## 最初の版に当たる指摘（5件）

| 番号 | PR | 指摘（引用は記録の文面） | 出所の区分 | 最初の版で当たる箇所 |
| --- | --- | --- | --- | --- |
| A1 | #177 | 「まだ全然日本語が不自然」「警告レベル」「指摘の9割以上は日本語の不自然さ」 | 指摘 | 全章（読点の多い文、ガイドブックの硬い語）。#168 後の版への指摘 |
| A2 | #178 | 3.3 が「〜のことではない」という打ち消しから始まり、何を一番伝えたいのかがわからない。資料全体にある | 指摘 | 3.3 の1文目「AI-Ready は特定のファイル形式を指すものではなく、…」、節の書き出し |
| A3 | #179 | 「前後の文脈から浮いている。」 | 指摘 | 4.1 の最後の文（指摘の文は後の版で言い換えた形。最初の版は「2つ目のリスクは、実装と検証の速度に差がないときにも生じるので、…」） |
| A4 | #181 | 4.4「完了の定義」は「何を言いたいか全然わからない」（H13 は「超当たり前」も記録） | 指摘 | 4.4 |
| A5 | #183 | 「薄っぺらい水平展開、再発防止は許されない」「自然言語の文書の修正は、スクリプトで解決できない」。AI の記録では、5.1〜5.4 は1節ずつ聞かれると不自然だった | 指摘（進め方を含む） | 5章の全節（最初の版の文がそのまま残っていたかは、組ごとに `before_in_baseline` を参照） |

## 指摘の件数に数えないもの

- #167 の作成中：「提案が長すぎて読めない。承認もできない」（資料ではなく、構成案の出し方への指摘）
- #168：公開の後に、依頼者の依頼で日本語と無駄な文を検証して全章を書き直した。依頼者がどの文を指したかの記録はない

## 直した前と後の組

`feedback_pairs.jsonl`（H06_before_after.jsonl から抜き出した 102組）。`before_in_baseline` が true の 55組は、`before` の文字列が最初の版にある（脚注記号、強調、空白を除いた部分一致で機械的に判定）。false の組は、後の版で生まれた文か、表記が変わった文である。組には、依頼者の指摘でなく AI の自己点検で直したものも含まれうる（各行の `trigger` を参照）。

## 評価での使い方

- 「最初の版に当たる指摘」の表が、評価役に同じ指摘が出るかを見る対象である。
- 表にない指摘を評価役が出しても、誤りとは限らない（依頼者がすべてを指摘した記録ではない）。

## 版

- 最初の版（`baseline/`）：PR #167 の head `bbe35921a742361e449c9f2dfb36cf7d79adc795`。md 8ファイル、本文 7,135字（md 全体 24,956字）、図 24枚、画面の画像 0枚
- 現在の版（`after_feedback/`）：作業ツリーの HEAD `d59239f5dc54585c14966d5a04e7523efd5b429f`（docs は origin/main と同じ）。本文 6,219字、画像 24枚

## 当時のハーネス

- コミット：`d5a947ffdc83c2857a7935c8cc28fd3ca627fa72`（PR の base。2026-12-20 18:29:41 +0900 Merge pull request #166 from plug-voice/claude/serene-mccarthy-59id27）
- `.claude/skills/` を最後に変えたコミット：`4f6bc3f4b8fb6236cc4af58dc4173b15133a9912（2026-12-20）`
- CLAUDE.md：69,251字。`.claude/` の md（assets を除く 8ファイル）：11,215字
- `.claude/settings.json`：あり
- 取り出し方：`git show d5a947ff:CLAUDE.md`、`git ls-tree -r --name-only d5a947ff .claude`
- ファイル（assets を除く）：`reminder.md`, `settings.json`, `skills/study-material-review/SKILL.md`, `skills/study-material-review/references/review-points.md`, `skills/study-material-review/scripts/check_links.py`, `skills/study-material-review/scripts/count_ratio.py`, `skills/study-material-update/SKILL.md`, `skills/study-material-update/references/research.md`, `skills/study-material-update/scripts/list_claims.py`, `skills/study-material/SKILL.md`, `skills/study-material/references/research.md`, `skills/study-material/references/writing-rules.md`, `skills/study-material/scripts/new_material.py`
- 作成時のセッションが実際に何を読んだかは、記録からは確かめられない（T1 は事例ファイル2節に記録がある）。
