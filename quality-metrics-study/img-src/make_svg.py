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


# ---------------------------------------------------------------- 4章 Meta
def drs_freeze(narrow):
    if not narrow:
        s = Svg(720, 230)
        s.text(130, 52, "これまで", 16, True, NAVY, "end")
        s.label(146, 22, 120, 60, "変更", "gray", 16)
        s.arrow(268, 52, 330, 52, MUTED)
        s.label(338, 22, 372, 60, "コードフリーズ中は、すべて止める", "red", 16)
        s.text(130, 160, "Diff Risk Score", 16, True, NAVY, "end")
        s.label(146, 130, 120, 60, "変更", "gray", 16)
        s.arrow(268, 160, 330, 160, MUTED)
        s.label(338, 124, 150, 72, "Diff Risk Score", "ai", 15, sub="障害の確率を予測", subsize=13)
        s.arrow(490, 140, 530, 116, RED, 2)
        s.label(538, 96, 172, 44, "リスクが高い：止める", "red", 14)
        s.arrow(490, 180, 530, 204, TEAL, 2)
        s.label(538, 184, 172, 40, "ほかは出荷", "ai", 15)
        s.write("drs-freeze.svg")
    else:
        s = Svg(400, 400)
        s.text(10, 16, "これまで", 15, True, NAVY, "start")
        s.label(10, 30, 110, 50, "変更", "gray", 15)
        s.arrow(122, 55, 150, 55, MUTED)
        s.label(156, 30, 234, 50, ["コードフリーズ中は、", "すべて止める"], "red", 14)
        s.text(10, 120, "Diff Risk Score", 15, True, NAVY, "start")
        s.label(10, 136, 110, 50, "変更", "gray", 15)
        s.arrow(122, 161, 150, 161, MUTED)
        s.label(156, 130, 234, 62, "Diff Risk Score", "ai", 15, sub="障害の確率を予測", subsize=13)
        s.arrow(230, 196, 160, 250, RED, 2)
        s.arrow(320, 196, 320, 250, TEAL, 2)
        s.label(70, 256, 160, 56, ["リスクが高い：", "止める"], "red", 14)
        s.label(246, 256, 144, 56, "ほかは出荷", "ai", 15)
        s.write("drs-freeze-narrow.svg")


def radar_flow(narrow):
    stages = [("対象の確認", "対象外のコードでないか", "gray"),
              ("Diff Risk Score", "リスクが低いか", "ai"),
              ("AI のレビュー", "人の判断が要らないか", "ai")]
    if not narrow:
        s = Svg(720, 230)
        s.label(10, 30, 70, 76, "変更", "gray", 15)
        x = 98
        for i, (a, b, st) in enumerate(stages):
            s.arrow(x - 16, 68, x - 2, 68, MUTED, 2)
            s.label(x, 30, 150, 76, a, st, 15, sub=b, subsize=12)
            s.arrow(x + 75, 108, x + 75, 162, RED, 2)
            x += 166
        s.arrow(x - 16, 68, x - 2, 68, TEAL)
        s.label(x, 30, 710 - x, 76, ["人のレビュー", "なしで取り込む"], "human", 14)
        s.label(98, 168, 482, 44, "どこかで不合格になれば、人のレビューに回す", "white", 15)
        s.write("radar-flow.svg")
    else:
        s = Svg(400, 470)
        s.label(70, 6, 200, 40, "変更", "gray", 15)
        y = 64
        for i, (a, b, st) in enumerate(stages):
            s.arrow(170, y - 16, 170, y - 2, MUTED, 2)
            s.label(70, y, 200, 64, a, st, 15, sub=b, subsize=12)
            s.arrow(272, y + 32, 318, y + 32, RED, 2)
            y += 64 + 30
        s.arrow(170, y - 28, 170, y - 2, TEAL)
        s.label(70, y, 200, 52, ["人のレビュー", "なしで取り込む"], "human", 14)
        s.label(324, 64, 66, y - 64 - 30, ["人", "の", "レ", "ビ", "ュ", "ー"], "white", 15)
        s.text(200, y + 78, "不合格になれば、人のレビューに回す", 13, False, MUTED)
        s.h = y + 96
        s.write("radar-flow-narrow.svg")


