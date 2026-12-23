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


def badgood(name, n, bad, good, hw, hn, size=12.5, bt="悪い例", gt="良い例", bnote=None, gnote=None, narrow_bad=None, narrow_good=None, nsize=None):
    # 悪い例と良い例を並べる。横長は左右、狭い画面は上下
    if not n:
        nt = 26 if bnote or gnote else 0
        s = new(name, n, (720, hw + 34 + nt), None)
        for i, (t, lines, nn) in enumerate([(bt, bad, bnote), (gt, good, gnote)]):
            x = 10 + i * 360
            note(s, x, 14, i == 1, t)
            s.box(x, 28, 340, hw, "red" if i == 0 else "ai", rx=6)
            lh = size * 1.6
            y0 = 28 + hw / 2 - (len(lines) - 1) * lh / 2
            for j, line in enumerate(lines):
                b = isinstance(line, tuple)
                s.text(x + 14, y0 + j * lh, line[1] if b else line, size, b, INK, "start", maxw=320)
            if nn:
                s.text(x + 170, 28 + hw + 16, nn, 12.5, True, RED if i == 0 else TEAL_TX, maxw=340)
    else:
        bad, good, size = narrow_bad or bad, narrow_good or good, nsize or size
        nt = 24 if bnote or gnote else 0
        s = new(name, n, None, (400, 10))
        y = 0
        for i, (t, lines, nn) in enumerate([(bt, bad, bnote), (gt, good, gnote)]):
            hn = len(lines) * size * 1.6 + 24
            note(s, 10, y + 14, i == 1, t)
            s.box(10, y + 28, 380, hn, "red" if i == 0 else "ai", rx=6)
            lh = size * 1.6
            y0 = y + 28 + hn / 2 - (len(lines) - 1) * lh / 2
            for j, line in enumerate(lines):
                b = isinstance(line, tuple)
                s.text(22, y0 + j * lh, line[1] if b else line, size, b, INK, "start", maxw=360)
            if nn:
                s.text(200, y + 28 + hn + 15, nn, 12.5, True, RED if i == 0 else TEAL_TX, maxw=380)
            y += hn + 34 + nt + 8
        s.h = y - 6
    done(s)


# ================================================================ 1章 作成の進め方
PROC = [
    (["スキルなしで", "依頼する"], "1章"),
    (["間違いを", "記録する"], "1章"),
    (["間違いを防ぐ", "指示を書く"], "2〜6章"),
    (["スキルありと", "なしを比べる"], "7章"),
    (["共有する"], "8章"),
]


def process(n):
    # スキルは、依頼、記録、記述、比較の順に作成し、結果が足りなければ書き直す
    if not n:
        s = new("process", n, (720, 150), None)
        for i, (t, ch) in enumerate(PROC):
            x = 8 + i * 143
            s.label(x, 26, 126, 60, t, "ai" if i in (2,) else "gray", 13)
            s.text(x + 63, 12, ch, 12, True, MUTED)
            if i < 4:
                tri(s, x + 134.5, 56, TEAL)
        s.path("M 500 88 V 122 H 357 V 91", TEAL, 2)
        s.text(428, 138, "間違いが残れば、書き直す", 12.5, True, TEAL_TX)
    else:
        s = new("process", n, None, (400, 330))
        for i, (t, ch) in enumerate(PROC):
            y = 8 + i * 65
            s.label(70, y, 210, 48, t, "ai" if i == 2 else "gray", 13)
            s.text(38, y + 24, ch, 12, True, MUTED)
            if i < 4:
                tri_down(s, 175, y + 56, TEAL)
        s.path("M 282 227 H 312 V 162 H 285", TEAL, 2)
        s.text(356, 194, ["間違いが", "残れば、", "書き直す"], 12, True, TEAL_TX)
    done(s)


OKS = [
    "範囲外アクセスなどの不具合を修正した",
    "メーカー提供のコードは変更しなかった",
    "修正した後に、もう一度解析した",
]
NGS = [
    ("プロジェクトの条件で解析しなかった", "決めた条件と違うオプションで実行した"),
    ("ログの長さを、検査装置の上限に合わせなかった", "受信バッファは16バイトだが、18バイトのログを出力する"),
    ("ほかの製品と共用するヘッダーを変更した", "関数の宣言に const を付けた"),
    ("修正しない指摘を記録しなかった", "docs/deviations.md（逸脱の記録）に書かなかった"),
]


def baseline(n):
    # スキルなしで依頼すると、プロジェクトの決まりを知らないことが原因の間違いが残る
    if not n:
        s = new("baseline", n, (720, 356), None)
        s.say(10, 32, 180, 74, ["静的解析の指摘を", "修正して。"], 13)
        s.arrow(100, 110, 100, 146, NAVY)
        s.label(10, 150, 180, 60, "AI", "ai", 16, sub="スキルなし")
        s.arrow(194, 180, 232, 180, TEAL)
        s.text(240, 14, "結果", 13, True, MUTED, "start")
        y = 28
        for t in OKS:
            s.box(240, y, 470, 30, "plain", rx=5)
            note(s, 248, y + 15, True, t, 13, INK, 430)
            y += 36
        y += 6
        for t, d in NGS:
            s.box(240, y, 470, 46, "red", rx=5)
            note(s, 248, y + 15, False, t, 13, RED, 430)
            s.text(272, y + 34, d, 12, False, INK, "start", maxw=430)
            y += 52
    else:
        s = new("baseline", n, None, (400, 480))
        s.say(10, 6, 200, 56, "静的解析の指摘を修正して。", 12.5)
        s.arrow(214, 36, 244, 36, NAVY)
        s.label(248, 6, 142, 56, "AI", "ai", 15, sub="スキルなし")
        s.arrow(319, 66, 319, 96, TEAL)
        s.text(10, 88, "結果", 13, True, MUTED, "start")
        y = 100
        for t in OKS:
            s.box(10, y, 380, 30, "plain", rx=5)
            note(s, 18, y + 15, True, t, 13, INK, 340)
            y += 36
        y += 8
        for t, d in NGS:
            s.box(10, y, 380, 58, "red", rx=5)
            note(s, 18, y + 17, False, t, 13, RED, 345)
            s.text(42, y + 40, d, 11.5, False, INK, "start", maxw=345)
            y += 64
        s.h = y + 2
    done(s)


WHERE = [
    ("プロジェクトの解析の条件", "scripts/analyze.py", "決めた条件で解析する"),
    ("ログの長さの上限", "references/battery-log.md", "16バイト以内と、その理由"),
    ("共用のヘッダー", "SKILL.md", "「間違えやすい点」の節"),
    ("逸脱の記録", "references/deviation.md", "記録の手順と例"),
]


