# 使い方: python scripts/new_material.py <フォルダ名> "<資料の題名>"
# assets/template/ を複製し、資料のフォルダを作成する
import json
import shutil
import sys
from pathlib import Path

if len(sys.argv) != 3:
    sys.exit('使い方: python scripts/new_material.py <フォルダ名> "<資料の題名>"')
folder, title = Path(sys.argv[1]), sys.argv[2]
template = Path(__file__).resolve().parent.parent / "assets" / "template"

# フォルダがすでにあるときは、上書きせずにエラーで止まる
shutil.copytree(template, folder)

# mkdocs.yml には、題名を引用符で囲んだ文字列として書き込む
for name, value in [
    ("mkdocs.yml", json.dumps(title, ensure_ascii=False)),
    ("docs/index.md", title),
    ("premises.md", title),
]:
    path = folder / name
    text = path.read_text(encoding="utf-8")
    path.write_text(text.replace("{{title}}", value), encoding="utf-8")

for path in sorted(folder.rglob("*")):
    if path.is_file():
        print(path)
