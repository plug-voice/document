# 図の SVG を書き出す。横長と、狭い画面用の -narrow を作る。
# 使い方：python3 make_svg.py（このフォルダに SVG を書き出す）
# PNG は render_all.sh で書き出す：sh render_all.sh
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


    def arrow(self, x1, y1, x2, y2, color=MUTED, width=2.2, dash=False):
        m = {TEAL: "arrow", MUTED: "arrow-gray", NAVY: "arrow-navy", RED: "arrow-red"}[color]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{d} marker-end="url(#{m})"/>')

    def path(self, d, color=MUTED, width=2.2, arrow=True, dash=False):
        m = {TEAL: "arrow", MUTED: "arrow-gray", NAVY: "arrow-navy", RED: "arrow-red"}[color]
        a = f' marker-end="url(#{m})"' if arrow else ""
        ds = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{ds}{a}/>')


    def mark(self, x, y, ok, size=20):
        # ○ と × の印
        if ok:
            self.add(f'<circle cx="{x}" cy="{y}" r="{size * 0.42}" fill="none" stroke="{TEAL}" stroke-width="3"/>')
        else:
            r = size * 0.36
            self.add(f'<path d="M{x - r} {y - r} L{x + r} {y + r} M{x + r} {y - r} L{x - r} {y + r}" stroke="{RED}" stroke-width="3" stroke-linecap="round"/>')



    def write(self, name):
        markers = "".join(
            f'<marker id="{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
            for i, c in [("arrow", TEAL), ("arrow-gray", MUTED), ("arrow-navy", NAVY), ("arrow-red", RED)])
        body = "\n  ".join(self.items)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}">\n'
               f'  <defs>{markers}</defs>\n  <rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n  {body}\n</svg>\n')
        (OUT / name).write_text(svg, encoding="utf-8")


def save(s, name):
    s.name = name
    s.write(name + ".svg")


def person(s, cx, y, color="#ffffff"):
    s.add(f'<circle cx="{cx}" cy="{y + 12}" r="12" fill="{color}"/><path d="M{cx - 20} {y + 50}a20 22 0 0 1 40 0z" fill="{color}"/>')


def card(s, x, y, w, h, title, color=MUTED, bg="#eef2f6", tcolor=INK):
    # 見出しの付いた箱
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#ffffff" stroke="{color}" stroke-width="1.5"/>')
    s.add(f'<path d="M{x} {y + 42}V{y + 8}a8 8 0 0 1 8 -8H{x + w - 8}a8 8 0 0 1 8 8V{y + 42}z" fill="{bg}" stroke="{color}" stroke-width="1.5"/>')
    s.text(x + w / 2, y + 21, title, 17, True, tcolor, maxw=w - 10)


def chip(s, x, y, w, h, t, ok, size=22):
    c, b = (NAVY, "#e8eef5") if ok else (RED, RED_BG)
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{b}" stroke="{c}" stroke-width="2"/>')
    s.text(x + w / 2, y + h / 2, t, size, True, c, maxw=w - 6)


def result(s, x, y, ok, t, size=18):
    # ○か×の印と、結果の文
    s.mark(x + 12, y, ok, 24)
    s.text(x + 32, y, t, size, True, TEAL_TX if ok else RED, "start")


# 2.2 作業の進め方
STEPS = [("① 調査", ["変更が必要な画面を", "調べる"], "AI", "ai"),
         ("② 方針", ["どう変更するかを", "提案する"], "AI", "ai"),
         ("③ 承認", ["方針を確認して", "承認する"], "人", "human"),
         ("④ 実装", ["コードとテストを", "書く"], "AI", "ai"),
         ("⑤ 検証", ["依頼どおりかどうかを", "確認する"], "別の AI", "ai")]


def steps():
    s = Svg(1000, 170)
    w, g = 172, 30
    for i, (a, b, who, st) in enumerate(STEPS):
        x = 10 + i * (w + g)
        hu = st == "human"
        s.box(x, 10, w, 150, st)
        s.text(x + w / 2, 38, a, 18, True, "#ffffff" if hu else TEAL_TX)
        s.text(x + w / 2, 68, who, 16, True, "#ffffff" if hu else TEAL_TX)
        s.text(x + w / 2, 118, b, 16, False, "#ffffff" if hu else INK, maxw=w - 6)
        if i:
            s.arrow(x - g + 2, 85, x - 3, 85)
    save(s, "steps")
    s = Svg(380, 520)
    for i, (a, b, who, st) in enumerate(STEPS):
        y = 10 + i * 102
        hu = st == "human"
        s.box(10, y, 360, 76, st)
        s.text(62, y + 26, a, 18, True, "#ffffff" if hu else TEAL_TX)
        s.text(62, y + 52, who, 16, True, "#ffffff" if hu else TEAL_TX)
        s.text(244, y + 38, b, 17, False, "#ffffff" if hu else INK, maxw=240)
        if i:
            s.arrow(190, y - 25, 190, y - 3)
    save(s, "steps-narrow")


