#!/usr/bin/env python3
"""資料に、図の部品（fig.css）と、狭い画面で表を読みやすくするスクリプト（fig.js）を追加する。

使い方:
    python add_parts.py <資料のフォルダ>

すでに追加されている資料では、ファイルを新しいものに置き換えるだけで、mkdocs.yml は変更しない。
"""
import shutil
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "template" / "docs"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    folder = Path(sys.argv[1])
    yml = folder / "mkdocs.yml"
    text = yml.read_text(encoding="utf-8")
    (folder / "docs/stylesheets").mkdir(parents=True, exist_ok=True)
    (folder / "docs/javascripts").mkdir(parents=True, exist_ok=True)
    shutil.copy(TEMPLATE / "stylesheets/fig.css", folder / "docs/stylesheets/fig.css")
    shutil.copy(TEMPLATE / "javascripts/fig.js", folder / "docs/javascripts/fig.js")

    def add(text, key, item, after=None):
        if item in text:
            return text
        if after and after in text:
            return text.replace(after + "\n", after + "\n  - " + item + "\n", 1)
        if key + ":\n" in text:
            return text.replace(key + ":\n", key + ":\n  - " + item + "\n", 1)
        return text.rstrip("\n") + "\n" + key + ":\n  - " + item + "\n"

    text = add(text, "extra_css", "stylesheets/fig.css", after="  - stylesheets/extra.css")
    text = add(text, "extra_javascript", "javascripts/fig.js", after="  - javascripts/extra.js")
    for ext in ("attr_list", "md_in_html", "def_list"):
        if "- " + ext not in text:
            text = add(text, "markdown_extensions", ext)
    yml.write_text(text, encoding="utf-8")
    print("図の部品を追加した：docs/stylesheets/fig.css、docs/javascripts/fig.js、mkdocs.yml")


if __name__ == "__main__":
    main()