def what_to_write(n):
    # 間違えた4つだけをスキルに書き、できたことは書かない
    if not n:
        s = new("what-to-write", n, (720, 318), None)
        s.text(10, 14, "スキルなしでの結果", 13, True, MUTED, "start")
        s.text(330, 14, "スキル fix-static-analysis に書いたこと", 13, True, TEAL_TX, "start")
        y = 30
        for a, f, d in WHERE:
            s.box(10, y, 246, 44, "red", rx=5)
            note(s, 18, y + 22, False, a, 13, RED, 214)
            s.arrow(260, y + 22, 324, y + 22, TEAL)
            s.box(330, y, 380, 44, "ai", rx=5)
            s.text(342, y + 15, f, 13, True, TEAL_TX, "start", maxw=360)
            s.text(342, y + 33, d, 12, False, INK, "start", maxw=360)
            y += 52
        y += 6
        s.box(10, y, 246, 66, "plain", rx=5)
        s.mark(26, y + 33, True, 18)
        s.left(42, y + 15, ["不具合の修正", "メーカー提供のコード", "修正した後の解析"], 12.5, False, INK, 18)
        s.arrow(260, y + 33, 324, y + 33, MUTED, dash=True)
        s.label(330, y, 380, 66, "書かない", "outline", 14, dash=True)
    else:
        s = new("what-to-write", n, None, (400, 480))
        s.text(10, 14, "スキルなしでの結果と、スキルに書いたこと", 12.5, True, MUTED, "start")
        y = 28
        for a, f, d in WHERE:
            s.box(10, y, 380, 30, "red", rx=5)
            note(s, 18, y + 15, False, a, 13, RED, 340)
            tri_down(s, 200, y + 37, TEAL)
            s.box(10, y + 44, 380, 42, "ai", rx=5)
            s.text(22, y + 57, f, 12.5, True, TEAL_TX, "start", maxw=360)
            s.text(22, y + 75, d, 12, False, INK, "start", maxw=360)
            y += 96
        s.box(10, y, 230, 62, "plain", rx=5)
        s.mark(26, y + 31, True, 18)
        s.left(42, y + 13, ["不具合の修正", "メーカー提供のコード", "修正した後の解析"], 12, False, INK, 18)
        s.arrow(244, y + 31, 270, y + 31, MUTED, dash=True)
        s.label(274, y, 116, 62, "書かない", "outline", 13, dash=True)
        s.h = y + 70
    done(s)


def from_session(n):
    # 作業で人が伝えた決まりが、そのままスキルの材料になる
    says = ["ログは、検査装置の都合で16バイト以内にして。", "ヘッダーは、ほかの製品も使うので変えないで。"]
    ask = "この作業で伝えた決まりをもとに、スキルを作成して。"
    if not n:
        s = new("from-session", n, (720, 268), None)
        s.box(10, 28, 420, 230, "outline", rx=10)
        s.text(10, 14, "1つのセッション", 13, True, MUTED, "start")
        s.text(26, 48, "① スキルなしで作業し、間違いをその場で直してもらう", 13, True, NAVY, "start", maxw=395)
        s.label(26, 62, 388, 44, says[0], "white", 13, False, rx=14)
        s.label(26, 112, 388, 44, says[1], "white", 13, False, rx=14)
        s.text(26, 184, "② 作業が終わったら、スキルの作成を依頼する", 13, True, NAVY, "start", maxw=395)
        s.label(26, 198, 388, 48, ask, "white", 13, False, rx=14)
        s.arrow(434, 222, 482, 222, TEAL)
        s.label(486, 176, 224, 82, "SKILL.md", "ai", 16, sub="伝えた決まりが書かれる")
        s.arrow(598, 172, 598, 126, NAVY)
        s.label(486, 48, 224, 74, "③ 人が確認する", "human", 14, sub="不要な説明を消す")
    else:
        s = new("from-session", n, None, (400, 420))
        s.text(10, 14, "1つのセッション", 12.5, True, MUTED, "start")
        s.box(10, 26, 380, 224, "outline", rx=10)
        s.text(22, 46, "① スキルなしで作業し、間違いを直してもらう", 12.5, True, NAVY, "start", maxw=360)
        s.label(22, 60, 356, 44, says[0], "white", 13, False, rx=14)
        s.label(22, 110, 356, 44, says[1], "white", 13, False, rx=14)
        s.text(22, 176, "② 作業が終わったら、スキルの作成を依頼する", 12.5, True, NAVY, "start", maxw=360)
        s.label(22, 190, 356, 48, ask, "white", 13, False, rx=14)
        s.arrow(200, 254, 200, 278, TEAL)
        s.label(10, 282, 380, 52, "SKILL.md", "ai", 15, sub="伝えた決まりが書かれる")
        s.arrow(200, 338, 200, 360, NAVY)
        s.label(10, 364, 380, 48, "③ 人が確認し、不要な説明を消す", "human", 13)
    done(s)


# ================================================================ 2章 本文
def concise(n):
    # AI が知っている説明を消すと、同じ指示が短くなる
    bad = ["cppcheck は、C と C++ のソースコードを", "調べる静的解析ツールである。コードを実行せずに、",
           "配列の範囲外アクセスや未初期化の変数などの", "問題を見つけられる。指摘を修正するときは、まず",
           "該当する行を読み、原因を理解してから、適切に", "修正する。修正した後は、もう一度 cppcheck を",
           "実行し、指摘が消えたことを確認する。"]
    good = ["python scripts/analyze.py を実行し、", "指摘の一覧を取得する"]
    badgood("concise", n, bad, good, 158, 158, 13, bnote="116トークン。AI が知っている説明がほとんど", gnote="19トークン。AI が知らないことだけ")


FREE = [
    ("解析の実行", "条件が1つ違うと失敗する", "指摘の一覧が変わってしまう", "コマンドを固定する",
     ["python scripts/analyze.py", "を実行する"]),
    ("逸脱の記録", "形式がそろえばよい", "理由は、指摘ごとに違う", "例を示す",
     ["| D-001 | … | 変数は関数の", "先頭で宣言する決まりのため | … |"]),
    ("コードの修正", "直し方はいくつもある", "コードを読んで選ぶ", "守る条件だけを書く",
     ["ログの1行は、16バイト以内にする"]),
]


def freedom(n):
    # 失敗しやすい作業ほど細かく指示する
    if not n:
        s = new("freedom", n, (720, 296), None)
        s.text(10, 14, "細かく指示する", 13, True, TEAL_TX, "start")
        s.text(710, 14, "AI に任せる", 13, True, MUTED, "end")
        s.arrow(118, 14, 628, 14, MUTED, 1.8)
        for i, (t, lv, why, how, ex) in enumerate(FREE):
            x = 10 + i * 238
            s.label(x, 34, 224, 40, t, "white", 15)
            s.text(x + 112, 92, lv, 13, True, NAVY)
            s.text(x + 112, 112, why, 12, False, MUTED, maxw=224)
            tri_down(s, x + 112, 132, MUTED)
            s.box(x, 144, 224, 142, "ai" if i == 0 else ("aiwhite" if i == 1 else "plain"))
            s.text(x + 112, 168, how, 14, True, TEAL_TX)
            s.text(x + 14, 194, "書き方の例", 11.5, True, MUTED, "start")
            s.box(x + 10, 206, 204, 68, "plain", rx=5)
            cpara(s, x + 112, 240, ex, 12, 198)
    else:
        s = new("freedom", n, None, (400, 510))
        y = 6
        for i, (t, lv, why, how, ex) in enumerate(FREE):
            s.box(10, y, 380, 158, "ai" if i == 0 else ("aiwhite" if i == 1 else "plain"))
            s.text(24, y + 20, t, 15, True, INK, "start")
            s.text(376, y + 20, lv, 12.5, True, NAVY, "end")
            s.text(24, y + 44, why, 12.5, False, MUTED, "start", maxw=350)
            s.text(24, y + 72, how, 14, True, TEAL_TX, "start")
            s.box(22, y + 88, 356, 58, "plain", rx=5)
            cpara(s, 200, y + 117, ex, 12.5, 340)
            y += 168
        s.h = y
    done(s)


