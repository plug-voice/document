# T3 最初の版への指摘

対象の選定：git-github-study は事前調査の記録がない。copilot-hands-on は調査の記録と指摘がそろうので選んだ。

出所の区分はすべて「記録の文面（当時の AI が CLAUDE.md などに書いたもの。依頼者の発言そのままかは確かめられない）」。

## 最初の版に当たる指摘（3件）

| 番号 | PR | 指摘（引用は記録の文面） | 出所の区分 | 最初の版で当たる箇所 |
| --- | --- | --- | --- | --- |
| A1 | #160 | 「ハンズオンになっていない」（機能の説明と依頼の例を並べただけの資料） | 指摘 | 全章 |
| A2 | #160 | 「配布した zip を使っていない」 | 指摘 | 最初の版は1章で zip を展開し、2章以降で ring_buffer を開く。どの使い方を指すかは記録からわからない |
| A3 | #160 | 「AGENTS.md の効果をハンズオンの中で確認できない」 | 指摘 | 7章（「ビルドとテストは実行しない」を AGENTS.md に書く演習） |

記録では、2026-12-20 の時点で公開されていたのは最初の版（8章）だけである。ただし、開発ブランチには6章の中間の版（c664bb9、ee13f7f）があり、依頼者がどの版を見て指摘したかは確定できない。

## 同じ PR の依頼者の指定（要件の変更。最初の版の欠陥として数えない）

VS Code と Copilot CLI の両方を扱う。コード補完は扱わない。準備物は 1.1 にまとめる（当日に準備すると時間が足りなくなる）。機能ごとに効果がわかるサンプルを用意する。時間の目安は目次だけに書く（時間をたくさん書くと読みづらくなる）。

## 後の版への指摘（最初の版の評価には使わない）

- #162：タブと、両方を書いた本文が混ざっていた
- #164：1章の準備の節をタブにまとめる
- #174：参加者は VS Code か Copilot CLI のどちらか一方で行う（依頼の読み違い）
- #172（依頼されたレビュー。直すかは AI に任された）：手順どおりに進まない箇所など。最初の版にもある可能性があるが、確かめていない
- #175：AI の提案（推定）を依頼者が承認して、2.2 と 1.3 を絞った

`after_feedback/` は要件が変わっている（両方のツール、演習の形式）ので、最初の版と同じ条件の「正解」ではない。

## 直した前と後の組

`feedback_pairs.jsonl`（H06_before_after.jsonl から抜き出した 7組）。`before_in_baseline` が true の 1組は、`before` の文字列が最初の版にある（脚注記号、強調、空白を除いた部分一致で機械的に判定）。false の組は、後の版で生まれた文か、表記が変わった文である。組には、依頼者の指摘でなく AI の自己点検で直したものも含まれうる（各行の `trigger` を参照）。

## 評価での使い方

- 「最初の版に当たる指摘」の表が、評価役に同じ指摘が出るかを見る対象である。
- 表にない指摘を評価役が出しても、誤りとは限らない（依頼者がすべてを指摘した記録ではない）。

## 版

- 最初の版（`baseline/`）：PR #149 の head `913ef0cadc4e15f3894867ad8fa71d915c044c14`。md 9ファイル、本文 4,751字（md 全体 13,417字）、図 10枚、画面の画像 8枚
- 現在の版（`after_feedback/`）：作業ツリーの HEAD `d59239f5dc54585c14966d5a04e7523efd5b429f`（docs は origin/main と同じ）。本文 9,319字、画像 28枚

## 当時のハーネス

- コミット：`2e1867772080b2df3025340c9766e1592b3e1203`（PR の base。2026-12-17 09:00:40 +0900 Merge pull request #148 from xclang-brain/claude/inspiring-darwin-e9fxug）
- `.claude/skills/` を最後に変えたコミット：`f779396d4848e2daf14900343b231823f2276396（2026-12-16）`
- CLAUDE.md：46,676字。`.claude/` の md（assets を除く 8ファイル）：8,258字
- `.claude/settings.json`：あり
- 取り出し方：`git show 2e186777:CLAUDE.md`、`git ls-tree -r --name-only 2e186777 .claude`
- ファイル（assets を除く）：`reminder.md`, `settings.json`, `skills/study-material-review/SKILL.md`, `skills/study-material-review/references/review-points.md`, `skills/study-material-review/scripts/check_links.py`, `skills/study-material-review/scripts/count_ratio.py`, `skills/study-material-update/SKILL.md`, `skills/study-material-update/references/research.md`, `skills/study-material-update/scripts/list_claims.py`, `skills/study-material/SKILL.md`, `skills/study-material/references/research.md`, `skills/study-material/references/writing-rules.md`, `skills/study-material/scripts/new_material.py`
- 作成時のセッションが実際に何を読んだかは、記録からは確かめられない（T1 は事例ファイル2節に記録がある）。
