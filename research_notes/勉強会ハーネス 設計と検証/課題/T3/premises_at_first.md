<!-- 当時は premises.md がなく、CLAUDE.md の「資料ごとの前提」に書いていた。コミット 913ef0cadc4e15f3894867ad8fa71d915c044c14。作成した AI が、資料を書いた PR で書いたもので、章の役割、例、図の一覧など、書いた結果も含む。書き手への入力にはしない -->

### GitHub Copilot ハンズオン（copilot-hands-on）

- 目的は、GitHub Copilot を使い慣れていない開発者が、入門的な使い方から少し発展的な使い方までを、手を動かして身に付けること（依頼者の言葉：部署に展開したが、使い慣れていない人が多い。入門的な内容からちょっとした発展的な内容までを、ハンズオン形式で実施したい）
- 読む人は、GitHub Copilot を展開された部署の開発者。使い慣れていない
- 分量は、1時間程度のハンズオンに収まる量にする。資料には、時間（所要時間、時間配分）を書かない（依頼者の指定。時間をたくさん書くと読みづらくなる）
- 参加者が操作するのは VS Code だけ。Copilot CLI は扱わない（依頼者の選択）
- C のコードをビルドできない参加者がいるので、ビルドを使わない演習にする。Agent による変更は、差分を読んで確認するところまで（依頼者の選択）
- 章の構成は依頼者の承認済み。変えない。1章＝準備、2章＝コード補完、3章＝質問、4章＝編集の依頼、5章＝依頼の書き方、6章＝計画、7章＝カスタム指示、8章＝スキル。スキルは、依頼者の選択で発展的な内容に入れた
- 各章の役割：1章＝VS Code で題材のフォルダを開き、サインインし、Chat ビューの設定を確認する。2章＝コメントと関数の宣言を入力すると、続きのコードが候補として表示される。候補は読んでから受け入れる。3章＝Ask は、ファイルを変更せずに、コードについて回答する。対象は `#` で指定する。4章＝Agent による変更は、承認、差分の確認、チェックポイントで、人が確認し、取り消せる。5章＝依頼に、目的、対象、制約、確認の方法を書くと、期待した結果が得られやすくなる。結果が期待と違うときは、同じチャットで依頼を追加する。6章＝`/plan` で計画を先に確認すると、方向の違いを、ファイルが変更される前に直せる。7章＝依頼のたびに書く決まりは、`AGENTS.md` に書く。8章＝決まった手順で行う作業は、スキルに書いておき、`/` で呼び出す
- 話は「1章（準備）→ 2章（エディタで候補を受け入れる）→ 3章（Chat ビューで質問する。ファイルは変更されない）→ 4章（編集を任せ、承認、差分、チェックポイントで確認する）→ 5章（依頼を具体的に書く）→ 6章（複数のファイルにまたがる変更は、計画を先に確認する）→ 7章（依頼のたびに書く決まりをファイルにする）→ 8章（決まった手順の作業をスキルにする）」と進める。5章と6章の依頼に書いた「ビルドとテストは実行しない」を、7章で `AGENTS.md` に移す
- 題材は、リングバッファを C で実装したプロジェクト `ring-buffer`（`copilot-hands-on/sample/ring-buffer/`。`ring_buffer.h`、`ring_buffer.c`、`docs/spec.md`）。`docs/download/ring-buffer.zip` で配布する。題材を変更したら、zip を作成し直す。各章の例は、2章が `rb_is_empty()`、4章が `rb_count()`、5章が NULL のチェック、6章が上書きするモード、7章が `rb_peek()`、8章がスキル `test-cases`。ほかの資料の題材は使わない
- 画面の操作の名前は、VS Code の英語の表示のまま書く（Ask、Agent、Allow Once、Skip、Keep、Undo、Restore Checkpoint、New Chat、Implement Plan など）。操作と仕様は、VS Code Docs（VS Code 1.151）の原文で確かめた
- 5章の依頼の4つの要素は「目的」「対象」「制約」「確認の方法」。VS Code Docs の Best practices の goal、target scope、constraints、verification check に当たる
- 画面は、Copilot にサインインしていないデスクトップ版の VS Code 1.151 で撮影した。応答、承認、差分、チェックポイント、補完の候補、Review Plan のカードの画面は撮影できないので、SVG の図で示した。1.3 の入力欄の画像は、VS Code Docs のもの（CC BY 3.0 US。脚注に書いた）
- `AGENTS.md` は、Explorer で作成する手順にした。Customizations の Instructions の「+」は、実際の画面では `AGENTS.md` を提示せず、指示ファイルのフォルダを尋ねた。スキルは、Customizations の Skills の「+」で `.github/skills` に作成する（実際の画面で確かめた）
- 図の元データは `copilot-hands-on/img-src/` の SVG（横長と、狭い画面用の `-narrow`）。`img-src/make_svg.py` で SVG を生成し、`img-src/render_all.sh` で `docs/img/` に PNG を書き出す。図を直すときは `make_svg.py` を直す。2章は `ghost-text`。3章は `ask-agent`。4章は `approval`、`keep-undo`、`checkpoint`。5章は `prompt-compare`、`chat-switch`。6章は `plan-flow`。7章は `agents-md`。8章は `instructions-skill`
- 事前調査は `reports/Copilot ハンズオン勉強会 事前調査.md` と `research_notes/Copilot ハンズオン勉強会 事前調査/`