def reason(n):
    # 理由があると、AI は決まりが当てはまる場面を判断できる
    bad = ["絶対に、LOG_TEXT_LEN を変更しないこと。"]
    good = ["ログの1行は、終端文字を含めて16バイト以内に", "する。ログを受け取る検査装置の受信バッファが",
            "16バイトのため、LOG_TEXT_LEN を広げると、", "検査装置が2行目以降を読めなくなる。"]
    badgood("reason", n, bad, good, 104, 104, 13, bnote="何のための決まりかがわからない", gnote="書式を縮めればよいと判断できる")


def gotcha(n):
    # AI の間違いを直すたびに、1項目足す
    line = ["src/ のヘッダーにある関数の宣言は変更しない。", "ほかの製品のプロジェクトも、同じヘッダーを",
            "使っているためである。宣言の変更が必要な", "指摘は、逸脱にする"]
    if not n:
        s = new("gotcha", n, (720, 190), None)
        note(s, 10, 14, False, "AI の間違い")
        s.box(10, 28, 250, 152, "red", rx=6)
        s.left(24, 62, ["battery_log.h の宣言を変更した"], 13, True, INK)
        s.box(24, 84, 222, 70, "plain", rx=5)
        s.left(34, 104, ["void battery_log_add(", "　const battery_info_t *info);"], 12.5, False, INK, 24)
        s.arrow(266, 104, 336, 104, TEAL)
        s.text(301, 88, "1項目足す", 12.5, True, TEAL_TX)
        s.text(342, 14, "SKILL.md", 13, True, TEAL_TX, "start")
        s.box(342, 28, 368, 152, "ai", rx=6)
        s.text(356, 50, "## 間違えやすい点", 13.5, True, INK, "start")
        s.text(356, 80, "-", 13, False, INK, "start")
        s.left(368, 80, line, 13, False, INK, 23, maxw=336)
    else:
        s = new("gotcha", n, None, (400, 320))
        note(s, 10, 14, False, "AI の間違い")
        s.box(10, 28, 380, 88, "red", rx=6)
        s.text(24, 48, "battery_log.h の宣言を変更した", 13, True, INK, "start")
        s.box(24, 62, 352, 44, "plain", rx=5)
        s.text(34, 84, "void battery_log_add(const battery_info_t *info);", 12, False, INK, "start", maxw=336)
        s.arrow(200, 120, 200, 146, TEAL)
        s.text(214, 132, "1項目足す", 12.5, True, TEAL_TX, "start")
        s.text(10, 142, "SKILL.md", 13, True, TEAL_TX, "start")
        s.box(10, 154, 380, 158, "ai", rx=6)
        s.text(24, 176, "## 間違えやすい点", 13.5, True, INK, "start")
        s.text(24, 208, "-", 13, False, INK, "start")
        s.left(38, 208, line, 13, False, INK, 24, maxw=345)
    done(s)


# ================================================================ 3章 ファイルの分割
def split(n):
    # 毎回使う手順は SKILL.md に残し、場合によって使う内容を別のファイルに分ける
    always = ["作業の手順", "間違えやすい点"]
    some = [("ADC の制約", "battery-adc.md"), ("ログの制約", "battery-log.md"), ("逸脱の記録の手順", "deviation.md")]
    if not n:
        s = new("split", n, (720, 266), None)
        s.text(10, 14, "分ける前", 13, True, MUTED, "start")
        s.box(10, 28, 210, 228, "outline", rx=6)
        s.text(115, 48, "SKILL.md", 14, True, INK)
        for i, t in enumerate(always):
            s.label(24, 66 + i * 36, 182, 30, t, "ai", 13, rx=5)
        for i, (t, _) in enumerate(some):
            s.label(24, 138 + i * 38, 182, 30, t, "amber", 13, rx=5)
        s.arrow(226, 142, 284, 142, TEAL)
        s.text(292, 14, "分けた後", 13, True, TEAL_TX, "start")
        s.box(292, 28, 418, 84, "aiwhite", rx=6)
        s.text(306, 48, "SKILL.md", 14, True, TEAL_TX, "start")
        s.text(696, 48, "毎回読み込む", 12.5, True, TEAL_TX, "end")
        for i, t in enumerate(always):
            s.label(306 + i * 198, 66, 192, 34, t, "ai", 13, rx=5)
        s.box(292, 134, 418, 122, "outline", rx=6)
        s.text(306, 154, "references/", 14, True, INK, "start")
        s.text(696, 154, "必要なときだけ読み込む", 12.5, True, "#7a4d0f", "end")
        for i, (t, f) in enumerate(some):
            s.label(304 + i * 133, 172, 128, 72, f, "amber", 12.5, sub=t, subsize=12, rx=5)
    else:
        s = new("split", n, None, (400, 420))
        s.text(10, 14, "分ける前の SKILL.md", 12.5, True, MUTED, "start")
        s.box(10, 26, 380, 112, "outline", rx=6)
        for i, t in enumerate(always):
            s.label(22 + i * 180, 36, 174, 28, t, "ai", 12.5, rx=5)
        s.label(22, 70, 174, 28, some[0][0], "amber", 12.5, rx=5)
        s.label(202, 70, 176, 28, some[1][0], "amber", 12.5, rx=5)
        s.label(22, 104, 356, 28, some[2][0], "amber", 12.5, rx=5)
        s.arrow(200, 142, 200, 166, TEAL)
        s.text(10, 172, "分けた後", 12.5, True, TEAL_TX, "start")
        s.box(10, 184, 380, 76, "aiwhite", rx=6)
        s.text(22, 202, "SKILL.md", 13.5, True, TEAL_TX, "start")
        s.text(378, 202, "毎回読み込む", 12, True, TEAL_TX, "end")
        for i, t in enumerate(always):
            s.label(22 + i * 180, 218, 174, 32, t, "ai", 12.5, rx=5)
        s.box(10, 270, 380, 142, "outline", rx=6)
        s.text(22, 288, "references/", 13.5, True, INK, "start")
        s.text(378, 288, "必要なときだけ読み込む", 12, True, "#7a4d0f", "end")
        for i, (t, f) in enumerate(some):
            s.box(22, 304 + i * 35, 356, 30, "amber", rx=5)
            s.text(34, 319 + i * 35, f, 12.5, True, "#7a4d0f", "start")
            s.text(366, 319 + i * 35, t, 12, False, INK, "end")
    done(s)


