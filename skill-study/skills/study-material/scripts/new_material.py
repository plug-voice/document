#!/usr/bin/env python3
"""新しい資料のフォルダを、ひな形から作成する。

使い方:
    python new_material.py <フォルダ名> "<資料の題名>"

作成されるもの：mkdocs.yml、docs/index.md、デザインと図の部品（docs/stylesheets、docs/javascripts）、前提（premises.md）。
フォルダがすでにある場合は、上書きせずに終了する。
"""
import json
import shutil
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    folder, title = Path(sys.argv[1]), sys.argv[2]
    shutil.copytree(TEMPLATE, folder)
    for name, value in (("mkdocs.yml", json.dumps(title, ensure_ascii=False)), ("docs/index.md", title), ("premises.md", title)):
        path = folder / name
        path.write_text(path.read_text(encoding="utf-8").replace("{{title}}", value), encoding="utf-8")
    print(f"{folder} を作成した。次に、{folder}/premises.md を書く")


if __name__ == "__main__":
    main()
