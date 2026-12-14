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


def process_quality(narrow):
    hyp = "仮説：正しいプロセスで開発すれば、正しい成果物ができる"
    if not narrow:
        s = Svg(720, 190)
        mini_grid(s, 14, 8, 30)
        s.text(54, 23, "ゾーン分析が確かめること", 15, True, NAVY, "start")
        s.label(10, 50, 300, 88, ["レビューと試験が", "適切に行われたか"], "white", 17, sub="量は十分か、誤りを検出できたか", subsize=13)
        s.arrow(318, 94, 424, 94, NAVY, 2.5)
        s.text(370, 76, "予測", 15, True, NAVY)
        s.label(432, 50, 278, 88, "成果物の品質", "gray", 18)
        s.text(360, 168, hyp, 14, False, MUTED)
        s.write("process-quality.svg")
    else:
        s = Svg(400, 330)
        mini_grid(s, 14, 8, 28)
        s.text(52, 22, "ゾーン分析が確かめること", 14, True, NAVY, "start")
        s.label(10, 46, 380, 84, ["レビューと試験が", "適切に行われたか"], "white", 16, sub="量は十分か、誤りを検出できたか", subsize=13)
        s.arrow(200, 134, 200, 180, NAVY, 2.5)
        s.text(214, 157, "予測", 14, True, NAVY, "start")
        s.label(10, 186, 380, 64, "成果物の品質", "gray", 17)
        s.text(200, 284, ["仮説：正しいプロセスで開発すれば、", "正しい成果物ができる"], 13, False, MUTED)
        s.write("process-quality-narrow.svg")


def five_m(narrow):
    rows = [("材料・部品", "ライブラリ、フレームワーク"), ("設備・機械", "開発ツール、システム基盤"), ("作業者", "開発者、テスター"),
            ("作業方法", "開発標準、規約"), ("検査・測定", "テスト、メトリクス")]
    if not narrow:
        s = Svg(720, 300)
        s.text(95, 18, "開発の条件", 14, True, MUTED)
        s.text(320, 18, "ソフトウェア開発での例", 14, True, MUTED)
        for i, (name, ex) in enumerate(rows):
            y = 34 + i * 52
            s.label(10, y, 170, 42, name, "human", 16)
            s.label(190, y, 260, 42, ex, "gray", 15, bold=False)
        s.path("M462 36 H476 V282 H462", MUTED, 2, arrow=False)
        s.arrow(476, 159, 502, 159, MUTED, 2)
        s.label(510, 104, 200, 110, ["過去のプロジェクトと", "そろっている"], "ai", 16, sub=["基準値と比べられる"], subsize=14)
        s.write("five-m.svg")
    else:
        s = Svg(400, 420)
        y = 8
        for name, ex in rows:
            s.label(10, y, 150, 44, name, "human", 15)
            s.label(168, y, 222, 44, ex, "gray", 13, bold=False)
            y += 52
        s.arrow(200, y, 200, y + 30, MUTED, 2)
        s.label(10, y + 36, 380, 96, ["過去のプロジェクトとそろっている"], "ai", 16, sub=["基準値と比べられる"], subsize=14)
        s.h = y + 140
        s.write("five-m-narrow.svg")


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


