# 文と段落の「直す前と後」の組（評価役の調整用）

作成日 2026-12-31。元データは H06_before_after.jsonl（426組）、B04、H06 の報告。

## ファイル

| ファイル | 中身 | 件数 |
| --- | --- | ---: |
| pairs.jsonl | 本文の文の組（言い方だけが変わったと判定したもの） | 166 |
| cells.jsonl | 表のセル、図の alt、見出し、名詞句の組（同じ形式） | 69 |
| regressions.jsonl | 直して悪くなった例（逆向きの組） | 34 |
| excluded.jsonl | H06 のうち pairs、cells の行にしなかった組と理由 | 191 |

426 = pairs 166 + cells 69 + excluded 191。

## 項目

- `before`、`after`：最初の版の文と、採用した最後の版の文。`chain` に途中の版（pr、sha、trigger、text）を順に入れた。chain の先頭が before。
- `before_par`、`heading`、`file`、`base`：before を含む段落、直前の見出し、ファイル、コミット。`after_par`、`after_heading`、`after_file`、`after_sha` は after の版。alt の組の段落は `<picture>` のかたまり。
- `head`：H06 の PR の head。`after_sha` は、後の版をつないだ場合はその PR の merge コミット。
- `ops`：A〜F（下の表）。この作業で1人で付け直した。
- `trigger`：chain のどれかの版が user_feedback なら user_feedback。それ以外は最初の直しの値。版ごとの値は chain にある。H06 にない後の版は台帳の PR 単位の値。
- `survives`：after が origin/main（cd27391。PR #202 まで）の同じ資料の docs に、そのまま残っているか。脚注番号、リンク、強調記号、空白の違いは無視した。ローカルの main（4b6d574）は52コミット古いので使っていない。
- `after_merged`：false は未マージの PR #200 の版。
- `split`：fewshot（markdown-study、skill-study）、test（llm-study、spec-kit-study）、dev（そのほか）。
- `id`：`h06-NNNN` は H06 の id。`h06_row` は H06 の jsonl の行（0始まり）。

## pairs の件数

| split | trigger | survives=true | survives=false | 計 |
| --- | --- | ---: | ---: | ---: |
| fewshot | user_feedback | 16 | 22 | 38 |
| fewshot | user_request | 1 | 0 | 1 |
| fewshot | unknown | 1 | 0 | 1 |
| test | user_feedback | 22 | 3 | 25 |
| test | user_request | 26 | 14 | 40 |
| dev | user_feedback | 18 | 26 | 44 |
| dev | user_request | 5 | 6 | 11 |
| dev | self | 4 | 2 | 6 |
| 計 | | 93 | 73 | 166 |

## cells の件数

| split | trigger | survives=true | survives=false | 計 |
| --- | --- | ---: | ---: | ---: |
| fewshot | user_feedback | 3 | 13 | 16 |
| fewshot | user_request | 1 | 0 | 1 |
| test | user_feedback | 11 | 0 | 11 |
| test | user_request | 1 | 2 | 3 |
| test | self | 1 | 0 | 1 |
| dev | user_feedback | 34 | 1 | 35 |
| dev | user_request | 1 | 0 | 1 |
| dev | self | 1 | 0 | 1 |
| 計 | | 53 | 16 | 69 |

## ops の内訳（重複あり）

| ops | 内容 | pairs fewshot | pairs test | pairs dev | pairs 計 | cells |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| A | 名詞の連なりを動詞の文に開く | 1 | 5 | 9 | 15 | 8 |
| B | 主語・対象・条件・理由を書き足す | 8 | 10 | 9 | 27 | 9 |
| C | 英語の構文や語順を直す | 12 | 25 | 12 | 49 | 19 |
| D | 硬い語・据わりの悪い語の言い換え | 20 | 29 | 38 | 87 | 40 |
| E | 文を分ける・語順を入れ替える | 5 | 9 | 13 | 27 | 8 |
| F | 削る | 4 | 8 | 8 | 20 | 3 |