def jit_flow(narrow):
    steps = [(["リスクが高い", "変更を選ぶ"], "ai"), (["意図とリスク", "を推定"], "ai"), (["失敗する", "テストを生成"], "ai"), (["誤検出を", "除く"], "ai"), (["開発者が", "確認する"], "human")]
    if not narrow:
        s = Svg(720, 130)
        for i, (t, st) in enumerate(steps):
            x = 10 + i * 144
            s.label(x, 20, 124, 72, t, st, 15)
            if i < 4:
                s.arrow(x + 126, 56, x + 142, 56, TEAL if i < 3 else NAVY, 2)
        s.text(512 + 10, 116, "意図した変更かどうかだけを確認", 13, False, MUTED)
        s.write("jit-flow.svg")
    else:
        s = Svg(400, 440)
        for i, (t, st) in enumerate(steps):
            y = 8 + i * 84
            s.label(80, y, 240, 64, "".join(t), st, 15)
            if i < 4:
                s.arrow(200, y + 66, 200, y + 82, TEAL if i < 3 else NAVY, 2)
        s.text(200, 430, "意図した変更かどうかだけを確認", 13, False, MUTED)
        s.write("jit-flow-narrow.svg")


# ---------------------------------------------------------------- 5章 Uber
def ureview_flow(narrow):
    steps = [(["指摘を", "生成"], "ai"), (["確信度を", "採点"], "ai"), (["しきい値未満", "を除く"], "ai"), (["投稿"], "ai"), (["開発者が", "評価する"], "human")]
    if not narrow:
        s = Svg(720, 150)
        s.label(10, 30, 70, 64, "変更", "gray", 15)
        for i, (t, st) in enumerate(steps):
            x = 96 + i * 124
            s.arrow(x - 14, 62, x - 2, 62, TEAL if st == "ai" else NAVY, 2)
            s.label(x, 30, 108, 64, t, st, 14)
        s.text(96 + 124 + 54, 116, "別のプロンプト", 12, False, TEAL_TX)
        s.text(96 + 4 * 124 + 54, 116, "役に立った", 12, False, MUTED)
        s.text(96 + 4 * 124 + 54, 134, "役に立たない", 12, False, MUTED)
        s.write("ureview-flow.svg")
    else:
        s = Svg(400, 500)
        s.label(110, 6, 180, 40, "変更", "gray", 15)
        y = 62
        notes = [None, "別のプロンプトで採点", None, None, "役に立った／役に立たない"]
        for i, (t, st) in enumerate(steps):
            s.arrow(200, y - 14, 200, y - 2, TEAL if st == "ai" else NAVY, 2)
            s.label(80, y, 240, 62 if notes[i] else 50, "".join(t), st, 15, sub=notes[i], subsize=12)
            y += (62 if notes[i] else 50) + 22
        s.h = y
        s.write("ureview-flow-narrow.svg")


def addressed_rate(narrow):
    bars = [("AI の指摘", 65, TEAL), ("人の指摘", 51, LIGHT)]
    if not narrow:
        s = Svg(720, 160)
        s.text(360, 18, "同じ変更の中で修正された指摘の割合", 15, True, NAVY)
        for i, (name, v, col) in enumerate(bars):
            y = 42 + i * 56
            s.text(150, y + 20, name, 16, True, INK, "end")
            s.bar(164, y, 460, 40, GRAY_BG)
            s.bar(164, y, 460 * v / 100, 40, col)
            s.text(164 + 460 * v / 100 + 8, y + 20, f"{v}%", 18, True, TEAL_TX if i == 0 else MUTED, "start")
        s.write("addressed-rate.svg")
    else:
        s = Svg(400, 170)
        s.text(200, 16, "同じ変更の中で修正された指摘の割合", 14, True, NAVY)
        for i, (name, v, col) in enumerate(bars):
            y = 40 + i * 58
            s.text(96, y + 20, name, 14, True, INK, "end")
            s.bar(106, y, 230, 40, GRAY_BG)
            s.bar(106, y, 230 * v / 100, 40, col)
            s.text(106 + 230 * v / 100 + 6, y + 20, f"{v}%", 16, True, TEAL_TX if i == 0 else MUTED, "start")
        s.write("addressed-rate-narrow.svg")