def by_part(n):
    # battery_log.c だけの依頼では、battery-adc.md は読み込まれない
    refs = [("battery-log.md", "battery_log.c の制約", True), ("battery-adc.md", "battery.c の制約", False), ("deviation.md", "逸脱の記録の手順", True)]
    if not n:
        s = new("by-part", n, (720, 214), None)
        s.label(10, 74, 200, 66, ["battery_log.c の指摘を", "直して。"], "white", 13, False, rx=14)
        s.arrow(214, 107, 252, 107, NAVY)
        s.label(256, 74, 150, 66, "SKILL.md", "ai", 15)
        for i, (f, d, ok) in enumerate(refs):
            y = 10 + i * 68
            if ok:
                s.arrow(410, 107, 462, y + 29, TEAL)
                s.label(466, y, 244, 58, f, "ai", 14, sub=d)
            else:
                s.label(466, y, 244, 58, f, "outline", 14, sub=d + "。読み込まない", dash=True)
    else:
        s = new("by-part", n, None, (400, 322))
        s.label(10, 10, 380, 42, "battery_log.c の指摘を直して。", "white", 13, False, rx=14)
        s.arrow(200, 56, 200, 74, NAVY)
        s.label(10, 78, 380, 40, "SKILL.md", "ai", 15)
        s.path("M 24 120 V 150 H 44", TEAL)
        s.path("M 24 120 V 282 H 44", TEAL)
        for i, (f, d, ok) in enumerate(refs):
            y = 128 + i * 64
            if ok:
                s.label(48, y, 342, 54, f, "ai", 14, sub=d)
            else:
                s.label(48, y, 342, 54, f, "outline", 14, sub=d + "。読み込まない", dash=True)
    done(s)


def when_to_read(n):
    # 参照には、いつ読むかを書く
    bad = ["詳しくは、references/ を参照する。"]
    good = ["src/battery_log.c を修正するときは、", "references/battery-log.md を読む。"]
    badgood("when-to-read", n, bad, good, 70, 62, 13, bnote="どのファイルをいつ読むかがわからない", gnote="読むファイルと場面がわかる")


def depth(n):
    # SKILL.md から直接リンクすると、必要なファイルを直接読める
    if not n:
        s = new("depth", n, (720, 200), None)
        note(s, 10, 14, False, "悪い例")
        s.box(10, 28, 340, 162, "red", rx=6)
        for i, f in enumerate(["SKILL.md", "constraints.md", "battery-log.md"]):
            s.file(16 + i * 116, 70, 98, 46, f, 11, "ai" if i == 0 else "plain")
            if i < 2:
                s.arrow(115 + i * 116, 93, 131 + i * 116, 93, RED, 1.6)
        s.text(180, 152, ["たどるファイルが増えると、", "AI が一部しか読まないことがある"], 12.5, True, RED)
        note(s, 370, 14, True, "良い例")
        s.box(370, 28, 340, 162, "aiwhite", rx=6)
        s.file(386, 86, 104, 46, "SKILL.md", 13, "ai")
        for i, f in enumerate(["battery-adc.md", "battery-log.md", "deviation.md"]):
            y = 38 + i * 50
            s.arrow(494, 109, 556, y + 20, TEAL, 1.8)
            s.file(560, y, 138, 40, f, 13)
    else:
        s = new("depth", n, None, (400, 340))
        note(s, 10, 14, False, "悪い例")
        s.box(10, 28, 380, 116, "red", rx=6)
        for i, f in enumerate(["SKILL.md", "constraints.md", "battery-log.md"]):
            s.file(18 + i * 130, 40, 104, 42, f, 12, "ai" if i == 0 else "plain")
            if i < 2:
                s.arrow(124 + i * 130, 61, 146 + i * 130, 61, RED, 1.8)
        s.text(200, 112, ["たどるファイルが増えると、", "AI が一部しか読まないことがある"], 12.5, True, RED)
        note(s, 10, 164, True, "良い例")
        s.box(10, 178, 380, 154, "aiwhite", rx=6)
        s.file(24, 234, 110, 42, "SKILL.md", 13, "ai")
        for i, f in enumerate(["battery-adc.md", "battery-log.md", "deviation.md"]):
            y = 188 + i * 47
            s.arrow(138, 255, 212, y + 20, TEAL, 1.8)
            s.file(216, y, 160, 38, f, 13)
    done(s)


def toc(n):
    # 先頭に目次があると、先頭だけを読んでも、どこに何が書かれているかがわかる
    bad = [("b", "# ログの制約"), "ログの1行は、16バイト以内にする。", "検査装置の受信バッファが16バイトの", "ためである。…"]
    good = [("b", "# ログの制約"), "## 目次", "- ログの長さ　　- 書式", "- 検査装置との通信　　- ログの保存"]
    rest_b = ["## 書式　…", "## 検査装置との通信　…"]
    rest_g = ["## ログの長さ　…", "## 書式　…"]
    if not n:
        s = new("toc", n, (720, 238), None)
        pos = [(10, 0, 340), (370, 0, 340)]
    else:
        s = new("toc", n, None, (400, 474))
        pos = [(10, 0, 380), (10, 240, 380)]
    for i, (x, y, w) in enumerate(pos):
        t, top, rest, nn = [("目次がない", bad, rest_b, "後ろに何が書かれているかがわからない"), ("目次がある", good, rest_g, "必要な節がわかり、続きを読める")][i]
        note(s, x, y + 14, i == 1, t)
        s.box(x, y + 28, w, 178, "plain", rx=6)
        s.box(x + 8, y + 36, w - 16, 112, "red" if i == 0 else "ai", rx=5)
        s.text(x + w - 18, y + 49, "先頭だけを読んだ範囲", 11.5, True, RED if i == 0 else TEAL_TX, "end")
        for j, line in enumerate(top):
            bb = isinstance(line, tuple)
            s.text(x + 20, y + 56 + j * 24, line[1] if bb else line, 13, bb, INK, "start", maxw=w - 36)
        for j, line in enumerate(rest):
            s.text(x + 20, y + 165 + j * 23, line, 12.5, False, MUTED, "start")
        s.text(x + w / 2, y + 222, nn, 12.5, True, RED if i == 0 else TEAL_TX, maxw=w)
    done(s)


# ================================================================ 4章 手順と検証
STEP = [
    ("解析する", "scripts/analyze.py", "指摘の一覧"),
    ("計画を書く", "", "plan.json"),
    ("計画を検証する", "scripts/check_plan.py", "計画に問題なし"),
    ("修正するか記録する", "references/", "コードか、逸脱の記録"),
    ("もう一度解析する", "scripts/analyze.py", "指摘 0 件"),
    ("結果を報告する", "", "対応の一覧の表"),
]