# 3.1 AI-Ready とは
def spec_clear():
    rows = [("何回か", False, "5回でロックするコード", "意図と違う"), ("3回", True, "3回でロックするコード", "意図どおり")]
    s = Svg(900, 330)
    s.text(150, 20, "仕様", 18, True)
    s.text(530, 20, "AI が書いたコード", 18, True)
    for i, (t, ok, code, r) in enumerate(rows):
        y = 44 + i * 146
        s.box(10, y, 280, 124, "outline")
        cw = 90 if not ok else 66
        chip(s, 150 - cw / 2, y + 16, cw, 38, t, ok)
        s.text(150, y + 86, "間違えたら、ロックする", 19)
        s.arrow(296, y + 62, 384, y + 62)
        s.label(390, y + 26, 280, 72, code, "ai", 19)
        result(s, 710, y + 62, ok, r, 20)
    save(s, "spec-clear")
    s = Svg(380, 560)
    for i, (t, ok, code, r) in enumerate(rows):
        y = 10 + i * 280
        card(s, 20, y, 340, 138, "仕様")
        cw = 90 if not ok else 66
        chip(s, 190 - cw / 2, y + 54, cw, 36, t, ok)
        s.text(190, y + 112, "間違えたら、ロックする", 19)
        s.arrow(190, y + 142, 190, y + 166)
        s.label(20, y + 170, 340, 50, code, "ai", 18)
        result(s, 120, y + 242, ok, r, 19)
    save(s, "spec-clear-narrow")


# 3.4 Excel の表の書き方
def table(s, x, y, cols, rows, size=16, rh=40):
    # cols は (列名, 幅)。セルは 文字列か、(文字列, 色)。None は上のセルと結合
    tot = sum(w for _, w in cols)
    s.add(f'<rect x="{x}" y="{y}" width="{tot}" height="{rh}" fill="#eef2f6"/>')
    cx = x
    for j, (n, w) in enumerate(cols):
        s.text(cx + w / 2, y + rh / 2, n, size, True, maxw=w)
        i = 0
        while i < len(rows):
            n2 = 1
            while i + n2 < len(rows) and rows[i + n2][j] is None:
                n2 += 1
            c = rows[i][j]
            t, f = c if isinstance(c, tuple) else (c, "#ffffff")
            yy = y + rh * (i + 1)
            s.add(f'<rect x="{cx}" y="{yy}" width="{w}" height="{rh * n2}" fill="{f}" stroke="{LIGHT}" stroke-width="1.5"/>')
            s.text(cx + w / 2, yy + rh * n2 / 2, t, size, maxw=w)
            i += n2
        s.add(f'<rect x="{cx}" y="{y}" width="{w}" height="{rh}" fill="none" stroke="{LIGHT}" stroke-width="1.5"/>')
        cx += w


def office_example():
    bad = [["操作", "暗証番号の入力"], [None, ("ロック中", "#fbe7a8")], ["管理", "設定"]]
    good = [["S-01", "操作", "暗証番号の入力", "確定"], ["S-02", "操作", "ロック中", "未確定"], ["S-03", "管理", "設定", "確定"]]
    badt = ["「操作」のセルを結合している", "未確定の画面を、色だけで表している"]
    goodt = ["1行に1件ずつ書いている", "未確定の画面を、文字で書いている"]
    s = Svg(940, 290)
    s.text(10, 18, "悪い例", 20, True, RED, "start")
    table(s, 10, 40, [("区分", 110), ("画面", 230)], bad)
    s.text(440, 18, "良い例", 20, True, TEAL_TX, "start")
    table(s, 440, 40, [("ID", 90), ("区分", 90), ("画面", 190), ("状態", 110)], good)
    for i in range(2):
        result(s, 8, 230 + i * 36, False, badt[i], 17)
        result(s, 438, 230 + i * 36, True, goodt[i], 17)
    save(s, "office-example")
    s = Svg(380, 590)
    for k, (h, col, cols, rows, tx, ok) in enumerate([
            ("悪い例", RED, [("区分", 110), ("画面", 250)], bad, badt, False),
            ("良い例", TEAL_TX, [("ID", 64), ("区分", 64), ("画面", 150), ("状態", 82)], good, goodt, True)]):
        y = k * 300
        s.text(10, y + 20, h, 20, True, col, "start")
        table(s, 10, y + 42, cols, rows)
        for i in range(2):
            result(s, 6, y + 228 + i * 34, ok, tx[i], 17)
    save(s, "office-example-narrow")