# ---------------------------------------------------------------- 6章 OpenAI
def harness_loop(narrow):
    if not narrow:
        s = Svg(720, 240)
        s.label(10, 40, 130, 70, "AI エージェント", "ai", 15)
        s.arrow(142, 75, 186, 75, TEAL)
        s.text(164, 62, "変更", 13, False, MUTED)
        s.label(194, 30, 170, 90, ["lint・", "構造テスト"], "white", 16)
        s.arrow(366, 75, 410, 75, TEAL)
        s.text(388, 62, "合格", 13, True, TEAL_TX)
        s.label(418, 40, 150, 70, ["AI エージェント", "のレビュー"], "ai", 14)
        s.arrow(570, 75, 614, 75, TEAL)
        s.label(622, 40, 88, 70, "マージ", "gray", 15)
        s.path("M279 122 V176 H75 V114", MUTED)
        s.text(177, 198, "不合格：修正の方法をエラーメッセージで返す", 13, True, MUTED)
        s.line(493, 112, 493, 160, LIGHT, 1.5, dash=True)
        s.label(418, 162, 150, 46, "人のレビュー（任意）", "plain", 13, dash=True)
        s.write("harness-loop.svg")
    else:
        s = Svg(400, 470)
        s.label(110, 8, 180, 56, "AI エージェント", "ai", 15)
        s.arrow(200, 66, 200, 104, TEAL)
        s.text(212, 86, "変更", 13, False, MUTED, "start")
        s.label(110, 110, 180, 70, "lint・構造テスト", "white", 16)
        s.path("M110 145 H50 V36 H104", MUTED)
        s.add(f'<text x="34" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="{MUTED}" transform="rotate(-90 34 92)">不合格：修正の方法を返す</text>')
        s.arrow(200, 182, 200, 222, TEAL)
        s.text(212, 204, "合格", 13, True, TEAL_TX, "start")
        s.label(110, 228, 180, 60, ["AI エージェント", "のレビュー"], "ai", 13)
        s.line(290, 258, 314, 258, LIGHT, 1.5, dash=True)
        s.label(316, 232, 74, 52, ["人", "（任意）"], "plain", 12, dash=True)
        s.arrow(200, 290, 200, 330, TEAL)
        s.label(110, 336, 180, 50, "マージ", "gray", 15)
        s.h = 400
        s.write("harness-loop-narrow.svg")


def rule_capture(narrow):
    if not narrow:
        s = Svg(720, 220)
        s.text(130, 46, "人のレビュー", 15, True, NAVY, "end")
        s.label(146, 16, 170, 60, "人の指摘", "human", 15)
        s.arrow(318, 46, 362, 46, MUTED)
        s.label(370, 16, 340, 60, "その変更だけが直る", "plain", 15)
        s.text(130, 154, "OpenAI", 15, True, NAVY, "end")
        s.label(146, 116, 170, 76, "人の指摘、不具合", "human", 15)
        s.arrow(318, 154, 362, 154, TEAL)
        s.label(370, 116, 150, 76, ["lint、構造テスト、", "文書"], "ai", 14)
        s.arrow(522, 154, 556, 154, TEAL)
        s.label(564, 116, 146, 76, ["すべての変更に", "毎回適用"], "white", 14)
        s.write("rule-capture.svg")
    else:
        s = Svg(400, 400)
        s.text(10, 16, "人のレビュー", 15, True, NAVY, "start")
        s.label(10, 30, 150, 54, "人の指摘", "human", 15)
        s.arrow(162, 57, 194, 57, MUTED)
        s.label(200, 30, 190, 54, "その変更だけが直る", "plain", 14)
        s.text(10, 130, "OpenAI", 15, True, NAVY, "start")
        s.label(10, 146, 380, 50, "人の指摘、不具合", "human", 15)
        s.arrow(200, 198, 200, 230, TEAL)
        s.label(10, 236, 380, 50, "lint、構造テスト、文書", "ai", 15)
        s.arrow(200, 288, 200, 320, TEAL)
        s.label(10, 326, 380, 50, "すべての変更に毎回適用", "white", 15)
        s.write("rule-capture-narrow.svg")


