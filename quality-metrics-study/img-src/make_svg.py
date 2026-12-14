# 図の SVG を書き出す。横長と、狭い画面用の -narrow を作る。
# 使い方：python3 make_svg.py（このフォルダに SVG を書き出す）
# PNG は render.js で書き出す：node render.js zone-grid.svg ../docs/img/zone-grid.png
from pathlib import Path

OUT = Path(__file__).resolve().parent

# 色（ほかの資料の図と同じ）
TEAL_BG, TEAL, TEAL_TX = "#e6f3f2", "#0b7a75", "#0b5f5b"   # AI
NAVY = "#14304d"                                            # 人、見出し
GRAY_BG, GRAY_LN, INK = "#f4f7fa", "#d5dde6", "#1c2733"     # 一般の箱
MUTED = "#4a5766"                                           # 補助の文字、線
AMBER_BG, AMBER = "#fdf6e3", "#b7791f"                      # 誤り、注意
RED_BG, RED = "#fbeaea", "#b83232"                          # 不合格、止める
LIGHT = "#a3b1bf"

FONT = "'Noto Sans JP', 'Yu Gothic', 'Meiryo', sans-serif"


class Svg:
    def __init__(self, w, h):
        self.w, self.h, self.items = w, h, []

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
        }[style]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, s, size=16, bold=False, color=INK, anchor="middle", lh=None, halo=None):
        # halo は文字の縁取りの色。線の上に文字を置くときに使う
        lines = s if isinstance(s, list) else [s]
        lh = lh or size * 1.35
        y0 = y - (len(lines) - 1) * lh / 2
        w = ' font-weight="700"' if bold else ""
        h = f' stroke="{halo}" stroke-width="6" stroke-linejoin="round" paint-order="stroke"' if halo else ""
        for i, line in enumerate(lines):
            self.add(f'<text x="{x}" y="{y0 + i * lh + size * 0.35:.1f}" text-anchor="{anchor}" font-size="{size}"{w} fill="{color}"{h}>{line}</text>')

    def label(self, x, y, w, h, s, style="gray", size=16, bold=True, color=None, sub=None, subsize=13, dash=False):
        # 箱と、中央の文字。sub は下の補足の行
        self.box(x, y, w, h, style, dash=dash)
        if color is None:
            color = {"ai": TEAL_TX, "human": "#ffffff", "amber": "#7a4d0f", "red": RED}.get(style, INK)
        if sub:
            lines = s if isinstance(s, list) else [s]
            subl = sub if isinstance(sub, list) else [sub]
            total = len(lines) * size * 1.3 + len(subl) * subsize * 1.35
            top = y + h / 2 - total / 2
            for i, line in enumerate(lines):
                self.text(x + w / 2, top + size * 0.65 + i * size * 1.3, line, size, bold, color)
            sc = "#dbe4ee" if style == "human" else MUTED
            base = top + len(lines) * size * 1.3
            for i, line in enumerate(subl):
                self.text(x + w / 2, base + subsize * 0.7 + i * subsize * 1.35, line, subsize, False, sc)
        else:
            self.text(x + w / 2, y + h / 2, s, size, bold, color)

    def arrow(self, x1, y1, x2, y2, color=TEAL, width=2.5, dash=False):
        m = {TEAL: "arrow", MUTED: "arrow-gray", NAVY: "arrow-navy", RED: "arrow-red"}[color]
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{d} marker-end="url(#{m})"/>')

    def path(self, d, color=MUTED, width=2.5, arrow=True, dash=False):
        m = {TEAL: "arrow", MUTED: "arrow-gray", NAVY: "arrow-navy", RED: "arrow-red"}[color]
        a = f' marker-end="url(#{m})"' if arrow else ""
        ds = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{ds}{a}/>')

    def line(self, x1, y1, x2, y2, color=LIGHT, width=1.5, dash=False):
        d = ' stroke-dasharray="6 4"' if dash else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{d}/>')

    def bar(self, x, y, w, h, color):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{color}"/>')

    def write(self, name):
        markers = "".join(
            f'<marker id="{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
            for i, c in [("arrow", TEAL), ("arrow-gray", MUTED), ("arrow-navy", NAVY), ("arrow-red", RED)])
        body = "\n  ".join(self.items)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}">\n'
               f'  <defs>{markers}</defs>\n  <rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n  {body}\n</svg>\n')
        (OUT / name).write_text(svg, encoding="utf-8")


