#!/usr/bin/env python3
"""資料を、機械で調べられる範囲で調べ、一覧を出す。

使い方:
    python check.py <資料のフォルダ> [章のファイル名 ...] [--links]

章のファイル名を付けると、その章だけを調べる。章を足したときや、一部の章を直したときに使う。

調べること：
1. ビルド（mkdocs build --strict）の警告
2. 日本語の説明が付いていないかもしれない英語
3. スマートフォンの幅（390px）での、横のはみ出し、横に切れるコード、小さい字
4. 読む時間の見積もり（1分400字）
5. --links を付けると、外部のリンクが開けるか

出るのは、確かめる所の一覧である。件数を0にすることは、目的ではない。1件ずつ、直すか、そのままにする理由を決める。
画面の画像は、<資料のフォルダ>/.preview/ に保存する（Git には入れない）。
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import find_english  # noqa: E402


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    folder = Path(args[0])
    only = [Path(a).name for a in args[1:]]
    missing = [n for n in only if not (folder / "docs" / n).is_file()]
    if missing:
        sys.exit(f"章のファイルがない：{'、'.join(missing)}")
    todo = 0

    print("## 1. ビルド")
    site = Path(tempfile.mkdtemp(prefix="site_"))
    r = subprocess.run(["mkdocs", "build", "--strict", "-f", str(folder / "mkdocs.yml"), "-d", str(site)],
                       capture_output=True, text=True, env={**os.environ, "NO_MKDOCS_2_WARNING": "1"})
    lines = [l for l in (r.stdout + r.stderr).splitlines() if l.startswith(("WARNING", "ERROR", "Aborted"))]
    if r.returncode != 0:
        print("\n".join(lines) or r.stderr[-800:])
        print("ビルドが通らない。先に直す。")
        sys.exit(1)
    print("警告なし")

    print("\n## 2. 日本語の説明が付いていないかもしれない英語")
    found = find_english.scan(folder, only or None)
    for f, n, kind, text in found:
        print(f"- {f}:{n}　{kind}　{text}")
    print(f"{len(found)} 件" if found else "なし")
    todo += len(found)

    print("\n## 3. スマートフォンの幅での表示、4. 読む時間")
    preview = folder / ".preview"
    shutil.rmtree(preview, ignore_errors=True)
    if shutil.which("node"):
        pages = [n[:-3] + ".html" for n in only]
        r = subprocess.run(["node", str(HERE / "shots.js"), str(site), str(preview)] + pages, capture_output=True, text=True)
        report = preview / "report.json"
        if r.returncode == 0 and report.exists():
            total = 0
            for p in json.loads(report.read_text(encoding="utf-8")):
                total += p["chars"]
                notes = []
                if p["overflow"]:
                    notes.append("はみ出し：" + " / ".join(sorted(set(p["overflow"]))))
                if p["code_scroll"]:
                    notes.append(f"横に切れるコード {p['code_scroll']}個")
                if p["small_text"]:
                    notes.append("小さい字：" + " ".join(p["small_text"][:5]))
                if p.get("narrow"):
                    notes.append(f"PC の幅で、文が細切れに折り返す表の列 {len(p['narrow'])}個：" + " ".join(p["narrow"][:3]) + "（列を減らすか、ほかの列の文を短くする）")
                small_img = [i["src"] for i in p["images"] if i["scale"] < 0.5]
                if small_img:
                    notes.append("半分以下に縮む画像（字が小さくなる）：" + "、".join(small_img))
                todo += len(notes)
                print(f"- {p['page']}　約{p['chars']}字（約{p['minutes']}分）" + ("　" + "　".join(notes) if notes else ""))
            scope = "この章で" if only else "全体で"
            print(f"{scope}約{total}字、読む時間は約{round(total / 400)}分（1分400字で見積もった。図と表を読む時間は入っていない）。資料の全体で20〜30分が目安")
            shots = sorted(x.name for x in preview.glob("*.png"))
            print(f"画面の画像：{preview}/ に {len(shots)} 枚（{shots[0]} 〜 {shots[-1]}）。{len(shots)} 枚すべてを、順に開いて読む。飛ばさない")
        else:
            print("画面の画像を作れなかった：" + (r.stderr or r.stdout)[-400:])
    else:
        print("node がないので、画面の確認は行っていない。ビルドしたページをブラウザーの幅を狭めて開き、目で確かめる")

    if "--links" in sys.argv:
        print("\n## 5. 外部のリンク")
        r = subprocess.run([sys.executable, str(HERE / "check_links.py"), str(folder)], capture_output=True, text=True)
        bad = [l for l in r.stdout.splitlines() if not l.startswith("OK")]
        print("\n".join(bad) if bad else "すべて開ける")
        todo += len([l for l in bad if l.startswith(("NG", "REDIRECT"))])

    shutil.rmtree(site, ignore_errors=True)
    print(f"\n確かめる所は {todo} 件。1件ずつ、直すか、そのままにする理由を決める。")


if __name__ == "__main__":
    main()