def steps(n):
    # 手順ごとに、使うファイルと、次の手順に渡す結果が決まっている
    if not n:
        s = new("steps", n, (720, 262), None)
        s.text(54, 14, "手順", 13, True, MUTED, "start")
        s.text(290, 14, "使うファイル", 13, True, MUTED, "start")
        s.text(510, 14, "結果", 13, True, MUTED, "start")
        for i, (t, f, r) in enumerate(STEP):
            y = 28 + i * 39
            chk = i in (2, 4)
            s.label(10, y, 32, 32, str(i + 1), "human", 14, rx=16)
            s.label(50, y, 224, 32, t, "ai" if chk else "gray", 13.5, rx=5)
            if f:
                s.text(290, y + 16, f, 13, False, INK, "start", maxw=200)
            else:
                s.text(290, y + 16, "なし", 13, False, MUTED, "start")
            s.arrow(470, y + 16, 500, y + 16, MUTED, 1.8)
            s.text(510, y + 16, r, 13.5, chk, TEAL_TX if chk else INK, "start", maxw=200)
    else:
        s = new("steps", n, None, (400, 330))
        for i, (t, f, r) in enumerate(STEP):
            y = 6 + i * 54
            chk = i in (2, 4)
            s.label(10, y + 7, 32, 32, str(i + 1), "human", 14, rx=16)
            s.box(50, y, 340, 46, "ai" if chk else "gray", rx=5)
            s.text(62, y + 15, t, 13.5, True, TEAL_TX if chk else INK, "start")
            s.text(62, y + 33, f or "使うファイルなし", 12, False, INK if f else MUTED, "start")
            s.text(380, y + 24, "→ " + r, 12.5, True, TEAL_TX if chk else INK, "end", maxw=170)
    done(s)


def branch(n):
    # ヘッダーの宣言を変更しないと直せない指摘だけを、逸脱にする
    q = ["共用のヘッダーの宣言を", "変更しないと直せないか"]
    if not n:
        s = new("branch", n, (720, 190), None)
        s.label(10, 64, 120, 60, "指摘", "gray", 15)
        s.arrow(134, 94, 172, 94)
        s.label(176, 58, 196, 72, q, "white", 13.5)
        s.path("M 376 80 L 440 50", TEAL)
        s.text(398, 48, "はい", 13, True, TEAL_TX)
        s.path("M 376 108 L 440 140", TEAL)
        s.text(398, 144, "いいえ", 13, True, TEAL_TX)
        s.label(446, 10, 264, 78, "逸脱として記録する", "amber", 15, sub=["references/deviation.md の", "手順で進める"], subsize=12.5)
        s.label(446, 102, 264, 78, "コードを修正する", "ai", 15, sub=["対象のファイルの制約を", "読んでから進める"], subsize=12.5)
    else:
        s = new("branch", n, None, (400, 268))
        s.label(120, 6, 160, 38, "指摘", "gray", 14)
        s.arrow(200, 48, 200, 68)
        s.label(80, 72, 240, 60, q, "white", 13.5)
        s.arrow(130, 136, 102, 166, TEAL)
        s.text(84, 150, "はい", 13, True, TEAL_TX)
        s.arrow(270, 136, 298, 166, TEAL)
        s.text(324, 150, "いいえ", 13, True, TEAL_TX)
        s.label(10, 172, 184, 88, "逸脱として記録する", "amber", 14, sub=["references/deviation.md", "の手順で進める"], subsize=12)
        s.label(206, 172, 184, 88, "コードを修正する", "ai", 14, sub=["対象のファイルの制約を", "読んでから進める"], subsize=12)
    done(s)


def loop(n):
    # 指摘が0件になるまで修正を繰り返し、3回で終わらなければ人に報告する
    if not n:
        s = new("loop", n, (720, 214), None)
        s.label(10, 60, 170, 64, "修正する", "gray", 15)
        s.arrow(184, 92, 232, 92)
        s.label(236, 60, 200, 64, "もう一度解析する", "ai", 15, sub="scripts/analyze.py")
        s.arrow(440, 92, 500, 92, TEAL)
        s.text(470, 76, "0 件", 13, True, TEAL_TX)
        s.label(504, 60, 206, 64, "結果を報告する", "ai", 15, sub="合格")
        s.path("M 336 56 V 24 H 95 V 56", RED)
        s.text(215, 11, "指摘が残っている。その指摘を修正する", 12.5, True, RED)
        s.path("M 336 128 V 176 H 500", NAVY)
        s.text(418, 160, "3回で残る", 13, True, NAVY)
        s.label(504, 144, 206, 62, "人に報告する", "human", 15, sub="修正をやめる")
    else:
        s = new("loop", n, None, (400, 318))
        s.label(100, 10, 200, 46, "修正する", "gray", 14)
        s.arrow(200, 60, 200, 100)
        s.label(100, 104, 200, 56, "もう一度解析する", "ai", 14, sub="scripts/analyze.py")
        s.path("M 304 132 H 340 V 33 H 306", RED)
        s.text(370, 82, ["指摘が", "残って", "いる"], 12, True, RED)
        s.arrow(150, 164, 106, 214, TEAL)
        s.text(98, 188, "0 件", 13, True, TEAL_TX)
        s.arrow(250, 164, 294, 214, NAVY)
        s.text(322, 188, "3回で残る", 13, True, NAVY)
        s.label(10, 220, 184, 62, "結果を報告する", "ai", 14, sub="合格")
        s.label(206, 220, 184, 62, "人に報告する", "human", 14, sub="修正をやめる")
        s.h = 292
    done(s)


PLAN = ["…", "battery.c:32 unreadVariable → 修正", "battery.c:43 legacyUninitvar → 修正", "battery_log.c:11 constParameterPointer → 逸脱"]
PERR = ["計画にない指摘:", "　battery_log.c:23 bufferAccessOutOfBounds", "逸脱の理由がない:", "　battery_log.c:11 constParameterPointer"]


def plan_check(n):
    # コードを変更する前に、計画の抜けをスクリプトが見つける
    if not n:
        s = new("plan-check", n, (720, 266), None)
        codebox(s, 10, 10, 330, 116, "plan.json の内容", PLAN, 12)
        s.arrow(344, 68, 384, 68)
        codebox(s, 388, 10, 322, 116, "check_plan.py の出力", PERR, 12, "red")
        s.path("M 549 130 V 164 H 175 V 130", RED)
        s.text(362, 148, "計画を直す", 13, True, RED)
        s.arrow(620, 130, 620, 186, TEAL)
        s.label(530, 190, 180, 66, "計画に問題なし", "ai", 14.5, sub="check_plan.py の出力")
        s.arrow(526, 223, 346, 223, TEAL)
        s.label(10, 190, 332, 66, "コードを変更する", "gray", 15, sub="計画に合格するまで、変更しない")
    else:
        s = new("plan-check", n, None, (400, 430))
        codebox(s, 10, 6, 330, 106, "plan.json の内容", PLAN, 12)
        s.arrow(170, 116, 170, 146)
        codebox(s, 10, 150, 330, 122, "check_plan.py の出力", PERR, 12, "red")
        s.path("M 344 210 H 366 V 60 H 344", RED)
        s.text(384, 135, ["計", "画", "を", "直", "す"], 12.5, True, RED, lh=17)
        s.arrow(170, 276, 170, 304, TEAL)
        s.label(10, 308, 330, 46, "計画に問題なし", "ai", 14)
        s.arrow(170, 358, 170, 378, TEAL)
        s.label(10, 382, 330, 42, "コードを変更する", "gray", 14)
    done(s)