# ---------------------------------------------------------------- 7章 セゾンテクノロジー
def saison_time(narrow):
    if not narrow:
        s = Svg(720, 210)
        s.arrow(10, 176, 706, 176, MUTED, 1.5)
        s.text(706, 196, "時間", 13, False, MUTED, "end")
        for i in range(6):
            x = 20 + i * 70
            s.box(x, 96, 56, 40, "outline", rx=6)
            s.text(x + 28, 116, "PR", 13, True, MUTED)
        s.text(225, 150, "プルリクエストごとのレビュー", 14, True, INK)
        s.text(225, 82, "実装ルールへの適合、変更の妥当性", 13, False, MUTED)
        s.path("M14 90 V60 H436 V90", NAVY, 1.5, arrow=False)
        s.label(474, 30, 236, 106, "変更静止点", "ai", 17, sub=["変更がたまった時点で、", "責務の境界、意味的な重複", "を見る"], subsize=13)
        s.write("saison-time.svg")
    else:
        s = Svg(400, 330)
        for i in range(6):
            x = 12 + i * 62
            s.box(x, 40, 50, 36, "outline", rx=6)
            s.text(x + 25, 58, "PR", 12, True, MUTED)
        s.text(200, 16, "プルリクエストごとのレビュー", 14, True, INK)
        s.text(200, 96, "実装ルールへの適合、変更の妥当性", 12, False, MUTED)
        s.arrow(200, 112, 200, 150, MUTED, 2)
        s.text(212, 132, "変更がたまる", 12, False, MUTED, "start")
        s.label(40, 156, 320, 110, "変更静止点", "ai", 17, sub=["変更がたまった時点で、", "責務の境界、意味的な重複", "を見る"], subsize=13)
        s.write("saison-time-narrow.svg")


def saison_context(narrow):
    if not narrow:
        s = Svg(720, 300)
        s.label(10, 110, 110, 70, "設計", "gray", 17)
        s.path("M122 130 H150 V54 H170", TEAL, 2)
        s.path("M122 160 H150 V236 H170", TEAL, 2)
        s.label(176, 20, 200, 68, "テストを書く AI", "ai", 15, sub="プロダクトコードを知らない", subsize=12)
        s.label(176, 202, 200, 68, "実装する AI", "ai", 15, sub="設計への適合を自らレビュー", subsize=12)
        s.arrow(378, 54, 410, 54, TEAL)
        s.arrow(378, 236, 410, 236, TEAL)
        s.label(416, 30, 120, 48, "テストコード", "gray", 14)
        s.label(416, 212, 120, 48, "プロダクトコード", "gray", 13)
        s.path("M476 80 V210", NAVY, 2)
        s.text(486, 146, "テストがすべて通るか", 13, True, NAVY, "start")
        s.arrow(538, 236, 570, 236, TEAL)
        s.label(576, 190, 134, 92, ["敵対的", "レビューの AI"], "ai", 14, sub=["変更の目的と", "設計を知らない"], subsize=11)
        s.write("saison-context.svg")
    else:
        s = Svg(400, 470)
        s.label(110, 6, 180, 48, "設計", "gray", 17)
        s.path("M150 56 V86 H100 V100", TEAL, 2)
        s.path("M250 56 V86 H300 V100", TEAL, 2)
        s.label(10, 106, 180, 76, "テストを書く AI", "ai", 14, sub=["プロダクトコードを", "知らない"], subsize=12)
        s.label(210, 106, 180, 76, "実装する AI", "ai", 14, sub=["設計への適合を", "自らレビュー"], subsize=12)
        s.arrow(100, 184, 100, 214, TEAL)
        s.arrow(300, 184, 300, 214, TEAL)
        s.label(10, 220, 180, 46, "テストコード", "gray", 14)
        s.label(210, 220, 180, 46, "プロダクトコード", "gray", 14)
        s.arrow(192, 243, 206, 243, NAVY, 2)
        s.text(200, 290, "テストがすべて通るか", 13, True, NAVY)
        s.arrow(300, 268, 300, 360, TEAL)
        s.label(170, 366, 220, 84, "敵対的レビューの AI", "ai", 14, sub="変更の目的と設計を知らない", subsize=12)
        s.write("saison-context-narrow.svg")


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