# 3.5 正本
def source():
    s = Svg(960, 150)
    s.label(10, 30, 130, 90, "人", "human", 20)
    s.arrow(144, 75, 246, 75)
    s.text(195, 54, "直す", 17, True)
    s.label(250, 20, 180, 110, "Excel", "white", 21, sub="正本", subsize=17)
    s.arrow(434, 75, 536, 75)
    s.text(485, 54, "変換する", 17, True)
    s.label(540, 20, 180, 110, "Markdown", "gray", 21)
    s.arrow(816, 75, 724, 75, TEAL)
    s.text(770, 54, "読む", 17, True)
    s.label(820, 30, 130, 90, "AI", "ai", 20)
    save(s, "source")
    s = Svg(380, 480)
    s.label(60, 10, 260, 66, "人", "human", 20)
    s.arrow(190, 80, 190, 126)
    s.text(212, 102, "直す", 17, True, anchor="start")
    s.label(60, 130, 260, 86, "Excel", "white", 21, sub="正本", subsize=17)
    s.arrow(190, 220, 190, 266)
    s.text(212, 242, "変換する", 17, True, anchor="start")
    s.label(60, 270, 260, 66, "Markdown", "gray", 21)
    s.arrow(190, 384, 190, 340, TEAL)
    s.text(212, 364, "読む", 17, True, anchor="start")
    s.label(60, 388, 260, 66, "AI", "ai", 20)
    save(s, "source-narrow")


# 4.2 作業の分け方
def split_request():
    three = ["間違えた回数を数える", "画面をロックする", "ロックを解除する"]
    s = Svg(900, 330)
    card(s, 10, 10, 420, 310, "まとめて依頼する", RED, RED_BG, RED)
    s.label(40, 76, 360, 60, "ロック機能を全部作成して", "outline", 19, color=INK)
    s.arrow(220, 140, 220, 180)
    s.text(220, 206, "コードが大量にできる", 19)
    result(s, 104, 270, False, "人が確認しきれない", 20)
    card(s, 470, 10, 420, 310, "分けて依頼する", TEAL, TEAL_BG, TEAL_TX)
    for i, t in enumerate(three):
        y = 68 + i * 62
        s.label(490, y, 236, 46, t, "outline", 17, color=INK)
        s.arrow(730, y + 23, 766, y + 23)
        s.label(770, y, 104, 46, "人が確認", "human", 17)
    result(s, 572, 282, True, "1つずつ確認できる", 20)
    save(s, "split-request")
    s = Svg(380, 570)
    card(s, 10, 10, 360, 230, "まとめて依頼する", RED, RED_BG, RED)
    s.label(30, 66, 320, 50, "ロック機能を全部作成して", "outline", 18, color=INK)
    s.arrow(190, 120, 190, 146)
    s.text(190, 166, "コードが大量にできる", 18)
    result(s, 82, 210, False, "人が確認しきれない", 19)
    card(s, 10, 270, 360, 280, "分けて依頼する", TEAL, TEAL_BG, TEAL_TX)
    for i, t in enumerate(three):
        y = 326 + i * 58
        s.label(20, y, 204, 44, t, "outline", 17, color=INK)
        s.arrow(228, y + 22, 258, y + 22)
        s.label(262, y, 98, 44, "人が確認", "human", 17)
    result(s, 86, 522, True, "1つずつ確認できる", 19)
    save(s, "split-request-narrow")


# 5.1 品質ゲートとは
CHECKS = ["静的解析", "テスト", "AI レビュー"]