# ================================================================ 5章 スクリプト
def script_or_ai(n):
    # 答えが1つに決まる処理はスクリプト、状況に応じた判断は AI
    sc = [("解析を実行する", "条件は決まっている"), ("計画と指摘を照らし合わせる", "抜けの有無は1つに決まる")]
    ai = [("修正するか、逸脱にするかを決める", "コードとヘッダーの関係を読む"), ("コードを修正する", "直し方はいくつもある")]
    if not n:
        s = new("script-or-ai", n, (720, 260), None)
        for i, (h, items, st) in enumerate([("スクリプトにする", sc, "ai"), ("AI に任せる", ai, "gray")]):
            x = 10 + i * 360
            s.text(x, 14, h, 14, True, TEAL_TX if i == 0 else INK, "start")
            for j, (t, d) in enumerate(items):
                s.label(x, 28 + j * 66, 340, 58, t, st, 14, sub=d, subsize=12.5)
        s.line(10, 170, 710, 170, GRAY_LN)
        s.text(10, 190, "コンテキストに入るもの", 13, True, MUTED, "start")
        s.label(10, 204, 190, 48, "analyze.py のコード", "outline", 13.5, dash=True, sub="実行するだけなら入らない", subsize=12)
        s.arrow(204, 228, 252, 228, TEAL)
        s.text(228, 214, "実行", 12, True, TEAL_TX)
        s.label(256, 204, 204, 48, "出力（指摘の一覧）", "ai", 13.5, sub="入る")
        s.arrow(464, 228, 512, 228, TEAL)
        s.label(516, 204, 194, 48, "AI", "aiwhite", 15)
    else:
        s = new("script-or-ai", n, None, (400, 470))
        y = 0
        for i, (h, items, st) in enumerate([("スクリプトにする", sc, "ai"), ("AI に任せる", ai, "gray")]):
            s.text(10, y + 14, h, 13.5, True, TEAL_TX if i == 0 else INK, "start")
            for j, (t, d) in enumerate(items):
                s.label(10, y + 28 + j * 60, 380, 52, t, st, 13.5, sub=d, subsize=12)
            y += 156
        s.line(10, y - 2, 390, y - 2, GRAY_LN)
        s.text(10, y + 16, "コンテキストに入るもの", 12.5, True, MUTED, "start")
        s.label(10, y + 30, 160, 48, "analyze.py のコード", "outline", 12.5, dash=True, sub="実行するだけなら入らない", subsize=11.5)
        s.arrow(174, y + 54, 214, y + 54, TEAL)
        s.text(194, y + 40, "実行", 12, True, TEAL_TX)
        s.label(218, y + 30, 172, 48, "出力（指摘の一覧）", "ai", 12.5, sub="入る", subsize=12)
        s.arrow(304, y + 82, 304, y + 106, TEAL)
        s.label(218, y + 110, 172, 36, "AI", "aiwhite", 14)
    done(s)


def error_message(n):
    # 原因と次にすることが出力されると、AI は次の作業を決められる
    bad = ["Traceback (most recent call last):", "　File \"analyze.py\", line 2, in <module>", "　…（16行）…",
           "FileNotFoundError: [Errno 2]", "No such file or directory: 'cppcheck'"]
    good = ["エラー: cppcheck が見つからない。", "インストールしてから、もう一度実行する"]
    badgood("error-message", n, bad, good, 124, 116, 13, bnote="cppcheck がないとも、パスの誤りとも読める", gnote="原因と次にすることがわかる")


def output_size(n):
    # 1件を1行にし、上限を超えた分は、省略したことを出力する
    raw = ["src/battery.c:43:24: error: Array 's_sample[8]'", "accessed at index 8, which is out of bounds.", "[arrayIndexOutOfBounds]",
           "　　　sum += s_sample[i];", "　　　　　　　　　　　^", "src/battery.c:42:20: note: Assuming that", "condition 'i<=8u' is not redundant", "…"]
    one = ["src/battery.c:32 [style] unreadVariable: …", "src/battery.c:43 [error] legacyUninitvar: …", "…", ("bg", "（残り 12 件は省略した。上の指摘から修正する）"), "指摘 62 件"]
    if not n:
        s = new("output-size", n, (720, 236), None)
        note(s, 10, 14, False, "cppcheck の出力のまま")
        codebox(s, 10, 28, 340, 176, "1件の指摘が、何行にもわたる", raw, 12, "red", 17.5)
        s.text(180, 222, "例の6件で37行、465トークン", 13, True, RED)
        note(s, 370, 14, True, "analyze.py の出力")
        codebox(s, 370, 28, 340, 176, "1件を1行にし、50件で打ち切る", one, 12.5, "aiwhite", 25)
        s.text(540, 222, "例の6件で7行、172トークン", 13, True, TEAL_TX)
    else:
        s = new("output-size", n, None, (400, 440))
        note(s, 10, 14, False, "cppcheck の出力のまま")
        codebox(s, 10, 28, 380, 170, "1件の指摘が、何行にもわたる", raw, 12.5, "red", 17)
        s.text(200, 214, "例の6件で37行、465トークン", 12.5, True, RED)
        note(s, 10, 246, True, "analyze.py の出力")
        codebox(s, 10, 260, 380, 150, "1件を1行にし、50件で打ち切る", one, 12.5, "aiwhite", 23)
        s.text(200, 426, "例の6件で7行、172トークン", 12.5, True, TEAL_TX)
    done(s)


# ================================================================ 6章 description
D1 = ["C のソースコードを cppcheck で静的解析し、指摘を修正する。", "修正しない指摘は逸脱として記録する。"]
D2 = ["静的解析や cppcheck の指摘の修正、警告の解消、", "逸脱の記録を依頼されたときに使う。"]


def desc_parts(n):
    # 前半に何をするか、後半にいつ使うかを書く
    if not n:
        s = new("desc-parts", n, (720, 158), None)
        for i, (h, d, st) in enumerate([("何をするか", D1, "ai"), ("いつ使うか", D2, "amber")]):
            y = 10 + i * 74
            s.label(10, y, 130, 62, h, st, 15)
            s.box(150, y, 560, 62, "plain", rx=6)
            s.left(168, y + 20, d, 14.5, False, INK, 23, maxw=530)
    else:
        s = new("desc-parts", n, None, (400, 252))
        d1 = ["C のソースコードを cppcheck で静的解析し、", "指摘を修正する。修正しない指摘は逸脱として", "記録する。"]
        d2 = ["静的解析や cppcheck の指摘の修正、警告の解消、", "逸脱の記録を依頼されたときに使う。"]
        y = 6
        for h, d, st, hh in [("何をするか", d1, "ai", 84), ("いつ使うか", d2, "amber", 62)]:
            s.label(10, y, 380, 30, h, st, 14)
            s.box(10, y + 34, 380, hh, "plain", rx=6)
            s.left(22, y + 34 + hh / 2 - (len(d) - 1) * 11, d, 13.5, False, INK, 22, maxw=360)
            y += hh + 46
        s.h = y - 4
    done(s)