# ---------------------------------------------------------------- 8章 AUMOVIO
def v_model(narrow):
    if not narrow:
        s = Svg(720, 270)
        pts = {"sys": (40, 20), "det": (140, 100), "impl": (260, 180), "unit": (380, 100), "int": (480, 20)}
        s.label(40, 20, 170, 50, "システム設計", "gray", 15)
        s.label(110, 100, 150, 50, "詳細設計", "gray", 15)
        s.label(200, 186, 170, 66, "実装", "ai", 16, sub="AI が関数の本体を生成", subsize=12)
        s.label(310, 100, 150, 50, "単体試験", "ai", 15)
        s.label(360, 20, 170, 50, "結合試験", "gray", 15)
        s.line(125, 72, 160, 98, LIGHT, 2)
        s.line(185, 152, 240, 184, LIGHT, 2)
        s.line(330, 184, 385, 152, LIGHT, 2)
        s.line(410, 98, 445, 72, LIGHT, 2)
        s.path("M125 20 V8 H570 V125 H462", TEAL, 2)
        s.path("M570 125 V219 H372", TEAL, 2)
        s.label(584, 60, 126, 110, ["システム設計", "から生成"], "ai", 14, sub=["単体テストも", "AI が生成"], subsize=12)
        s.write("v-model.svg")
    else:
        s = Svg(400, 320)
        s.label(10, 10, 140, 46, "システム設計", "gray", 14)
        s.label(50, 90, 120, 46, "詳細設計", "gray", 14)
        s.label(110, 170, 180, 64, "実装", "ai", 15, sub="AI が関数の本体を生成", subsize=11)
        s.label(230, 90, 120, 46, "単体試験", "ai", 14, sub=None)
        s.label(250, 10, 140, 46, "結合試験", "gray", 14)
        s.line(90, 58, 105, 88, LIGHT, 2)
        s.line(130, 138, 160, 168, LIGHT, 2)
        s.line(240, 168, 270, 138, LIGHT, 2)
        s.line(295, 88, 310, 58, LIGHT, 2)
        s.text(200, 266, "システム設計から、関数の本体と", 13, True, TEAL_TX)
        s.text(200, 288, "単体テストを AI が生成する", 13, True, TEAL_TX)
        s.write("v-model-narrow.svg")


def verify_tool(narrow):
    if not narrow:
        s = Svg(720, 240)
        s.label(10, 30, 150, 64, "AI エージェント", "ai", 15)
        s.label(10, 140, 150, 64, "開発者", "human", 16)
        s.label(220, 16, 170, 44, "generate（生成）", "ai", 14)
        s.label(220, 70, 170, 44, "edit（修正）", "ai", 14)
        s.label(220, 150, 170, 44, "verify（検査）", "white", 14)
        s.arrow(162, 52, 214, 38, TEAL, 2)
        s.arrow(162, 66, 214, 90, TEAL, 2)
        s.arrow(162, 172, 214, 172, NAVY, 2)
        s.text(300, 216, "どのコードにも実行できる", 12, False, MUTED)
        s.box(470, 16, 240, 208, "plain")
        s.text(590, 40, "commit の条件", 15, True, INK)
        for i, t in enumerate(["レビュー", "要求へのトレース", "MISRA・AUTOSAR の検査"]):
            s.label(486, 64 + i * 52, 208, 40, t, "gray", 14)
        s.arrow(392, 172, 462, 172, NAVY, 2)
        s.write("verify-tool.svg")
    else:
        s = Svg(400, 470)
        s.label(10, 8, 180, 56, "AI エージェント", "ai", 15)
        s.label(210, 8, 180, 56, "開発者", "human", 16)
        s.arrow(100, 66, 100, 90, TEAL, 2)
        s.arrow(300, 66, 300, 90, NAVY, 2)
        s.label(10, 96, 180, 40, "generate（生成）", "ai", 13)
        s.label(10, 144, 180, 40, "edit（修正）", "ai", 13)
        s.label(210, 96, 180, 88, "verify（検査）", "white", 14, sub="どのコードにも実行できる", subsize=11)
        s.arrow(200, 196, 200, 230, NAVY, 2)
        s.label(10, 236, 380, 216, "", "plain", 15)
        s.text(200, 260, "commit の条件", 15, True, INK)
        for i, t in enumerate(["レビュー", "要求へのトレース", "MISRA・AUTOSAR の検査"]):
            s.label(30, 284 + i * 54, 340, 42, t, "gray", 14)
        s.write("verify-tool-narrow.svg")