def gate_flow():
    s = Svg(900, 210)
    s.box(10, 20, 170, 118, "ai")
    s.text(95, 62, "AI", 20, True, TEAL_TX)
    s.text(95, 95, "コードを生成する", 17)
    s.arrow(184, 79, 238, 79)
    s.box(242, 20, 380, 118, "white")
    s.text(432, 46, "品質ゲート（自動）", 18, True, NAVY)
    for i, n in enumerate(CHECKS):
        s.label(256 + i * 121.3, 72, 109, 46, n, "outline", 16, color=INK)
    s.arrow(626, 79, 716, 79)
    s.text(668, 60, "合格", 17, True, TEAL_TX)
    s.box(720, 20, 170, 118, "human")
    s.text(805, 62, "人", 20, True, "#ffffff")
    s.text(805, 95, "レビューする", 17, False, "#ffffff")
    s.path("M432 142L432 184L95 184L95 142", RED)
    s.text(264, 168, "不合格なら、AI が修正する", 16, True, RED)
    save(s, "gate-flow")
    s = Svg(380, 540)
    s.box(70, 10, 300, 80, "ai")
    s.text(220, 36, "AI", 19, True, TEAL_TX)
    s.text(220, 66, "コードを生成する", 17)
    s.arrow(220, 94, 220, 136)
    s.box(70, 140, 300, 216, "white")
    s.text(220, 166, "品質ゲート（自動）", 18, True, NAVY)
    for i, n in enumerate(CHECKS):
        s.label(90, 190 + i * 53, 260, 44, n, "outline", 17, color=INK)
    s.arrow(220, 360, 220, 434)
    s.text(240, 397, "合格", 17, True, TEAL_TX, "start")
    s.box(70, 438, 300, 80, "human")
    s.text(220, 464, "人", 19, True, "#ffffff")
    s.text(220, 494, "レビューする", 17, False, "#ffffff")
    s.path("M68 250L30 250L30 50L66 50", RED)
    s.text(8, 386, ["不合格なら、", "AI が修正する"], 15, True, RED, "start")
    save(s, "gate-flow-narrow")


# 5.3 人によるテストの確認
def test_check():
    def spec(s, x, y, w, title, n, ok):
        card(s, x, y, w, 150, title)
        m = x + w / 2
        s.text(m - 62, y + 80, "暗証番号を", 20)
        chip(s, m - 4, y + 61, 62, 38, n, ok)
        s.text(m, y + 122, "間違えたら、ロックする", 20)

    def human(s, x, y, w):
        s.box(x, y, w, 76, "human")
        person(s, x + 40, y + 13)
        s.text(x + w / 2 + 28, y + 25, "人が見比べる", 17, False, "#ffffff")
        s.text(x + w / 2 + 28, y + 52, "回数が違うので、テストを直す", 18, True, "#ffffff", maxw=w - 70)
    s = Svg(900, 300)
    spec(s, 70, 10, 350, "仕様", "3回", True)
    spec(s, 480, 10, 350, "AI が作成したテスト", "4回", False)
    s.arrow(245, 164, 370, 208)
    s.arrow(655, 164, 530, 208)
    human(s, 270, 212, 360)
    save(s, "test-check")
    s = Svg(380, 464)
    spec(s, 20, 10, 340, "仕様", "3回", True)
    spec(s, 20, 176, 340, "AI が作成したテスト", "4回", False)
    s.arrow(190, 330, 190, 366)
    human(s, 20, 370, 340)
    save(s, "test-check-narrow")


