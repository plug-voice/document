<!-- 当時は premises.md がなく、CLAUDE.md の「資料ごとの前提」に書いていた。コミット 2e908058a2e5403d781694c9e9e852cbfc4e9497。作成した AI が、資料を書いた PR で書いたもので、章の役割、例、図の一覧など、書いた結果も含む。書き手への入力にはしない -->

### LLM 勉強会資料（llm-study）

- 目的は、開発者が、LLM、コンテキストウィンドウ、ハーネスを理解したうえで、モデルの選択と、セッションを続ける・切り替える・圧縮するの判断を自分でできるようになること（依頼者が選んだ方向「使い方を判断できる」）
- 読む人は、GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者
- 依頼者が挙げた内容：LLM とは。各社の LLM（特に OpenAI と Anthropic。4段階、各社が公式に示す用途、GitHub Copilot CLI などで使うときのトークンあたりの単価）。コンテキストウィンドウ（LLM が参照する領域、サイズの制限、マルチエージェント、コンパクト、セッションの切り替え）。ハーネス（人は LLM を直接操作していない。GitHub Copilot CLI も GitHub Copilot もハーネス）
- 章の構成は依頼者の承認済み。変えない。1章＝LLM とは、2章＝各社の LLM、3章＝コンテキストウィンドウ、4章＝コンテキストの管理、5章＝ハーネス、6章＝場面ごとの判断
- 各章の役割：1章＝LLM は入力されたテキストの続きを生成するモデルで、使えるのは、学習した知識と、入力として渡された情報だけ。2章＝Anthropic と OpenAI は、性能と単価の違う4段階のモデルを提供している。作業の難しさに合わせて選ぶ。3章＝コンテキストウィンドウには上限があり、会話が続くほど埋まって、料金が増え、精度が下がる。4章＝履歴が今の作業に必要なら続け、不要なら新しいセッションを始める。長い作業は、圧縮とサブエージェントで続ける。5章＝人は GitHub Copilot というハーネスを介して LLM を使う。履歴の送り直し、ツールの実行、圧縮は、ハーネスが行う。6章＝モデルとエフォートレベルは作業の難しさで、セッションは履歴が必要かどうかで決める
- 話は「1章（LLM が使える情報）→ 2章（モデルと単価）→ 3章（コンテキストウィンドウが埋まる）→ 4章（履歴を今の作業に必要なものに絞る）→ 5章（それを行っているのはハーネス）→ 6章（場面ごとの選び方）」と進める。「LLM は前のリクエストを覚えておらず、履歴を毎回送り直す」（1.4）で、3章、4章、5章を通す
- 例は、CAN ドライバ（`can_driver.c`）への受信フィルタの追加で通す。ほかの資料の題材は使わない
- 扱うモデルは、Anthropic の4つ（Fable、Opus、Sonnet、Haiku）と OpenAI の4つ（Astra、Sol、Terra、Luna）。Google は扱わない（依頼者の指定は「特に OpenAI と Anthropic」。Google の段階は、一次情報で確かめられなかった）
- 「エフォートレベル」は、依頼者が承認した構成の語。GitHub Docs は「推論レベル」、Visual Studio Code Docs は thinking effort と書いている。2.4 の脚注に書く
- 依頼者の主張を、調査の結果で書き換えた点
    - 「マルチエージェントなら、実質的にコンテキストのサイズが増える」は、「サブエージェントは、別のコンテキストウィンドウで作業し、結果だけを返す。全体の料金が減るとは限らない」と書く（4.3）
    - 「同じ話題ならセッションを変えない」は、「履歴が今の作業に必要かどうかで決める」と書く。同じ作業でも、圧縮を繰り返したときと、誤った方向に進んだときは、新しく始める（4.1。GitHub Docs の「GitHub Copilotのコンテキストの管理」による）
    - 「必ずハーネスがある」は、「GitHub Copilot はハーネス」と書く。API は直接呼び出せるので、「必ず」とは書かない
- 単価は、GitHub Docs の「GitHub Copilot のモデルと価格設定」の、既定のレベルの100万トークンあたりの米ドルの価格（2026年12月時点）。GitHub Copilot は、2026年6月1日から、すべてのプランが AI クレジットでの課金になった
- モデルの選び方（2.5、6.1）は、GitHub Docs（迷ったら汎用のモデルから始める。エフォートレベルは既定で使い、複雑な作業のときだけ上げる）と、Anthropic の「Choosing the right model」（モデルを変えるより、エフォートレベルの調整のほうが有効なことが多い）による。Anthropic と OpenAI が API の利用者に勧める最初のモデル（Opus、Sol）は、GitHub Copilot での選び方と段階が違うので書いていない
- 1.2 の図のトークンの区切りは、tiktoken の `o200k_base` で実際に区切った結果
- 「ハーネス」の定義は、Visual Studio Code Docs の「Understand agent harnesses」に合わせる。ハーネスという語が指す範囲は話し手によって異なるので、5.1 の補足の枠にそう書く
- Copilot の画面は入れていない。サインインしていないので、Copilot CLI の `/context` と `/model` は表示できなかった。操作は図で示す
- 章末の結論で強調する語は、短くする。`.key-message strong` は行の途中で分かれないので、長い語句を強調すると、狭い画面で改行が崩れる
- 6.1 の表は、1列目が文の3列の表なので、`<div class="wrap-first" markdown>` で囲む（`docs/stylesheets/extra.css` の20）
- 図の元データは `llm-study/img-src/` の SVG（横長と、狭い画面用の `-narrow`）。`img-src/make_svg.py` で SVG を生成し、`img-src/render_all.sh` で `docs/img/` に PNG を書き出す。図を直すときは `make_svg.py` を直す。1章は `next-token`、`tokens`、`knowledge`、`history`。2章は `tiers`、`effort`。3章は `context-window`、`context-contents`、`context-growth`。4章は `session-switch`、`compaction`、`subagent`。5章は `harness`、`agent-loop`、`copilot-harness`、`model-harness`
- 事前調査は `reports/LLM 勉強会 事前調査.md` と `research_notes/LLM 勉強会 事前調査/`