def violations(narrow):
    bars = [("AI が生成したコード", 1.22, TEAL), ("人が書いた量産コード", 2.45, LIGHT)]
    if not narrow:
        s = Svg(720, 190)
        s.text(360, 18, "関数あたりの違反数（C、コーディング規則）", 15, True, NAVY)
        for i, (name, v, col) in enumerate(bars):
            y = 42 + i * 56
            s.text(200, y + 20, name, 15, True, INK, "end")
            s.bar(214, y, 420, 40, GRAY_BG)
            s.bar(214, y, 420 * v / 3, 40, col)
            s.text(214 + 420 * v / 3 + 8, y + 20, f"{v:.2f}", 17, True, TEAL_TX if i == 0 else MUTED, "start")
        s.text(360, 172, "AI のコードは、検査が数える形（NULL チェックなど）を多く含む", 13, False, MUTED)
        s.write("violations.svg")
    else:
        s = Svg(400, 250)
        s.text(200, 16, "関数あたりの違反数", 14, True, NAVY)
        s.text(200, 36, "（C、コーディング規則）", 13, False, NAVY)
        for i, (name, v, col) in enumerate(bars):
            y = 56 + i * 70
            s.text(10, y + 8, name, 13, True, INK, "start")
            s.bar(10, y + 20, 300, 36, GRAY_BG)
            s.bar(10, y + 20, 300 * v / 3, 36, col)
            s.text(10 + 300 * v / 3 + 6, y + 38, f"{v:.2f}", 15, True, TEAL_TX if i == 0 else MUTED, "start")
        s.text(200, 214, "AI のコードは、検査が数える形", 12, False, MUTED)
        s.text(200, 232, "（NULL チェックなど）を多く含む", 12, False, MUTED)
        s.write("violations-narrow.svg")


# ---------------------------------------------------------------- 9章
def criteria_map(narrow):
    rows = [("人がすべての変更をレビュー", "リスクで人が見る変更を選ぶ", "Meta"),
            ("指摘の件数", ["修正されたかどうか、", "既知の不具合を見つけたか"], "Uber"),
            ("人の判断", "毎回同じ結果を出す検査", "OpenAI、AUMOVIO")]
    if not narrow:
        s = Svg(720, 240)
        s.text(125, 18, "ゾーン分析", 15, True, MUTED)
        s.text(443, 18, "各社", 15, True, MUTED)
        for i, (a, b, who) in enumerate(rows):
            y = 36 + i * 68
            s.label(10, y, 230, 54, a, "plain", 15)
            s.arrow(244, y + 27, 300, y + 27, TEAL)
            s.label(308, y, 270, 54, b, "ai", 14 if isinstance(b, list) else 15)
            s.text(590, y + 27, who, 13, True, NAVY, "start")
        s.write("criteria-map.svg")
    else:
        s = Svg(400, 430)
        y = 8
        for i, (a, b, who) in enumerate(rows):
            s.label(10, y, 380, 40, a, "plain", 14)
            s.arrow(200, y + 42, 200, y + 58, TEAL, 2)
            s.label(10, y + 62, 380, 54, b, "ai", 14)
            s.text(390, y + 132, who, 12, True, NAVY, "end")
            y += 142
        s.h = y
        s.write("criteria-map-narrow.svg")


