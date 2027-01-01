# 勉強会資料のスキル

| スキル | 使うとき |
| --- | --- |
| `study-material` | 資料を作成、修正する |
| `study-material-review` | 資料をレビューする |
| `study-material-update` | 資料を最新の情報に更新する |

どの資料にも当てはまる手順は、この3つのスキルに書く。1つの資料だけの決まりは、その資料のフォルダの `premises.md` に書く。

## 仕組み

- このスキルを実行する AI は進行役であり、章や節の本文を自分では書かない。`study-material/scripts/draft.py` が、別の AI（書き手）3人に書かせ、依頼者の評価を基準にして1本を選び、伝わらない箇所を別の編集者に修正させ、事実を材料と照合する
- 編集者が書き換えた行は、判定役と指摘役がもう一度読む。再び挙がった行は、削除するか、書き換える前の文に戻す。編集者が言い換えて作成した文を、依頼者が不自然だと評価したためである
- 書き手に渡すのは、短い依頼書（`study-material/references/brief.md`）と、文体の手本（`study-material/assets/example/`）である。依頼書は、資料と同じ文体で書く。書き手の文体は、依頼書の文体に引きずられる
- 資料の日本語は、依頼者の評価を基準にして判定する（`study-material/scripts/gate.py`）。基準は `study-material/assets/judge/` にあり、依頼者から評価を受けるたびに追加する。AI だけの判断では、依頼者が不自然だと感じる文章を見分けられなかった
- 公開（main へのマージ）の前に依頼者の確認を取る仕組みは、スキルの外の `.claude/hooks/` にある。試験は `python .claude/hooks/test_hooks.py` で行う
- この形にした理由と、確認した結果は、`reports/勉強会ハーネス 設計と検証.md` にある

## スキルを変更するとき

- 指摘を受けるたびに、決まりを追加しない。決まりが増えると、書き手は決まりを守ることに気を取られる。依頼者の評価は、決まりにせず、判定の基準（`study-material/assets/judge/`）に追加する
- スキルの文章は、資料と同じ文体で書く。進行役の書く依頼書と、書き手の書く本文が、スキルの文体に引きずられる
- スキルには、AI がスキルなしでは間違えることだけを書く。過去の経緯と日付は書かない
- 正本は、このフォルダである。Claude Code 用の複製が `.claude/skills/` にある。変更したら複製し、差がないことを確かめる

    ```bash
    for s in study-material study-material-review study-material-update; do
      rm -rf .claude/skills/$s
      cp -r skill-study/skills/$s .claude/skills/$s
    done
    diff -r -x README.md skill-study/skills .claude/skills
    ```

- `study-material-review` と `study-material-update` は、`study-material` のスクリプトと手引きを使う。3つを、同じ場所に置く
- スキル勉強会の付録は、3つの `SKILL.md` を取り込んで表示する。スキルのファイルを増やしたり減らしたりしたら、`skill-study/img-src/make_tree.py` の一覧を直して図を作り直し、付録の alt を直す

## 変更を確認する

スキル、依頼書のひな形、使用するモデルを変更した場合は、同じ依頼から資料を作成し、文体の判定と、依頼者の評価で確認する。手順は `skill-study/evals/README.md` にある。