def mini_grid(s, x, y, size=36, color=NAVY):
    # ゾーン分析を表す小さな 3×3 の格子
    c = size / 3
    s.add(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#ffffff" stroke="{color}" stroke-width="1.5"/>')
    s.add(f'<rect x="{x + c}" y="{y + c}" width="{c}" height="{c}" fill="{TEAL_BG}" stroke="none"/>')
    for i in (1, 2):
        s.line(x + c * i, y, x + c * i, y + size, color, 1, dash=True)
        s.line(x, y + c * i, x + size, y + c * i, color, 1, dash=True)


# ---------------------------------------------------------------- 1章
def metrics(narrow):
    rows = [("レビュー", [("レビュー密度", "レビュー工数 ÷ 規模"), ("レビュー指摘率", "指摘件数 ÷ 規模")]),
            ("試験", [("試験密度", "試験項目数 ÷ 規模"), ("試験誤り検出率", "検出した誤りの件数 ÷ 規模")])]
    styles = ["gray", "amber"]
    if not narrow:
        s = Svg(720, 300)
        s.text(330, 22, "投入した量", 16, True, MUTED)
        s.text(600, 22, "見つかった誤り", 16, True, MUTED)
        for r, (name, cells) in enumerate(rows):
            y = 44 + r * 100
            s.label(10, y, 120, 84, name, "human", 18)
            for c, (m, f) in enumerate(cells):
                s.label(150 + c * 290, y, 270, 84, m, styles[c], 18, sub=f, subsize=15)
        s.text(360, 268, "規模：コードの行数（KLOC）、設計書のページ数", 15, False, MUTED)
        s.write("metrics.svg")
    else:
        s = Svg(400, 520)
        y = 8
        for name, cells in rows:
            s.label(10, y, 380, 40, name, "human", 17)
            y += 52
            for c, (m, f) in enumerate(cells):
                s.label(10, y, 380, 76, m, styles[c], 17, sub=[("投入した量" if c == 0 else "見つかった誤り") + "：" + f], subsize=14)
                y += 88
            y += 6
        s.text(200, y + 14, ["規模：コードの行数（KLOC）、", "設計書のページ数"], 14, False, MUTED)
        s.write("metrics-narrow.svg")


def zone_grid(narrow):
    labels = [[["レビュー不足", "品質不良"], ["設計不良"], ["設計不良"]],
              [["レビュー不足"], ["品質は良好"], ["進め方・体制", "を点検"]],
              [["レビュー不足"], ["進め方・体制・", "漏れを点検"], ["レビュー効率", "が悪い"]]]
    if not narrow:
        cw, ch, gx, gy, fs = 170, 78, 150, 40, 15
        s = Svg(720, 360)
    else:
        cw, ch, gx, gy, fs = 104, 74, 74, 40, 13
        s = Svg(400, 354)
    fills = {"ai": TEAL_BG, "amber": AMBER_BG, "plain": "#ffffff"}
    cells = []
    for r in range(3):
        for c in range(3):
            x, y = gx + c * cw, gy + r * ch
            center = r == 1 and c == 1
            st = "ai" if center else ("amber" if (r, c) in [(0, 0), (0, 1), (0, 2)] else "plain")
            s.add(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{fills[st]}" stroke="{GRAY_LN}" stroke-width="1"/>')
            cells.append((x, y, center, fills[st], labels[r][c]))
    gw, gh = cw * 3, ch * 3
    s.add(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="none" stroke="{NAVY}" stroke-width="2"/>')
    for i in (1, 2):
        s.line(gx + cw * i, gy, gx + cw * i, gy + gh, NAVY, 1.5, dash=True)
        s.line(gx, gy + ch * i, gx + gw, gy + ch * i, NAVY, 1.5, dash=True)
    # 原点を通る斜めの線。傾きは、レビュー指摘率 ÷ レビュー密度 ＝ 指摘件数 ÷ レビュー工数
    s.line(gx, gy + gh, gx + gw, gy, NAVY, 2.5)
    s.text(gx + gw, gy - 16, "傾き：指摘件数 ÷ レビュー工数", 15 if not narrow else 13, True, NAVY, "end")
    for x, y, center, fill, lab in cells:
        s.text(x + cw / 2, y + ch / 2, lab, fs, center, TEAL_TX if center else INK, halo=fill)
    # 軸
    s.text(gx - 8, gy + gh + 14, "0", 13, False, MUTED, "end")
    s.text(gx + cw, gy + gh + 18, "下限", 13, False, MUTED)
    s.text(gx + cw * 2, gy + gh + 18, "上限", 13, False, MUTED)
    s.text(gx + gw / 2, gy + gh + 48, "レビュー密度 →", 16 if not narrow else 15, True, NAVY)
    s.text(gx - 8, gy + ch * 2, "下限", 13, False, MUTED, "end")
    s.text(gx - 8, gy + ch, "上限", 13, False, MUTED, "end")
    ax = 40 if not narrow else 22
    s.add(f'<text x="{ax}" y="{gy + gh / 2}" text-anchor="middle" font-size="{16 if not narrow else 15}" font-weight="700" fill="{NAVY}" transform="rotate(-90 {ax} {gy + gh / 2})">レビュー指摘率 →</text>')
    s.write("zone-grid-narrow.svg" if narrow else "zone-grid.svg")


def phase_gate(narrow):
    phases = [("設計", ["レビュー密度 ×", "レビュー指摘率"]), ("実装", ["レビュー密度 ×", "レビュー指摘率"]), ("試験", ["試験密度 ×", "試験誤り検出率"])]
    if not narrow:
        s = Svg(720, 180)
        x = 10
        for i, (p, m) in enumerate(phases):
            s.label(x, 24, 100, 56, p, "gray", 18)
            gx = x + 100 + 46          # 格子の中心
            s.arrow(x + 102, 52, gx - 22, 52, MUTED, 2)
            mini_grid(s, gx - 18, 34, 36)
            s.text(gx, 102, "移行判定", 15, True, NAVY)
            s.text(gx, 140, m, 13, False, MUTED)
            s.arrow(gx + 20, 52, gx + 44, 52, MUTED, 2)
            x = gx + 46
        s.label(x, 24, 710 - x, 56, "出荷", "human", 17)
        s.write("phase-gate.svg")
    else:
        s = Svg(400, 470)
        y = 8
        for i, (p, m) in enumerate(phases):
            s.label(10, y, 160, 52, p, "gray", 18)
            s.arrow(90, y + 54, 90, y + 84, MUTED, 2)
            mini_grid(s, 72, y + 90, 36)
            s.text(130, y + 100, "移行判定", 15, True, NAVY, "start")
            s.text(130, y + 120, m[0] + m[1], 12, False, MUTED, "start")
            s.arrow(90, y + 128, 90, y + 150, MUTED, 2)
            y += 154
        s.label(10, y, 160, 46, "出荷", "human", 17)
        s.h = y + 54
        s.write("phase-gate-narrow.svg")


# ---------------------------------------------------------------- 2章
def ai_driven(narrow):
    tasks = ["作成", "レビュー", "試験", "承認"]
    rows = [("これまで", ["人", "人", "人", "人"]), ("AI 駆動開発", ["AI エージェント", "AI エージェント", "AI エージェント", "人"])]
    if not narrow:
        s = Svg(720, 190)
        for c, t in enumerate(tasks):
            s.text(210 + c * 140, 20, t, 16, True, MUTED)
        for r, (name, who) in enumerate(rows):
            y = 40 + r * 74
            s.text(130, y + 30, name, 17, True, NAVY, "end")
            for c, w in enumerate(who):
                s.label(146 + c * 140, y, 128, 60, w, "human" if w == "人" else "ai", 16)
        s.write("ai-driven.svg")
    else:
        s = Svg(400, 330)
        for c, (name, _) in enumerate(rows):
            s.text(180 + c * 112 + 50, 18, name, 15, True, NAVY)
        for r, t in enumerate(tasks):
            y = 36 + r * 72
            s.text(110, y + 30, t, 16, True, MUTED, "end")
            for c, (_, who) in enumerate(rows):
                w = who[r]
                s.label(124 + c * 136, y, 124, 60, ["AI", "エージェント"] if w != "人" else w, "human" if w == "人" else "ai", 15)
        s.write("ai-driven-narrow.svg")


# ---------------------------------------------------------------- 3章
def premises(narrow):
    cols = [("指摘件数", ["人のレビュー", "AI のレビュー"]), ("規模", ["人が作成したコード", "AI が作成したコード"]), ("基準値", ["人の開発の実績", "まだ実績がない"])]
    if not narrow:
        s = Svg(720, 250)
        xs, ws = [200, 400, 620], [140, 170, 160]
        for i, (t, _) in enumerate(cols):
            s.label(xs[i] - ws[i] / 2, 14, ws[i], 46, t, "white", 17)
        s.text(292, 37, "÷", 24, True, NAVY)
        s.text(512, 37, "比べる", 14, True, NAVY)
        for r, (name, st) in enumerate([("これまで", "human"), ("AI 駆動開発", "ai")]):
            y = 92 + r * 76
            s.text(118, y + 29, name, 15, True, NAVY if r == 0 else TEAL_TX, "end")
            for i, (t, vals) in enumerate(cols):
                style = "red" if (r == 1 and i == 2) else st
                s.label(xs[i] - ws[i] / 2, y, ws[i], 58, vals[r], style, 15)
        s.write("premises.svg")
    else:
        s = Svg(400, 470)
        s.text(200, 18, "指摘件数 ÷ 規模 を、基準値と比べる", 15, True, NAVY)
        s.text(103, 52, "これまで", 13, True, NAVY)
        s.text(297, 52, "AI 駆動開発", 13, True, TEAL_TX)
        y = 68
        for i, (t, vals) in enumerate(cols):
            s.label(10, y, 380, 36, t, "white", 16)
            s.label(10, y + 44, 186, 66, vals[0], "human", 14)
            s.label(204, y + 44, 186, 66, vals[1], "red" if i == 2 else "ai", 14)
            y += 130
        s.h = y
        s.write("premises-narrow.svg")


def density_example(narrow):
    if not narrow:
        s = Svg(720, 230)
        unit = 0.17  # 1 行あたりの幅
        rows = [("人が作成", 1000, "ai", "10 件 ÷ 1 KLOC ＝ 10 件/KLOC", "範囲内"), ("AI が作成", 2000, "ai", "10 件 ÷ 2 KLOC ＝ 5 件/KLOC", "下限を下回る")]
        s.text(16, 20, "同じ機能、同じ指摘 10 件の例", 15, True, MUTED, "start")
        for r, (name, loc, st, f, verdict) in enumerate(rows):
            y = 44 + r * 86
            s.text(110, y + 22, name, 16, True, NAVY, "end")
            s.box(124, y, loc * unit, 44, "human" if r == 0 else "ai", rx=4)
            s.text(124 + loc * unit / 2, y + 22, f"{loc:,} 行", 15, True, "#ffffff" if r == 0 else TEAL_TX)
            s.text(124, y + 64, f, 14, False, INK, "start")
            vx = 124 + 2000 * unit + 20
            s.label(vx, y + 2, 712 - vx, 40, verdict, "plain" if r == 0 else "amber", 15)
        s.text(360, 218, "レビュー指摘率の下限を 8 件/KLOC としたとき", 13, False, MUTED)
        s.write("density-example.svg")
    else:
        s = Svg(400, 330)
        unit = 0.17
        s.text(10, 16, "同じ機能、同じ指摘 10 件の例", 14, True, MUTED, "start")
        rows = [("人が作成", 1000, "10 件 ÷ 1 KLOC ＝ 10 件/KLOC", "範囲内"), ("AI が作成", 2000, "10 件 ÷ 2 KLOC ＝ 5 件/KLOC", "下限を下回る")]
        y = 36
        for r, (name, loc, f, verdict) in enumerate(rows):
            s.text(10, y + 10, name, 15, True, NAVY, "start")
            s.box(10, y + 24, loc * unit, 40, "human" if r == 0 else "ai", rx=4)
            s.text(10 + loc * unit / 2, y + 44, f"{loc:,} 行", 14, True, "#ffffff" if r == 0 else TEAL_TX)
            s.text(10, y + 82, f, 13, False, INK, "start")
            s.label(260, y + 66, 130, 32, verdict, "plain" if r == 0 else "amber", 13)
            y += 128
        s.text(200, y + 4, "レビュー指摘率の下限を 8 件/KLOC としたとき", 12, False, MUTED)
        s.write("density-example-narrow.svg")


def review_findings(narrow):
    bars = [("導入前", 16, LIGHT), ("導入後", 54, TEAL)]
    if not narrow:
        s = Svg(720, 170)
        s.text(360, 18, "実質的な指摘が付いたプルリクエストの割合（AI のレビューの導入前後）", 15, True, NAVY)
        for i, (name, v, col) in enumerate(bars):
            y = 44 + i * 58
            s.text(150, y + 20, name, 16, True, INK, "end")
            s.bar(164, y, 460, 40, GRAY_BG)
            s.bar(164, y, 460 * v / 100, 40, col)
            s.text(164 + 460 * v / 100 + 8, y + 20, f"{v}%", 18, True, TEAL_TX if i == 1 else MUTED, "start")
        s.write("review-findings.svg")
    else:
        s = Svg(400, 190)
        s.text(200, 16, "実質的な指摘が付いた", 14, True, NAVY)
        s.text(200, 36, "プルリクエストの割合", 14, True, NAVY)
        for i, (name, v, col) in enumerate(bars):
            y = 60 + i * 58
            s.text(76, y + 20, name, 14, True, INK, "end")
            s.bar(86, y, 250, 40, GRAY_BG)
            s.bar(86, y, 250 * v / 100, 40, col)
            s.text(86 + 250 * v / 100 + 6, y + 20, f"{v}%", 16, True, TEAL_TX if i == 1 else MUTED, "start")
        s.write("review-findings-narrow.svg")


def review_bottleneck(narrow):
    if not narrow:
        s = Svg(720, 200)
        s.label(10, 50, 150, 80, "AI エージェント", "ai", 17)
        s.arrow(166, 90, 210, 90, TEAL)
        for i in range(12):
            cx, cy = 222 + (i % 6) * 54, 44 + (i // 6) * 54
            s.box(cx, cy, 44, 44, "outline", rx=6)
            s.text(cx + 22, cy + 22, "変更", 11, False, MUTED)
        s.text(380, 176, "レビューを待つ変更", 15, True, MUTED)
        s.arrow(552, 90, 596, 90, MUTED)
        s.label(604, 50, 106, 80, ["人の", "レビュー"], "human", 17)
        s.write("review-bottleneck.svg")
    else:
        s = Svg(400, 400)
        s.label(110, 8, 180, 60, "AI エージェント", "ai", 17)
        s.arrow(200, 72, 200, 100, TEAL)
        for i in range(12):
            cx, cy = 62 + (i % 6) * 48, 110 + (i // 6) * 50
            s.box(cx, cy, 40, 40, "outline", rx=6)
            s.text(cx + 20, cy + 20, "変更", 10, False, MUTED)
        s.text(200, 228, "レビューを待つ変更", 15, True, MUTED)
        s.arrow(200, 244, 200, 290, MUTED)
        s.label(130, 298, 140, 80, ["人の", "レビュー"], "human", 17)
        s.write("review-bottleneck-narrow.svg")


# ---------------------------------------------------------------- 4章 AUMOVIO
def metric_form(narrow):
    rows = [("ゾーン分析", "レビュー指摘率", "指摘件数", "規模", "human"),
            ("AUMOVIO", "関数あたりの規則違反数", "規則違反数", "関数の数", "ai")]
    if not narrow:
        s = Svg(720, 220)
        s.text(410, 20, "見つかった件数", 15, True, MUTED)
        s.text(620, 20, "規模", 15, True, MUTED)
        for r, (who, metric, num, den, st) in enumerate(rows):
            y = 42 + r * 88
            s.label(10, y, 280, 70, metric, st, 17, sub=who, subsize=14)
            s.text(307, y + 35, "＝", 22, True, NAVY)
            s.label(326, y + 6, 168, 58, num, "amber", 16)
            s.text(515, y + 35, "÷", 22, True, NAVY)
            s.label(536, y + 6, 168, 58, den, "gray", 16)
        s.write("metric-form.svg")
    else:
        s = Svg(400, 340)
        y = 8
        for who, metric, num, den, st in rows:
            s.label(10, y, 380, 64, metric, st, 16, sub=who, subsize=13)
            s.text(24, y + 106, "＝", 20, True, NAVY)
            s.label(46, y + 78, 150, 56, num, "amber", 15, sub="見つかった件数", subsize=12)
            s.text(210, y + 106, "÷", 20, True, NAVY)
            s.label(226, y + 78, 164, 56, den, "gray", 15, sub=None if den == "規模" else "規模", subsize=12)
            y += 166
        s.write("metric-form-narrow.svg")


def violations(narrow):
    lo, hi, human, top = 1.22, 1.80, 2.45, 3.0
    if not narrow:
        s = Svg(720, 170)
        s.text(360, 18, "関数あたりの規則違反数（C、コーディング規則）", 15, True, NAVY)
        x0, w = 214, 420
        y = 44
        s.text(200, y + 20, "AI が生成したコード", 15, True, INK, "end")
        s.bar(x0, y, w, 40, GRAY_BG)
        s.bar(x0, y, w * hi / top, 40, "#9fd0cc")
        s.bar(x0, y, w * lo / top, 40, TEAL)
        s.text(x0 + w * hi / top + 8, y + 20, "1.22〜1.80", 17, True, TEAL_TX, "start")
        y = 104
        s.text(200, y + 20, "人が書いた量産コード", 15, True, INK, "end")
        s.bar(x0, y, w, 40, GRAY_BG)
        s.bar(x0, y, w * human / top, 40, LIGHT)
        s.text(x0 + w * human / top + 8, y + 20, "2.45", 17, True, MUTED, "start")
        s.write("violations.svg")
    else:
        s = Svg(400, 210)
        s.text(200, 16, "関数あたりの規則違反数", 14, True, NAVY)
        s.text(200, 36, "（C、コーディング規則）", 13, False, NAVY)
        x0, w = 10, 290
        y = 56
        s.text(10, y + 8, "AI が生成したコード", 13, True, INK, "start")
        s.bar(x0, y + 20, w, 36, GRAY_BG)
        s.bar(x0, y + 20, w * hi / top, 36, "#9fd0cc")
        s.bar(x0, y + 20, w * lo / top, 36, TEAL)
        s.text(x0 + w * hi / top + 6, y + 38, "1.22〜1.80", 15, True, TEAL_TX, "start")
        y = 132
        s.text(10, y + 8, "人が書いた量産コード", 13, True, INK, "start")
        s.bar(x0, y + 20, w, 36, GRAY_BG)
        s.bar(x0, y + 20, w * human / top, 36, LIGHT)
        s.text(x0 + w * human / top + 6, y + 38, "2.45", 15, True, MUTED, "start")
        s.write("violations-narrow.svg")


def violation_count(narrow):
    rows = [("人が書いたコード", ["NULL でないことを呼び出し元で", "保証し、関数の中では確認しない"], "違反と数える", "human", "amber"),
            ("AI が生成したコード", ["関数ごとに", "NULL かどうかを確認する"], "違反と数えない", "ai", "plain")]
    if not narrow:
        s = Svg(720, 230)
        s.text(360, 20, "コードの書き方", 15, True, MUTED)
        s.text(618, 20, "検査の結果", 15, True, MUTED)
        for r, (who, how, res, st, rst) in enumerate(rows):
            y = 42 + r * 94
            s.label(10, y, 170, 76, who.replace("コード", "") if False else who, st, 15)
            s.label(196, y, 328, 76, how, "gray", 15, bold=False)
            s.arrow(528, y + 38, 546, y + 38, MUTED, 2)
            s.label(552, y, 158, 76, res, rst, 16)
        s.write("violation-count.svg")
    else:
        s = Svg(400, 400)
        y = 8
        for who, how, res, st, rst in rows:
            s.label(10, y, 380, 44, who, st, 16)
            s.label(10, y + 52, 380, 68, how, "gray", 14, bold=False)
            s.arrow(200, y + 124, 200, y + 140, MUTED, 2)
            s.label(90, y + 144, 220, 40, "検査：" + res, rst, 15)
            y += 200
        s.write("violation-count-narrow.svg")


# ---------------------------------------------------------------- 5章 Microsoft
def revert(narrow):
    steps = [("変更を作成", "ai"), ("レビュー", "gray"), ("マージ", "gray"), ("問題が見つかる", "amber"), ("取り消し", "red")]
    if not narrow:
        s = Svg(720, 190)
        w, gap = 124, 22
        for i, (t, st) in enumerate(steps):
            x = 10 + i * (w + gap)
            s.label(x, 16, w, 58, t, st, 15)
            if i < 4:
                s.arrow(x + w + 2, 45, x + w + gap - 3, 45, MUTED, 2)
        s.label(110, 112, 190, 56, "取り消しの割合", "white", 16)
        s.text(318, 140, "＝", 22, True, NAVY)
        s.label(338, 112, 170, 56, ["取り消した", "変更の件数"], "red", 14)
        s.text(526, 140, "÷", 22, True, NAVY)
        s.label(546, 112, 164, 56, ["マージした", "変更の件数"], "gray", 14)
        s.write("revert.svg")
    else:
        s = Svg(400, 500)
        y = 8
        for i, (t, st) in enumerate(steps):
            s.label(90, y, 220, 46, t, st, 15)
            if i < 4:
                s.arrow(200, y + 48, 200, y + 66, MUTED, 2)
            y += 70
        y += 6
        s.label(10, y, 380, 44, "取り消しの割合", "white", 16)
        s.text(24, y + 86, "＝", 20, True, NAVY)
        s.label(46, y + 56, 150, 60, ["取り消した", "変更の件数"], "red", 14)
        s.text(210, y + 86, "÷", 20, True, NAVY)
        s.label(226, y + 56, 164, 60, ["マージした", "変更の件数"], "gray", 14)
        s.h = y + 126
        s.write("revert-narrow.svg")


def revert_rate(narrow):
    bars = [("AI エージェントが作成した変更", ["AI エージェントが", "作成した変更"], 0.6, "535件のうち3件", TEAL),
            ("それ以外の変更", ["それ以外の変更"], 0.8, "4,251件のうち33件", LIGHT)]
    if not narrow:
        s = Svg(720, 170)
        s.text(360, 18, "マージした変更のうち、取り消した変更の割合", 15, True, NAVY)
        for i, (name, _, v, n, col) in enumerate(bars):
            y = 44 + i * 60
            s.text(250, y + 20, name, 15, True, INK, "end")
            s.bar(264, y, 240, 40, GRAY_BG)
            s.bar(264, y, 240 * v / 1.0, 40, col)
            s.text(264 + 240 * v + 10, y + 20, f"{v}%", 18, True, TEAL_TX if i == 0 else MUTED, "start")
            s.text(710, y + 20, n, 13, False, MUTED, "end")
        s.write("revert-rate.svg")
    else:
        s = Svg(400, 220)
        s.text(200, 16, "マージした変更のうち、", 14, True, NAVY)
        s.text(200, 36, "取り消した変更の割合", 14, True, NAVY)
        for i, (name, _, v, n, col) in enumerate(bars):
            y = 58 + i * 80
            s.text(10, y + 8, name, 13, True, INK, "start")
            s.text(390, y + 8, n, 12, False, MUTED, "end")
            s.bar(10, y + 22, 300, 36, GRAY_BG)
            s.bar(10, y + 22, 300 * v / 1.0, 36, col)
            s.text(10 + 300 * v + 8, y + 40, f"{v}%", 15, True, TEAL_TX if i == 0 else MUTED, "start")
        s.write("revert-rate-narrow.svg")


# ---------------------------------------------------------------- 6章 Anthropic
def revert_trend(narrow):
    bars = [("2026年6月", 4.9, LIGHT, MUTED), ("2026年10月", 1.6, TEAL, TEAL_TX)]
    if not narrow:
        s = Svg(720, 200)
        s.text(360, 18, "マージした変更 1,000件あたりの取り消しの件数", 15, True, NAVY)
        for i, (name, v, col, tc) in enumerate(bars):
            y = 44 + i * 58
            s.text(150, y + 20, name, 15, True, INK, "end")
            s.bar(164, y, 440, 40, GRAY_BG)
            s.bar(164, y, 440 * v / 6, 40, col)
            s.text(164 + 440 * v / 6 + 8, y + 20, f"{v}件", 18, True, tc, "start")
        s.text(360, 180, "この間に、マージした変更の件数は 7倍超に増えた", 14, True, NAVY)
        s.write("revert-trend.svg")
    else:
        s = Svg(400, 250)
        s.text(200, 16, "マージした変更 1,000件あたりの", 14, True, NAVY)
        s.text(200, 36, "取り消しの件数", 14, True, NAVY)
        for i, (name, v, col, tc) in enumerate(bars):
            y = 58 + i * 74
            s.text(10, y + 8, name, 13, True, INK, "start")
            s.bar(10, y + 20, 300, 36, GRAY_BG)
            s.bar(10, y + 20, 300 * v / 6, 36, col)
            s.text(10 + 300 * v / 6 + 6, y + 38, f"{v}件", 15, True, tc, "start")
        s.text(200, 214, "この間に、マージした変更の件数は", 13, True, NAVY)
        s.text(200, 234, "7倍超に増えた", 13, True, NAVY)
        s.write("revert-trend-narrow.svg")


def outcome_loop(narrow):
    steps = [(["マージした後の", "結果を測る"], "障害、不具合、取り消し", "amber"),
             (["基準値と", "比べる"], "毎日", "white"),
             (["原因を", "調べる"], "基準値から外れたとき", "gray"),
             (["変更の承認の", "方法を見直す"], None, "ai")]
    if not narrow:
        s = Svg(720, 220)
        w, gap = 156, 24
        for i, (t, sub, st) in enumerate(steps):
            x = 12 + i * (w + gap)
            s.label(x, 20, w, 70, t, st, 15)
            if sub:
                s.text(x + w / 2, 108, sub, 13, False, MUTED)
            if i < 3:
                s.arrow(x + w + 2, 55, x + w + gap - 3, 55, MUTED, 2)
        s.path(f"M{12 + 3 * (w + gap) + w / 2} 94 V170 H{12 + w / 2} V128", NAVY, 2.5)
        s.text(360, 196, "次の変更に反映する", 14, True, NAVY)
        s.write("outcome-loop.svg")
    else:
        s = Svg(400, 440)
        y = 8
        for i, (t, sub, st) in enumerate(steps):
            s.label(60, y, 240, 70, "".join(t), st, 15, sub=sub, subsize=12)
            if i < 3:
                s.arrow(180, y + 72, 180, y + 96, MUTED, 2)
            y += 100
        s.path("M300 343 H350 V43 H306", NAVY, 2.5)
        s.add(f'<text x="372" y="193" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}" transform="rotate(90 372 193)">次の変更に反映する</text>')
        s.h = 392
        s.write("outcome-loop-narrow.svg")


# ---------------------------------------------------------------- 7章 セゾンテクノロジー
def saison_actor(narrow):
    steps = [("開発・QA", "正しく動くか、意図どおりか", "gray"), ("製品検査", "初見でわかるか、用語がそろっているか", "white"), ("社内実利用", "実際の使われ方", "gray")]
    if not narrow:
        s = Svg(720, 190)
        for i, (n, sub, st) in enumerate(steps):
            x = 10 + i * 226
            s.label(x, 20, 196, 70, n, st, 17)
            s.text(x + 98, 112, sub if len(sub) < 14 else [sub.split("、")[0] + "、", sub.split("、")[1]], 13, False, MUTED)
            if i < 2:
                s.arrow(x + 198, 55, x + 224, 55, MUTED, 2)
        s.text(10 + 226 + 98, 166, "開発部門から独立して出荷の可否を判定", 13, True, NAVY)
        s.write("saison-actor.svg")
    else:
        s = Svg(400, 400)
        y = 8
        for i, (n, sub, st) in enumerate(steps):
            extra = "開発部門から独立して出荷の可否を判定" if i == 1 else None
            subl = [sub] if len(sub) < 18 else [sub.split("、")[0] + "、", sub.split("、")[1]]
            h = 84 if extra else 70
            s.label(10, y, 380, h + (16 if len(subl) > 1 else 0), n, st, 17, sub=subl + ([extra] if extra else []), subsize=12)
            y += h + (16 if len(subl) > 1 else 0)
            if i < 2:
                s.arrow(200, y + 2, 200, y + 26, MUTED, 2)
                y += 30
        s.h = y + 8
        s.write("saison-actor-narrow.svg")


# ---------------------------------------------------------------- 8章 NTT データ
def three_layer(narrow):
    layers = [("入力品質", "要件、ガイドライン", ["曖昧語出現率", "矛盾率"], "human"),
              ("AI プロセス品質", "AI の要件理解、推論", ["要件理解正確度", "推論正確性"], "ai"),
              ("成果物品質", "設計書、コード、試験結果", ["要件適合率", "脆弱性検出率"], "gray")]
    if not narrow:
        s = Svg(720, 300)
        w, gap = 216, 26
        for i, (name, target, ms, st) in enumerate(layers):
            x = 10 + i * (w + gap)
            s.label(x, 10, w, 66, name, st, 17, sub=target, subsize=13)
            if i < 2:
                s.arrow(x + w + 2, 43, x + w + gap - 3, 43, MUTED, 2)
            s.box(x, 86, w, 84, "plain")
            s.text(x + w / 2, 104, "メトリクスの例", 12, False, MUTED)
            for j, m in enumerate(ms):
                s.text(x + w / 2, 128 + j * 24, m, 15, True, INK)
            s.arrow(x + w / 2, 174, x + w / 2, 206, NAVY, 2)
        s.label(10, 212, 700, 74, "総合品質 ＝ 成果物品質 × √（入力品質 × AI プロセス品質）", "white", 17,
                sub="どのスコアも 0〜1。1 に近いほど品質が高い", subsize=13)
        s.write("three-layer.svg")
    else:
        s = Svg(400, 640)
        y = 8
        for i, (name, target, ms, st) in enumerate(layers):
            s.label(10, y, 380, 60, name, st, 16, sub=target, subsize=13)
            s.box(10, y + 66, 380, 70, "plain")
            s.text(200, y + 84, "メトリクスの例", 12, False, MUTED)
            s.text(200, y + 110, "、".join(ms), 14, True, INK)
            s.arrow(200, y + 140, 200, y + 164, MUTED if i < 2 else NAVY, 2)
            y += 170
        s.label(10, y, 380, 96, ["総合品質 ＝ 成果物品質 ×", "√（入力品質 × AI プロセス品質）"], "white", 15,
                sub=["どのスコアも 0〜1。", "1 に近いほど品質が高い"], subsize=12)
        s.h = y + 104
        s.write("three-layer-narrow.svg")


def q1_baseline(narrow):
    rows = [("正常なケース", 25, "25% 未満", "75% 以上"), ("品質を下げたケース", 86, "86% 以上", "14% 未満")]
    if not narrow:
        s = Svg(720, 200)
        x0, w = 200, 500
        s.bar(x0, 12, 16, 16, AMBER_BG)
        s.add(f'<rect x="{x0}" y="12" width="16" height="16" rx="3" fill="none" stroke="{AMBER}" stroke-width="1.5"/>')
        s.text(x0 + 24, 20, "基準値未満", 14, True, "#7a4d0f", "start")
        s.bar(x0 + 130, 12, 16, 16, TEAL)
        s.text(x0 + 154, 20, "基準値以上", 14, True, TEAL_TX, "start")
        for i, (name, below, lb, la) in enumerate(rows):
            y = 46 + i * 66
            s.text(x0 - 14, y + 24, name, 15, True, INK, "end")
            bw = w * below / 100
            s.add(f'<rect x="{x0}" y="{y}" width="{bw}" height="48" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>')
            s.add(f'<rect x="{x0 + bw}" y="{y}" width="{w - bw}" height="48" fill="{TEAL}" stroke="{TEAL}" stroke-width="1.5"/>')
            s.text(x0 + bw / 2, y + 24, lb, 15, True, "#7a4d0f")
            s.text(x0 + bw + (w - bw) / 2, y + 24, la, 15 if w - bw > 90 else 12, True, "#ffffff")
        s.text(x0 + w / 2, 184, "基準値：正常なケースのスコアの下側 25% 点", 13, False, MUTED)
        s.write("q1-baseline.svg")
    else:
        s = Svg(400, 250)
        x0, w = 10, 380
        s.bar(x0, 8, 14, 14, AMBER_BG)
        s.add(f'<rect x="{x0}" y="8" width="14" height="14" rx="3" fill="none" stroke="{AMBER}" stroke-width="1.5"/>')
        s.text(x0 + 20, 15, "基準値未満", 13, True, "#7a4d0f", "start")
        s.bar(x0 + 110, 8, 14, 14, TEAL)
        s.text(x0 + 130, 15, "基準値以上", 13, True, TEAL_TX, "start")
        for i, (name, below, lb, la) in enumerate(rows):
            y = 38 + i * 88
            s.text(x0, y + 8, name, 14, True, INK, "start")
            bw = w * below / 100
            s.add(f'<rect x="{x0}" y="{y + 20}" width="{bw}" height="42" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>')
            s.add(f'<rect x="{x0 + bw}" y="{y + 20}" width="{w - bw}" height="42" fill="{TEAL}" stroke="{TEAL}" stroke-width="1.5"/>')
            s.text(x0 + bw / 2, y + 41, lb, 14, True, "#7a4d0f")
            if w - bw > 90:
                s.text(x0 + bw + (w - bw) / 2, y + 41, la, 14, True, "#ffffff")
            else:
                s.text(x0 + w, y + 74, "基準値以上は " + la, 12, True, TEAL_TX, "end")
        s.text(200, 222, "基準値：正常なケースのスコアの", 12, False, MUTED)
        s.text(200, 240, "下側 25% 点", 12, False, MUTED)
        s.write("q1-baseline-narrow.svg")


def release_judge(narrow):
    rows = [(["いずれかのスコアが基準値未満、", "または個別条件が未達"], ["要是正", "（リリース不可候補）"], ["是正して、", "同じ観点で再評価"], "red"),
            (["すべてのスコアが基準値以上、", "かつ個別条件を達成"], ["通常確認", "（リリース可候補）"], ["通常の確認の後、", "リリース可"], "ai")]
    if not narrow:
        s = Svg(720, 220)
        s.text(138, 20, "条件", 15, True, MUTED)
        s.text(398, 20, "判定", 15, True, MUTED)
        s.text(618, 20, "扱い", 15, True, MUTED)
        for r, (cond, verdict, act, st) in enumerate(rows):
            y = 40 + r * 90
            s.label(10, y, 256, 72, cond, "gray", 14, bold=False)
            s.arrow(270, y + 36, 292, y + 36, MUTED, 2)
            s.label(298, y, 200, 72, verdict, st, 16)
            s.arrow(502, y + 36, 524, y + 36, MUTED, 2)
            s.label(530, y, 180, 72, act, "plain", 14, bold=False)
        s.write("release-judge.svg")
    else:
        s = Svg(400, 520)
        y = 8
        for cond, verdict, act, st in rows:
            s.label(10, y, 380, 64, cond, "gray", 14, bold=False)
            s.arrow(200, y + 66, 200, y + 82, MUTED, 2)
            s.label(60, y + 86, 280, 64, verdict, st, 16)
            s.arrow(200, y + 152, 200, y + 168, MUTED, 2)
            s.label(60, y + 172, 280, 60, act, "plain", 14, bold=False)
            y += 256
        s.h = y - 12
        s.write("release-judge-narrow.svg")


# ---------------------------------------------------------------- 9章
def measure_point(narrow):
    stages = [("入力", "要件、ガイドライン", ["NTT データ"]),
              ("AI の処理", "要件理解、推論", ["NTT データ"]),
              ("成果物の検査", "レビュー、試験、静的解析", ["ゾーン分析", "AUMOVIO", "セゾンテクノロジー", "NTT データ"]),
              ("取り込んだ後", "取り消し、障害", ["Microsoft", "Anthropic"])]
    if not narrow:
        s = Svg(720, 300)
        w, gap = 160, 20
        for i, (name, sub, who) in enumerate(stages):
            x = 10 + i * (w + gap)
            s.label(x, 10, w, 66, name, "white" if i == 2 else "gray", 15, sub=sub, subsize=12)
            if i < 3:
                s.arrow(x + w + 2, 43, x + w + gap - 3, 43, MUTED, 2)
            for j, n in enumerate(who):
                s.label(x, 92 + j * 50, w, 40, n, "human" if n == "ゾーン分析" else "ai", 14)
        s.write("measure-point.svg")
    else:
        s = Svg(400, 500)
        y = 8
        for i, (name, sub, who) in enumerate(stages):
            n = len(who)
            h = max(70, n * 34 + (n - 1) * 6)
            s.label(10, y, 180, h, name, "white" if i == 2 else "gray", 14, sub=sub, subsize=11)
            for j, nm in enumerate(who):
                yy = y + (h - n * 34 - (n - 1) * 6) / 2 + j * 40
                s.label(204, yy, 186, 34, nm, "human" if nm == "ゾーン分析" else "ai", 13)
            if i < 3:
                s.arrow(100, y + h + 2, 100, y + h + 18, MUTED, 2)
            y += h + 22
        s.h = y - 14
        s.write("measure-point-narrow.svg")


def baseline_source(narrow):
    left = ("ゾーン分析", "過去のプロジェクトの実績")
    right = [("AUMOVIO", "人が書いた量産コード"), ("Microsoft", "同じ期間のそれ以外の変更"),
             ("Anthropic", "自社の以前の値"), ("NTT データ", "正常なケースの分布")]
    if not narrow:
        s = Svg(720, 250)
        s.text(140, 20, "これまで", 15, True, NAVY)
        s.text(505, 20, "AI の成果物と同じ指標で測った値", 15, True, TEAL_TX)
        s.label(10, 92, 260, 76, left[1], "human", 16, sub=left[0], subsize=13)
        for i, (who, src) in enumerate(right):
            y = 36 + i * 52
            s.label(300, y, 130, 42, who, "ai", 14)
            s.label(440, y, 270, 42, src, "gray", 14, bold=False)
        s.write("baseline-source.svg")
    else:
        s = Svg(400, 400)
        s.text(200, 16, "これまで", 14, True, NAVY)
        s.label(10, 30, 380, 66, left[1], "human", 16, sub=left[0], subsize=13)
        s.text(200, 124, "AI の成果物と同じ指標で測った値", 14, True, TEAL_TX)
        for i, (who, src) in enumerate(right):
            y = 140 + i * 64
            s.label(10, y, 380, 54, src, "gray", 14, sub=who, subsize=12)
        s.h = 140 + 4 * 64
        s.write("baseline-source-narrow.svg")


FIGS = [metrics, zone_grid, phase_gate, ai_driven, premises, density_example, review_findings, review_bottleneck,
        metric_form, violations, violation_count, revert, revert_rate, revert_trend, outcome_loop, saison_actor,
        three_layer, q1_baseline, release_judge, measure_point, baseline_source]

if __name__ == "__main__":
    for f in FIGS:
        f(False)
        f(True)
    print(len(FIGS), "figures")
