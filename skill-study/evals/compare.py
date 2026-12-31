#!/usr/bin/env python3
"""2つの版の資料を、画面の画像で読み比べさせる。作り方（スキル、依頼書、モデル）を変えたときに、良くなったかを確かめる。

使い方:
    python skill-study/evals/compare.py <資料のフォルダA> <資料のフォルダB> [章のファイル名 ...]
        [--b-chapters <B の章のファイル名> ...] [--judges opus,fable] [--reader "<読む人>"] [--out <結果を保存するフォルダ>]

- A と B は、同じ依頼から作った、同じ資料の2つの版（それぞれ mkdocs.yml のあるフォルダ）
- 章のファイル名を付けると、その章のページだけを比べる。B で章のファイル名が違うときは、--b-chapters で指定する
- 審査役を4回動かすので、数分かかる
- 審査役は、資料を作った経緯を知らない別の AI。A と B の順を入れ替えて、2回ずつ読む。
  順を入れ替えるのは、審査役に、後に読んだほうを選びやすい癖があるからである
- 出るのは、選ばれた回数と、決め手、それぞれの版でいちばん悪い所

読み比べでわかるのは、大きな差だけである。1回ずつの勝ち負けで決めず、同じ作り方で3本は作って比べる。
最後に決めるのは、依頼者である。
"""
import argparse
import itertools
import json
import shutil
import sys
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "skills" / "study-material" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import draft  # noqa: E402
import roles  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("chapters", nargs="*")
    ap.add_argument("--b-chapters", nargs="*")
    ap.add_argument("--judges", default="opus,fable")
    ap.add_argument("--reader", default=roles.READER)
    ap.add_argument("--out")
    args = ap.parse_args()
    roles.need_claude()
    root = Path(tempfile.mkdtemp(prefix="compare_"))
    pages = {"A": [Path(c).name[:-3] + ".html" for c in args.chapters]}
    pages["B"] = [Path(c).name[:-3] + ".html" for c in args.b_chapters] if args.b_chapters else pages["A"]
    for key, folder in (("A", args.a), ("B", args.b)):
        src = Path(folder).resolve()
        if not (src / "mkdocs.yml").is_file():
            sys.exit(f"資料のフォルダではない：{src}")
        if not draft.tiles(src.parent, src.name, pages[key], root / "pk" / key):
            sys.exit(f"画面の画像を作れなかった：{src}")
    scope = "入っているのは、資料のうち、一部の章のページです。" if pages["A"] else ""
    prompt = draft.JUDGE_HEAD.format(reader=args.reader) + draft.JUDGE_IMAGES.format(scope=scope) + draft.JUDGE_TAIL
    jobs, meta = [], []
    for x, y in itertools.permutations("AB", 2):
        mdir = root / "pair" / f"{x}{y}"
        shutil.copytree(root / "pk" / x, mdir / "A")
        shutil.copytree(root / "pk" / y, mdir / "B")
        for model in args.judges.split(","):
            jobs.append((prompt, draft.JUDGE_SCHEMA, mdir, model))
            meta.append((x, y, model))
    wins, rows = {"A": 0, "B": 0}, []
    for (x, y, model), ans in zip(meta, roles.ask_many(jobs)):
        if not ans:
            print(f"（{model} の答えを得られなかった）")
            continue
        won = x if ans["choice"] == "A" else y
        wins[won] += 1
        rows.append({"judge": model, "first": x, "won": won, "reason": roles.relabel(ans["reason"], x, y),
                     "worst_A": ans["worst_A"] if x == "A" else ans["worst_B"], "worst_B": ans["worst_B"] if x == "A" else ans["worst_A"]})
    print(f"選ばれた回数：A（{args.a}）{wins['A']}、B（{args.b}）{wins['B']}（費用：約 {roles.spent():.0f} ドル）\n")
    for r in rows:
        print(f"- {r['judge']}（先に読んだのは {r['first']}）：{r['won']} を選んだ。{r['reason']}")
        print(f"    - A のいちばん悪い所：{r['worst_A']}\n    - B のいちばん悪い所：{r['worst_B']}")
    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "result.json").write_text(json.dumps({"a": args.a, "b": args.b, "wins": wins, "cost": round(roles.spent(), 2), "rows": rows}, ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.rmtree(root, ignore_errors=True)


if __name__ == "__main__":
    main()
