# 勉強会資料のスキル

| スキル | 使うとき |
| --- | --- |
| `study-material` | 資料を作成、修正する |
| `study-material-review` | 資料をレビューする |
| `study-material-update` | 資料を最新の情報に更新する |

どの資料にも当てはまる決まりは、この3つのスキルに書く。1つの資料だけの決まりは、その資料のフォルダの `premises.md` に書く。

## スキルを変更するとき

- スキルには、AI がスキルなしでは間違えることだけを書く。AI が知っていること、過去の経緯、日付は書かない
- 正本は、このフォルダである。Claude Code 用の複製が `.claude/skills/` にある。変更したら、`evals/` を除いて複製し、差がないことを確かめる

    ```bash
    for s in study-material study-material-review study-material-update; do
      rm -rf .claude/skills/$s
      cp -r skill-study/skills/$s .claude/skills/$s
      rm -rf .claude/skills/$s/evals
    done
    diff -r -x evals -x README.md skill-study/skills .claude/skills
    ```

- `references/japanese-patterns.md`、`references/structure-patterns.md`、`scripts/read_as_reader.py` は、作成とレビューのスキルで同じ内容にする
- `study-material/assets/example/markdown-study/` は、手本の資料である。`markdown-study/` の `mkdocs.yml`、`docs/`、`img-src/` の複製なので、Markdown 勉強会の資料を変更したら複製し直す
- スキル勉強会の付録は、3つの `SKILL.md` を取り込んで表示する。スキルのファイルを増やしたり減らしたりしたら、付録の図 `study-material-tree` と alt を直す

## eval

- ケースは、各スキルの `evals/` にある。`files/` の資料は、わざと欠陥や古い記述を入れたものなので、直さない
- 実行は `skill-study/evals/run_eval.py`、読む人の質問の確認は `skill-study/evals/reader_test.py` で行う。どちらも、リポジトリの外のフォルダで Claude Code を別プロセスとして起動する
- 採点は、形式（ビルド、リンク、図の有無）だけでなく、資料の質を見る
- 指摘の再発を防ぐために型や手順を足したら、指摘を受ける前の版の資料をレビューのスキルにかけ、指摘された箇所をスキルが自力で指摘できるかを数える。指摘できなければ、スキルを直してやり直す
- 型を足す前のスキルでも同じケースを実行し、指摘できる数を比べる。直した後の版の資料も同じスキルにかけ、足した型がほかの決まりと食い違って、直した書き方を不合格にしないことを確かめる
