# 勉強会資料のスキル

| スキル | 使うとき |
| --- | --- |
| `study-material` | 資料を作成、修正する |
| `study-material-review` | 資料をレビューする |
| `study-material-update` | 資料を最新の情報に更新する |

どの資料にも当てはまる手順は、この3つのスキルに書く。1つの資料だけの決まりは、その資料のフォルダの `premises.md` に書く。

## しくみ

- 作業をしている AI は、進行役である。章や節の文章を、自分では書かない。`study-material/scripts/draft.py` が、新しい文脈の書き手3人に書かせ、画面の画像の読み比べで1本を選び、別の編集者に2回直させ、事実を材料と突き合わせる
- 書き手に渡すのは、短い依頼書（`study-material/references/brief.md`）だけである。書き方の決まりを多く渡すと、下書きが細かい話で埋まる
- 公開（main へのマージ）の前に依頼者の確認を取る仕組みは、スキルの外の `.claude/hooks/` にある。試験は `python .claude/hooks/test_hooks.py` で行う
- この形にした理由と、確かめた結果は、`reports/勉強会ハーネス 設計と検証.md` にある

## スキルを変更するとき

- 指摘を受けるたびに、決まりを足さない。決まりが増えると、書き手は決まりを守ることに気を取られ、読む人のことを考えなくなる。足す前に、下の「変更を確かめる」で確かめる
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

## 変更を確かめる

スキル、依頼書のひな形、使うモデルを変えたときは、変える前と後で、同じ依頼から資料を作り、読み比べさせる。手順は、`skill-study/evals/README.md` にある。