名詞句にする向きの直し（表、見出し）は A〜F に当てはまらないので、cells では近いもの（D、F、C）を付けた。

## 除いた件数と理由（excluded.jsonl）

| 理由 | 件数 |
| --- | ---: |
| 内容が変わった（数値・事実・名前・範囲・断定の強さ・理由の増減）、または迷う | 138 |
| 系列としてまとめた（最初の before の組に含めた） | 23 |
| 表記・脚注番号・章番号・句点・文体（です/ます）だけの差 | 15 |
| 往復した（正味の直しがない）か、戻された | 8 |
| 直して悪くなった（regressions.jsonl へ移した） | 4 |
| 分割の片方だけなど、対応が不完全 | 3 |

「系列としてまとめた」は捨てたのではなく、chain の中にある（一部は、最初の組が内容の変更で除かれたため、どこにも入らない）。
後の版が内容を変えた場合は、その手前の版を after にした。このとき survives はたいてい false になる。

## regressions.jsonl

| type | strength | 件数 |
| --- | --- | ---: |
| broken_japanese | worse | 4 |
| content_lost | worse | 19 |
| meaning_changed | worse | 4 |
| redundant | worse | 1 |
| stiff_japanese | worse | 1 |
| still_unnatural | still_unnatural | 1 |
| unclear_japanese | worse | 4 |

- `strength` が `worse` のものだけを「直した後のほうが悪い」の正解に使う。`still_unnatural`（h06r-327）は、直した後も不自然なだけで、悪くなったとは言えない。
- B04 の35件のうち、図化（#11）、大量削除（#12）、CLAUDE.md の行の混入（#14）は文の組にできないので入れていない。#10 は #9 と同じ直しなので #9 にまとめた。H06 の「after でもまだ不自然」のうち、「図の具体的な依頼で」は b04-15、「ハーネスは、ほかに、」は b04-17 と同じ。lint と CI の alt は、前との違いが「フック」を外した内容の変更なので入れていない。
- `content_lost`、`meaning_changed` は日本語の自然さではなく内容の悪化。日本語だけを判定する評価役には、`broken_japanese`、`unclear_japanese`、`redundant`、`stiff_japanese` を使う。
- b04-07 は h06-1111 と before が同じ（pairs の after はさらに後の版で、重複を解消したもの）。h06r-327 は h06-1177 と同じ組。

## 使うときの注意

1. after は依頼者が承認した正解ではない。どの組にも、依頼者が個々の文を良いと言った記録はない。`trigger=user_feedback` は PR 単位の分類で、その文を依頼者が指摘したという意味ではない。
2. `survives=true` は「後の PR で直されなかった」だけである。依頼者がその箇所を読んだかは確かめていない。最近の版（ai-ready-study など）ほど直される機会が少ない。
3. 「内容が同じか」「ops」「悪くなったか」は、AI の1回の読みである。第2の判定者も依頼者の確認もない。評価役の一致率を測る前に、test から30組ほどを依頼者に見せて、どちらがよいかを選んでもらうとよい。
4. 削る（F）や書き足す（B）の組は、削った語や足した語が前後の段落から分かるものを「内容は同じ」とした。厳しく判定するなら除く。
5. 評価は「after と一致するか」ではなく、前後を順不同で見せて「どちらがよいか」で行う。提示順は入れ替える。
6. test は llm-study と spec-kit-study の2資料だけで、user_request の組が多い。regressions は dev に偏り、test は1件しかないので、test の成績の確認には使えない。
7. fewshot の組を評価役の例に入れる場合、同じ文や同じ言い回しが test に無いことを確かめる。既存の型の一覧（japanese-patterns.md）の例には、この履歴の文が含まれると H06 が指摘している（重なりはこの作業では調べていない）。
8. 段落は版が違うので、対象の文以外も変わっていることがある。評価役には対象の文を示して判定させる。
