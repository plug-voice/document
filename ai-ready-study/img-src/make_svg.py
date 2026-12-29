# 図の SVG を書き出す。横長と、狭い画面用の -narrow を作る。
# 使い方：python3 make_svg.py（このフォルダに SVG を書き出す）
# PNG は render_all.sh で書き出す：sh render_all.sh
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent

# 色（ほかの資料の図と同じ）
TEAL_BG, TEAL, TEAL_TX = "#e6f3f2", "#0b7a75", "#0b5f5b"   # AI
NAVY = "#14304d"                                            # 人、見出し
GRAY_BG, GRAY_LN, INK = "#f4f7fa", "#d5dde6", "#1c2733"     # 一般の箱
MUTED = "#4a5766"                                           # 補助の文字、線
AMBER_BG, AMBER = "#fdf6e3", "#b7791f"                      # 注意、制限
RED_BG, RED = "#fbeaea", "#b83232"                          # 使えない
LIGHT = "#a3b1bf"

FONT = "'Noto Sans JP', 'Yu Gothic', 'Meiryo', sans-serif"

WARN = []


def tw(s, size, bold=False):
    # 文字列の幅の見積もり。全角は 1 文字、半角は 0.56 文字として数える
    w = sum(size * (0.56 if ord(ch) < 0x2000 else 1.0) for ch in s)
    return w * (1.03 if bold else 1.0)


class Svg:
    def __init__(self, w, h, name=""):
        self.w, self.h, self.items, self.name = w, h, [], name

    def add(self, s):
        self.items.append(s)

    def box(self, x, y, w, h, style="gray", rx=8, dash=False):
        fill, stroke, sw = {
            "gray": (GRAY_BG, GRAY_LN, 1.5),
            "ai": (TEAL_BG, TEAL, 1.5),
            "human": (NAVY, NAVY, 1.5),
            "amber": (AMBER_BG, AMBER, 1.5),
            "red": (RED_BG, RED, 1.5),
            "white": ("#ffffff", NAVY, 2),
            "outline": ("#ffffff", LIGHT, 1.5),
            "plain": ("#ffffff", GRAY_LN, 1.5),
            "aiwhite": ("#ffffff", TEAL, 1.5),
        }[style]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, s, size=16, bold=False, color=INK, anchor="middle", lh=None, maxw=None):
        # y は、行のまとまりの中央
        lines = s if isinstance(s, list) else [s]
        lh = lh or size * 1.4
        y0 = y - (len(lines) - 1) * lh / 2
        w = ' font-weight="700"' if bold else ""
        for i, line in enumerate(lines):
            if maxw and tw(line, size, bold) > maxw:
                WARN.append(f"{self.name}: 「{line}」 {tw(line, size, bold):.0f} > {maxw:.0f}")
            self.add(f'<text x="{x}" y="{y0 + i * lh + size * 0.35:.1f}" text-anchor="{anchor}" font-size="{size}"{w} fill="{color}">{line}</text>')

    def label(self, x, y, w, h, s, style="gray", size=16, bold=True, color=None, sub=None, subsize=13, dash=False, rx=8):
        # 箱と、中央の文字。sub は下の補足の行
        self.box(x, y, w, h, style, dash=dash, rx=rx)
        if color is None:
            color = {"ai": TEAL_TX, "human": "#ffffff", "amber": "#7a4d0f", "red": RED, "aiwhite": TEAL_TX,
                     "outline": MUTED}.get(style, INK)
        lines = s if isinstance(s, list) else [s]
        if sub:
            subl = sub if isinstance(sub, list) else [sub]
            total = len(lines) * size * 1.35 + len(subl) * subsize * 1.4 + 2
            top = y + h / 2 - total / 2
            for i, line in enumerate(lines):
                self.text(x + w / 2, top + size * 0.68 + i * size * 1.35, line, size, bold, color, maxw=w - 10)
            sc = "#dbe4ee" if style == "human" else MUTED
            base = top + len(lines) * size * 1.35 + 2
            for i, line in enumerate(subl):
                self.text(x + w / 2, base + subsize * 0.7 + i * subsize * 1.4, line, subsize, False, sc, maxw=w - 10)
        else:
            self.text(x + w / 2, y + h / 2, lines, size, bold, color, maxw=w - 10)

    def left(self, x, y, lines, size=14, bold=False, color=INK, lh=None, maxw=None):
        # 左ぞろえの複数行。y は 1 行目の中央
        lh = lh or size * 1.5
        for i, line in enumerate(lines if isinstance(lines, list) else [lines]):
            self.text(x, y + i * lh, line, size, bold, color, "start", maxw=maxw)

    def arrow(self, x1, y1, x2, y2, color=MUTED, width=2.2, dash=False):
        m = {TEAL: "arrow", MUTED: "arrow-gray", NAVY: "arrow-navy", RED: "arrow-red"}[color]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{d} marker-end="url(#{m})"/>')

    def path(self, d, color=MUTED, width=2.2, arrow=True, dash=False):
        m = {TEAL: "arrow", MUTED: "arrow-gray", NAVY: "arrow-navy", RED: "arrow-red"}[color]
        a = f' marker-end="url(#{m})"' if arrow else ""
        ds = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{ds}{a}/>')

    def line(self, x1, y1, x2, y2, color=LIGHT, width=1.5, dash=False):
        d = ' stroke-dasharray="5 4"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{d}/>')

    def mark(self, x, y, ok, size=20):
        # ○ と × の印
        if ok:
            self.add(f'<circle cx="{x}" cy="{y}" r="{size * 0.42}" fill="none" stroke="{TEAL}" stroke-width="3"/>')
        else:
            r = size * 0.36
            self.add(f'<path d="M{x - r} {y - r} L{x + r} {y + r} M{x + r} {y - r} L{x - r} {y + r}" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')

    def file(self, x, y, w, h, name, size=14, style="plain", sub=None):
        # ファイルを表す箱。右上の角を折る
        c = 12
        fill, stroke = {"plain": ("#ffffff", LIGHT), "ai": (TEAL_BG, TEAL), "gray": (GRAY_BG, LIGHT)}[style]
        self.add(f'<path d="M{x} {y} H{x + w - c} L{x + w} {y + c} V{y + h} H{x} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.5" stroke-linejoin="round"/>')
        self.add(f'<path d="M{x + w - c} {y} V{y + c} H{x + w}" fill="none" stroke="{stroke}" stroke-width="1.5"/>')
        if sub:
            self.text(x + w / 2, y + h / 2 - size * 0.55, name, size, True, INK, maxw=w - 10)
            self.text(x + w / 2, y + h / 2 + size * 0.75, sub, size - 2, False, MUTED, maxw=w - 10)
        else:
            self.text(x + w / 2, y + h / 2, name, size, False, INK, maxw=w - 10)

    def say(self, x, y, w, h, lines, size=14, who="依頼"):
        # チャットの依頼の文。左に見出しを付ける
        self.box(x, y, w, h, "white", rx=14)
        self.text(x + 14, y + 16, who, 12, True, MUTED, "start")
        ls = lines if isinstance(lines, list) else [lines]
        y0 = y + 16 + (h - 16) / 2 - (len(ls) - 1) * size * 1.45 / 2 - 2
        for i, line in enumerate(ls):
            self.text(x + 14, y0 + i * size * 1.45, line, size, False, INK, "start", maxw=w - 24)

    def write(self, name):
        markers = "".join(
            f'<marker id="{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
            for i, c in [("arrow", TEAL), ("arrow-gray", MUTED), ("arrow-navy", NAVY), ("arrow-red", RED)])
        body = "\n  ".join(self.items)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}">\n'
               f'  <defs>{markers}</defs>\n  <rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n  {body}\n</svg>\n')
        (OUT / name).write_text(svg, encoding="utf-8")


