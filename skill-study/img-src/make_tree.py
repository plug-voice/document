#!/usr/bin/env python3
"""付録の図「3つのスキルのフォルダツリー」の SVG を作る。

使い方（skill-study/img-src/ で実行する）:
    python make_tree.py
    node render.js study-material-tree.svg ../docs/img/study-material-tree.png
    node render.js study-material-tree-narrow.svg ../docs/img/study-material-tree-narrow.png

スキルのファイルを増やしたり減らしたりしたら、下の TREE を直して、作り直す。
画像の alt に書く文も出力するので、docs/07-appendix.md の alt に写す。
"""
from pathlib import Path

# (スキル, [(ファイル, 説明) か (フォルダ, [(ファイル, 説明), ...])])
TREE = [
    ("study-material", [
        ("SKILL.md", "手順"),
        ("scripts", [
            ("new_material.py", "資料のフォルダを作成する"),
            ("draft.py", "別の AI に下書きを作成させる"),
            ("gate.py", "依頼者の評価を基準に文体を判定する"),
            ("roles.py", "別の AI を役として実行する部品"),
            ("check.py", "ビルド、英語、表示、文章量を確認する"),
            ("find_english.py", "説明のない英語を探す"),
            ("check_links.py", "リンクを検証する"),
            ("shots.js", "画面の画像を保存する"),
            ("preview.py", "依頼者に見せるページを作成する"),
            ("compare.py", "修正前と修正後を比較させる"),
            ("add_parts.py", "資料に図の部品を追加する"),
        ]),
        ("references", [
            ("brief.md", "書き手への依頼書"),
            ("design.md", "新しい資料の設計"),
            ("research.md", "調査と材料"),
            ("figures.md", "図の部品"),
            ("feedback.md", "指摘の受け方"),
            ("writing.md", "文の修正例"),
        ]),
        ("assets", [
            ("example/", "文体の手本"),
            ("judge/", "依頼者の評価（判定の基準）"),
            ("template/", "資料のひな形"),
            ("researcher.agent.md", "調査エージェントのひな形"),
        ]),
    ]),
    ("study-material-review", [
        ("SKILL.md", "手順"),
        ("scripts", [
            ("review.py", "別の AI に読ませ、候補を表示する"),
        ]),
    ]),
    ("study-material-update", [
        ("SKILL.md", "手順"),
        ("scripts", [
            ("list_claims.py", "出典と本文の行を一覧にする"),
        ]),
    ]),
]

LINE = '  <path d="{d}" stroke="#9aa6b2" stroke-width="1.5" fill="none"/>'
BOX = '  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#ffffff" stroke="#0b7a75" stroke-width="1.2"/>'
NAME = '  <text x="{x}" y="{y}" font-size="15" font-weight="700" fill="#1c2733">{t}</text>'
DESC = '  <text x="{x}" y="{y}" font-size="{s}" fill="#4a5766">{t}</text>'
DIR = '  <text x="{x}" y="{y}" font-size="{s}" font-weight="700" fill="#0b5f5b">{t}/</text>'

# 横長と、狭い画面用で、位置の決まりだけが違う
WIDE = dict(width=720, x0=75, trunk=85, x1=109, w1=536, stub=103, branch=119, x2=143, w2=502, h=32, gap=5,
            first=18, label=26, child=16, name_dx=14, name_dy=21, desc=lambda x: (345, 21, 14))
NARROW = dict(width=360, x0=14, trunk=24, x1=44, w1=302, stub=38, branch=54, x2=74, w2=272, h=52, gap=8,
              first=22, label=32, child=22, name_dx=14, name_dy=22, desc=lambda x: (x + 14, 42, 13))


def draw(g, tree=None):
    lines, items = [], []
    half = g["h"] // 2

    def box(x, w, top, name, desc):
        dx, dy, size = g["desc"](x)
        items.append(BOX.format(x=x, y=top, w=w, h=g["h"]))
        items.append(NAME.format(x=x + g["name_dx"], y=top + g["name_dy"], t=name))
        items.append(DESC.format(x=dx, y=top + dy, s=size, t=desc))

    y = 36  # スキルの名前の文字の下端
    bottom = 0
    for skill, children in tree or TREE:
        items.append(DIR.format(x=g["x0"], y=y, s=17, t=skill))
        at = len(lines)  # 幹の線は、そのスキルの線の先頭に置く
        trunk_to = y
        top = y + g["first"]
        for name, body in children:
            if isinstance(body, str):
                box(g["x1"], g["w1"], top, name, body)
                trunk_to = top + half
                lines.append(LINE.format(d=f"M{g['trunk']} {trunk_to} H{g['x1']}"))
                bottom = top + g["h"]
                top = bottom + g["gap"]
                continue
            base = bottom + g["label"]  # フォルダの名前の文字の下端
            items.append(DIR.format(x=g["x1"], y=base, s=15, t=name))
            trunk_to = base - 5
            lines.append(LINE.format(d=f"M{g['trunk']} {trunk_to} H{g['stub']}"))
            top = base + g["child"]
            for i, (fname, desc) in enumerate(body):
                box(g["x2"], g["w2"], top, fname, desc)
                mid = top + half
                if i < len(body) - 1:
                    lines.append(LINE.format(d=f"M{g['branch']} {mid} H{g['x2']}"))
                else:
                    lines.append(LINE.format(d=f"M{g['branch']} {base + 7} V{mid} H{g['x2']}"))
                bottom = top + g["h"]
                top = bottom + g["gap"]
        lines.insert(at, LINE.format(d=f"M{g['trunk']} {y + 6} V{trunk_to}"))
        y = bottom + 54
    height = bottom + 16
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {g["width"]} {height}" width="{g["width"]}" height="{height}" '
            'font-family="\'Noto Sans JP\', \'Yu Gothic\', \'Meiryo\', sans-serif">\n'
            f'  <rect width="{g["width"]}" height="{height}" fill="#ffffff"/>\n')
    return head + "\n" + "\n".join(lines) + "\n\n" + "\n".join(items) + "\n</svg>\n"


def alt():
    def phrase(desc, path):
        return f"{desc} {path}" if desc.endswith(("る", "す")) else f"{desc}の {path}"

    parts = []
    for skill, children in TREE:
        names = []
        for name, body in children:
            if isinstance(body, str):
                names.append(phrase(body, name))
            else:
                names += [phrase(desc, f"{name}/{fname}") for fname, desc in body]
        parts.append(f"{skill} は、" + "、".join(names))
    return "3つのスキルのフォルダツリー。" + "。".join(parts)


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    (here / "study-material-tree.svg").write_text(draw(WIDE), encoding="utf-8")
    (here / "study-material-tree-narrow.svg").write_text(draw(NARROW), encoding="utf-8")
    print(alt())