def timing(narrow):
    def check(s, x, y, size):
        s.box(x, y, size, size, "outline", rx=5)
        s.add(f'<path d="M{x + size * 0.25} {y + size * 0.5} l{size * 0.17} {size * 0.2} l{size * 0.33} {size * 0.4 * -1}" fill="none" stroke="{TEAL}" stroke-width="2.5"/>')
    if not narrow:
        s = Svg(720, 260)
        s.text(110, 50, "ゾーン分析", 15, True, NAVY, "end")
        for i, p in enumerate(["設計", "実装", "試験"]):
            x = 124 + i * 196
            s.label(x, 26, 150, 48, p, "gray", 15)
            mini_grid(s, x + 156, 33, 34)
        s.text(416, 96, "工程の終わりに判定する", 13, True, NAVY)
        s.text(110, 154, "各社", 15, True, TEAL_TX, "end")
        for i in range(12):
            x = 124 + i * 36 + (40 if i >= 6 else 0)
            check(s, x, 138, 28)
        s.label(124 + 6 * 36 - 2, 128, 36, 48, "", "amber", 12)
        s.label(600, 128, 106, 48, "製品検査", "white", 14)
        s.text(330, 194, "変更ごとに判定する", 13, True, TEAL_TX)
        s.text(358, 214, "変更静止点", 12, True, "#7a4d0f")
        s.text(653, 194, "出荷の前", 12, False, MUTED)
        s.arrow(124, 238, 706, 238, MUTED, 1.5)
        s.text(706, 254, "時間", 12, False, MUTED, "end")
        s.write("timing.svg")
    else:
        s = Svg(400, 320)
        s.text(10, 16, "ゾーン分析", 15, True, NAVY, "start")
        for i, p in enumerate(["設計", "実装", "試験"]):
            x = 10 + i * 130
            s.label(x, 30, 84, 44, p, "gray", 14)
            mini_grid(s, x + 90, 37, 30)
        s.text(200, 96, "工程の終わりに判定する", 13, True, NAVY)
        s.text(10, 140, "各社", 15, True, TEAL_TX, "start")
        for i in range(8):
            x = 10 + i * 32 + (30 if i >= 4 else 0)
            check(s, x, 158, 24)
        s.label(10 + 4 * 32, 150, 26, 40, "", "amber", 12)
        s.label(10 + 8 * 32 + 34, 150, 92, 40, "製品検査", "white", 13)
        s.text(140, 214, "変更ごとに判定する", 12, True, TEAL_TX)
        s.text(140, 234, "（変更静止点で構造を見る）", 11, False, "#7a4d0f")
        s.arrow(10, 266, 390, 266, MUTED, 1.5)
        s.text(390, 284, "時間", 12, False, MUTED, "end")
        s.write("timing-narrow.svg")