def new(name, n, wide, narrow):
    # wide と narrow は (幅, 高さ)
    w, h = narrow if n else wide
    return Svg(w, h, name + ("-narrow" if n else ""))


def done(s):
    s.write(s.name + ".svg")



def wrap(s, size, maxw, bold=False):
    # 「、」「。」の後で折り返す。それでも収まらないときは、文字の単位で折り返す
    lines, cur = [], ""
    for t in re.findall(r"[^、。]*[、。]?", s):
        if not t:
            continue
        if tw(cur + t, size, bold) <= maxw:
            cur += t
        elif cur and tw(t, size, bold) <= maxw:
            lines.append(cur)
            cur = t
        else:
            for ch in t:
                if tw(cur + ch, size, bold) > maxw and ch not in "、。）」":
                    lines.append(cur)
                    cur = ch
                else:
                    cur += ch
    if cur:
        lines.append(cur)
    return lines


def para(s, x, y, text, size, maxw, color=INK, bold=False, lh=None):
    # 左ぞろえの段落。y は 1 行目の中央。行数を返す
    lines = text if isinstance(text, list) else wrap(text, size, maxw, bold)
    s.left(x, y, lines, size, bold, color, lh or size * 1.5, maxw=maxw)
    return len(lines)


def cpara(s, cx, cy, text, size, maxw, color=INK, bold=False, lh=None):
    # 中央ぞろえの段落。cy は、行のまとまりの中央
    lines = text if isinstance(text, list) else wrap(text, size, maxw, bold)
    s.text(cx, cy, lines, size, bold, color, lh=lh or size * 1.45, maxw=maxw)


def tri(s, x, y, color=MUTED, r=5):
    # 右向きの小さな三角。箱と箱の間が狭いときの矢印
    s.add(f'<path d="M{x - r} {y - r} L{x + r} {y} L{x - r} {y + r} Z" fill="{color}"/>')


def tri_down(s, x, y, color=MUTED, r=5):
    s.add(f'<path d="M{x - r} {y - r} L{x + r} {y - r} L{x} {y + r} Z" fill="{color}"/>')


def note(s, x, y, ok, text, size=13, color=None, maxw=None):
    # ○ か × の印と、その右の文。y は文の中央
    s.mark(x + 8, y, ok, 18)
    s.text(x + 24, y, text, size, True, color or (TEAL_TX if ok else RED), "start", maxw=maxw)