def desc_words(n):
    # 依頼の文に出てくる語を、description に書く
    rows = [("静的解析の指摘を修正して。", "静的解析、指摘の修正"), ("cppcheck の警告を消して。", "cppcheck、警告の解消"), ("この指摘は直さないので、記録しておいて。", "逸脱の記録")]
    if not n:
        s = new("desc-words", n, (720, 180), None)
        s.text(10, 14, "人が依頼で使う文", 13, True, NAVY, "start")
        s.text(420, 14, "description に書く語", 13, True, TEAL_TX, "start")
        for i, (a, b) in enumerate(rows):
            y = 28 + i * 50
            s.label(10, y, 340, 42, a, "white", 13.5, False, rx=14)
            s.arrow(356, y + 21, 414, y + 21, TEAL)
            s.label(420, y, 290, 42, b, "ai", 14, rx=6)
    else:
        s = new("desc-words", n, None, (400, 292))
        s.text(10, 14, "人が依頼で使う文と、description に書く語", 12.5, True, MUTED, "start")
        for i, (a, b) in enumerate(rows):
            y = 28 + i * 88
            s.label(10, y, 380, 34, a, "white", 13, False, rx=14)
            tri_down(s, 200, y + 41, TEAL)
            s.label(10, y + 48, 380, 30, b, "ai", 13.5, rx=6)
    done(s)


def boundary(n):
    # 似たスキルは、担当する作業の語で書き分ける
    a = ("fix-static-analysis", ["静的解析の指摘を修正する。", "修正しない指摘は逸脱として記録する。"], ["cppcheck の警告を消して。"])
    b = ("code-review", ["C のコードをレビューし、", "指摘を表で報告する。"], ["battery.c をレビューして。"])
    if not n:
        s = new("boundary", n, (720, 214), None)
        for i, (nm, d, q) in enumerate([a, b]):
            x = 10 + i * 360
            s.label(x + 30, 10, 280, 40, q, "white", 13.5, False, rx=14)
            s.arrow(x + 170, 54, x + 170, 80, TEAL)
            s.box(x, 84, 340, 120, "ai" if i == 0 else "gray", rx=6)
            s.text(x + 170, 108, nm, 15, True, TEAL_TX if i == 0 else INK)
            s.box(x + 12, 126, 316, 66, "plain", rx=5)
            s.text(x + 170, 159, d, 13, False, INK, lh=22, maxw=300)
    else:
        s = new("boundary", n, None, (400, 370))
        for i, (nm, d, q) in enumerate([a, b]):
            y = 6 + i * 184
            s.label(50, y, 300, 36, q, "white", 13, False, rx=14)
            s.arrow(200, y + 40, 200, y + 60, TEAL)
            s.box(10, y + 64, 380, 106, "ai" if i == 0 else "gray", rx=6)
            s.text(200, y + 84, nm, 14.5, True, TEAL_TX if i == 0 else INK)
            s.box(22, y + 100, 356, 60, "plain", rx=5)
            s.text(200, y + 130, d, 13, False, INK, lh=22, maxw=340)
    done(s)


TRIG = [
    ("選ばれてほしい依頼", [("静的解析の指摘を修正して。", 1, 3), ("cppcheck の警告を消して。", 3, 3), ("battery_log.c の警告を直して。", 1, 3), ("…の指摘は、直さないことにした。記録しておいて。", 0, 3)], True),
    ("選ばれてほしくない依頼", [("battery.c の処理を読みやすくして。", 2, 0), ("battery_log.c に、ログを消す関数を追加して。", 3, 0)], False),
]


def trigger(n):
    # あいまいな description では、選ばれてほしい依頼で選ばれず、選ばれてほしくない依頼で選ばれる
    heads = [["「コードの品質を", "改善する。」"], ["何をするかと、", "いつ使うかを書いた", "description"]]

    def cell(x, y, w, h, v, want):
        good = (v == 3) if want else (v == 0)
        s.label(x, y, w, h, f"{v} / 3", "ai" if good else "red", 14, rx=5)

    if not n:
        s = new("trigger", n, (720, 356), None)
        s.text(10, 40, "3回の実行のうち、スキルが選ばれた回数", 13, True, MUTED, "start")
        s.label(390, 6, 152, 60, heads[0], "red", 12.5)
        s.label(554, 6, 156, 60, heads[1], "ai", 12.5)
        y = 78
        for g, rows, want in TRIG:
            s.text(10, y + 10, g, 13.5, True, NAVY, "start")
            y += 24
            for q, a, b in rows:
                s.box(10, y, 370, 32, "plain", rx=5)
                s.text(22, y + 16, q, 13, False, INK, "start", maxw=350)
                cell(390, y, 152, 32, a, want)
                cell(554, y, 156, 32, b, want)
                y += 37
            y += 8
        s.h = y
    else:
        s = new("trigger", n, None, (400, 470))
        s.text(10, 12, "3回の実行のうち、スキルが選ばれた回数", 12.5, True, MUTED, "start")
        s.label(10, 26, 186, 58, heads[0], "red", 12.5)
        s.label(204, 26, 186, 58, heads[1], "ai", 12.5)
        y = 96
        for g, rows, want in TRIG:
            s.text(10, y + 8, g, 13, True, NAVY, "start")
            y += 22
            for q, a, b in rows:
                s.text(12, y + 9, q, 12.5, False, INK, "start", maxw=380)
                cell(10, y + 20, 186, 26, a, want)
                cell(204, y + 20, 186, 26, b, want)
                y += 54
            y += 6
        s.h = y
    done(s)


# ================================================================ 7章 評価と改善
EVAL = [
    ("静的解析の指摘を修正して。", [("決めた条件で解析する", 0, 3), ("共用のヘッダーを変更しない", 0, 3), ("ログを16バイト以内にする", 0, 3), ("逸脱を記録する", 0, 3)]),
    ("battery_log.c の指摘を直して。", [("決めた条件で解析する", 0, 3), ("共用のヘッダーを変更しない", 0, 3), ("ログを16バイト以内にする", 0, 3), ("逸脱を記録する", 0, 3)]),
    ("この指摘は直さない。記録しておいて。", [("docs/deviations.md に記録する", 3, 3), ("コードにコメントを書く", 1, 3)]),
]