def precision_recall(narrow):
    # 既知の不具合 10件に対し、AI が 8件を指摘し、6件が既知の不具合と一致した例
    def dots(s, x, y, n, cols, hit_from, hit_to, style, size=26, gap=8):
        for i in range(n):
            cx = x + (i % cols) * (size + gap)
            cy = y + (i // cols) * (size + gap)
            hit = hit_from <= i < hit_to
            fill = {"bug": AMBER_BG, "cmt": TEAL_BG}[style]
            stroke = {"bug": AMBER, "cmt": TEAL}[style]
            s.add(f'<rect x="{cx}" y="{cy}" width="{size}" height="{size}" rx="5" fill="{fill if not hit else stroke}" stroke="{stroke}" stroke-width="1.5"/>')
    if not narrow:
        s = Svg(720, 250)
        s.text(130, 20, "例：既知の不具合 10 件", 15, True, "#7a4d0f")
        dots(s, 22, 40, 10, 5, 0, 6, "bug")
        s.text(130, 130, "6 件を見つけた", 13, False, MUTED)
        s.text(130, 170, "再現率", 16, True, NAVY)
        s.text(130, 198, "6 ÷ 10 ＝ 60%", 16, True, INK)
        s.text(130, 226, "見つけるべき不具合を見つけたか", 12, False, MUTED)
        s.line(260, 20, 260, 236, GRAY_LN, 1)
        s.text(390, 20, "AI の指摘 8 件", 15, True, TEAL_TX)
        dots(s, 282, 40, 8, 4, 0, 6, "cmt")
        s.text(390, 130, "6 件が既知の不具合", 13, False, MUTED)
        s.text(390, 170, "適合率", 16, True, NAVY)
        s.text(390, 198, "6 ÷ 8 ＝ 75%", 16, True, INK)
        s.text(390, 226, "指摘が正しいか", 12, False, MUTED)
        s.line(520, 20, 520, 236, GRAY_LN, 1)
        s.label(540, 60, 170, 120, "F1", "white", 18, sub=["再現率と適合率の", "調和平均"], subsize=13)
        s.write("precision-recall.svg")
    else:
        s = Svg(400, 470)
        s.text(110, 18, "例：既知の不具合 10 件", 14, True, "#7a4d0f")
        dots(s, 22, 34, 10, 5, 0, 6, "bug", 26, 6)
        s.text(310, 54, "再現率", 15, True, NAVY)
        s.text(310, 78, "6 ÷ 10 ＝ 60%", 14, True, INK)
        s.text(200, 120, "見つけるべき不具合を見つけたか", 12, False, MUTED)
        s.line(10, 140, 390, 140, GRAY_LN, 1)
        s.text(110, 164, "AI の指摘 8 件", 14, True, TEAL_TX)
        dots(s, 42, 180, 8, 4, 0, 6, "cmt", 26, 6)
        s.text(310, 200, "適合率", 15, True, NAVY)
        s.text(310, 224, "6 ÷ 8 ＝ 75%", 14, True, INK)
        s.text(200, 266, "指摘が正しいか", 12, False, MUTED)
        s.line(10, 286, 390, 286, GRAY_LN, 1)
        s.label(100, 304, 200, 100, "F1", "white", 18, sub="再現率と適合率の調和平均", subsize=12)
        s.text(200, 440, "色の濃い箱：一致した 6 件", 12, False, MUTED)
        s.write("precision-recall-narrow.svg")


def calibration(narrow):
    if not narrow:
        s = Svg(720, 230)
        boxes = [(30, 70, "しきい値で判定", "ai"), (270, 70, "取り込む", "gray"), (510, 70, ["取り消し、障害", "を測る"], "amber")]
        for x, y, t, st in boxes:
            s.label(x, y, 180, 64, t, st, 15)
        s.arrow(212, 102, 266, 102, TEAL)
        s.arrow(452, 102, 506, 102, TEAL)
        s.path("M600 136 V196 H120 V140", NAVY, 2.5)
        s.text(360, 216, "結果を見て、しきい値を調整する", 14, True, NAVY)
        s.write("calibration.svg")
    else:
        s = Svg(400, 380)
        items = [(40, "しきい値で判定", "ai"), (140, "取り込む", "gray"), (240, "取り消し、障害を測る", "amber")]
        for y, t, st in items:
            s.label(90, y, 220, 56, t, st, 15)
        s.arrow(200, 98, 200, 136, TEAL)
        s.arrow(200, 198, 200, 236, TEAL)
        s.path("M310 268 H360 V68 H316", NAVY, 2.5)
        s.add(f'<text x="378" y="168" text-anchor="middle" font-size="13" font-weight="700" fill="{NAVY}" transform="rotate(90 378 168)">しきい値を調整する</text>')
        s.h = 312
        s.write("calibration-narrow.svg")


FIGS = [metrics, zone_grid, phase_gate, ai_driven, premises, density_example, review_findings, review_bottleneck,
        drs_freeze, radar_flow, jit_flow, ureview_flow, addressed_rate, precision_recall, harness_loop, rule_capture,
        saison_time, saison_context, saison_actor, v_model, verify_tool, violations, criteria_map, timing, calibration]

if __name__ == "__main__":
    for f in FIGS:
        f(False)
        f(True)
    print(len(FIGS), "figures")