def codebox(s, x, y, w, h, title, lines, size=12.5, style="plain", lh=None, tcolor=INK):
    # 見出しの帯が付いた、ファイルの中身や出力を表す箱。lines の要素が ("b", 文) のときは太字
    lh = lh or size * 1.6
    head = 26
    s.box(x, y, w, h, style, rx=6)
    fill = {"plain": GRAY_BG, "aiwhite": TEAL_BG, "red": "#f6d9d9", "ai": "#d3e9e7"}[style]
    stroke = {"plain": GRAY_LN, "aiwhite": TEAL, "red": RED, "ai": TEAL}[style]
    s.add(f'<path d="M{x} {y + head} V{y + 6} a6 6 0 0 1 6 -6 H{x + w - 6} a6 6 0 0 1 6 6 V{y + head} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
    s.text(x + 12, y + head / 2, title, 12, True, {"red": RED, "aiwhite": TEAL_TX, "ai": TEAL_TX}.get(style, MUTED), "start", maxw=w - 20)
    n = len(lines)
    y0 = y + head + (h - head) / 2 - (n - 1) * lh / 2
    for i, line in enumerate(lines):
        bold, color = False, tcolor
        if isinstance(line, tuple):
            kind, line = line
            bold = "b" in kind
            color = {"r": RED, "g": TEAL_TX, "m": MUTED}.get(kind[-1], tcolor)
        s.text(x + 12, y0 + i * lh, line, size, bold, color, "start", maxw=w - 20)




def icon(s, x, y, kind, color=MUTED, fill="#ffffff"):
    # フォルダ（d）とファイル（f）の小さな絵。x は左端、y は中央
    if kind == "d":
        s.add(f'<path d="M{x} {y - 6} h5 l2 2 h8 v10 h-15 z" fill="{fill}" stroke="{color}" stroke-width="1.3" stroke-linejoin="round"/>')
    elif kind == "f":
        s.add(f'<path d="M{x + 2} {y - 7} h7 l3 3 v11 h-10 z" fill="{fill}" stroke="{color}" stroke-width="1.3" stroke-linejoin="round"/>')


def chip(s, x, y, text, style="amber", size=11.5, anchor="start"):
    # 小さな札。x は左端（anchor が end のときは右端）、y は中央。幅を返す
    w = tw(text, size, True) + 16
    if anchor == "end":
        x = x - w
    fill, stroke, col = {
        "amber": (AMBER_BG, AMBER, "#7a4d0f"),
        "ai": (TEAL_BG, TEAL, TEAL_TX),
        "gray": (GRAY_BG, LIGHT, MUTED),
        "navy": (NAVY, NAVY, "#ffffff"),
        "red": (RED_BG, RED, RED),
    }[style]
    s.add(f'<rect x="{x:.0f}" y="{y - 10}" width="{w:.0f}" height="20" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
    s.text(x + w / 2, y, text, size, True, col)
    return w


def tree(s, x, y, rows, rh=28, size=14, indent=22):
    # フォルダツリー。rows は (深さ, 名前, 種類 d/f/-, 見た目 None/new/dim/bold)。各行の中央の y の一覧を返す
    ys = [y + i * rh for i in range(len(rows))]
    for i, (d, name, kind, look) in enumerate(rows):
        if d > 0:
            p = max(j for j in range(i) if rows[j][0] == d - 1)
            xv = x + (d - 1) * indent + 7
            s.line(xv, ys[p] + 9, xv, ys[i], LIGHT, 1.3)
            s.line(xv, ys[i], x + d * indent - 3, ys[i], LIGHT, 1.3)
        col, ic, fill, bold = INK, MUTED, "#ffffff", False
        if look == "new":
            col, ic, fill, bold = TEAL_TX, TEAL, TEAL_BG, True
        elif look == "dim":
            col, ic = MUTED, LIGHT
        elif look == "bold":
            bold = True
        xi = x + d * indent
        if kind in ("d", "f"):
            icon(s, xi, ys[i], kind, ic, fill)
            s.text(xi + 21, ys[i], name, size, bold, col, "start")
        else:
            s.text(xi + 2, ys[i], name, size, bold, col, "start")
    return ys


AMBER_TX = "#7a4d0f"
LIGHT_ARROW = MUTED


# ---------- 1章 ----------

def guess(n):
    # 仕様に書かれていないことを、AI が推測で補う
    if not n:
        rows = [("何 mm 以下で停止するか", "100 mm 以下で停止する"),
                ("どれだけ続いたら停止するか", "すぐに停止する"),
                ("どうなれば運転に戻すか", "水位が戻ったら、自動で運転する")]
        s = new("guess", n, (720, 292), None)
        codebox(s, 110, 10, 500, 62, "仕様", ["水位が低いときは、ポンプを停止する。"], 15)
        s.text(180, 96, "書かれていないこと", 13.5, True, AMBER_TX)
        s.text(540, 96, "AI の推測", 13.5, True, TEAL_TX)
        for i, (a, b) in enumerate(rows):
            y = 112 + i * 58
            s.label(20, y, 320, 48, a, "amber", 14.5)
            s.arrow(346, y + 24, 374, y + 24, TEAL)
            s.label(380, y, 320, 48, b, "ai", 14.5)
    else:
        rows = [(["何 mm 以下で", "停止するか"], ["100 mm 以下で", "停止する"]),
                (["どれだけ続いたら", "停止するか"], ["すぐに停止する"]),
                (["どうなれば", "運転に戻すか"], ["水位が戻ったら、", "自動で運転する"])]
        s = new("guess", n, None, (400, 286))
        codebox(s, 10, 10, 380, 60, "仕様", ["水位が低いときは、ポンプを停止する。"], 14)
        s.text(98, 92, "書かれていないこと", 12.5, True, AMBER_TX)
        s.text(300, 92, "AI の推測", 12.5, True, TEAL_TX)
        for i, (a, b) in enumerate(rows):
            y = 106 + i * 58
            s.label(10, y, 176, 50, a, "amber", 12.5)
            tri(s, 198, y + 25, TEAL)
            s.label(210, y, 180, 50, b, "ai", 12.5)
    done(s)


def structure_roles(n):
    # 構造の3つの役割
    rows = [("書く場所を決める", ["書かれていないことに", "気づける"], "3章、5章"),
            ("文書を分ける", ["必要な箇所だけを", "AI に読ませられる"], "2章、6章、7章"),
            ("形をそろえる", ["抜けと食い違いを", "機械で検査できる"], "4章、8章")]
    if not n:
        s = new("structure-roles", n, (720, 196), None)
        for i, (a, b, c) in enumerate(rows):
            x = 20 + i * 233
            s.label(x, 14, 214, 48, a, "white", 16)
            s.arrow(x + 107, 66, x + 107, 92, TEAL)
            s.label(x, 96, 214, 86, b, "ai", 14.5, sub=c, subsize=12.5)
    else:
        s = new("structure-roles", n, None, (400, 264))
        for i, (a, b, c) in enumerate(rows):
            y = 8 + i * 86
            s.label(10, y + 13, 140, 50, a, "white", 13.5)
            tri(s, 162, y + 38, TEAL)
            s.label(174, y, 216, 76, b, "ai", 13.5, sub=c, subsize=12)
    done(s)


# ---------- 2章 ----------

def feature_folders(n):
    # Spec Kit と Kiro は、機能ごとのフォルダに、要件、設計、実装タスクを置く
    sk = [(0, "specs/", "d", None), (1, "003-user-auth/", "d", "new"),
          (2, "spec.md", "f", None), (2, "plan.md", "f", None), (2, "tasks.md", "f", None)]
    ki = [(0, ".kiro/specs/", "d", None), (1, "github-issue-automation/", "d", "new"),
          (2, "requirements.md", "f", None), (2, "design.md", "f", None), (2, "tasks.md", "f", None)]
    kinds = ["要件", "設計", "実装タスク"]

    def panel(x, y, w, title, rows, size, indent, cx):
        s.box(x, y, w, 190, "outline", rx=6)
        s.text(x + 14, y + 20, title, 14, True, NAVY, "start")
        chip(s, x + w - 12, y + 20, "機能ごとのフォルダ", "ai", 11.5, "end")
        ys = tree(s, x + 16, y + 52, rows, 29, size, indent)
        for i, k in enumerate(kinds):
            chip(s, x + cx, ys[2 + i], k, "gray", 11.5)

    if not n:
        s = new("feature-folders", n, (720, 210), None)
        panel(10, 10, 345, "Spec Kit", sk, 14, 22, 228)
        panel(365, 10, 345, "Kiro", ki, 14, 22, 228)
    else:
        s = new("feature-folders", n, None, (400, 410))
        panel(10, 10, 380, "Spec Kit", sk, 14, 22, 240)
        panel(10, 210, 380, "Kiro", ki, 14, 22, 240)
    done(s)


def openai_docs(n):
    # AGENTS.md は目次で、詳しい内容は docs/ の文書に分ける
    rows = [(0, "docs/", "d", "bold"),
            (1, "design-docs/", "d", None), (1, "exec-plans/", "d", None), (1, "generated/", "d", None),
            (1, "product-specs/", "d", None), (1, "references/", "d", None),
            (1, "DESIGN.md、FRONTEND.md、PLANS.md", "f", None),
            (1, "PRODUCT_SENSE.md、QUALITY_SCORE.md", "f", None),
            (1, "RELIABILITY.md、SECURITY.md", "f", None)]
    notes = ["設計の文書", "実行計画", "生成した文書", "製品の仕様", "参考資料"]
    if not n:
        s = new("openai-docs", n, (720, 296), None)
        chip(s, 30, 84, "AI が毎回読み込む", "ai", 12)
        s.file(20, 102, 210, 76, "AGENTS.md", 15, "ai", sub="約100行の目次")
        s.arrow(236, 140, 296, 140, TEAL)
        s.text(266, 124, "場所を書く", 11.5, True, TEAL_TX)
        s.box(302, 10, 408, 276, "outline", rx=6)
        chip(s, 698, 30, "AI は、必要な文書だけを読む", "gray", 12, "end")
        ys = tree(s, 318, 30, rows, 28, 13.5, 22)
        for i, t in enumerate(notes):
            s.text(500, ys[1 + i], t, 12.5, False, MUTED, "start")
    else:
        s = new("openai-docs", n, None, (400, 390))
        chip(s, 18, 20, "AI が毎回読み込む", "ai", 12)
        s.file(10, 36, 380, 56, "AGENTS.md", 14.5, "ai", sub="約100行の目次")
        s.arrow(200, 96, 200, 124, TEAL)
        s.text(212, 110, "場所を書く", 11.5, True, TEAL_TX, "start")
        s.box(10, 128, 380, 254, "outline", rx=6)
        chip(s, 380, 148, "AI は、必要な文書だけを読む", "gray", 11.5, "end")
        ys = tree(s, 22, 148, rows, 26, 12.5, 18)
        for i, t in enumerate(notes):
            s.text(380, ys[1 + i], t, 12, False, MUTED, "end")
    done(s)


def example_tree(n):
    # 例のプロジェクトのフォルダ構成
    rows = [(0, "pump-controller/", "d", "bold"),
            (1, "AGENTS.md", "f", None),
            (1, "specs/", "d", "new"),
            (2, "001-dry-run-protection/", "d", None),
            (3, "spec.md", "f", None), (3, "plan.md", "f", None), (3, "tasks.md", "f", None),
            (1, "docs/", "d", "new"),
            (2, "task-messaging.md", "f", None), (2, "coding-rules.md", "f", None),
            (2, "test-policy.md", "f", None), (2, "glossary.md", "f", None), (2, "decisions/", "d", None),
            (1, "src/、tests/", "d", "dim")]
    notes = [None, "指示ファイル。目次の役割を持つ", "機能ごとの文書", "機能「空運転防止」", "要件", "設計", "実装タスク",
             "機能をまたぐ文書", "タスク間通信仕様", "コーディング規約", "試験方針", "用語集", "決定記録", "コードとテスト"]
    short = [None, "指示ファイル（目次）", "機能ごとの文書", "空運転防止", "要件", "設計", "実装タスク",
             "機能をまたぐ文書", "タスク間通信仕様", "コーディング規約", "試験方針", "用語集", "決定記録", "コードとテスト"]
    if not n:
        s = new("example-tree", n, (720, 396), None)
        ys = tree(s, 30, 24, rows, 27, 14.5, 24)
        for i, t in enumerate(notes):
            if not t:
                continue
            if rows[i][3] == "new":
                chip(s, 380, ys[i], t, "ai", 12.5)
            else:
                s.line(330, ys[i], 372, ys[i], LIGHT, 1.2, dash=True)
                s.text(380, ys[i], t, 13.5, False, INK if rows[i][3] != "dim" else MUTED, "start")
    else:
        s = new("example-tree", n, None, (400, 384))
        ys = tree(s, 8, 20, rows, 26.5, 12.5, 17)
        for i, t in enumerate(short):
            if not t:
                continue
            if rows[i][3] == "new":
                chip(s, 392, ys[i], t, "ai", 11.5, "end")
            else:
                s.text(392, ys[i], t, 12, False, INK if rows[i][3] != "dim" else MUTED, "end")
    done(s)


# ---------- 3章 ----------

def spec_headings(n):
    # 例の spec.md の見出しと、書くこと
    rows = [("# 機能仕様：空運転防止", None, None),
            ("## 目的", "なぜ必要か、何を実現するか", "DS-930"),
            ("## 対象外", "この機能で扱わないこと", "エブリー"),
            ("## 要件", "番号を付けた要件", "Spec Kit"),
            ("## 受け入れ基準", "要件ごとに確認する条件", "DS-930"),
            ("## 前提", "ほかの文書や機能で決まっていること", "Spec Kit"),
            ("## 未確定箇所", "決まっていないこと、決める人、期限", "エブリー"),
            ("## 関連文書", "用語集、共通の仕様、設計の場所", None)]
    if not n:
        s = new("spec-headings", n, (720, 326), None)
        lh = 35
        codebox(s, 10, 10, 250, 306, "spec.md", [("b", r[0]) for r in rows], 14, lh=lh)
        y0 = 10 + 26 + (306 - 26) / 2 - 3.5 * lh
        s.text(280, y0, "書くこと", 12.5, True, MUTED, "start")
        s.text(700, y0, "参考にした実例", 12.5, True, MUTED, "end")
        for i, (_, t, src) in enumerate(rows):
            if not t:
                continue
            y = y0 + i * lh
            s.line(264, y, 274, y, LIGHT, 1.3)
            s.text(280, y, t, 14, False, INK, "start")
            if src:
                chip(s, 700, y, src, "gray", 11.5, "end")
    else:
        s = new("spec-headings", n, None, (400, 420))
        s.box(10, 10, 380, 400, "plain", rx=6)
        s.text(22, 30, "spec.md", 12, True, MUTED, "start")
        s.text(22, 56, rows[0][0], 13.5, True, INK, "start")
        for i, (h, t, src) in enumerate(rows[1:]):
            y = 86 + i * 46
            s.line(22, y - 14, 378, y - 14, GRAY_LN, 1)
            s.text(22, y, h, 13.5, True, INK, "start")
            s.text(22, y + 19, t, 12.5, False, MUTED, "start")
            if src:
                chip(s, 378, y, src, "gray", 11, "end")
    done(s)


def empty_section(n):
    # 内容のない章の扱い。章を消す方法と、「なし」と書いて残す方法
    def panel(x, y, w, title, src, name, lines, struck, note):
        s.box(x, y, w, 176, "outline", rx=6)
        s.text(x + 14, y + 20, title, 14, True, NAVY, "start")
        chip(s, x + w - 12, y + 20, src, "gray", 11.5, "end")
        lh, h = 24, 100
        codebox(s, x + 14, y + 38, w - 28, h, name, lines, 13, lh=lh)
        if struck is not None:
            yy = y + 38 + 26 + (h - 26) / 2 - (len(lines) - 1) * lh / 2 + struck * lh
            s.line(x + 24, yy, x + 24 + tw(lines[struck][1], 13) + 4, yy, RED, 1.6)
        s.text(x + w / 2, y + 157, note, 12.5, True, MUTED)

    sk = [("b", "## Requirements"), ("b", "### Functional Requirements"), ("m", "### Key Entities")]
    aq = [("b", "### 4. 備考"), "なし"]
    if not n:
        s = new("empty-section", n, (720, 196), None)
        panel(10, 10, 345, "章を消す", "Spec Kit", "spec.md", sk, 2, "データを扱わない機能では、章ごと消す")
        panel(365, 10, 345, "「なし」と書く", "アジアクエスト", "詳細設計書", aq, None, "内容がなくても、見出しを残す")
    else:
        s = new("empty-section", n, None, (400, 382))
        panel(10, 10, 380, "章を消す", "Spec Kit", "spec.md", sk, 2, "データを扱わない機能では、章ごと消す")
        panel(10, 196, 380, "「なし」と書く", "アジアクエスト", "詳細設計書", aq, None, "内容がなくても、見出しを残す")
    done(s)


# ---------- 4章 ----------

def id_format(n):
    # Spec Kit の番号は、種類を表す記号と連番の組み合わせ
    kinds = ["FR：機能要件", "SC：成功基準", "T：実装タスク"]
    if not n:
        s = new("id-format", n, (720, 132), None)
        s.box(10, 16, 250, 100, "aiwhite", rx=6)
        s.text(135, 38, "種類を表す記号", 13.5, True, TEAL_TX)
        s.text(135, 82, kinds, 12.5, False, INK, lh=19)
        s.line(260, 66, 296, 66, TEAL, 1.5)
        s.label(300, 36, 74, 60, "FR", "ai", 26)
        s.text(387, 66, "-", 26, True, INK)
        s.label(400, 36, 94, 60, "001", "amber", 26)
        s.line(494, 66, 530, 66, AMBER, 1.5)
        s.box(534, 42, 110, 48, "amber", rx=6)
        s.text(589, 66, "連番", 13.5, True, AMBER_TX)
    else:
        s = new("id-format", n, None, (400, 214))
        s.label(108, 10, 74, 56, "FR", "ai", 25)
        s.text(195, 38, "-", 25, True, INK)
        s.label(208, 10, 94, 56, "001", "amber", 25)
        s.line(145, 66, 145, 86, TEAL, 1.5)
        s.line(255, 66, 255, 86, AMBER, 1.5)
        s.box(10, 86, 200, 118, "aiwhite", rx=6)
        s.text(110, 108, "種類を表す記号", 13, True, TEAL_TX)
        s.text(110, 158, kinds, 12.5, False, INK, lh=20)
        s.box(222, 86, 168, 56, "amber", rx=6)
        s.text(306, 114, "連番", 13, True, AMBER_TX)
    done(s)


def hl(s, x, y, text, size, keys, color=INK, maxw=None):
    # 左ぞろえの1行。keys の語だけを、太字の色付きにする
    if maxw and tw(text, size) > maxw:
        WARN.append(f"{s.name}: 「{text}」 {tw(text, size):.0f} > {maxw:.0f}")
    parts = re.split("(" + "|".join(re.escape(k) for k in keys) + ")", text)
    spans = "".join(f'<tspan font-weight="700" fill="{TEAL}">{t}</tspan>' if t in keys else t for t in parts)
    s.add(f'<text x="{x}" y="{y + size * 0.35:.1f}" text-anchor="start" font-size="{size}" fill="{color}">{spans}</text>')


def id_chain(n):
    # 要件の番号で、受け入れ基準、設計、実装タスク、テスト、コードをつなぐ
    keys = ["FR-001", "AC-001", "AC001"]
    if not n:
        rows = [("spec.md", "要件", ["FR-001：ポンプの運転中に、水位が水位下限値以下の状態が 3 秒続いたとき、…"]),
                ("spec.md", "受け入れ基準", ["AC-001（FR-001）：ポンプの運転中に、水位 150 mm の通知が 30 回続いた場合、…"]),
                ("plan.md", "設計", ["正常 --> 空運転異常 : 運転中に、水位下限値以下の通知が30回続く（FR-001）"]),
                ("tasks.md", "実装タスク", ["T002 [FR-001] src/pump/dry_run.c に、水位下限値以下の通知を数えて…"]),
                ("test_dry_run.cpp", "テスト", ["TEST_F(DryRun, AC001_StopsAfter30LowLevels)"]),
                ("dry_run.h", "コード", ["#define LEVEL_LOW_MM 150 /* 水位下限値（FR-001） */"])]
        s = new("id-chain", n, (720, 346), None)
        for i, (f, k, t) in enumerate(rows):
            y = 10 + i * 56
            s.label(10, y, 150, 44, f, "gray", 13, sub=k, subsize=12)
            s.box(168, y, 542, 44, "plain", rx=6)
            hl(s, 180, y + 22, t[0], 12.5, keys, maxw=522)
            if i:
                tri_down(s, 85, y - 6, TEAL)
    else:
        rows = [("spec.md", "要件", ["FR-001：ポンプの運転中に、", "水位が水位下限値以下の状態が 3 秒続いたとき、…"]),
                ("spec.md", "受け入れ基準", ["AC-001（FR-001）：ポンプの運転中に、", "水位 150 mm の通知が 30 回続いた場合、…"]),
                ("plan.md", "設計", ["正常 --> 空運転異常 : 運転中に、", "水位下限値以下の通知が30回続く（FR-001）"]),
                ("tasks.md", "実装タスク", ["T002 [FR-001] src/pump/dry_run.c に、", "水位下限値以下の通知を数えて…"]),
                ("test_dry_run.cpp", "テスト", ["TEST_F(DryRun, AC001_StopsAfter30LowLevels)"]),
                ("dry_run.h", "コード", ["#define LEVEL_LOW_MM 150 /* 水位下限値（FR-001） */"])]
        s = new("id-chain", n, None, (400, 552))
        y = 8
        for i, (f, k, t) in enumerate(rows):
            h = 38 + len(t) * 19 + 8
            s.box(10, y, 380, h, "plain", rx=6)
            s.text(22, y + 18, f, 12.5, True, MUTED, "start")
            chip(s, 378, y + 18, k, "gray", 11, "end")
            for j, line in enumerate(t):
                hl(s, 22, y + 44 + j * 19, line, 12, keys, maxw=358)
            if i:
                tri_down(s, 200, y - 7, TEAL)
            y += h + 14
    done(s)


# ---------- 5章 ----------

def drawio_mermaid(n):
    # 同じ遷移を書いた、draw.io のファイルと Mermaid
    xml = ['&lt;mxCell id="2" value="正常" vertex="1"',
           '  style="rounded=1;whiteSpace=wrap;html=1;"&gt;',
           '  &lt;mxGeometry x="120" y="80" width="120"',
           '    height="60" as="geometry"/&gt;',
           '&lt;/mxCell&gt;',
           '&lt;mxCell id="4" edge="1" source="2" target="3"',
           '  style="edgeStyle=orthogonalEdgeStyle;…"&gt;']
    mm = ["stateDiagram-v2", "    正常 --&gt; 空運転異常"]
    if not n:
        s = new("drawio-mermaid", n, (720, 236), None)
        codebox(s, 10, 10, 400, 186, "draw.io のファイル（例）", xml, 12, lh=21)
        codebox(s, 426, 10, 284, 92, "Mermaid（例）", mm, 13, "aiwhite", lh=24)
        chip(s, 20, 216, "座標とスタイルの情報が多い", "amber", 12)
        chip(s, 436, 122, "要素のつながりを書く", "ai", 12)
    else:
        s = new("drawio-mermaid", n, None, (400, 366))
        codebox(s, 10, 10, 380, 190, "draw.io のファイル（例）", xml, 11.5, lh=21)
        chip(s, 18, 216, "座標とスタイルの情報が多い", "amber", 12)
        codebox(s, 10, 238, 380, 92, "Mermaid（例）", mm, 13, "aiwhite", lh=24)
        chip(s, 18, 346, "要素のつながりを書く", "ai", 12)
    done(s)


def rewrite(n):
    # 曖昧な要件を、条件、主語、動作のある要件に書き直す
    if not n:
        s = new("rewrite", n, (720, 352), None)
        codebox(s, 10, 10, 700, 58, "悪い例", ["水位が低いときは、速やかにポンプを停止する。"], 14.5, "red")
        s.arrow(360, 72, 360, 92, TEAL)
        codebox(s, 10, 96, 700, 246, "良い例", [
            ("b", "FR-001"),
            "ポンプの運転中に、水位が水位下限値以下の状態が 3 秒続いたとき、",
            "ポンプ制御タスクは、ポンプを停止する。",
            ("b", "AC-001（FR-001）"),
            "ポンプの運転中に、水位 150 mm の通知が 30 回続いた場合、ポンプが停止する。",
            ("b", "FR-004"),
            "[要確認：空運転異常からの復帰を、水位の回復による自動の復帰にするか、",
            "操作パネルでの解除の操作にするか]"], 13.5, "aiwhite", lh=25.5)
        chip(s, 698, 139, "条件、主語、動作", "ai", 11.5, "end")
        chip(s, 698, 215, "数値と単位", "ai", 11.5, "end")
        chip(s, 698, 266, "未確定の印", "amber", 11.5, "end")
    else:
        s = new("rewrite", n, None, (400, 440))
        codebox(s, 10, 10, 380, 72, "悪い例", ["水位が低いときは、", "速やかにポンプを停止する。"], 13.5, "red")
        s.arrow(200, 86, 200, 104, TEAL)
        codebox(s, 10, 108, 380, 324, "良い例", [
            ("b", "FR-001"),
            "ポンプの運転中に、水位が水位下限値以下の",
            "状態が 3 秒続いたとき、ポンプ制御タスクは、",
            "ポンプを停止する。",
            ("b", "AC-001（FR-001）"),
            "ポンプの運転中に、水位 150 mm の通知が",
            "30 回続いた場合、ポンプが停止する。",
            ("b", "FR-004"),
            "[要確認：空運転異常からの復帰を、水位の",
            "回復による自動の復帰にするか、操作パネル",
            "での解除の操作にするか]"], 12.5, "aiwhite", lh=25.5)
        chip(s, 378, 159, "条件、主語、動作", "ai", 11, "end")
        chip(s, 378, 261, "数値と単位", "ai", 11, "end")
        chip(s, 378, 338, "未確定の印", "amber", 11, "end")
    done(s)


# ---------- 6章 ----------

def load_conditions(n):
    # 読む条件を付けた文書は、条件に合う作業のときだけ読み込まれる
    rows = [("product.md", "always", "毎回", True),
            ("ui-components.md", "fileMatch", "components/**/*.tsx", True),
            ("troubleshooting.md", "manual", "人が指定したとき", False)]
    if not n:
        s = new("load-conditions", n, (720, 226), None)
        s.text(105, 18, "共通の文書（例）", 12.5, True, MUTED)
        s.text(340, 18, "読み込む条件", 12.5, True, MUTED)
        s.text(590, 18, "components/Button.tsx の編集", 12.5, True, MUTED)
        for i, (f, inc, cond, ok) in enumerate(rows):
            y = 34 + i * 62
            s.file(10, y, 190, 50, f, 13.5)
            s.label(214, y, 252, 50, inc, "gray", 13.5, sub=cond, subsize=12)
            s.arrow(470, y + 25, 496, y + 25, TEAL if ok else LIGHT_ARROW)
            s.box(500, y, 210, 50, "ai" if ok else "outline", rx=8, dash=not ok)
            note(s, 540 if ok else 532, y + 25, ok, "読み込まれる" if ok else "読み込まれない", 13, None if ok else MUTED)
    else:
        s = new("load-conditions", n, None, (400, 318))
        s.text(200, 16, "components/Button.tsx を編集するとき", 12.5, True, MUTED)
        for i, (f, inc, cond, ok) in enumerate(rows):
            y = 32 + i * 96
            s.box(10, y, 380, 84, "outline", rx=6)
            s.file(20, y + 10, 170, 30, f, 12.5)
            s.text(22, y + 60, inc + "：" + cond, 12, False, INK, "start")
            s.box(200, y + 10, 180, 30, "ai" if ok else "outline", rx=8, dash=not ok)
            note(s, 226 if ok else 220, y + 25, ok, "読み込まれる" if ok else "読み込まれない", 12.5, None if ok else MUTED)
    done(s)


def filebox(s, x, y, w, h, name, subs, size=14, style="plain", subsize=12.5):
    # ファイルの箱。名前の下に、複数行の説明を書く
    c = 12
    fill, stroke = {"plain": ("#ffffff", LIGHT), "ai": (TEAL_BG, TEAL)}[style]
    s.add(f'<path d="M{x} {y} H{x + w - c} L{x + w} {y + c} V{y + h} H{x} Z" fill="{fill}" stroke="{stroke}" stroke-width="1.5" stroke-linejoin="round"/>')
    s.add(f'<path d="M{x + w - c} {y} V{y + c} H{x + w}" fill="none" stroke="{stroke}" stroke-width="1.5"/>')
    total = size * 1.4 + len(subs) * subsize * 1.45
    top = y + h / 2 - total / 2
    s.text(x + w / 2, top + size * 0.7, name, size, True, INK, maxw=w - 10)
    for i, t in enumerate(subs):
        s.text(x + w / 2, top + size * 1.4 + subsize * 0.75 + i * subsize * 1.45, t, subsize, False, MUTED, maxw=w - 10)


def msg_source(n):
    # タスク間通信仕様の表が正本で、msg.h は表から生成する
    if not n:
        s = new("msg-source", n, (720, 272), None)
        filebox(s, 10, 30, 200, 92, "AGENTS.md", ["メッセージを追加、変更する", "ときに読む、と書く"])
        s.arrow(214, 76, 258, 76, MUTED)
        s.text(236, 60, "参照", 11.5, True, MUTED)
        chip(s, 272, 16, "正本", "navy", 12)
        filebox(s, 264, 30, 220, 92, "docs/task-messaging.md", ["メッセージ一覧の表、", "項目の表"], 14, "ai")
        s.arrow(488, 76, 546, 76, TEAL)
        s.text(517, 60, "make msg", 11.5, True, TEAL_TX)
        filebox(s, 552, 30, 158, 92, "src/ipc/msg.h", ["表から生成する。", "手で編集しない"])
        s.arrow(374, 176, 374, 128, MUTED)
        s.text(386, 152, "参照", 11.5, True, MUTED, "start")
        filebox(s, 154, 180, 440, 82, "機能の spec.md、plan.md", ["メッセージを、MSG_LEVEL_UPDATE のように名前で参照する。", "項目は書き写さない"])
    else:
        s = new("msg-source", n, None, (400, 420))
        filebox(s, 10, 10, 380, 76, "AGENTS.md", ["メッセージを追加、変更するときに読む、と書く"])
        s.arrow(200, 90, 200, 126, MUTED)
        s.text(212, 108, "参照", 11.5, True, MUTED, "start")
        chip(s, 18, 118, "正本", "navy", 12)
        filebox(s, 10, 132, 380, 72, "docs/task-messaging.md", ["メッセージ一覧の表、項目の表"], 14, "ai")
        s.arrow(105, 246, 105, 210, MUTED)
        s.text(117, 228, "参照", 11.5, True, MUTED, "start")
        s.arrow(295, 208, 295, 244, TEAL)
        s.text(307, 226, "make msg", 11.5, True, TEAL_TX, "start")
        filebox(s, 205, 250, 185, 72, "src/ipc/msg.h", ["表から生成する。", "手で編集しない"], 13.5, subsize=12)
        filebox(s, 10, 250, 185, 72, "機能の spec.md、", ["plan.md"], 13.5, subsize=13.5)
        s.box(10, 334, 380, 76, "gray", rx=6)
        s.left(22, 354, ["機能の文書は、メッセージを", "MSG_LEVEL_UPDATE のように名前で参照する。", "項目は書き写さない"], 12.5, False, INK, 19)
    done(s)


# ---------- 7章 ----------

def tdd_phases(n):
    # Red、Green、Refactor の3つの段階と、段階の間の人のレビュー
    rows = [("Red", ["テストを追加し、", "失敗を確認する"], "red"),
            ("Green", ["テストに合格する", "実装を書く"], "ai"),
            ("Refactor", ["動作を変えずに、", "コードを整理する"], "gray")]
    if not n:
        s = new("tdd-phases", n, (720, 124), None)
        for i, (a, b, st) in enumerate(rows):
            x = 10 + i * 262
            s.label(x, 30, 176, 84, a, st, 17, sub=b, subsize=12.5)
            if i:
                s.arrow(x - 80, 72, x - 6, 72, MUTED)
                chip(s, x - 86 + (86 - 78) / 2, 50, "人のレビュー", "navy", 11.5)
    else:
        s = new("tdd-phases", n, None, (400, 298))
        for i, (a, b, st) in enumerate(rows):
            y = 8 + i * 106
            s.label(40, y, 320, 70, a, st, 16, sub="".join(b), subsize=12.5)
            if i:
                s.arrow(200, y - 32, 200, y - 4, MUTED)
                chip(s, 212, y - 18, "人のレビュー", "navy", 11.5)
    done(s)


def enforce(n):
    # 決まりを書く場所ごとの仕組みと、守らせる強さ
    rows = [("指示ファイル", "AI が毎回読み込む", "AI が必ず守るとは限らない", False),
            ("スキル", ["AI が、その作業を", "するときだけ読み込む"], "AI が必ず守るとは限らない", False),
            ("lint、CI、フック", "機械が判定して実行する", "例外なく守らせる", True)]
    if not n:
        s = new("enforce", n, (720, 218), None)
        s.text(110, 18, "決まりを書く場所", 12.5, True, MUTED)
        s.text(340, 18, "仕組み", 12.5, True, MUTED)
        s.text(590, 18, "守らせる強さ", 12.5, True, MUTED)
        for i, (a, b, c, ok) in enumerate(rows):
            y = 34 + i * 60
            s.label(10, y, 200, 48, a, "human" if ok else "white", 15)
            s.label(224, y, 232, 48, b, "gray", 13, bold=False)
            s.label(470, y, 240, 48, c, "ai" if ok else "amber", 13.5)
    else:
        s = new("enforce", n, None, (400, 300))
        for i, (a, b, c, ok) in enumerate(rows):
            y = 8 + i * 98
            s.box(10, y, 380, 86, "outline", rx=6)
            s.label(20, y + 10, 140, 66, a, "human" if ok else "white", 13.5)
            s.text(275, y + 24, "".join(b) if isinstance(b, list) else b, 11.5, False, INK, maxw=216)
            s.label(170, y + 44, 210, 32, c, "ai" if ok else "amber", 12.5)
    done(s)


# ---------- 8章 ----------

def stale(n):
    # 指示ファイルの古い記述と既存のコードが食い違うと、AI は古い記述に従う
    if not n:
        s = new("stale", n, (720, 216), None)
        codebox(s, 10, 10, 300, 78, "指示ファイル（記述が古い）", ["出力には print を使う"], 14, "red")
        codebox(s, 10, 128, 300, 78, "既存のコード", ["logging を使っている"], 14)
        s.text(160, 108, "食い違い", 12.5, True, RED)
        s.label(360, 78, 110, 60, "AI", "ai", 17, sub="機能を追加", subsize=12)
        s.arrow(314, 60, 354, 92, RED)
        s.arrow(314, 156, 354, 124, MUTED)
        s.arrow(474, 108, 514, 108, TEAL)
        s.box(520, 54, 190, 108, "red", rx=8)
        s.text(615, 86, "90.1%", 26, True, RED)
        s.text(615, 126, ["AI の選択が、", "古い記述に従った割合"], 12.5, False, INK, lh=18)
    else:
        s = new("stale", n, None, (400, 318))
        codebox(s, 10, 10, 185, 84, "指示ファイル（古い）", ["出力には", "print を使う"], 13, "red")
        codebox(s, 205, 10, 185, 84, "既存のコード", ["logging を", "使っている"], 13)
        s.arrow(102, 98, 170, 128, RED)
        s.arrow(298, 98, 230, 128, MUTED)
        s.label(130, 132, 140, 56, "AI", "ai", 16, sub="機能を追加", subsize=12)
        s.arrow(200, 192, 200, 214, TEAL)
        s.box(60, 218, 280, 92, "red", rx=8)
        s.text(200, 246, "90.1%", 24, True, RED)
        s.text(200, 282, "AI の選択が、古い記述に従った割合", 12.5, False, INK)
    done(s)


def check_flow(n):
    # make docs-check が実行する4つの検査
    rows = [("見出しの並び", ["spec.md の見出しが、決めた並びと一致するか"], "markdownlint"),
            ("データ構造の一致", ["msg.h が、タスク間通信仕様の表と一致するか"], "gen_msg_h.py"),
            ("番号のつながり", ["参照する番号が spec.md にあるか。", "要件ごとに実装タスクが、受け入れ基準ごとにテストがあるか"], "check_docs.py"),
            ("未確定の印", ["[要確認：] の残っている要件を、一覧にする"], "check_docs.py")]
    if not n:
        s = new("check-flow", n, (720, 296), None)
        s.label(10, 10, 200, 40, "make docs-check", "human", 15)
        s.path("M110 50 V60", TEAL, 2)
        y = 64
        for a, b, tool in rows:
            h = 26 + len(b) * 20
            s.box(10, y, 700, h, "aiwhite", rx=6)
            s.text(24, y + h / 2, a, 13.5, True, TEAL_TX, "start")
            s.text(176, y + h / 2, b, 13, False, INK, "start", lh=20, maxw=410)
            chip(s, 698, y + h / 2, tool, "gray", 11.5, "end")
            y += h + 6
    else:
        nr = [("見出しの並び", ["spec.md の見出しが、決めた並びと一致するか"], "markdownlint"),
              ("データ構造の一致", ["msg.h が、タスク間通信仕様の表と一致するか"], "gen_msg_h.py"),
              ("番号のつながり", ["参照する番号が spec.md にあるか。", "要件ごとに実装タスクが、", "受け入れ基準ごとにテストがあるか"], "check_docs.py"),
              ("未確定の印", ["[要確認：] の残っている要件を、一覧にする"], "check_docs.py")]
        s = new("check-flow", n, None, (400, 386))
        s.label(10, 8, 200, 38, "make docs-check", "human", 14.5)
        s.path("M110 46 V56", TEAL, 2)
        y = 60
        for a, b, tool in nr:
            h = 38 + len(b) * 19 + 8
            s.box(10, y, 380, h, "aiwhite", rx=6)
            s.text(22, y + 19, a, 13, True, TEAL_TX, "start")
            chip(s, 378, y + 19, tool, "gray", 11, "end")
            s.left(22, y + 44, b, 12, False, INK, 19, maxw=358)
            y += h + 6
    done(s)


# ---------- 9章 ----------

def derive(n):
    # 正本は Markdown。AI は Markdown を読み、人は生成した Web サイトで読む
    if not n:
        s = new("derive", n, (720, 180), None)
        s.label(10, 60, 110, 60, "AI", "ai", 17)
        s.arrow(196, 90, 126, 90, TEAL)
        s.text(160, 74, "読む", 11.5, True, TEAL_TX)
        chip(s, 208, 44, "正本", "navy", 12)
        s.file(200, 60, 180, 60, "Markdown", 15, "ai", sub="人と AI が編集する")
        s.arrow(386, 90, 446, 90, MUTED)
        s.text(416, 74, "生成", 11.5, True, MUTED)
        s.label(452, 56, 150, 68, "Web サイト", "gray", 15, sub="手で直さない", subsize=12)
        s.arrow(606, 90, 636, 90, NAVY)
        s.text(621, 74, "読む", 11.5, True, NAVY)
        s.label(642, 60, 68, 60, "人", "human", 17)
    else:
        s = new("derive", n, None, (400, 326))
        s.label(145, 8, 110, 44, "AI", "ai", 16)
        s.arrow(200, 90, 200, 56, TEAL)
        s.text(212, 73, "読む", 11.5, True, TEAL_TX, "start")
        chip(s, 78, 84, "正本", "navy", 12)
        s.file(70, 94, 260, 56, "Markdown", 14.5, "ai", sub="人と AI が編集する")
        s.arrow(200, 154, 200, 182, MUTED)
        s.text(212, 168, "生成", 11.5, True, MUTED, "start")
        s.label(100, 186, 200, 56, "Web サイト", "gray", 14.5, sub="手で直さない", subsize=12)
        s.arrow(200, 246, 200, 272, NAVY)
        s.text(212, 258, "読む", 11.5, True, NAVY, "start")
        s.label(165, 276, 70, 42, "人", "human", 16)
    done(s)


def volume(n):
    # エブリーの例。人が読む文書と AI が読む文書を分ける
    rows = [("design.md", "設計書", "人", "何を、なぜ作るか", ["しっかり読んで、", "議論する"], True),
            ("plan.md", "実装計画", "AI", "どうやって作るか", ["ファイルの数、実装タスクの", "順序、コミットの粒度を確認する"], False)]
    if not n:
        s = new("volume", n, (720, 180), None)
        for x, t in [(95, "文書"), (240, "主な読み手"), (398, "内容"), (602, "人のレビュー")]:
            s.text(x, 16, t, 12.5, True, MUTED)
        for i, (f, k, who, what, rev, h) in enumerate(rows):
            y = 32 + i * 72
            s.file(10, y, 170, 60, f, 14.5, "plain", sub=k)
            s.label(196, y + 6, 88, 48, who, "human" if h else "ai", 16)
            s.label(300, y + 6, 196, 48, what, "gray", 13.5, bold=False)
            s.label(512, y, 198, 60, rev, "white" if h else "outline", 12.5, bold=h, color=NAVY if h else INK)
    else:
        s = new("volume", n, None, (400, 268))
        for i, (f, k, who, what, rev, h) in enumerate(rows):
            y = 8 + i * 132
            s.box(10, y, 380, 120, "outline", rx=6)
            s.file(20, y + 10, 150, 50, f, 13.5, "plain", sub=k)
            s.label(180, y + 12, 60, 46, who, "human" if h else "ai", 15)
            s.text(312, y + 35, what, 12.5, False, INK)
            rv = ["人のレビュー：しっかり読んで、議論する"] if h else ["人のレビュー：ファイルの数、実装タスクの順序、", "コミットの粒度を確認する"]
            s.label(20, y + 68, 360, 42, rv, "white" if h else "gray", 11.5, bold=h, color=NAVY if h else INK)
    done(s)


# ---------- 10章 ----------

def principles_map(n):
    # DS-930 の4つの原則と、この資料で決めたこと
    rows = [("構造化", [("文書を種類ごとに分け、機能のフォルダに置く", "2章"),
                        ("見出しの構成を、文書の種類ごとに固定する", "3章"),
                        ("データ構造を表で定義する", "6章")]),
            ("文脈の明示", [("目的、対象外、前提、未確定箇所を書く", "3章"),
                            ("決定の理由を、決定記録に書く", "3章"),
                            ("未確定箇所に印を付ける", "5章")]),
            ("トレーサビリティ", [("要件と受け入れ基準に番号を付け、", None),
                                  ("設計、実装タスク、テストから参照する", "4章")]),
            ("機械可読性", [("曖昧な語を避け、数値と単位で書く", "5章"),
                            ("用語集の語を使う", "5章")])]
    if not n:
        s = new("principles-map", n, (720, 394), None)
        s.text(100, 16, "DS-930 の原則", 12.5, True, MUTED)
        s.text(216, 16, "この資料で決めたこと", 12.5, True, MUTED, "start")
        y = 30
        for a, items in rows:
            h = 16 + len(items) * 26
            s.label(10, y, 180, h, a, "human", 15)
            s.box(200, y, 510, h, "aiwhite", rx=6)
            for j, (t, ch) in enumerate(items):
                yy = y + 8 + 13 + j * 26
                s.text(216, yy, t, 13.5, False, INK, "start")
                if ch:
                    chip(s, 698, yy, ch, "ai", 11.5, "end")
            y += h + 10
    else:
        s = new("principles-map", n, None, (400, 470))
        y = 8
        short = {"文書を種類ごとに分け、機能のフォルダに置く": "文書を種類ごとに分け、機能のフォルダに置く",
                 "見出しの構成を、文書の種類ごとに固定する": "見出しの構成を、文書の種類ごとに固定する"}
        for a, items in rows:
            h = 34 + len(items) * 25 + 8
            s.box(10, y, 380, h, "aiwhite", rx=6)
            s.add(f'<path d="M10 {y + 30} V{y + 6} a6 6 0 0 1 6 -6 H384 a6 6 0 0 1 6 6 V{y + 30} Z" fill="{NAVY}"/>')
            s.text(22, y + 15, a, 13.5, True, "#ffffff", "start")
            for j, (t, ch) in enumerate(items):
                yy = y + 34 + 14 + j * 25
                s.text(22, yy, short.get(t, t), 12.5, False, INK, "start", maxw=312)
                if ch:
                    chip(s, 380, yy, ch, "ai", 11, "end")
            y += h + 10
    done(s)


FIGS = [guess, structure_roles,
        feature_folders, openai_docs, example_tree,
        empty_section, spec_headings,
        id_format, id_chain,
        drawio_mermaid, rewrite,
        load_conditions, msg_source,
        tdd_phases, enforce,
        stale, check_flow,
        derive, volume,
        principles_map]

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    k = 0
    for f in FIGS:
        if only and f.__name__ not in only:
            continue
        f(False)
        f(True)
        k += 1
    print(k, "figures")
    for w in WARN:
        print("幅の警告", w)