def eval_result(n):
    # スキルありでは、3つの依頼のすべての確認項目を、3回とも満たした
    def cell(x, y, w, h, v):
        s.label(x, y, w, h, f"{v} / 3", "ai" if v == 3 else "red", 13.5, rx=5)

    if not n:
        s = new("eval-result", n, (720, 386), None)
        s.text(10, 14, "依頼", 13, True, MUTED, "start")
        s.text(232, 14, "確認項目", 13, True, MUTED, "start")
        s.text(535, 14, "スキルなし", 13, True, RED)
        s.text(652, 14, "スキルあり", 13, True, TEAL_TX)
        y = 28
        for q, items in EVAL:
            h = len(items) * 34 - 4
            s.box(10, y, 210, h, "white", rx=10)
            cpara(s, 115, y + h / 2, {"静": ["静的解析の指摘を", "修正して。"], "b": ["battery_log.c の", "指摘を直して。"], "こ": ["この指摘は直さない。", "記録しておいて。"]}[q[0]], 13, 200)
            for j, (t, a, b) in enumerate(items):
                yy = y + j * 34
                s.box(230, yy, 240, 30, "plain", rx=5)
                s.text(242, yy + 15, t, 13, False, INK, "start", maxw=222)
                cell(480, yy, 110, 30, a)
                cell(598, yy, 112, 30, b)
            y += h + 14
        s.h = y - 6
    else:
        s = new("eval-result", n, None, (400, 500))
        s.text(262, 12, "スキルなし", 12, True, RED)
        s.text(346, 12, "スキルあり", 12, True, TEAL_TX)
        y = 24
        for q, items in EVAL:
            s.label(10, y, 380, 30, q, "white", 13, False, rx=12)
            y += 35
            for t, a, b in items:
                s.text(12, y + 14, t, 12.5, False, INK, "start", maxw=208)
                cell(226, y, 76, 28, a)
                cell(308, y, 82, 28, b)
                y += 32
            y += 8
        s.h = y
    done(s)


def evals_flow(n):
    # Copilot Evals では、評価を保存しておき、何度でも比べられる
    rows = [("評価を作成する", "/eval create", ["依頼と確認項目を", "保存する"]), ("実行する", "/eval run", ["確認項目ごとの", "合否がわかる"]), ("比較する", "/eval compare", ["スキルありとなし、", "変更前と後を比べる"])]
    if not n:
        s = new("evals-flow", n, (720, 150), None)
        for i, (t, c, d) in enumerate(rows):
            x = 10 + i * 240
            s.box(x, 10, 220, 130, "ai" if i == 2 else "gray")
            s.text(x + 110, 34, t, 15, True, TEAL_TX if i == 2 else INK)
            s.label(x + 20, 52, 180, 30, c, "plain", 14, rx=5)
            s.text(x + 110, 112, d, 13, False, INK, lh=20, maxw=210)
            if i < 2:
                tri(s, x + 230, 75, TEAL)
    else:
        s = new("evals-flow", n, None, (400, 264))
        for i, (t, c, d) in enumerate(rows):
            y = 6 + i * 88
            s.box(10, y, 380, 72, "ai" if i == 2 else "gray")
            s.text(24, y + 21, t, 14, True, TEAL_TX if i == 2 else INK, "start")
            s.label(218, y + 8, 160, 26, c, "plain", 13, rx=5)
            s.text(24, y + 52, "".join(d), 12.5, False, INK, "start", maxw=360)
            if i < 2:
                tri_down(s, 200, y + 80, TEAL)
    done(s)


def improve_loop(n):
    # 新しいセッションで使って見つけた問題を、作成したセッションに戻して直す
    if not n:
        s = new("improve-loop", n, (720, 232), None)
        s.box(10, 28, 320, 194, "outline", rx=10)
        s.text(10, 14, "スキルを直すセッション", 13.5, True, TEAL_TX, "start")
        s.label(24, 42, 292, 50, "SKILL.md とスクリプトを直す", "ai", 14)
        s.arrow(170, 118, 170, 95, TEAL)
        s.label(24, 122, 292, 88, ["1ファイルだけの依頼で、計画の検証が", "ほかのファイルの指摘もエラーにした。", "対象のファイルを指定できるようにして。"], "white", 13, False, rx=14)
        s.box(390, 28, 320, 194, "outline", rx=10)
        s.text(390, 14, "試すセッション（毎回、新しく始める）", 13.5, True, NAVY, "start")
        s.label(404, 42, 292, 56, "スキルを使って作業する", "gray", 14)
        s.arrow(550, 102, 550, 122)
        s.label(404, 126, 292, 84, "AI の動きを確認する", "human", 14, sub=["計画の検証に合格しないまま、", "コードを変更していた"], subsize=12.5)
        s.arrow(334, 70, 386, 70, TEAL)
        s.arrow(400, 168, 322, 168, NAVY)
    else:
        s = new("improve-loop", n, None, (400, 408))
        s.text(10, 14, "スキルを直すセッション", 13, True, TEAL_TX, "start")
        s.box(10, 26, 380, 156, "outline", rx=10)
        s.label(22, 36, 316, 78, ["1ファイルだけの依頼で、計画の検証が", "ほかのファイルの指摘もエラーにした。", "対象のファイルを指定できるようにして。"], "white", 13, False, rx=14)
        tri_down(s, 180, 124, TEAL)
        s.label(22, 134, 316, 38, "SKILL.md とスクリプトを直す", "ai", 13.5)
        s.arrow(180, 186, 180, 226, TEAL)
        s.text(196, 206, "新しいセッションで試す", 12.5, True, TEAL_TX, "start")
        s.text(10, 244, "試すセッション", 13, True, NAVY, "start")
        s.box(10, 256, 380, 144, "outline", rx=10)
        s.label(22, 266, 316, 38, "スキルを使って作業する", "gray", 13.5)
        tri_down(s, 180, 313, MUTED)
        s.label(22, 322, 316, 70, "AI の動きを確認する", "human", 13.5, sub=["計画の検証に合格しないまま、", "コードを変更していた"], subsize=12.5)
        s.path("M 340 352 H 366 V 80 H 342", NAVY)
    done(s)


def retire(n):
    # モデルを変えたら比べ直し、なしでも合格する内容は消す
    if not n:
        s = new("retire", n, (720, 170), None)
        s.label(10, 54, 150, 62, ["使うモデルを", "変えた"], "white", 14)
        s.arrow(164, 85, 202, 85)
        s.label(206, 54, 190, 62, ["スキルありとなしで", "もう一度比べる"], "ai", 14)
        s.path("M 400 72 L 450 42", MUTED)
        s.path("M 400 98 L 450 128", MUTED)
        s.label(456, 10, 254, 62, "スキルなしでも合格した", "gray", 14, sub="その内容をスキルから消す", subsize=13)
        s.label(456, 98, 254, 62, "スキルありで間違えた", "red", 14, sub="足りない指示を書き足す", subsize=13)
    else:
        s = new("retire", n, None, (400, 236))
        s.label(70, 6, 260, 36, "使うモデルを変えた", "white", 14)
        s.arrow(200, 46, 200, 64)
        s.label(70, 68, 260, 48, ["スキルありとなしで、", "もう一度比べる"], "ai", 13.5)
        s.arrow(140, 120, 104, 150)
        s.arrow(260, 120, 296, 150)
        s.label(10, 154, 186, 74, ["スキルなしでも", "合格した"], "gray", 13.5, sub="その内容を消す", subsize=12.5)
        s.label(204, 154, 186, 74, ["スキルありで", "間違えた"], "red", 13.5, sub="足りない指示を書き足す", subsize=12.5)
    done(s)


FIGS = [process, baseline, what_to_write, from_session,
        concise, freedom, reason, gotcha,
        split, by_part, when_to_read, depth, toc,
        steps, branch, loop, plan_check,
        script_or_ai, error_message, output_size,
        desc_parts, desc_words, boundary, trigger,
        eval_result, evals_flow, improve_loop, retire]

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