def phase_work(narrow):
    phases = [("設計", "設計書", "作成、レビュー"), ("実装", "コード", "作成、レビュー"), ("試験", "試験項目", "作成、試験")]
    if not narrow:
        s = Svg(720, 190)
        aw, hw, gap = 146, 60, 16
        x = 11
        for name, art, work in phases:
            s.text(x + aw / 2, 18, name, 16, True, MUTED)
            s.label(x, 36, aw, 80, art, "ai", 17, sub=work, subsize=14)
            s.arrow(x + aw + 2, 76, x + aw + gap - 3, 76, MUTED, 2)
            hx = x + aw + gap
            s.label(hx, 46, hw, 60, "承認", "human", 15)
            if name != "試験":
                s.arrow(hx + hw + 2, 76, hx + hw + gap - 3, 76, MUTED, 2)
            x = hx + hw + gap
        s.bar(210, 150, 16, 16, TEAL_BG)
        s.add(f'<rect x="210" y="150" width="16" height="16" rx="3" fill="none" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(234, 158, "AI エージェント", 14, True, TEAL_TX, "start")
        s.bar(400, 150, 16, 16, NAVY)
        s.text(424, 158, "人", 14, True, NAVY, "start")
        s.write("phase-work.svg")
    else:
        s = Svg(400, 480)
        y = 8
        for name, art, work in phases:
            s.text(60, y + 36, name, 16, True, MUTED)
            s.label(120, y, 270, 72, art, "ai", 16, sub=work, subsize=13)
            s.arrow(255, y + 74, 255, y + 92, MUTED, 2)
            s.label(120, y + 96, 270, 40, "承認", "human", 15)
            if name != "試験":
                s.arrow(255, y + 138, 255, y + 152, MUTED, 2)
            y += 156
        s.bar(90, y, 14, 14, TEAL_BG)
        s.add(f'<rect x="90" y="{y}" width="14" height="14" rx="3" fill="none" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(110, y + 7, "AI エージェント", 13, True, TEAL_TX, "start")
        s.bar(250, y, 14, 14, NAVY)
        s.text(270, y + 7, "人", 13, True, NAVY, "start")
        s.h = y + 24
        s.write("phase-work-narrow.svg")


# ---------------------------------------------------------------- 3章
def premises(narrow):
    cols = [(["レビュー・試験の", "量と誤りの件数"], ["人のレビュー・試験", "AI のレビュー・試験"]),
            (["規模"], ["人が作成した成果物", "AI が作成した成果物"]),
            (["基準値"], ["人の開発の実績", "まだ実績がない"])]
    if not narrow:
        s = Svg(720, 262)
        xs, ws = [210, 410, 625], [180, 170, 160]
        for i, (t, _) in enumerate(cols):
            s.label(xs[i] - ws[i] / 2, 10, ws[i], 58, t, "white", 16)
        s.text(312, 39, "÷", 24, True, NAVY)
        s.text(520, 39, "比べる", 14, True, NAVY)
        for r, (name, st) in enumerate([("これまで", "human"), ("AI 駆動開発", "ai")]):
            y = 100 + r * 76
            s.text(108, y + 29, name, 15, True, NAVY if r == 0 else TEAL_TX, "end")
            for i, (t, vals) in enumerate(cols):
                style = "red" if (r == 1 and i == 2) else st
                s.label(xs[i] - ws[i] / 2, y, ws[i], 58, vals[r], style, 15)
        s.write("premises.svg")
    else:
        s = Svg(400, 500)
        s.text(200, 18, "量と件数 ÷ 規模 を、基準値と比べる", 15, True, NAVY)
        s.text(103, 52, "これまで", 13, True, NAVY)
        s.text(297, 52, "AI 駆動開発", 13, True, TEAL_TX)
        y = 68
        for i, (t, vals) in enumerate(cols):
            s.label(10, y, 380, 36, "".join(t), "white", 15)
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


def _zone(s, gx, gy, cw, ch, xname, yname, fs):
    # 3×3 の格子。中央が、基準値の範囲
    gw, gh = cw * 3, ch * 3
    s.add(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/>')
    s.add(f'<rect x="{gx + cw}" y="{gy + ch}" width="{cw}" height="{ch}" fill="{TEAL_BG}" stroke="none"/>')
    for i in (1, 2):
        s.line(gx + cw * i, gy, gx + cw * i, gy + gh, NAVY, 1.5, dash=True)
        s.line(gx, gy + ch * i, gx + gw, gy + ch * i, NAVY, 1.5, dash=True)
    s.text(gx + cw, gy + gh + 14, "下限", 12, False, MUTED)
    s.text(gx + cw * 2, gy + gh + 14, "上限", 12, False, MUTED)
    s.text(gx - 6, gy + ch * 2, "下限", 12, False, MUTED, "end")
    s.text(gx - 6, gy + ch, "上限", 12, False, MUTED, "end")
    s.text(gx + gw, gy + gh + 38, xname + " →", fs, True, NAVY, "end")
    s.text(gx, gy - 14, "↑ " + yname, fs, True, NAVY, "start")


def _dot(s, x, y, color, r=8):
    s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#ffffff" stroke-width="2"/>')


def zone_shift_review(narrow):
    a = ["人のレビュー工数だけを数える", "レビュー密度が下限を下回る"]
    b = ["AI のレビューの指摘も数える", "レビュー指摘率が上限を超える"]
    if not narrow:
        s = Svg(720, 290)
        gx, gy, cw, ch = 262, 40, 72, 62
        s.text(14, 18, "例", 15, True, MUTED, "start")
        _zone(s, gx, gy, cw, ch, "レビュー密度", "レビュー指摘率", 15)
        cx, cy = gx + cw * 1.5, gy + ch * 1.5
        s.arrow(cx - 12, cy, cx - cw + 12, cy, RED, 2.5)
        s.arrow(cx, cy - 12, cx, cy - ch + 12, RED, 2.5)
        _dot(s, cx, cy, NAVY)
        _dot(s, cx - cw, cy, RED)
        _dot(s, cx, cy - ch, RED)
        s.text(cx + 14, cy + 20, "これまで", 12, True, NAVY, "start")
        s.text(gx - 44, cy - 10, a[0], 14, True, INK, "end")
        s.text(gx - 44, cy + 12, a[1], 13, False, RED, "end")
        s.text(gx + cw * 3 + 16, cy - ch - 10, b[0], 14, True, INK, "start")
        s.text(gx + cw * 3 + 16, cy - ch + 12, b[1], 13, False, RED, "start")
        s.write("zone-shift-review.svg")
    else:
        s = Svg(400, 370)
        gx, gy, cw, ch = 100, 40, 66, 56
        s.text(10, 16, "例", 14, True, MUTED, "start")
        _zone(s, gx, gy, cw, ch, "レビュー密度", "レビュー指摘率", 14)
        cx, cy = gx + cw * 1.5, gy + ch * 1.5
        s.arrow(cx - 12, cy, cx - cw + 12, cy, RED, 2.5)
        s.arrow(cx, cy - 12, cx, cy - ch + 12, RED, 2.5)
        _dot(s, cx, cy, NAVY)
        _dot(s, cx - cw, cy, RED, 10)
        _dot(s, cx, cy - ch, RED, 10)
        s.text(cx - cw, cy, "1", 12, True, "#ffffff")
        s.text(cx, cy - ch, "2", 12, True, "#ffffff")
        y = gy + ch * 3 + 66
        for n, (t1, t2) in enumerate([a, b]):
            _dot(s, 22, y + 8, RED, 10)
            s.text(22, y + 8, str(n + 1), 12, True, "#ffffff")
            s.text(40, y, t1, 14, True, INK, "start")
            s.text(40, y + 20, t2, 13, False, RED, "start")
            y += 54
        s.h = y - 8
        s.write("zone-shift-review-narrow.svg")


def zone_shift_test(narrow):
    a = ["AI エージェントが試験項目を作成する", "試験密度が上限を超える"]
    if not narrow:
        s = Svg(720, 290)
        gx, gy, cw, ch = 180, 40, 72, 62
        s.text(14, 18, "例", 15, True, MUTED, "start")
        _zone(s, gx, gy, cw, ch, "試験密度", "試験誤り検出率", 15)
        cx, cy = gx + cw * 1.5, gy + ch * 1.5
        s.arrow(cx + 12, cy, cx + cw - 12, cy, RED, 2.5)
        _dot(s, cx, cy, NAVY)
        _dot(s, cx + cw, cy, RED)
        s.text(cx - 14, cy + 20, "これまで", 12, True, NAVY, "end")
        s.text(gx + cw * 3 + 20, cy - 10, a[0], 14, True, INK, "start")
        s.text(gx + cw * 3 + 20, cy + 12, a[1], 13, False, RED, "start")
        s.write("zone-shift-test.svg")
    else:
        s = Svg(400, 320)
        gx, gy, cw, ch = 100, 40, 66, 56
        s.text(10, 16, "例", 14, True, MUTED, "start")
        _zone(s, gx, gy, cw, ch, "試験密度", "試験誤り検出率", 14)
        cx, cy = gx + cw * 1.5, gy + ch * 1.5
        s.arrow(cx + 12, cy, cx + cw - 12, cy, RED, 2.5)
        _dot(s, cx, cy, NAVY)
        _dot(s, cx + cw, cy, RED)
        y = gy + ch * 3 + 66
        s.text(200, y, a[0], 14, True, INK)
        s.text(200, y + 20, a[1], 13, False, RED)
        s.h = y + 36
        s.write("zone-shift-test-narrow.svg")


# ---------------------------------------------------------------- 4章 NTT データ
def viewpoint_coverage(narrow):
    heads = [["画面", "レイアウト"], ["画面遷移"], ["入力", "チェック"], ["DB 更新"], ["ログ出力"]]
    rows = [("検索機能", [10, 3, 0, 0, 5]), ("登録機能", [15, 5, 10, 10, 10]), ("更新機能", [15, 5, 5, 10, 10]), ("削除機能", [10, 5, 5, 5, 5])]
    mark = {(0, 2), (2, 2)}   # 漏れの可能性がある箇所
    note = "0 件や、ほかより少ない箇所に、試験の漏れがないかを確認する"

    def table(s, x0, y0, c0, cw, hh, rh, fs):
        s.box(x0, y0, c0 + cw * 5, hh + rh * 4, "plain", rx=4)
        for c, h in enumerate(heads):
            s.text(x0 + c0 + cw * c + cw / 2, y0 + hh / 2, h, fs - 2, True, MUTED, lh=(fs - 2) * 1.25)
        for r, (name, vals) in enumerate(rows):
            y = y0 + hh + rh * r
            s.line(x0, y, x0 + c0 + cw * 5, y, GRAY_LN, 1)
            s.text(x0 + c0 / 2, y + rh / 2, name, fs - 1, True, INK)
            for c, v in enumerate(vals):
                cx = x0 + c0 + cw * c
                if (r, c) in mark:
                    s.add(f'<rect x="{cx + 4}" y="{y + 4}" width="{cw - 8}" height="{rh - 8}" rx="4" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>')
                s.text(cx + cw / 2, y + rh / 2, str(v), fs, (r, c) in mark, "#7a4d0f" if (r, c) in mark else INK)

    if not narrow:
        s = Svg(720, 280)
        s.text(10, 16, "観点カバレッジ", 16, True, NAVY, "start")
        s.text(140, 17, "テスト対象 × テスト観点の試験の件数", 13, False, MUTED, "start")
        table(s, 10, 34, 86, 66, 46, 36, 15)
        s.text(10, 250, note, 13, False, MUTED, "start")
        s.text(462, 16, "DDP（欠陥検出率）", 16, True, NAVY, "start")
        s.box(462, 34, 248, 120, "white")
        s.text(586, 70, "その工程で検出したバグ", 15, True, INK)
        s.line(478, 94, 694, 94, NAVY, 2)
        s.text(586, 120, "その工程で検出すべきだったバグ", 14, True, INK)
        s.text(586, 190, ["後工程で見つかるバグが", "増えると下がる"], 13, False, MUTED)
        s.write("viewpoint-coverage.svg")
    else:
        s = Svg(400, 470)
        s.text(10, 14, "観点カバレッジ", 15, True, NAVY, "start")
        s.text(10, 36, "テスト対象 × テスト観点の試験の件数", 12, False, MUTED, "start")
        table(s, 8, 50, 74, 62, 42, 34, 13)
        s.text(200, 250, ["0 件や、ほかより少ない箇所に、", "試験の漏れがないかを確認する"], 12, False, MUTED)
        s.text(10, 296, "DDP（欠陥検出率）", 15, True, NAVY, "start")
        s.box(10, 312, 380, 104, "white")
        s.text(200, 342, "その工程で検出したバグ", 14, True, INK)
        s.line(40, 364, 360, 364, NAVY, 2)
        s.text(200, 388, "その工程で検出すべきだったバグ", 14, True, INK)
        s.text(200, 444, "後工程で見つかるバグが増えると下がる", 12, False, MUTED)
        s.write("viewpoint-coverage-narrow.svg")


def ntt_policy(narrow):
    steps = [(["小規模な", "事前の検証"], "gray"), (["品質評価の方法と", "基準を定める"], "white"),
             (["開発しながら", "データを蓄積する"], "gray"), (["分析して、方法と", "基準を見直す"], "gray")]
    if not narrow:
        s = Svg(720, 160)
        w, gap = 160, 20
        for i, (t, st) in enumerate(steps):
            x = 10 + i * (w + gap)
            s.label(x, 14, w, 72, t, st, 15)
            if i < 3:
                s.arrow(x + w + 2, 50, x + w + gap - 3, 50, MUTED, 2)
        x2, x4 = 10 + (w + gap) + w / 2, 10 + 3 * (w + gap) + w / 2
        s.path(f"M{x4} 88 V124 H{x2} V92", MUTED, 2, dash=True)
        s.text((x2 + x4) / 2, 142, "繰り返す", 13, True, MUTED)
        s.write("ntt-policy.svg")
    else:
        s = Svg(400, 400)
        y = 8
        for i, (t, st) in enumerate(steps):
            s.label(70, y, 260, 64, t, st, 15)
            if i < 3:
                s.arrow(200, y + 66, 200, y + 88, MUTED, 2)
            y += 92
        s.path(f"M330 {8 + 3 * 92 + 32} H366 V{8 + 92 + 32} H334", MUTED, 2, dash=True)
        s.text(366, 8 + 3 * 92 + 52, "繰り返す", 12, True, MUTED, "end")
        s.h = y - 20
        s.write("ntt-policy-narrow.svg")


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


# ---------------------------------------------------------------- 5章 NEC
def two_tier(narrow):
    rows = [("共通指標", ["工数に応じた品質指標、欠陥検出率、", "DORA の 4Keys"], "組織で維持する", "human"),
            ("個別指標", ["開発ツールやプロジェクトに", "特有の挙動を捉える指標"], "現場が磨く", "white")]
    if not narrow:
        s = Svg(720, 190)
        s.text(340, 16, "指標の内容", 14, True, MUTED)
        s.text(620, 16, "扱い", 14, True, MUTED)
        for r, (name, ex, how, st) in enumerate(rows):
            y = 32 + r * 78
            s.label(10, y, 150, 64, name, st, 17)
            s.label(170, y, 340, 64, ex, "gray", 14, bold=False)
            s.label(530, y, 180, 64, how, "plain", 15)
        s.write("two-tier.svg")
    else:
        s = Svg(400, 330)
        y = 8
        for name, ex, how, st in rows:
            s.label(10, y, 380, 40, name, st, 16)
            s.label(10, y + 46, 380, 60, ex, "gray", 13, bold=False)
            s.label(10, y + 112, 380, 36, how, "plain", 14)
            y += 162
        s.h = y - 6
        s.write("two-tier-narrow.svg")


def screening(narrow):
    if not narrow:
        s = Svg(720, 200)
        s.text(96, 16, "データの役割", 14, True, MUTED)
        s.label(10, 32, 172, 64, "合格判定", "gray", 16)
        s.label(204, 32, 150, 64, "定量データ", "plain", 15, bold=False)
        s.arrow(358, 64, 384, 64, MUTED, 2)
        s.label(390, 32, 320, 64, "合格かどうかを判定する", "plain", 15, bold=False)
        s.label(10, 116, 172, 68, ["リスクの", "スクリーニング"], "ai", 16)
        s.label(204, 116, 150, 68, ["定量データ、", "定性的なリスク情報"], "plain", 14, bold=False)
        s.arrow(358, 150, 384, 150, MUTED, 2)
        s.label(390, 116, 140, 68, ["点検する", "箇所を選ぶ"], "plain", 15, bold=False)
        s.arrow(534, 150, 560, 150, MUTED, 2)
        s.label(566, 116, 144, 68, ["専門家が", "現物を確認する"], "human", 15)
        s.write("screening.svg")
    else:
        s = Svg(400, 500)
        s.label(10, 8, 380, 40, "合格判定", "gray", 16)
        s.label(60, 56, 280, 44, "定量データ", "plain", 14, bold=False)
        s.arrow(200, 102, 200, 118, MUTED, 2)
        s.label(60, 122, 280, 44, "合格かどうかを判定する", "plain", 14, bold=False)
        s.label(10, 196, 380, 40, "リスクのスクリーニング", "ai", 16)
        s.label(60, 244, 280, 60, ["定量データ、", "定性的なリスク情報"], "plain", 14, bold=False)
        s.arrow(200, 306, 200, 322, MUTED, 2)
        s.label(60, 326, 280, 44, "点検する箇所を選ぶ", "plain", 14, bold=False)
        s.arrow(200, 372, 200, 388, MUTED, 2)
        s.label(60, 392, 280, 48, "専門家が現物を確認する", "human", 15)
        s.h = 450
        s.write("screening-narrow.svg")


# ---------------------------------------------------------------- 6章 日立システムズ
def cl_density(narrow):
    dens = [("AI 活用前", 20.2), ("AI 活用後", 58.1)]
    comp = [("AI 活用前", [90.9, 5.8, 3.3]), ("AI 活用後", [76.6, 7.1, 16.2])]
    cols = [LIGHT, AMBER, TEAL]
    names = ["正常値", "異常値", "境界・限界値"]

    def stacked(s, x0, y, w, h, vals, fs):
        x = x0
        for v, col in zip(vals, cols):
            bw = w * v / 100
            s.add(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{h}" fill="{col}"/>')
            if bw > 34:
                s.text(x + bw / 2, y + h / 2, f"{v}", fs, True, "#ffffff" if col != LIGHT else INK)
            x += bw

    def legend(s, x, y, fs, step):
        for n, col in zip(names, cols):
            s.bar(x, y, 14, 14, col)
            s.text(x + 20, y + 7, n, fs, False, INK, "start")
            x += step[names.index(n)]

    if not narrow:
        s = Svg(720, 220)
        s.text(10, 16, "試験項目の密度（件/Ks）", 15, True, NAVY, "start")
        for i, (name, v) in enumerate(dens):
            y = 40 + i * 58
            s.text(88, y + 20, name, 14, True, INK, "end")
            s.bar(98, y, 200 * v / 60, 40, LIGHT if i == 0 else TEAL)
            s.text(98 + 200 * v / 60 + 8, y + 20, f"{v}", 18, True, MUTED if i == 0 else TEAL_TX, "start")
        s.text(390, 16, "確認する値の内訳（%）", 15, True, NAVY, "start")
        for i, (name, vals) in enumerate(comp):
            y = 40 + i * 58
            s.text(468, y + 20, name, 14, True, INK, "end")
            stacked(s, 478, y, 232, 40, vals, 13)
            if i == 0:
                s.text(710, y - 8, "5.8　3.3", 11, False, MUTED, "end")
        legend(s, 390, 176, 13, [90, 90, 0])
        s.write("cl-density.svg")
    else:
        s = Svg(400, 400)
        s.text(10, 16, "試験項目の密度（件/Ks）", 14, True, NAVY, "start")
        for i, (name, v) in enumerate(dens):
            y = 36 + i * 54
            s.text(84, y + 19, name, 13, True, INK, "end")
            s.bar(92, y, 220 * v / 60, 38, LIGHT if i == 0 else TEAL)
            s.text(92 + 220 * v / 60 + 6, y + 19, f"{v}", 16, True, MUTED if i == 0 else TEAL_TX, "start")
        s.text(10, 178, "確認する値の内訳（%）", 14, True, NAVY, "start")
        for i, (name, vals) in enumerate(comp):
            y = 210 + i * 62
            s.text(84, y + 19, name, 13, True, INK, "end")
            stacked(s, 92, y, 298, 38, vals, 12)
            if i == 0:
                s.text(390, y - 8, "5.8　3.3", 11, False, MUTED, "end")
        legend(s, 40, 346, 13, [100, 100, 0])
        s.h = 374
        s.write("cl-density-narrow.svg")


def judgment_error(narrow):
    rate = "人の却下判断誤り率 ＝ 19 ÷ 79 ＝ 24%"
    if not narrow:
        s = Svg(720, 220)
        s.text(85, 16, "AI が提案", 14, True, MUTED)
        s.text(310, 16, "担当者が採否を判断", 14, True, MUTED)
        s.text(570, 16, "審査者が確認", 14, True, MUTED)
        s.label(10, 60, 150, 72, "提案", "ai", 16, sub="155 件", subsize=15)
        s.arrow(164, 78, 224, 56, MUTED, 2)
        s.arrow(164, 114, 224, 136, MUTED, 2)
        s.label(230, 32, 160, 52, "採用　76 件", "plain", 15)
        s.label(230, 112, 160, 52, "却下　79 件", "plain", 15)
        s.arrow(394, 128, 444, 100, MUTED, 2)
        s.arrow(394, 148, 444, 160, MUTED, 2)
        s.label(450, 68, 260, 52, "採用すべきだった　19 件", "red", 15)
        s.label(450, 134, 260, 44, "却下でよい　60 件", "plain", 14, bold=False)
        s.text(580, 204, rate, 14, True, RED)
        s.write("judgment-error.svg")
    else:
        s = Svg(400, 430)
        s.text(200, 14, "AI が提案", 13, True, MUTED)
        s.label(110, 28, 180, 56, "提案", "ai", 15, sub="155 件", subsize=14)
        s.arrow(200, 86, 200, 104, MUTED, 2)
        s.text(200, 120, "担当者が採否を判断", 13, True, MUTED)
        s.label(10, 134, 186, 48, "採用　76 件", "plain", 14)
        s.label(204, 134, 186, 48, "却下　79 件", "plain", 14)
        s.arrow(297, 184, 297, 202, MUTED, 2)
        s.text(200, 218, "審査者が確認", 13, True, MUTED)
        s.label(10, 232, 380, 52, "採用すべきだった　19 件", "red", 15)
        s.label(10, 292, 380, 44, "却下でよい　60 件", "plain", 14, bold=False)
        s.text(200, 364, rate, 14, True, RED)
        s.h = 386
        s.write("judgment-error-narrow.svg")


def evidence_gate(narrow):
    if not narrow:
        s = Svg(720, 190)
        s.text(120, 16, "証跡", 14, True, MUTED)
        s.label(10, 32, 220, 56, "AI エージェントの出力", "ai", 15)
        s.label(10, 104, 220, 56, ["担当者の採否と、", "その理由"], "gray", 15)
        s.arrow(234, 60, 276, 86, MUTED, 2)
        s.arrow(234, 132, 276, 106, MUTED, 2)
        s.label(282, 58, 170, 76, "審査者が確認", "human", 16)
        s.arrow(456, 84, 498, 60, TEAL, 2.5)
        s.arrow(456, 108, 498, 132, RED, 2.5)
        s.label(504, 32, 206, 56, "次工程へ進む", "ai", 16)
        s.label(504, 104, 206, 56, ["証跡がなければ", "担当者に差し戻す"], "red", 14)
        s.write("evidence-gate.svg")
    else:
        s = Svg(400, 420)
        s.text(200, 14, "証跡", 13, True, MUTED)
        s.label(10, 28, 186, 64, ["AI エージェント", "の出力"], "ai", 14)
        s.label(204, 28, 186, 64, ["担当者の採否と、", "その理由"], "gray", 14)
        s.arrow(200, 96, 200, 122, MUTED, 2)
        s.label(90, 128, 220, 56, "審査者が確認", "human", 16)
        s.arrow(150, 188, 110, 220, TEAL, 2.5)
        s.arrow(250, 188, 290, 220, RED, 2.5)
        s.label(10, 226, 186, 64, "次工程へ進む", "ai", 15)
        s.label(204, 226, 186, 64, ["証跡がなければ", "担当者に差し戻す"], "red", 13)
        s.h = 300
        s.write("evidence-gate-narrow.svg")


# ---------------------------------------------------------------- 7章 AUMOVIO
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


# ---------------------------------------------------------------- 8章 SCSK
def double_check(narrow):
    if not narrow:
        s = Svg(720, 200)
        s.label(10, 60, 120, 80, ["工程の", "成果物"], "gray", 16)
        s.arrow(134, 86, 170, 58, MUTED, 2)
        s.arrow(134, 114, 170, 142, MUTED, 2)
        s.label(176, 14, 250, 76, "品質ゲートチェック", "white", 16, sub="工程ごとに成果物を確認", subsize=13)
        s.label(176, 110, 250, 76, ["成果物品質チェック", "AI エージェント"], "ai", 15, sub="第三者の視点で確認", subsize=13)
        s.arrow(430, 58, 466, 86, MUTED, 2)
        s.arrow(430, 142, 466, 114, MUTED, 2)
        s.label(472, 50, 150, 100, "人", "human", 18, sub=["AI が指摘した箇所、", "重要な判断を確認"], subsize=12)
        s.arrow(626, 100, 650, 100, MUTED, 2)
        s.label(656, 68, 54, 64, ["次", "工程"], "gray", 15)
        s.write("double-check.svg")
    else:
        s = Svg(400, 470)
        s.label(110, 8, 180, 48, "工程の成果物", "gray", 15)
        s.arrow(170, 58, 120, 82, MUTED, 2)
        s.arrow(230, 58, 280, 82, MUTED, 2)
        s.label(10, 88, 186, 104, ["品質ゲート", "チェック"], "white", 15, sub=["工程ごとに", "成果物を確認"], subsize=12)
        s.label(204, 88, 186, 104, ["成果物品質チェック", "AI エージェント"], "ai", 14, sub=["第三者の視点で", "確認"], subsize=12)
        s.arrow(120, 194, 170, 218, MUTED, 2)
        s.arrow(280, 194, 230, 218, MUTED, 2)
        s.label(70, 224, 260, 84, "人", "human", 17, sub=["AI が指摘した箇所、", "重要な判断を確認"], subsize=13)
        s.arrow(200, 310, 200, 332, MUTED, 2)
        s.label(110, 338, 180, 44, "次工程", "gray", 15)
        s.h = 392
        s.write("double-check-narrow.svg")


FIGS = [metrics, zone_grid, phase_gate, process_quality, five_m, ai_driven, phase_work, premises, density_example,
        zone_shift_review, zone_shift_test, viewpoint_coverage, ntt_policy, three_layer, q1_baseline, release_judge,
        two_tier, screening, cl_density, judgment_error, evidence_gate, metric_form, violations, violation_count, double_check]

if __name__ == "__main__":
    for f in FIGS:
        f(False)
        f(True)
    print(len(FIGS), "figures")