# 6.1 利用者と使う場面
def keypad(s, cx, y, big):
    # 暗証番号の入力画面。ボタンの大きさだけを変える
    w, h = 236, 236
    x = cx - w / 2
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#ffffff" stroke="{MUTED}" stroke-width="2.5"/>')
    b, g = (52, 8) if big else (24, 14)
    s.text(cx, y + 22, "暗証番号", 14, True)
    gw = 3 * b + 2 * g
    x0, y0 = cx - gw / 2, y + 38 + (188 - (gw)) / 2
    for i in range(9):
        bx, by = x0 + (i % 3) * (b + g), y0 + (i // 3) * (b + g)
        s.add(f'<rect x="{bx}" y="{by}" width="{b}" height="{b}" rx="5" fill="#e8eef5" stroke="{NAVY}" stroke-width="1.5"/>')
        s.text(bx + b / 2, by + b / 2, str(i + 1), 26 if big else 14, True, NAVY)


def use_context():
    A = ("利用者を伝えない", ["暗証番号の画面を作成して"], False, "手袋では押しにくい")
    B = ("利用者を伝える", ["暗証番号の画面を作成して。", "工場の作業者が、手袋をしたまま使う"], True, "手袋でも押しやすい")
    s = Svg(900, 480)
    for i, (h, req, ok, r) in enumerate([A, B]):
        x = 10 + i * 460
        c = (TEAL, TEAL_BG, TEAL_TX) if ok else (RED, RED_BG, RED)
        card(s, x, 10, 420, 460, h, *c)
        s.box(x + 24, 68, 372, 72, "outline")
        s.text(x + 210, 104, req, 18, maxw=366)
        s.arrow(x + 210, 144, x + 210, 170)
        keypad(s, x + 210, 176, ok)
        result(s, x + 100, 442, ok, r, 19)
    save(s, "use-context")
    s = Svg(380, 960)
    for i, (h, req, ok, r) in enumerate([A, B]):
        y = 10 + i * 480
        c = (TEAL, TEAL_BG, TEAL_TX) if ok else (RED, RED_BG, RED)
        card(s, 10, y, 360, 460, h, *c)
        s.box(22, y + 56, 336, 72, "outline")
        s.text(190, y + 92, req, 17, maxw=330)
        s.arrow(190, y + 132, 190, y + 158)
        keypad(s, 190, y + 164, ok)
        result(s, 82, y + 430, ok, r, 19)
    save(s, "use-context-narrow")


# 6.2 エラーの表示
def error_screen():
    bad = ("悪い例", ["エラー E-21"], False, "何が起きたのかわからない")
    good = ("良い例", ["暗証番号を3回間違えたため、", "ロックしました。", "管理者に連絡してください。"], True, "理由と、次にすることがわかる")

    def screen(s, x, y, w, item):
        h, tx, ok, r = item
        s.text(x, y + 10, h, 20, True, TEAL_TX if ok else RED, "start")
        s.add(f'<rect x="{x}" y="{y + 32}" width="{w}" height="150" rx="10" fill="#ffffff" stroke="{MUTED}" stroke-width="2.5"/>')
        s.text(x + w / 2, y + 107, tx, 20, True, INK, lh=32, maxw=w - 16)
        result(s, x - 2, y + 208, ok, r, 18)
    s = Svg(900, 240)
    screen(s, 10, 10, 400, bad)
    screen(s, 490, 10, 400, good)
    save(s, "error-screen")
    s = Svg(380, 490)
    screen(s, 10, 10, 360, bad)
    screen(s, 10, 260, 360, good)
    save(s, "error-screen-narrow")


# 7.1 設定ファイルとは
def config_file():
    s = Svg(900, 270)
    card(s, 10, 10, 420, 110, "依頼（毎回書く）")
    s.text(220, 86, "ロック機能を追加して", 19)
    card(s, 10, 150, 420, 110, "AGENTS.md（一度だけ書く）")
    s.text(220, 226, "人が確認したテストは変更しない", 19)
    s.arrow(436, 65, 636, 118, TEAL)
    s.arrow(436, 205, 636, 152, TEAL)
    s.box(642, 80, 248, 110, "ai")
    s.text(766, 114, "AI", 20, True, TEAL_TX)
    s.text(766, 150, "両方を読んで作業する", 18, maxw=240)
    save(s, "config-file")
    s = Svg(380, 380)
    card(s, 10, 10, 360, 100, "依頼（毎回書く）")
    s.text(190, 82, "ロック機能を追加して", 18)
    card(s, 10, 126, 360, 100, "AGENTS.md（一度だけ書く）")
    s.text(190, 198, "人が確認したテストは変更しない", 18, maxw=350)
    s.arrow(190, 230, 190, 270, TEAL)
    s.box(10, 274, 360, 90, "ai")
    s.text(190, 302, "AI", 20, True, TEAL_TX)
    s.text(190, 334, "両方を読んで作業する", 18)
    save(s, "config-file-narrow")


# 7.5 操作の制限
def limit():
    A = ("AGENTS.md に書く", "「変更履歴を削除しない」", False, "AI が守らないことがある")
    B = ("AI ツールの設定で禁止する", "変更履歴の削除：禁止", True, "AI は実行できない")

    def one(s, x, y, w, item):
        h, t, ok, r = item
        c = (TEAL, TEAL_BG, TEAL_TX) if ok else (RED, RED_BG, RED)
        card(s, x, y, w, 154, h, *c)
        s.text(x + w / 2, y + 76, t, 20, maxw=w - 10)
        rw = 32 + tw(r, 19, True)
        result(s, x + (w - rw) / 2, y + 122, ok, r, 19)
    s = Svg(900, 174)
    one(s, 10, 10, 420, A)
    one(s, 470, 10, 420, B)
    save(s, "limit")
    s = Svg(380, 344)
    one(s, 10, 10, 360, A)
    one(s, 10, 180, 360, B)
    save(s, "limit-narrow")


if __name__ == "__main__":
    for f in (steps, spec_clear, office_example, source, split_request, gate_flow, test_check, use_context, error_screen, config_file, limit):
        f()
    print("\n".join(WARN) or "はみ出しなし")
