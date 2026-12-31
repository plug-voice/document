# 図の SVG を書き出す。横長と、狭い画面用の -narrow を作る。
# 使い方：python3 make_svg.py（このフォルダに SVG を書き出す）
# PNG は render_all.sh で書き出す：sh render_all.sh
from pathlib import Path

OUT = Path(__file__).resolve().parent

# 色（ほかの資料の図と同じ）
TEAL_BG, TEAL, TEAL_TX = "#e6f3f2", "#0b7a75", "#0b5f5b"   # LLM、AI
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
        m = {TEAL: "arrow", MUTED: "arrow-gray", NAVY: "arrow-navy", RED: "arrow-red"}.get(color, "arrow-gray")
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


def chip(s, x, y, text, style="amber", size=11.5):
    # 小さな札。x は左端、y は中央。幅を返す
    w = tw(text, size, True) + 16
    fill, stroke, col = {
        "amber": (AMBER_BG, AMBER, "#7a4d0f"),
        "ai": (TEAL_BG, TEAL, TEAL_TX),
        "gray": (GRAY_BG, LIGHT, MUTED),
        "navy": (NAVY, NAVY, "#ffffff"),
        "red": (RED_BG, RED, RED),
    }[style]
    s.add(f'<rect x="{x}" y="{y - 10}" width="{w:.0f}" height="20" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
    s.text(x + w / 2, y, text, size, True, col)
    return w


def icon(s, x, y, kind, color=MUTED, fill="#ffffff"):
    # フォルダ（d）とファイル（f）の小さな絵。x は左端、y は中央
    if kind == "d":
        s.add(f'<path d="M{x} {y - 6} h5 l2 2 h8 v10 h-15 z" fill="{fill}" stroke="{color}" stroke-width="1.3" stroke-linejoin="round"/>')
    elif kind == "f":
        s.add(f'<path d="M{x + 2} {y - 7} h7 l3 3 v11 h-10 z" fill="{fill}" stroke="{color}" stroke-width="1.3" stroke-linejoin="round"/>')


def tree(s, x, y, rows, rh=28, size=14, indent=22):
    # フォルダツリー。rows は (深さ, 名前, 種類 d/f/-, 見た目 None/new/dim)。各行の中央の y の一覧を返す
    ys = [y + i * rh for i in range(len(rows))]
    for i, (d, name, kind, look) in enumerate(rows):
        if d > 0:
            p = max(j for j in range(i) if rows[j][0] == d - 1)
            xv = x + (d - 1) * indent + 7
            s.line(xv, ys[p] + 9, xv, ys[i], LIGHT, 1.3)
            s.line(xv, ys[i], x + d * indent - 3, ys[i], LIGHT, 1.3)
        col, ic, fill, bold = INK, MUTED, "#ffffff", False
        if look == "new":
            col, ic, fill = TEAL_TX, TEAL, TEAL_BG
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


def brace(s, x, y1, y2, w=8, color=LIGHT):
    # 右に開いた行のまとまりを示す線
    s.path(f"M{x} {y1} h{w} V{y2} h{-w}", color, 1.5, arrow=False)


# ---------- 1章 ----------

def sdd_compare(n):
    # プロンプトから直接実装する場合と、仕様駆動開発を比べる
    files = [("仕様", "何を、なぜ"), ("計画", "実現方法"), ("タスク", "作業の分解")]
    if not n:
        s = new("sdd-compare", n, (720, 236), None)
        for y, title in [(30, "プロンプトから直接実装する"), (134, "仕様駆動開発")]:
            s.text(10, y - 14, title, 14, True, NAVY, "start")
            s.label(10, y, 76, 52, "人", "human", 16)
            s.arrow(90, y + 26, 164, y + 26, NAVY)
            s.text(127, y + 14, "プロンプト", 11.5)
            s.label(168, y, 134, 52, "AI エージェント", "ai", 15)
            s.file(640, y + 2, 70, 48, "コード", 14)
        s.arrow(306, 56, 636, 56, TEAL)
        s.line(10, 100, 710, 100, GRAY_LN, 1)
        s.arrow(306, 160, 336, 160, TEAL)
        for i, (name, sub) in enumerate(files):
            x = 340 + i * 100
            s.file(x, 134, 80, 52, name, 14, sub=sub)
            s.arrow(x + 83, 160, x + 97, 160, TEAL, 1.8)
        s.path("M340 194 v8 h280 v-8", LIGHT, 1.5, arrow=False)
        s.text(480, 220, "実装の前にファイルとして作成し、人が確認する", 13, False, INK)
    else:
        s = new("sdd-compare", n, None, (400, 318))
        for y, title in [(30, "プロンプトから直接実装する"), (130, "仕様駆動開発")]:
            s.text(10, y - 14, title, 14, True, NAVY, "start")
            s.label(10, y, 58, 48, "人", "human", 16)
            s.arrow(72, y + 24, 136, y + 24, NAVY)
            s.text(104, y + 12, "プロンプト", 10.5)
            s.label(140, y, 136, 48, "AI エージェント", "ai", 14.5)
        s.arrow(280, 54, 312, 54, TEAL)
        s.file(316, 32, 74, 44, "コード", 14)
        s.line(10, 96, 390, 96, GRAY_LN, 1)
        s.path("M208 180 V196 H50 V208", TEAL)
        for i, (name, sub) in enumerate(files):
            x = 10 + i * 100
            s.file(x, 212, 80, 50, name, 14, sub=sub)
            s.arrow(x + 83, 237, x + 97, 237, TEAL, 1.8)
        s.file(310, 212, 80, 50, "コード", 14)
        s.path("M10 270 v8 h280 v-8", LIGHT, 1.5, arrow=False)
        s.text(150, 296, ["実装の前にファイルとして作成し、", "人が確認する"], 12.5, False, INK, lh=17)
    done(s)


def speckit_parts(n):
    # Spec Kit が提供するものと、AI エージェントとの関係
    if not n:
        s = new("speckit-parts", n, (720, 236), None)
        s.box(10, 8, 300, 220, "white")
        s.text(160, 28, "Spec Kit", 17, True, NAVY)
        s.label(24, 46, 272, 52, "specify CLI", "gray", 15, sub="プロジェクトに導入する", subsize=12)
        s.label(24, 106, 272, 52, "コマンド", "gray", 15, sub="AI エージェントが実行する手順", subsize=12)
        s.label(24, 166, 272, 52, "テンプレート", "gray", 15, sub="作成する文書のひな形", subsize=12)
        s.label(425, 14, 100, 44, "人", "human", 16)
        s.arrow(475, 62, 475, 100, NAVY)
        s.text(485, 81, "コマンドを実行", 12, False, INK, "start")
        s.label(400, 104, 150, 72, "AI エージェント", "ai", 15, sub="GitHub Copilot など", subsize=12)
        s.arrow(300, 132, 396, 132, MUTED)
        s.path("M300 192 H348 V156 H396", MUTED)
        s.text(348, 120, "読み込む", 12)
        s.box(606, 62, 104, 156, "outline", dash=True)
        for y, name in [(72, "仕様"), (120, "計画"), (168, "タスク")]:
            s.file(616, y, 84, 38, name, 14)
        s.arrow(554, 140, 602, 140, TEAL)
        s.text(578, 128, "作成", 12, False, TEAL_TX)
    else:
        s = new("speckit-parts", n, None, (400, 400))
        s.box(10, 8, 380, 182, "white")
        s.text(200, 28, "Spec Kit", 17, True, NAVY)
        s.label(24, 44, 352, 42, "specify CLI", "gray", 14, sub="プロジェクトに導入する", subsize=11.5)
        s.label(24, 92, 352, 42, "コマンド", "gray", 14, sub="AI エージェントが実行する手順", subsize=11.5)
        s.label(24, 140, 352, 42, "テンプレート", "gray", 14, sub="作成する文書のひな形", subsize=11.5)
        s.arrow(240, 190, 240, 228, MUTED)
        s.text(250, 209, "読み込む", 12, False, INK, "start")
        s.label(150, 232, 180, 60, "AI エージェント", "ai", 15, sub="GitHub Copilot など", subsize=12)
        s.label(10, 240, 70, 44, "人", "human", 16)
        s.arrow(84, 262, 146, 262, NAVY)
        s.text(115, 304, ["コマンドを", "実行"], 11.5, False, INK, lh=15)
        s.arrow(240, 296, 240, 332, TEAL)
        s.text(250, 314, "作成", 12, False, TEAL_TX, "start")
        s.box(86, 336, 304, 56, "outline", dash=True)
        for x, name in [(96, "仕様"), (194, "計画"), (292, "タスク")]:
            s.file(x, 345, 88, 38, name, 14)
    done(s)


def artifacts(n):
    # 従来の文書と、Spec Kit のファイルの対応
    cols = [("要件", "spec.md", "何を、なぜ作るか"), ("設計", "plan.md", "どう実現するか"), ("実装タスク", "tasks.md", "どの順に作業するか")]
    if not n:
        s = new("artifacts", n, (720, 212), None)
        s.text(10, 46, "従来の開発", 14, True, NAVY, "start")
        s.text(10, 140, "Spec Kit", 14, True, NAVY, "start")
        for x, (old, f, sub) in zip([140, 334, 528], cols):
            s.label(x, 22, 180, 48, old, "gray", 15)
            s.line(x + 90, 70, x + 90, 110, LIGHT, 1.5, dash=True)
            s.file(x, 110, 180, 60, f, 15, sub=sub)
        s.path("M140 178 v8 h568 v-8", LIGHT, 1.5, arrow=False)
        s.text(424, 200, "機能追加ごとに、1組を作成する", 13, False, INK)
    else:
        s = new("artifacts", n, None, (400, 262))
        s.text(70, 16, "従来の開発", 13.5, True, NAVY)
        s.text(275, 16, "Spec Kit", 13.5, True, NAVY)
        for y, (old, f, sub) in zip([32, 96, 160], cols):
            s.label(10, y, 120, 52, old, "gray", 15)
            s.line(130, y + 26, 160, y + 26, LIGHT, 1.5, dash=True)
            s.file(160, y, 230, 52, f, 15, sub=sub)
        s.path("M160 220 v8 h230 v-8", LIGHT, 1.5, arrow=False)
        s.text(275, 244, "機能追加ごとに、1組を作成する", 12.5, False, INK)
    done(s)


def existing_docs(n):
    # 既存の文書はインプットになり、Spec Kit の文書は機能追加ごとに作成する
    old = ["仕様書・設計書", "プロトコル仕様書", "README"]
    new_ = ["spec.md", "plan.md", "tasks.md"]
    if not n:
        s = new("existing-docs", n, (720, 216), None)
        s.box(10, 8, 220, 178, "outline", dash=True)
        s.text(120, 26, "既存の文書", 13.5, True, NAVY)
        for y, name in zip([40, 86, 132], old):
            s.file(22, y, 196, 40, name, 14)
        s.text(120, 202, "置き換えない", 12.5, False, INK)
        s.arrow(234, 97, 286, 97, MUTED)
        s.text(260, 84, "読み込む", 12, False, INK)
        s.label(290, 62, 150, 70, "AI エージェント", "ai", 15, sub="Spec Kit のコマンド", subsize=12.5)
        s.arrow(444, 97, 486, 97, TEAL)
        s.text(465, 84, "作成", 12, False, TEAL_TX)
        s.box(490, 8, 220, 178, "outline", dash=True)
        s.text(600, 26, "Spec Kit の文書", 13.5, True, NAVY)
        for y, name in zip([40, 86, 132], new_):
            s.file(502, y, 196, 40, name, 14)
        s.text(600, 202, "機能追加ごとに、変更する内容だけを書く", 12, False, INK)
    else:
        s = new("existing-docs", n, None, (400, 362))
        s.box(10, 8, 380, 104, "outline", dash=True)
        s.text(200, 25, "既存の文書", 13.5, True, NAVY)
        for x, name in zip([22, 143, 264], old):
            s.file(x, 38, 114, 40, name, 12.5)
        s.text(200, 95, "置き換えない", 12.5, False, INK)
        s.arrow(200, 116, 200, 146, MUTED)
        s.text(210, 131, "読み込む", 12, False, INK, "start")
        s.label(110, 150, 180, 60, "AI エージェント", "ai", 15, sub="Spec Kit のコマンド", subsize=12.5)
        s.arrow(200, 214, 200, 244, TEAL)
        s.text(210, 229, "作成", 12, False, TEAL_TX, "start")
        s.box(10, 248, 380, 104, "outline", dash=True)
        s.text(200, 265, "Spec Kit の文書", 13.5, True, NAVY)
        for x, name in zip([22, 143, 264], new_):
            s.file(x, 278, 114, 40, name, 13.5)
        s.text(200, 335, "機能追加ごとに、変更する内容だけを書く", 12, False, INK)
    done(s)


# ---------- 2章 ----------

FLOW = [("specify", "何を、なぜ", "spec.md"), ("plan", "実現方法", "plan.md"), ("tasks", "タスクに分解", "tasks.md"),
        ("implement", "タスクを実装", "コード"), ("converge", "仕様との差分", None)]


def flow(n):
    # constitution は1回、機能ごとに specify から converge まで
    if not n:
        s = new("flow", n, (720, 232), None)
        s.text(71, 40, "プロジェクトごとに1回", 12, True, MUTED)
        s.label(10, 58, 122, 62, "constitution", "ai", 14.5, sub="プロジェクトの原則", subsize=11.5)
        s.line(71, 120, 71, 150, LIGHT, 1.5)
        s.file(14, 150, 114, 36, "constitution.md", 12)
        s.box(148, 22, 562, 200, "outline", dash=True)
        s.text(429, 40, "機能ごとに繰り返す", 12, True, MUTED)
        s.arrow(134, 89, 156, 89, MUTED)
        for i, (name, sub, f) in enumerate(FLOW):
            x = 160 + i * 112
            s.label(x, 58, 92, 62, name, "ai", 14.5, sub=sub, subsize=11)
            if i < 4:
                s.arrow(x + 94, 89, x + 110, 89, TEAL, 2)
            if f:
                s.line(x + 46, 120, x + 46, 150, LIGHT, 1.5)
                s.file(x, 150, 92, 36, f, 12.5)
            else:
                s.text(x + 46, 168, ["不足のタスクを", "tasks.md に追記"], 10.5, False, MUTED, lh=14)
        s.text(429, 206, "コマンドごとに、ファイルが作成される", 12.5, False, INK)
    else:
        s = new("flow", n, None, (400, 478))
        s.text(10, 16, "プロジェクトごとに1回", 12, True, MUTED, "start")
        s.label(10, 30, 160, 52, "constitution", "ai", 14.5, sub="プロジェクトの原則", subsize=11.5)
        s.line(170, 56, 244, 56, LIGHT, 1.5)
        s.file(244, 38, 146, 36, "constitution.md", 12.5)
        s.arrow(90, 86, 90, 106, MUTED)
        s.box(10, 110, 380, 360, "outline", dash=True)
        s.text(200, 128, "機能ごとに繰り返す", 12, True, MUTED)
        for i, (name, sub, f) in enumerate(FLOW):
            y = 144 + i * 65
            s.label(24, y, 146, 48, name, "ai", 14.5, sub=sub, subsize=11.5)
            if i < 4:
                s.arrow(97, y + 50, 97, y + 63, TEAL, 2)
            if f:
                s.line(170, y + 24, 244, y + 24, LIGHT, 1.5)
                s.file(244, y + 6, 132, 36, f, 12.5)
            else:
                s.text(310, y + 24, ["不足のタスクを", "tasks.md に追記"], 11, False, MUTED, lh=15)
    done(s)


def review(n):
    # コマンドごとに、人が実行し、AI エージェントが作成し、人が確認する
    human = ["specify を実行", ["spec.md を確認し、", "修正を依頼"], "plan を実行"]
    ai = ["spec.md を作成", "spec.md を修正", "plan.md を作成"]
    if not n:
        s = new("review", n, (720, 200), None)
        s.label(8, 26, 80, 44, "人", "human", 15)
        s.label(8, 132, 80, 44, ["AI エー", "ジェント"], "ai", 12.5)
        s.line(100, 48, 710, 48, GRAY_LN, 1, dash=True)
        s.line(100, 154, 710, 154, GRAY_LN, 1, dash=True)
        for i in range(6):
            cx = 162 + i * 98
            if i % 2 == 0:
                s.label(cx - 66, 26, 132, 44, human[i // 2], "white", 12.5, bold=False)
                s.arrow(cx + 34, 74, cx + 64, 128, NAVY, 2)
            else:
                s.label(cx - 66, 132, 132, 44, ai[i // 2], "ai", 12.5, bold=False)
                if i < 5:
                    s.arrow(cx + 34, 128, cx + 64, 74, TEAL, 2)
        s.text(405, 190, "時間", 11.5, False, MUTED)
        s.arrow(430, 190, 480, 190, MUTED, 1.5)
    else:
        s = new("review", n, None, (400, 392))
        s.label(40, 8, 130, 36, "人", "human", 15)
        s.label(230, 8, 130, 36, "AI エージェント", "ai", 13)
        for i in range(6):
            y = 62 + i * 54
            if i % 2 == 0:
                s.label(15, y, 180, 42, human[i // 2], "white", 12.5, bold=False)
                s.arrow(199, y + 30, 244, y + 54, NAVY, 2)
            else:
                s.label(205, y, 180, 42, ai[i // 2], "ai", 12.5, bold=False)
                if i < 5:
                    s.arrow(201, y + 30, 156, y + 54, TEAL, 2)
    done(s)


def feature_tree(n):
    # constitution.md はプロジェクトに1つ、spec.md などは機能ごとのフォルダ
    rows = [(0, "プロジェクトのルート", "d", "bold"),
            (1, ".specify/memory/", "d", None),
            (2, "constitution.md", "f", None),
            (1, "specs/", "d", None),
            (2, "001-機能の名前/", "d", None),
            (3, "spec.md", "f", None),
            (3, "plan.md", "f", None),
            (3, "tasks.md", "f", None),
            (2, "002-機能の名前/", "d", None),
            (3, "spec.md、plan.md、tasks.md", "f", "dim"),
            (1, "src/、tests/ など", "d", "dim")]
    if not n:
        s = new("feature-tree", n, (720, 326), None)
        ys = tree(s, 20, 22, rows, 28, 14.5)
        s.line(250, ys[2], 396, ys[2], LIGHT, 1.3, dash=True)
        s.label(400, ys[2] - 13, 300, 26, "プロジェクトに1つ", "gray", 13)
        brace(s, 378, ys[4] - 10, ys[7] + 10)
        s.line(386, ys[5] + 14, 396, ys[5] + 14, LIGHT, 1.3)
        s.label(400, ys[5] - 6, 300, 40, "機能ごとに1フォルダ", "gray", 13.5)
        s.line(330, ys[9], 396, ys[9], LIGHT, 1.3, dash=True)
        s.label(400, ys[9] - 13, 300, 26, "次の機能は、別のフォルダ", "gray", 13)
        s.line(210, ys[10], 396, ys[10], LIGHT, 1.3, dash=True)
        s.label(400, ys[10] - 13, 300, 26, "コード", "gray", 13)
    else:
        s = new("feature-tree", n, None, (400, 330))
        ys = tree(s, 10, 22, rows, 28, 13.5, 20)
        chip(s, 250, ys[2], "プロジェクトに1つ", "gray", 11.5)
        brace(s, 196, ys[4] - 10, ys[7] + 10)
        chip(s, 212, ys[5] + 14, "機能ごとに1フォルダ", "gray", 11.5)
        chip(s, 250, ys[10], "コード", "gray", 11.5)
    done(s)


def increments(n):
    # 機能は1つずつ追加する。1つの機能を converge まで終えてから、次の機能を specify で始める
    names = [f[0] for f in FLOW]
    feats = [("機能 1", "specs/001-…/"), ("機能 2", "specs/002-…/"), ("機能 3", "specs/003-…/")]
    if not n:
        s = new("increments", n, (720, 236), None)
        for r, (name, d) in enumerate(feats):
            y = 8 + r * 82
            s.label(10, y, 118, 54, name, "gray", 15, sub=d, subsize=11.5)
            s.arrow(130, y + 27, 144, y + 27, MUTED, 2)
            for i, c in enumerate(names):
                x = 148 + i * 115
                s.label(x, y + 6, 100, 42, c, "ai", 13.5)
                if i < 4:
                    s.arrow(x + 101, y + 27, x + 113, y + 27, TEAL, 2)
            if r < 2:
                s.arrow(69, y + 56, 69, y + 80, NAVY)
                s.text(82, y + 68, "converge まで終えてから、次の機能を specify で始める", 12, False, INK, "start")
    else:
        s = new("increments", n, None, (400, 304))
        for r, (name, d) in enumerate(feats):
            y = 8 + r * 114
            s.text(10, y + 10, name, 14.5, True, INK, "start")
            s.text(66, y + 10, d, 11.5, False, MUTED, "start")
            for i, c in enumerate(names):
                x = 10 + i * 77
                s.label(x, y + 24, 70, 36, c, "ai", 11)
                if i < 4:
                    s.arrow(x + 70.5, y + 42, x + 76, y + 42, TEAL, 1.6)
            if r < 2:
                s.arrow(40, y + 64, 40, y + 104, NAVY)
                s.text(54, y + 84, ["converge まで終えてから、", "次の機能を specify で始める"], 12, False, INK, "start", lh=16)
    done(s)


# ---------- 3章 ----------

def example(n):
    # 例：既存のゲートウェイに、Modbus TCP クライアントを追加する
    if not n:
        s = new("example", n, (720, 246), None)
        s.box(10, 8, 400, 230, "white")
        s.text(210, 28, "ゲートウェイ（meter-gateway）", 15, True, NAVY)
        s.label(30, 46, 360, 44, "アプリケーション", "gray", 14, bold=False)
        s.label(30, 100, 360, 60, "Modbus TCP クライアント", "amber", 15, sub="追加する機能", subsize=12)
        s.label(30, 170, 360, 52, "TCP の抽象層（tcp_port.h）", "gray", 14, bold=False, sub="既存のコード", subsize=11.5)
        s.file(552, 22, 158, 60, "em300-modbus-tcp.md", 12.5, sub="EM-300 の通信仕様書")
        s.path("M552 52 H470 V130 H394", MUTED)
        s.text(482, 100, ["機能追加の", "インプット"], 11.5, False, INK, "start", lh=15)
        s.label(552, 158, 158, 76, "電力計 EM-300", "gray", 15, sub="Modbus TCP サーバー", subsize=12)
        s.arrow(394, 184, 548, 184, MUTED)
        s.text(471, 172, "要求", 12)
        s.arrow(548, 208, 394, 208, MUTED)
        s.text(471, 222, "応答", 12)
    else:
        s = new("example", n, None, (400, 420))
        s.file(60, 8, 280, 52, "docs/em300-modbus-tcp.md", 13, sub="EM-300 の通信仕様書")
        s.arrow(200, 64, 200, 98, MUTED)
        s.text(210, 81, "機能追加のインプット", 11.5, False, INK, "start")
        s.box(10, 102, 380, 210, "white")
        s.text(200, 122, "ゲートウェイ（meter-gateway）", 15, True, NAVY)
        s.label(24, 138, 352, 40, "アプリケーション", "gray", 14, bold=False)
        s.label(24, 186, 352, 56, "Modbus TCP クライアント", "amber", 15, sub="追加する機能", subsize=12)
        s.label(24, 250, 352, 50, "TCP の抽象層（tcp_port.h）", "gray", 13.5, bold=False, sub="既存のコード", subsize=11.5)
        s.arrow(170, 316, 170, 350, MUTED)
        s.text(160, 333, "要求", 12, False, INK, "end")
        s.arrow(230, 350, 230, 316, MUTED)
        s.text(240, 333, "応答", 12, False, INK, "start")
        s.label(100, 354, 200, 58, "電力計 EM-300", "gray", 15, sub="Modbus TCP サーバー", subsize=12)
    done(s)


def init_tree(n):
    # specify init で追加されるファイル
    rows = [(0, "meter-gateway/", "d", "bold"),
            (1, ".github/skills/", "d", "new"),
            (2, "speckit-constitution/", "d", "new"),
            (3, "SKILL.md", "f", "new"),
            (2, "speckit-specify/", "d", "new"),
            (2, "…（ほか7個）", "-", "new"),
            (1, ".specify/", "d", "new"),
            (2, "memory/constitution.md", "f", "new"),
            (2, "templates/", "d", "new"),
            (2, "scripts/", "d", "new"),
            (1, "docs/、src/、tests/", "d", None),
            (1, "Makefile、README.md", "f", None)]
    if not n:
        s = new("init-tree", n, (720, 352), None)
        ys = tree(s, 20, 22, rows, 28, 14.5)
        brace(s, 300, ys[1] - 10, ys[5] + 10, color=TEAL)
        s.line(308, ys[3], 326, ys[3], TEAL, 1.3)
        s.label(330, ys[3] - 26, 370, 52, "追加：コマンド", "ai", 14, sub="AI エージェントのスキル。9個", subsize=12)
        brace(s, 300, ys[6] - 10, ys[9] + 10, color=TEAL)
        s.line(308, ys[7] + 14, 326, ys[7] + 14, TEAL, 1.3)
        s.label(330, ys[7] - 12, 370, 52, "追加：テンプレートとスクリプト", "ai", 14, sub="constitution.md は、ひな形の状態", subsize=12)
        brace(s, 300, ys[10] - 10, ys[11] + 10)
        s.line(308, ys[10] + 14, 326, ys[10] + 14, LIGHT, 1.3)
        s.label(330, ys[10] - 6, 370, 40, "既存のファイル：変更されない", "gray", 14)
    else:
        s = new("init-tree", n, None, (400, 420))
        ys = tree(s, 10, 22, rows, 27, 13.5, 20)
        chip(s, 250, ys[1], "追加：コマンド 9個", "ai", 11.5)
        chip(s, 212, ys[6], "追加：テンプレートなど", "ai", 11.5)
        y = ys[11] + 30
        s.label(10, y, 380, 38, "既存のファイルは変更されない", "gray", 13.5)
        s.h = y + 46
    done(s)


def share_clone(n):
    # 初期化で追加されたファイルをコミットして共有すると、clone した人は、インストールも初期化もせずにコマンドを使える
    lanes = ["導入する人の PC", "GitHub のリポジトリ", "ほかの人の PC"]
    W = 720 if not n else 400
    s = new("share-clone", n, (720, 286), (400, 286))
    for i, name in enumerate(lanes):
        y = 6 + i * 94
        s.box(6, y, W - 12, 86, "outline")
        s.text(20, y + 16, name, 12.5, True, MUTED, "start")
    if not n:
        s.label(20, 34, 180, 50, "specify init", "ai", 14.5, sub="スキルなどが追加される", subsize=12)
        s.arrow(202, 59, 226, 59)
        s.label(230, 34, 160, 50, "コミット、push", "gray", 14.5)
        s.arrow(310, 86, 310, 124)
        s.label(230, 128, 300, 50, "初期化で追加されたファイル", "gray", 14, sub=".github/skills/、.specify/", subsize=12)
        s.arrow(470, 180, 470, 218)
        s.label(410, 222, 120, 50, "clone", "gray", 14.5)
        s.arrow(532, 247, 556, 247)
        s.label(560, 222, 146, 50, "/speckit-specify", "ai", 14, sub="インストールせずに使う", subsize=12)
    else:
        s.label(14, 34, 176, 50, "specify init", "ai", 14, sub="スキルなどが追加される", subsize=12)
        s.arrow(192, 59, 206, 59)
        s.label(210, 34, 176, 50, "コミット、push", "gray", 14)
        s.arrow(298, 86, 298, 124)
        s.label(14, 128, 372, 50, "初期化で追加されたファイル", "gray", 14, sub=".github/skills/、.specify/", subsize=12)
        s.arrow(126, 180, 126, 218)
        s.label(14, 222, 130, 50, "clone", "gray", 14)
        s.arrow(146, 247, 162, 247)
        s.label(166, 222, 220, 50, "/speckit-specify", "ai", 14, sub="インストールせずに使う", subsize=12)
    done(s)


def share_branch(n):
    # コマンドは、チェックアウトしたブランチのスキルを読み込むので、ブランチだけに導入しても使える。マージするまで main では使えない
    def dot(x, y, col):
        s.add(f'<circle cx="{x}" cy="{y}" r="7" fill="{col}"/>')

    def centered_chip(cx, y, text, style):
        w = tw(text, 11.5, True) + 16
        chip(s, cx - w / 2, y, text, style)
    ym, yb = 62, 146
    if not n:
        s = new("share-branch", n, (720, 192), None)
        c1, b1, b2, m1, x0, x1, lx = 160, 300, 470, 550, 130, 706, 14
        cm, cb, ca = 355, 400, 628
        k = 40
    else:
        s = new("share-branch", n, None, (400, 192))
        c1, b1, b2, m1, x0, x1, lx = 104, 150, 250, 284, 96, 394, 8
        cm, cb, ca = 194, 205, 337
        k = 20
    s.text(lx, ym, "main", 14, True, NAVY, "start")
    s.text(lx, yb, "try-speckit", 13 if n else 14, True, TEAL_TX, "start")
    s.line(x0, ym, x1, ym, LIGHT, 3)
    s.path(f"M{c1} {ym} C {c1 + k} {ym}, {c1 + k} {yb}, {c1 + 2 * k} {yb} H {b2} "
           f"C {b2 + (m1 - b2) / 2} {yb}, {b2 + (m1 - b2) / 2} {ym}, {m1} {ym}", LIGHT, 3, arrow=False)
    dot(c1, ym, NAVY)
    s.text(c1, ym - 26, "既存のコード", 13, False, INK)
    dot(b1, yb, TEAL)
    s.text(b1, yb + 26, "初期化してコミット", 13 if not n else 12.5, False, INK)
    dot(m1, ym, NAVY)
    s.text(m1, ym - 26, "マージ", 13, False, INK)
    centered_chip(cm, ym, "コマンドなし", "gray")
    centered_chip(cb, yb, "コマンド 9個", "ai")
    centered_chip(ca, ym, "コマンド 9個", "ai")
    done(s)


# ---------- 4章 ----------

def constitution_use(n):
    # constitution.md は、以降のコマンドが読み込む
    names = [f[0] for f in FLOW]
    if not n:
        s = new("constitution-use", n, (720, 176), None)
        s.file(250, 8, 220, 52, "constitution.md", 15, sub="プロジェクトの原則")
        s.line(360, 60, 360, 86, MUTED, 2.2)
        s.line(80, 86, 640, 86, MUTED, 2.2)
        s.text(476, 74, "コマンドの実行時に読み込む", 12, False, INK, "start")
        for i, name in enumerate(names):
            x = 20 + i * 140
            s.arrow(x + 60, 86, x + 60, 116, MUTED)
            s.label(x, 120, 120, 46, name, "ai", 15)
    else:
        s = new("constitution-use", n, None, (400, 246))
        s.file(10, 92, 150, 60, "constitution.md", 13.5, sub="プロジェクトの原則")
        s.line(160, 122, 196, 122, MUTED, 2.2)
        s.line(196, 28, 196, 216, MUTED, 2.2)
        s.text(85, 174, ["コマンドの実行時に", "読み込む"], 12, False, INK, lh=16)
        for i, name in enumerate(names):
            y = 8 + i * 47
            s.arrow(196, y + 20, 232, y + 20, MUTED)
            s.label(236, y, 154, 40, name, "ai", 15)
    done(s)


def constitution_agents(n):
    # AGENTS.md は依頼の内容を問わず読み込まれ、constitution.md は Spec Kit のコマンドの実行時に読み込まれる
    rows = [("Spec Kit のコマンド", "/speckit-plan など", True), ("そのほかの依頼", "質問、小さな修正など", False)]
    if not n:
        s = new("constitution-agents", n, (720, 184), None)
        s.text(135, 16, "依頼", 13, True, NAVY)
        s.text(505, 16, "AI エージェントが読み込むファイル", 13, True, NAVY)
        for y, (name, sub, on) in zip([32, 112], rows):
            s.label(10, y, 250, 60, name, "gray", 15, sub=sub, subsize=12.5)
            s.arrow(264, y + 30, 296, y + 30, MUTED)
            s.file(300, y + 6, 195, 48, "AGENTS.md", 14.5)
            if on:
                s.file(515, y + 6, 195, 48, "constitution.md", 14.5, style="ai")
            else:
                s.box(515, y + 6, 195, 48, "outline", dash=True)
                s.text(612, y + 30, "読み込まれない", 13, False, MUTED)
        s.line(10, 102, 710, 102, GRAY_LN, 1.2, dash=True)
    else:
        s = new("constitution-agents", n, None, (400, 286))
        for y, (name, sub, on) in zip([8, 152], rows):
            s.label(10, y, 380, 50, name, "gray", 15, sub=sub, subsize=12.5)
            s.arrow(200, y + 53, 200, y + 76, MUTED)
            s.text(210, y + 64, "読み込むファイル", 11.5, False, INK, "start")
            s.file(10, y + 80, 185, 46, "AGENTS.md", 14)
            if on:
                s.file(205, y + 80, 185, 46, "constitution.md", 14, style="ai")
            else:
                s.box(205, y + 80, 185, 46, "outline", dash=True)
                s.text(297, y + 103, "読み込まれない", 13, False, MUTED)
        s.line(10, 143, 390, 143, GRAY_LN, 1.2, dash=True)
    done(s)


CONST_ROWS = [("C11 で書く。警告はエラーとして扱う", True, "I. C11 と警告のエラー扱い"),
              ("動的メモリは使わない", True, "II. 動的メモリを使わない"),
              ("整数は固定幅の型を使う", False, "int の変数が残っている"),
              ("エラーは戻り値で返す", True, "III. エラーは戻り値で返す"),
              ("OS・ハードウェア依存の処理は抽象層の裏に置く", True, "IV. OS・ハードウェア依存は抽象層の裏に置く"),
              ("公開関数に単体テストを書く", False, "テストのない公開関数がある"),
              ("コメントと文書は日本語で書く", True, "V. コメントと文書は日本語")]


def constitution_example(n):
    # README の決まり7項目のうち、コードで守られている5項目だけが原則になった
    if not n:
        s = new("constitution-example", n, (720, 312), None)
        s.text(170, 16, "README.md の「開発の決まり」", 13.5, True, NAVY)
        s.text(555, 16, "constitution.md", 13.5, True, NAVY)
        for i, (item, ok, res) in enumerate(CONST_ROWS):
            y = 32 + i * 36
            s.box(10, y, 320, 30, "gray", rx=6)
            s.text(22, y + 15, item, 13, False, INK, "start", maxw=300)
            s.mark(365, y + 15, ok, 20)
            if ok:
                s.box(400, y, 310, 30, "ai", rx=6)
                s.text(412, y + 15, res, 13, True, TEAL_TX, "start", maxw=290)
            else:
                s.box(400, y, 310, 30, "outline", rx=6, dash=True)
                s.text(412, y + 15, "原則にしない：" + res, 12.5, False, MUTED, "start", maxw=292)
        s.mark(160, 296, True, 16)
        s.text(174, 296, "コードで守られている", 12.5, False, INK, "start")
        s.mark(400, 296, False, 16)
        s.text(414, 296, "コードで守られていない", 12.5, False, INK, "start")
    else:
        s = new("constitution-example", n, None, (400, 452))
        s.text(10, 16, "README.md の「開発の決まり」と、constitution.md", 12.5, True, NAVY, "start")
        for i, (item, ok, res) in enumerate(CONST_ROWS):
            y = 32 + i * 56
            s.box(10, y, 380, 50, "gray", rx=6)
            s.text(22, y + 15, item, 13, False, INK, "start", maxw=360)
            s.mark(32, y + 36, ok, 16)
            if ok:
                s.text(48, y + 36, res, 12.5, True, TEAL_TX, "start", maxw=336)
            else:
                s.text(48, y + 36, "原則にしない：" + res, 12, False, MUTED, "start", maxw=336)
        s.mark(24, 436, True, 15)
        s.text(36, 436, "コードで守られている", 12, False, INK, "start")
        s.mark(204, 436, False, 15)
        s.text(216, 436, "コードで守られていない", 12, False, INK, "start")
    done(s)


# ---------- 5章 ----------

def specify_io(n):
    # specify の入力（プロンプト、通信仕様書）と出力（spec.md）
    prompt = ["電力計 EM-300 から計測値を読み出せる", "ようにしたい。通信仕様は", "docs/em300-modbus-tcp.md にある。…"]
    if not n:
        s = new("specify-io", n, (720, 226), None)
        s.say(10, 8, 280, 100, prompt, 13, "人のプロンプト（何を、なぜ作るか）")
        s.file(10, 132, 280, 56, "docs/em300-modbus-tcp.md", 13.5, sub="EM-300 の通信仕様書")
        s.label(350, 70, 150, 70, "AI エージェント", "ai", 15, sub="/speckit-specify", subsize=12.5)
        s.arrow(294, 62, 346, 92, NAVY)
        s.arrow(294, 160, 346, 122, MUTED)
        s.text(312, 164, "読み込む", 12, False, INK, "start")
        s.arrow(504, 105, 546, 105, TEAL)
        s.text(525, 93, "作成", 12, False, TEAL_TX)
        s.box(550, 8, 160, 210, "outline", dash=True)
        s.text(630, 30, ["specs/", "001-em300-modbus-client/"], 11, False, MUTED, lh=15)
        s.file(562, 62, 136, 56, "spec.md", 15, sub="仕様")
        s.file(562, 136, 136, 66, "requirements.md", 13, sub="仕様の書き方の確認")
        s.text(630, 148, "checklists/", 10.5, False, MUTED)
    else:
        s = new("specify-io", n, None, (400, 436))
        s.say(10, 8, 380, 98, prompt, 13, "人のプロンプト（何を、なぜ作るか）")
        s.file(10, 118, 380, 52, "docs/em300-modbus-tcp.md", 13.5, sub="EM-300 の通信仕様書")
        s.arrow(200, 174, 200, 208, MUTED)
        s.text(210, 191, "読み込む", 12, False, INK, "start")
        s.label(110, 212, 180, 60, "AI エージェント", "ai", 15, sub="/speckit-specify", subsize=12.5)
        s.arrow(200, 276, 200, 306, TEAL)
        s.text(210, 291, "作成", 12, False, TEAL_TX, "start")
        s.box(10, 310, 380, 118, "outline", dash=True)
        s.text(200, 326, "specs/001-em300-modbus-client/", 11.5, False, MUTED)
        s.file(22, 342, 170, 74, "spec.md", 15, sub="仕様")
        s.file(208, 342, 170, 74, "requirements.md", 13, sub="仕様の書き方の確認")
        s.text(293, 356, "checklists/", 10.5, False, MUTED)
    done(s)


def page(s, x, y, w, h, c=16):
    # 文書を表す枠。右上の角を折る
    s.add(f'<path d="M{x} {y} H{x + w - c} L{x + w} {y + c} V{y + h} H{x} Z" fill="#ffffff" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    s.add(f'<path d="M{x + w - c} {y} V{y + c} H{x + w}" fill="none" stroke="{NAVY}" stroke-width="2"/>')


SPEC_ROWS = [("User Scenarios & Testing", ["ユーザーストーリーと", "受け入れシナリオ"], ["US1 計測値の読み出し（P1）"]),
             ("Requirements", ["機能要件"], ["FR-004 有効電力を 1 W の分解能で、", "負の値を含めて読み出せる"]),
             ("Success Criteria", ["成功基準"], ["SC-002 書き込んだ計測周期を", "読み戻すと一致する"]),
             ("Assumptions", ["AI エージェントが", "置いた前提"], ["対象の EM-300 は1台"])]


def spec_structure(n):
    # spec.md の構成と、例の内容
    if not n:
        s = new("spec-structure", n, (720, 272), None)
        page(s, 10, 8, 700, 256)
        s.text(28, 30, "spec.md", 16, True, NAVY, "start")
        s.text(142, 56, "節", 12, True, MUTED)
        s.text(350, 56, "内容", 12, True, MUTED)
        s.text(570, 56, "例", 12, True, MUTED)
        for i, (sec, desc, ex) in enumerate(SPEC_ROWS):
            y = 70 + i * 47
            s.label(24, y, 236, 40, sec, "gray", 13.5)
            s.text(350, y + 20, desc, 13, False, INK, lh=17, maxw=170)
            s.left(450, y + 20 - (len(ex) - 1) * 8, ex, 12, False, MUTED, lh=16, maxw=250)
    else:
        s = new("spec-structure", n, None, (400, 372))
        page(s, 10, 8, 380, 356)
        s.text(26, 30, "spec.md", 16, True, NAVY, "start")
        for i, (sec, desc, ex) in enumerate(SPEC_ROWS):
            y = 48 + i * 78
            s.box(22, y, 356, 70, "gray", rx=6)
            s.text(34, y + 16, sec, 13.5, True, INK, "start")
            s.text(34, y + 35, "".join(desc), 12.5, False, INK, "start")
            s.text(34, y + 54, "例：" + "".join(ex), 10.5, False, MUTED, "start", maxw=340)
    done(s)


def spec_review(n):
    # プロンプトに書かれていない点は、前提として補われるか、印を付けて残される
    if not n:
        s = new("spec-review", n, (720, 208), None)
        s.label(10, 52, 160, 70, ["プロンプトに", "書かれていない点"], "gray", 14, bold=False)
        s.arrow(174, 87, 216, 87, MUTED)
        s.label(220, 52, 140, 70, "AI エージェント", "ai", 15)
        s.arrow(364, 74, 426, 48, TEAL)
        s.arrow(364, 100, 426, 128, TEAL)
        s.label(430, 10, 280, 72, "妥当な前提を置く", "ai", 14.5, sub="Assumptions に書く", subsize=12.5)
        s.label(430, 96, 280, 72, "判断を人に残す", "amber", 14.5, sub="[NEEDS CLARIFICATION] の印を付ける", subsize=12.5)
        w = chip(s, 482, 190, "人", "navy", 12)
        s.text(482 + w + 8, 190, "この2か所を確認する", 13, False, INK, "start")
    else:
        s = new("spec-review", n, None, (400, 316))
        s.label(70, 8, 260, 44, "プロンプトに書かれていない点", "gray", 14, bold=False)
        s.arrow(200, 56, 200, 78, MUTED)
        s.label(110, 82, 180, 46, "AI エージェント", "ai", 15)
        s.arrow(160, 132, 110, 162, TEAL)
        s.arrow(240, 132, 290, 162, TEAL)
        s.label(10, 166, 185, 96, "妥当な前提を置く", "ai", 14, sub="Assumptions に書く", subsize=12)
        s.label(205, 166, 185, 96, "判断を人に残す", "amber", 14, sub=["[NEEDS CLARIFICATION]", "の印を付ける"], subsize=11)
        w = chip(s, 100, 292, "人", "navy", 12)
        s.text(100 + w + 8, 292, "この2か所を確認する", 13, False, INK, "start")
    done(s)



PLAN_FILES = ["plan.md", "research.md", "data-model.md", "contracts/", "quickstart.md"]


DRAFT_L = [("h", "やりたいこと"), ("i", "・電圧、電流、有効電力などを読み出す"), ("i", "・計測周期を読み出し、変更する"),
           ("i", "・例外応答と無応答を区別できる"), ("h", "対象外"), ("i", "・複数台の EM-300 との同時通信"),
           ("i", "・失敗したときの自動再試行")]
DRAFT_R = [("h", "ユーザーストーリー"), ("i", "US1 計測値の読み出し"), ("i", "US2 計測周期の読み出しと変更"),
           ("i", "US3 失敗原因の区別"), ("h", "機能要件（12件から抜粋）"), ("i", "FR-012 通信する EM-300 は1台"),
           ("i", "FR-011 自動で再試行しない")]


def draft_file(n):
    # 仕様案のファイルの項目が、spec.md のユーザーストーリーと機能要件になる
    def rows(s, x, ys, data, maxw):
        for y, (k, t) in zip(ys, data):
            if k == "h":
                s.text(x, y, t, 13.5, True, NAVY, "start", maxw=maxw)
            else:
                s.text(x, y, t, 13, False, INK, "start", maxw=maxw)
    if not n:
        s = new("draft-file", n, (720, 252), None)
        ys = [50, 78, 106, 134, 168, 196, 224]
        s.text(155, 14, "docs/em300-client-draft.md（仕様案）", 12.5, False, MUTED)
        page(s, 10, 28, 290, 216)
        rows(s, 26, ys, DRAFT_L, 262)
        s.text(565, 14, "spec.md", 12.5, False, MUTED)
        page(s, 420, 28, 290, 216)
        rows(s, 436, ys, DRAFT_R, 262)
        s.text(360, 50, "/speckit-specify", 12, True, TEAL_TX)
        for y, (k, _) in zip(ys, DRAFT_L):
            if k == "i":
                s.arrow(306, y, 414, y, TEAL, 1.8)
    else:
        s = new("draft-file", n, None, (400, 492))
        s.text(200, 14, "docs/em300-client-draft.md（仕様案）", 12.5, False, MUTED)
        page(s, 10, 28, 380, 196)
        rows(s, 26, [48, 74, 100, 126, 156, 182, 208], DRAFT_L, 350)
        s.arrow(200, 228, 200, 260, TEAL)
        s.text(210, 244, "/speckit-specify", 12, True, TEAL_TX, "start")
        s.text(200, 276, "spec.md", 12.5, False, MUTED)
        page(s, 10, 288, 380, 196)
        rows(s, 26, [308, 334, 360, 386, 416, 442, 468], DRAFT_R, 350)
    done(s)


SPLIT = [("機能 1", "接続と切断", "specs/001-em300-connect/", 20, 9),
         ("機能 2", "計測値の読み出し", "specs/002-em300-read-measurements/", 26, 33),
         ("機能 3", "計測周期の読み書き", "specs/003-em300-measurement-period/", 28, 52)]


def split(n):
    # 例のドライバを3つの機能に分け、1つずつ追加した結果。機能を追加するたびに、ドライバにできることが増える
    if not n:
        s = new("split", n, (720, 250), None)
        for i, (no, name, d, tasks, tests) in enumerate(SPLIT):
            x = 10 + i * 240
            s.box(x, 8, 220, 76, "gray")
            s.text(x + 110, 26, f"{no}　{name}", 14, True, INK, maxw=210)
            s.text(x + 110, 47, d, 10.5, False, MUTED, maxw=214)
            s.text(x + 110, 68, f"タスク {tasks}件", 12, False, INK)
            if i < 2:
                s.arrow(x + 222, 46, x + 238, 46, NAVY, 2)
            s.line(x + 110, 84, x + 110, 100, LIGHT, 1.5)
            s.text(x + 110, 110, "追加後のドライバ", 11.5, False, MUTED)
            for j in range(i + 1):
                y = 126 + j * 32
                s.label(x + 14, y, 192, 26, SPLIT[j][1], "ai" if j == i else "plain", 12.5, bold=(j == i), rx=6)
            s.text(x + 110, 236, f"テスト {tests}件、すべて成功", 12, False, INK)
    else:
        s = new("split", n, None, (400, 404))
        for i, (no, name, d, tasks, tests) in enumerate(SPLIT):
            y = 8 + i * 136
            s.box(10, y, 380, 50, "gray")
            s.text(22, y + 17, f"{no}　{name}", 14, True, INK, "start")
            s.text(378, y + 17, f"タスク {tasks}件", 12, False, INK, "end")
            s.text(22, y + 37, d, 10.5, False, MUTED, "start")
            s.text(10, y + 64, "追加後のドライバ", 11.5, False, MUTED, "start")
            for j in range(i + 1):
                s.label(10 + j * 128, y + 76, 124, 26, SPLIT[j][1], "ai" if j == i else "plain", 11.5, bold=(j == i), rx=6)
            s.text(10, y + 116, f"テスト {tests}件、すべて成功", 12, False, INK, "start")
            if i < 2:
                s.arrow(360, y + 106, 360, y + 132, NAVY, 2)
    done(s)


# ---------- 6章 ----------

def plan_io(n):
    # plan の入力（プロンプト、spec.md、constitution.md、既存のコード）と出力
    prompt = ["既存の tcp_port.h の抽象層の上に、", "src/modbus_client.h と .c として", "実装する。…"]
    if not n:
        s = new("plan-io", n, (720, 250), None)
        s.say(10, 8, 280, 98, prompt, 13, "人のプロンプト（実現方法）")
        s.file(10, 122, 134, 44, "spec.md", 13.5)
        s.file(156, 122, 134, 44, "constitution.md", 13)
        s.file(10, 178, 280, 52, "既存のコード", 13.5, sub="src/tcp_port.h、Makefile など")
        s.label(350, 90, 150, 70, "AI エージェント", "ai", 15, sub="/speckit-plan", subsize=12.5)
        s.arrow(294, 62, 346, 106, NAVY)
        s.arrow(294, 146, 346, 128, MUTED)
        s.arrow(294, 204, 346, 148, MUTED)
        s.text(352, 180, "読み込む", 12, False, INK, "start")
        s.arrow(504, 125, 546, 125, TEAL)
        s.text(525, 113, "作成", 12, False, TEAL_TX)
        s.box(550, 8, 160, 234, "outline", dash=True)
        s.text(630, 24, "specs/001-…/", 11.5, False, MUTED)
        for i, f in enumerate(PLAN_FILES):
            s.file(562, 38 + i * 40, 136, 33, f, 13)
    else:
        s = new("plan-io", n, None, (400, 500))
        s.say(10, 8, 380, 96, prompt, 13, "人のプロンプト（実現方法）")
        s.file(10, 114, 184, 42, "spec.md", 13.5)
        s.file(206, 114, 184, 42, "constitution.md", 13)
        s.file(10, 166, 380, 50, "既存のコード", 13.5, sub="src/tcp_port.h、Makefile など")
        s.arrow(200, 220, 200, 252, MUTED)
        s.text(210, 236, "読み込む", 12, False, INK, "start")
        s.label(110, 256, 180, 58, "AI エージェント", "ai", 15, sub="/speckit-plan", subsize=12.5)
        s.arrow(200, 318, 200, 346, TEAL)
        s.text(210, 332, "作成", 12, False, TEAL_TX, "start")
        s.box(10, 350, 380, 142, "outline", dash=True)
        s.text(200, 366, "specs/001-em300-modbus-client/", 11.5, False, MUTED)
        pos = [(22, 380), (142, 380), (262, 380), (82, 436), (202, 436)]
        for (x, y), f in zip(pos, PLAN_FILES):
            s.file(x, y, 116, 44, f, 12.5)
    done(s)


PLAN_ROWS = [(0, "specs/001-em300-modbus-client/", "d", "bold", None),
             (1, "spec.md", "f", "dim", None),
             (1, "plan.md", "f", None, "技術的な前提、ファイル構成"),
             (1, "research.md", "f", None, "設計の判断とその理由"),
             (1, "data-model.md", "f", None, "構造体と値の定義"),
             (1, "contracts/", "d", None, None),
             (2, "modbus_client_api.md", "f", None, "公開する関数の仕様"),
             (1, "quickstart.md", "f", None, "動作確認の手順")]


def plan_files(n):
    # plan が作成する文書と、その内容
    rows = [r[:4] for r in PLAN_ROWS]
    if not n:
        s = new("plan-files", n, (720, 276), None)
        ys = tree(s, 20, 24, rows, 33, 14.5)
        ends = {2: 136, 3: 168, 4: 186, 6: 262, 7: 180}
        for i, r in enumerate(PLAN_ROWS):
            if r[4]:
                s.line(ends[i] + 8, ys[i], 326, ys[i], LIGHT, 1.3, dash=True)
                s.label(330, ys[i] - 14, 380, 28, r[4], "gray", 13, bold=False)
    else:
        s = new("plan-files", n, None, (400, 330))
        ys = []
        y = 22
        for r in PLAN_ROWS:
            ys.append(y)
            y += 46 if r[4] else 30
        for i, (d, name, kind, look, note) in enumerate(PLAN_ROWS):
            if d > 0:
                pidx = max(j for j in range(i) if PLAN_ROWS[j][0] == d - 1)
                xv = 10 + (d - 1) * 20 + 7
                s.line(xv, ys[pidx] + 9, xv, ys[i], LIGHT, 1.3)
                s.line(xv, ys[i], 10 + d * 20 - 3, ys[i], LIGHT, 1.3)
            col = MUTED if look == "dim" else INK
            icon(s, 10 + d * 20, ys[i], kind, LIGHT if look == "dim" else MUTED)
            s.text(10 + d * 20 + 21, ys[i], name, 13.5, look == "bold", col, "start")
            if note:
                s.text(10 + d * 20 + 21, ys[i] + 18, note, 11.5, False, MUTED, "start", maxw=390 - (10 + d * 20 + 21))
        s.h = y
    done(s)


PLAN_REVIEW = [(["無応答の後に遅れて届く応答を、読み捨てるか、", "接続を閉じるか"], "接続を閉じる"),
               (["接続の待ち時間（仮に 3000 ms とした）"], "仮の値のまま進める"),
               (["仕様に分類のない送受信エラーの扱い", "（切断に含めた）"], "切断に含める")]


def plan_review(n):
    # plan の完了時に AI エージェントが報告した点と、人の判断
    if not n:
        s = new("plan-review", n, (720, 222), None)
        s.text(200, 16, "AI エージェントが報告した点", 13.5, True, TEAL_TX)
        s.text(580, 16, "人の判断", 13.5, True, NAVY)
        for i, (q, a) in enumerate(PLAN_REVIEW):
            y = 32 + i * 64
            s.box(10, y, 380, 54, "ai")
            s.text(24, y + 27 - (len(q) - 1) * 9, q[0], 13, False, INK, "start", maxw=356)
            if len(q) > 1:
                s.text(24, y + 36, q[1], 13, False, INK, "start", maxw=356)
            s.arrow(394, y + 27, 446, y + 27, NAVY)
            s.label(450, y, 260, 54, a, "white", 14)
    else:
        s = new("plan-review", n, None, (400, 408))
        for i, (q, a) in enumerate(PLAN_REVIEW):
            y = 8 + i * 134
            s.box(10, y, 380, 62, "ai")
            s.text(22, y + 12, "AI エージェントが報告した点", 10.5, True, TEAL_TX, "start")
            for j, line in enumerate(q):
                s.text(22, y + 31 + j * 17 + (0 if len(q) > 1 else 6), line, 12.5, False, INK, "start", maxw=360)
            s.arrow(200, y + 64, 200, y + 84, NAVY, 2)
            s.box(60, y + 88, 280, 36, "white")
            s.text(72, y + 106, "人の判断", 10.5, True, MUTED, "start")
            s.text(222, y + 106, a, 13.5, True, INK)
    done(s)


# ---------- 7章 ----------

PHASES = [("Setup", ["下準備"], "T001〜T005", False),
          ("Foundational", ["全体の前提"], "T006〜T008", False),
          ("US1", ["計測値の", "読み出し"], "T009〜T013", True),
          ("US2", ["計測周期の", "読み書き"], "T014〜T018", True),
          ("US3", ["失敗の原因の", "区別"], "T019〜T023", True),
          ("Polish", ["仕上げ"], "T024〜T027", False)]


def tasks_phases(n):
    # tasks.md のフェーズ。ユーザーストーリーごとに1フェーズ
    if not n:
        s = new("tasks-phases", n, (720, 150), None)
        s.path("M248 34 v-8 h342 v8", LIGHT, 1.5, arrow=False)
        s.text(419, 14, "ユーザーストーリーごとに1フェーズ", 12.5, True, MUTED)
        for i, (name, desc, rng, us) in enumerate(PHASES):
            x = 10 + i * 119
            s.box(x, 44, 104, 96, "aiwhite" if us else "gray")
            s.text(x + 52, 62, name, 13.5, True, TEAL_TX if us else INK)
            s.text(x + 52, 92, desc, 12, False, INK, lh=16)
            s.text(x + 52, 126, rng, 11, False, MUTED)
            if i < 5:
                s.arrow(x + 106, 92, x + 117, 92, MUTED, 1.6)
    else:
        s = new("tasks-phases", n, None, (400, 318))
        for i, (name, desc, rng, us) in enumerate(PHASES):
            y = 8 + i * 48
            s.box(10, y, 380, 40, "aiwhite" if us else "gray")
            s.text(24, y + 20, name, 13.5, True, TEAL_TX if us else INK, "start")
            s.text(130, y + 20, "".join(desc), 12.5, False, INK, "start")
            s.text(378, y + 20, rng, 11, False, MUTED, "end")
        s.box(10, 298, 16, 12, "aiwhite", rx=3)
        s.text(34, 304, "ユーザーストーリーごとに1フェーズ", 12, False, INK, "start")
    done(s)


CODE_ROWS = [("src/modbus_client.h", "新規"), ("src/modbus_client.c", "新規"), ("src/tcp_port.h ほか1ファイル", "変更"),
             ("tests/ の4ファイル", "新規"), ("Makefile", "変更")]
TASK_LINES = ["[X] T001 時刻の関数を宣言する", "[X] T002 時刻の関数を実装する", "　　…", "[X] T027 テストの不足を確認する"]


def implement_result(n):
    # implement は、tasks.md のタスクを順に実装し、完了したタスクに印を付ける
    if not n:
        s = new("implement-result", n, (720, 216), None)
        page(s, 10, 8, 246, 150)
        s.text(24, 28, "tasks.md", 14.5, True, NAVY, "start")
        s.left(24, 56, TASK_LINES, 12, False, INK, lh=22, maxw=224)
        s.text(133, 180, ["完了したタスクに、", "[X] が付く"], 12, False, MUTED, lh=16)
        s.label(292, 50, 140, 66, "AI エージェント", "ai", 14.5, sub="/speckit-implement", subsize=11.5)
        s.arrow(260, 83, 288, 83, MUTED)
        s.arrow(436, 83, 464, 83, TEAL)
        s.box(468, 8, 242, 200, "outline", dash=True)
        s.text(589, 26, "作成・変更されたコード", 12.5, True, MUTED)
        for i, (f, kind) in enumerate(CODE_ROWS):
            y = 52 + i * 27
            s.text(480, y, f, 11.5, False, INK, "start", maxw=176)
            chip(s, 660, y, kind, "ai" if kind == "新規" else "gray", 10.5)
        s.line(480, 180, 698, 180, GRAY_LN, 1)
        s.text(589, 194, "make test：成功", 12.5, True, TEAL_TX)
    else:
        s = new("implement-result", n, None, (400, 452))
        page(s, 10, 8, 380, 122)
        s.text(24, 28, "tasks.md", 14.5, True, NAVY, "start")
        s.left(24, 54, TASK_LINES, 12, False, INK, lh=20)
        s.text(378, 94, "完了したタスクに [X] が付く", 11, False, MUTED, "end")
        s.arrow(200, 134, 200, 158, MUTED)
        s.label(110, 162, 180, 58, "AI エージェント", "ai", 15, sub="/speckit-implement", subsize=12)
        s.arrow(200, 224, 200, 248, TEAL)
        s.box(10, 252, 380, 192, "outline", dash=True)
        s.text(200, 270, "作成・変更されたコード", 12.5, True, MUTED)
        for i, (f, kind) in enumerate(CODE_ROWS):
            y = 296 + i * 26
            s.text(24, y, f, 12, False, INK, "start")
            chip(s, 334, y, kind, "ai" if kind == "新規" else "gray", 10.5)
        s.line(24, 418, 376, 418, GRAY_LN, 1)
        s.text(200, 431, "make test：成功", 12.5, True, TEAL_TX)
    done(s)


LOOP = [("implement", "27件のタスクを実装", None, None),
        ("converge", "コードと文書を照合", "不足 1件", "amber"),
        ("tasks.md", "T028 を追記", None, None),
        ("implement", "T028 を実装", None, None),
        ("converge", "コードと文書を照合", "Converged", "ai")]


def converge_loop(n):
    # 不足がなくなるまで、implement と converge を繰り返す
    if not n:
        s = new("converge-loop", n, (720, 170), None)
        for i, (name, sub, res, st) in enumerate(LOOP):
            x = 10 + i * 145
            if name == "tasks.md":
                s.file(x, 34, 120, 62, name, 14, sub=sub)
            else:
                s.label(x, 34, 120, 62, name, "ai", 14.5, sub=sub, subsize=11)
            if i < 4:
                s.arrow(x + 123, 65, x + 142, 65, MUTED, 2)
            if res:
                s.text(x + 60, 16, "1回目" if i == 1 else "2回目", 12, True, MUTED)
                w = tw(res, 12, True) + 16
                s.line(x + 60, 96, x + 60, 110, LIGHT, 1.5)
                chip(s, x + 60 - w / 2, 121, res, st, 12)
        s.text(360, 154, "不足がなくなるまで、implement と converge を繰り返す", 13, False, INK)
    else:
        s = new("converge-loop", n, None, (400, 372))
        for i, (name, sub, res, st) in enumerate(LOOP):
            y = 8 + i * 66
            if name == "tasks.md":
                s.file(10, y, 200, 50, name, 14, sub=sub)
            else:
                s.label(10, y, 200, 50, name, "ai", 14.5, sub=sub, subsize=11.5)
            if i < 4:
                s.arrow(110, y + 52, 110, y + 64, MUTED, 1.8)
            if res:
                s.line(210, y + 25, 236, y + 25, LIGHT, 1.5)
                w = chip(s, 240, y + 25, res, st, 12)
                s.text(240 + w + 8, y + 25, "1回目" if i == 1 else "2回目", 12, True, MUTED, "start")
        s.text(200, 350, ["不足がなくなるまで、", "implement と converge を繰り返す"], 12.5, False, INK, lh=17)
    done(s)


def test_first(n):
    # ユーザーストーリーのフェーズの中で、テストのタスクが実装のタスクより前に置かれる
    steps = [("テストのタスク", "T009、T010", "先に作成し、失敗を確認する"),
             ("実装のタスク", "T011〜T013", "実装し、テストの成功を確認する")]
    if not n:
        s = new("test-first", n, (720, 118), None)
        s.box(10, 14, 120, 90, "aiwhite")
        s.text(70, 34, "US1", 13.5, True, TEAL_TX)
        s.text(70, 62, ["計測値の", "読み出し"], 12, False, INK, lh=16)
        s.text(70, 90, "T009〜T013", 11, False, MUTED)
        s.line(130, 59, 148, 59, LIGHT, 1.5)
        s.path("M160 20 h-12 V98 h12", LIGHT, 1.5, arrow=False)
        for i, (name, rng, note) in enumerate(steps):
            x = 172 + i * 280
            s.box(x, 20, 258, 78, "gray")
            s.text(x + 129, 40, name, 14, True, INK)
            s.text(x + 129, 60, rng, 11.5, False, MUTED)
            s.text(x + 129, 80, note, 12.5, False, INK, maxw=248)
            if i == 0:
                s.arrow(x + 260, 59, x + 278, 59, MUTED, 2)
    else:
        s = new("test-first", n, None, (400, 222))
        s.box(10, 8, 380, 40, "aiwhite")
        s.text(24, 28, "US1", 13.5, True, TEAL_TX, "start")
        s.text(70, 28, "計測値の読み出し", 12.5, False, INK, "start")
        s.text(378, 28, "T009〜T013", 11, False, MUTED, "end")
        s.line(24, 48, 24, 178, LIGHT, 1.5)
        for i, (name, rng, note) in enumerate(steps):
            y = 62 + i * 84
            s.line(24, y + 34, 40, y + 34, LIGHT, 1.5)
            s.box(40, y, 350, 68, "gray")
            s.text(54, y + 22, name, 14, True, INK, "start")
            s.text(378, y + 22, rng, 11.5, False, MUTED, "end")
            s.text(54, y + 46, note, 12.5, False, INK, "start", maxw=330)
            if i == 0:
                s.arrow(215, y + 70, 215, y + 82, MUTED, 1.8)
    done(s)


REWORK = [("作るものが違う", 0), ("実現方法が違う", 1), ("タスクの分け方が違う", 2), ("コードが文書と違う", 3)]
REWORK_COLS = [("spec.md", "仕様", None), ("plan.md", "計画", "plan"), ("tasks.md", "タスク", "tasks"), ("コード", None, "implement、converge")]


def rework(n):
    # 意図との違いに当たる文書を直し、それより後のコマンドをやり直す
    if not n:
        s = new("rework", n, (720, 276), None)
        xs, ws = [160, 294, 428, 562], [120, 120, 120, 150]
        s.text(10, 30, "意図との違い", 12.5, True, MUTED, "start")
        for j, (name, sub, _) in enumerate(REWORK_COLS):
            if sub:
                s.file(xs[j], 8, ws[j], 44, name, 13.5, sub=sub)
            else:
                s.label(xs[j], 8, ws[j], 44, name, "gray", 13.5)
        for i, (label, fix) in enumerate(REWORK):
            y = 66 + i * 46
            s.text(10, y + 18, label, 13.5, True, INK, "start", maxw=146)
            if fix < 3:
                s.label(xs[fix], y, ws[fix], 36, "直す", "amber", 13.5)
            for j in range(max(fix, 0) + (1 if fix < 3 else 0), 4):
                cmd = REWORK_COLS[j][2] if fix < 3 else "converge、implement"
                s.label(xs[j], y, ws[j], 36, cmd, "ai", 12.5)
                if j > fix:
                    s.arrow(xs[j - 1] + ws[j - 1] + 1, y + 18, xs[j] - 2, y + 18, MUTED, 1.6)
        s.box(190, 252, 18, 14, "amber", rx=3)
        s.text(216, 259, "人が直す文書", 12.5, False, INK, "start")
        s.box(380, 252, 18, 14, "ai", rx=3)
        s.text(406, 259, "やり直すコマンド", 12.5, False, INK, "start")
    else:
        s = new("rework", n, None, (400, 330))
        redo = ["plan → tasks → implement → converge", "tasks → implement → converge", "implement → converge", "converge → implement"]
        y = 8
        for i, (label, fix) in enumerate(REWORK):
            h = 78 if fix < 3 else 56
            s.box(10, y, 380, h, "gray")
            s.text(24, y + 19, label, 13.5, True, INK, "start")
            yy = y + 42
            if fix < 3:
                w = chip(s, 24, yy, "直す", "amber", 11.5)
                s.text(24 + w + 8, yy, REWORK_COLS[fix][0], 13, False, INK, "start")
                yy += 22
            w = chip(s, 24, yy, "やり直す", "ai", 11.5)
            s.text(24 + w + 8, yy, redo[i], 12.5, False, INK, "start", maxw=380 - 24 - w - 16)
            y += h + 8
    done(s)


# ---------- 8章 ----------

GATES = [("specify", None), ("clarify", ["仕様の", "あいまいな点"]), ("plan", None), ("checklist", ["要件の", "抜け"]),
         ("tasks", None), ("analyze", ["文書間の", "矛盾"]), ("implement", None), ("converge", None)]


def gates(n):
    # clarify、checklist、analyze の位置
    if not n:
        s = new("gates", n, (720, 160), None)
        w = chip(s, 10, 16, "任意", "amber", 11.5)
        s.text(10 + w + 8, 16, "確認のコマンド", 12.5, False, INK, "start")
        for i, (name, note) in enumerate(GATES):
            x = 8 + i * 90
            s.label(x, 40, 72, 46, name, "amber" if note else "ai", 12, dash=bool(note))
            if i < 7:
                s.arrow(x + 74, 63, x + 88, 63, MUTED, 1.5)
            if note:
                s.line(x + 36, 86, x + 36, 104, LIGHT, 1.5)
                s.text(x + 36, 126, note, 12, False, INK, lh=16)
    else:
        s = new("gates", n, None, (400, 432))
        w = chip(s, 10, 16, "任意", "amber", 11.5)
        s.text(10 + w + 8, 16, "確認のコマンド", 12.5, False, INK, "start")
        for i, (name, note) in enumerate(GATES):
            y = 36 + i * 50
            s.label(10, y, 150, 38, name, "amber" if note else "ai", 14, dash=bool(note))
            if i < 7:
                s.arrow(85, y + 40, 85, y + 48, MUTED, 1.5)
            if note:
                s.line(160, y + 19, 190, y + 19, LIGHT, 1.5)
                s.text(198, y + 19, "".join(note), 13, False, INK, "start")
    done(s)


def clarify_qa(n):
    # clarify の質問と回答で、spec.md の前提が具体的な値になる
    q = ["応答がないと判断するまでの", "待ち時間は、何ミリ秒にしますか？"]
    opts = ["A　300 ms", "B　500 ms（推奨）", "C　1000 ms"]
    before = ["無応答の待ち時間は、", "仕様の 200 ms に余裕を", "加えた固定値とする"]
    after = ["無応答の待ち時間は、", "500 ms の固定値とする"]
    if not n:
        s = new("clarify-qa", n, (720, 226), None)
        page(s, 10, 30, 196, 132)
        s.text(22, 50, "spec.md", 14, True, NAVY, "start")
        s.text(22, 76, "Assumptions", 12, True, MUTED, "start")
        s.left(22, 98, before, 12.5, False, INK, lh=19, maxw=176)
        s.arrow(210, 96, 240, 96, MUTED)
        s.box(244, 8, 232, 150, "ai")
        s.text(258, 26, "AI エージェントの質問", 11.5, True, TEAL_TX, "start")
        s.left(258, 50, q, 12.5, False, INK, lh=18, maxw=208)
        s.left(258, 94, opts, 12.5, False, INK, lh=19)
        s.arrow(330, 162, 330, 184, TEAL, 2)
        s.arrow(390, 184, 390, 162, NAVY, 2)
        s.label(290, 188, 140, 32, "人の回答：B", "white", 13.5)
        s.arrow(480, 96, 510, 96, TEAL)
        page(s, 514, 30, 196, 132)
        s.text(526, 50, "spec.md", 14, True, NAVY, "start")
        s.text(526, 76, "Assumptions", 12, True, MUTED, "start")
        s.left(526, 98, after, 12.5, True, TEAL_TX, lh=19, maxw=176)
        s.text(612, 180, "回答が反映される", 12, False, MUTED)
        s.text(108, 180, "clarify の前", 12, False, MUTED)
    else:
        s = new("clarify-qa", n, None, (400, 466))
        page(s, 10, 8, 380, 100)
        s.text(24, 28, "spec.md（clarify の前）", 14, True, NAVY, "start")
        s.text(24, 52, "Assumptions", 12, True, MUTED, "start")
        s.left(24, 72, ["無応答の待ち時間は、仕様の 200 ms に余裕を", "加えた固定値とする"], 12.5, False, INK, lh=18)
        s.arrow(200, 112, 200, 134, MUTED)
        s.box(10, 138, 380, 138, "ai")
        s.text(24, 156, "AI エージェントの質問", 11.5, True, TEAL_TX, "start")
        s.text(24, 180, "".join(q), 12, False, INK, "start", maxw=356)
        s.left(24, 206, opts, 12.5, False, INK, lh=20)
        s.arrow(170, 280, 170, 304, TEAL, 2)
        s.arrow(230, 304, 230, 280, NAVY, 2)
        s.label(120, 308, 160, 36, "人の回答：B", "white", 14)
        s.arrow(200, 348, 200, 372, TEAL)
        s.text(210, 360, "回答が反映される", 12, False, MUTED, "start")
        page(s, 10, 376, 380, 82)
        s.text(24, 396, "spec.md（clarify の後）", 14, True, NAVY, "start")
        s.text(24, 422, "Assumptions", 12, True, MUTED, "start")
        s.text(24, 444, "".join(after), 12.5, True, TEAL_TX, "start")
    done(s)


def checklist_target(n):
    # checklist は、コードではなく、要件の文を確認する
    b = ["応答が待ち時間内に得られない", "ときは、「応答なし」であること", "を知らせる"]
    c = ["500 ms の起点（要求の送信完了", "か、送信開始か）と終点が", "定義されているか"]
    a = ["要求の送信完了から 500 ms", "以内に応答の全体を受信できない", "ときは、「応答なし」であること", "を知らせる"]
    if not n:
        s = new("checklist-target", n, (720, 208), None)
        page(s, 10, 30, 212, 140)
        s.text(22, 50, "spec.md の要件 FR-010", 13, True, NAVY, "start")
        s.left(22, 78, b, 12.5, False, INK, lh=19, maxw=192)
        s.arrow(226, 100, 250, 100, MUTED)
        s.box(254, 30, 212, 140, "amber")
        s.text(266, 50, "チェック項目 CHK011", 13, True, "#7a4d0f", "start")
        s.left(266, 78, c, 12.5, False, INK, lh=19, maxw=192)
        s.text(266, 148, "→ 起点が書かれていない", 12, True, "#7a4d0f", "start")
        s.arrow(470, 100, 494, 100, NAVY)
        page(s, 498, 30, 212, 140)
        s.text(510, 50, "修正した FR-010", 13, True, NAVY, "start")
        s.left(510, 78, a, 12.5, False, INK, lh=19, maxw=194)
        s.text(360, 14, "要件の文を対象に、抜けとあいまいな点を確認する", 12.5, False, INK)
        s.text(482, 190, "人が方針を決め、修正を依頼", 12, False, MUTED)
    else:
        s = new("checklist-target", n, None, (400, 402))
        page(s, 10, 8, 380, 92)
        s.text(24, 28, "spec.md の要件 FR-010", 13.5, True, NAVY, "start")
        s.left(24, 54, ["応答が待ち時間内に得られないときは、", "「応答なし」であることを知らせる"], 12.5, False, INK, lh=19)
        s.arrow(200, 104, 200, 126, MUTED)
        s.box(10, 130, 380, 116, "amber")
        s.text(24, 150, "チェック項目 CHK011", 13.5, True, "#7a4d0f", "start")
        s.left(24, 176, ["500 ms の起点（要求の送信完了か、送信開始か）", "と終点が定義されているか"], 12.5, False, INK, lh=19, maxw=360)
        s.text(24, 226, "→ 起点が書かれていない", 12, True, "#7a4d0f", "start")
        s.arrow(200, 250, 200, 282, NAVY)
        s.text(210, 266, "人が方針を決め、修正を依頼", 12, False, MUTED, "start")
        page(s, 10, 286, 380, 108)
        s.text(24, 306, "修正した FR-010", 13.5, True, NAVY, "start")
        s.left(24, 334, ["要求の送信完了から 500 ms 以内に", "応答の全体を受信できないときは、", "「応答なし」であることを知らせる"], 12.5, False, INK, lh=19)
    done(s)


REPORT = [("F1", "HIGH", ["T008 が、後の T011 で作成する", "関数を使っている"]),
          ("F5", "MEDIUM", ["応答の長さの上限が、plan.md と", "data-model.md で違う"])]


def analyze_scope(n):
    # analyze は、spec.md、plan.md、tasks.md を照合し、指摘を報告する。ファイルは変更しない
    def dline(x1, y1, x2, y2):
        s.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{MUTED}" stroke-width="2" marker-start="url(#arrow-gray-s)" marker-end="url(#arrow-gray)"/>')
    if not n:
        s = new("analyze-scope", n, (720, 226), None)
        s.box(10, 8, 300, 210, "outline", dash=True)
        s.text(160, 26, "照合する文書", 12.5, True, MUTED)
        s.file(100, 42, 120, 44, "spec.md", 14)
        s.file(24, 150, 120, 44, "plan.md", 14)
        s.file(176, 150, 120, 44, "tasks.md", 14)
        s.line(128, 90, 92, 146, MUTED, 2)
        s.line(192, 90, 228, 146, MUTED, 2)
        s.line(148, 172, 172, 172, MUTED, 2)
        s.text(160, 122, "矛盾と抜け", 12.5, False, INK)
        s.arrow(314, 113, 338, 113, MUTED)
        s.label(342, 80, 130, 66, "AI エージェント", "ai", 14, sub="/speckit-analyze", subsize=11.5)
        s.text(407, 166, ["ファイルは", "変更しない"], 12, True, MUTED, lh=16)
        s.arrow(476, 113, 500, 113, TEAL)
        page(s, 504, 8, 206, 210)
        s.text(516, 28, "分析のレポート", 14, True, NAVY, "start")
        s.text(516, 54, "指摘 12件", 13.5, True, INK, "start")
        s.text(516, 74, "HIGH 1、MEDIUM 5、LOW 6", 11.5, False, MUTED, "start")
        for i, (fid, sev, lines) in enumerate(REPORT):
            y = 100 + i * 60
            s.text(516, y, f"{fid}（{sev}）", 12, True, INK, "start")
            s.left(516, y + 18, lines, 11.5, False, INK, lh=16, maxw=186)
    else:
        s = new("analyze-scope", n, None, (400, 474))
        s.box(10, 8, 380, 150, "outline", dash=True)
        s.text(200, 26, "照合する文書", 12.5, True, MUTED)
        s.file(140, 40, 120, 40, "spec.md", 14)
        s.file(40, 106, 120, 40, "plan.md", 14)
        s.file(240, 106, 120, 40, "tasks.md", 14)
        s.line(170, 84, 126, 102, MUTED, 2)
        s.line(230, 84, 274, 102, MUTED, 2)
        s.line(164, 126, 236, 126, MUTED, 2)
        s.text(200, 100, "矛盾と抜け", 12, False, INK)
        s.arrow(200, 162, 200, 186, MUTED)
        s.label(110, 190, 180, 58, "AI エージェント", "ai", 15, sub="/speckit-analyze", subsize=12)
        s.text(302, 219, ["ファイルは", "変更しない"], 12, True, MUTED, "start", lh=16)
        s.arrow(200, 252, 200, 276, TEAL)
        page(s, 10, 280, 380, 186)
        s.text(24, 300, "分析のレポート", 14, True, NAVY, "start")
        s.text(24, 326, "指摘 12件（HIGH 1、MEDIUM 5、LOW 6）", 13, True, INK, "start")
        for i, (fid, sev, lines) in enumerate(REPORT):
            y = 356 + i * 54
            s.text(24, y, f"{fid}（{sev}）", 12, True, INK, "start")
            s.text(24, y + 20, " ".join(lines) if fid == "F5" else "".join(lines), 11.5, False, INK, "start", maxw=356)
    done(s)


# ---------- 9章 ----------

GATE_STD = [("文書のあいまいな点、抜け、矛盾", "clarify、checklist、analyze"),
            ("計画が原則に合っているか", "plan（Constitution Check）"),
            ("コードが文書どおりか", "converge")]
GATE_ADD = [("テスト", "求めたときだけ、タスクになる"),
            ("ビルド確認、lint、静的解析", "実行するコマンドがない"),
            ("コードレビュー", "実行するコマンドがない")]


def gate_support(n):
    # 品質ゲートのうち、Spec Kit の標準のコマンドが確認するものと、追加が必要なもの
    groups = [("標準のコマンドが確認する", GATE_STD, "ai", TEAL_TX), ("追加が必要", GATE_ADD, "amber", "#7a4d0f")]
    if not n:
        s = new("gate-support", n, (720, 276), None)
        for g, (title, rows, style, col) in enumerate(groups):
            y = 8 + g * 136
            s.box(10, y, 700, 126, style)
            s.text(26, y + 20, title, 13.5, True, col, "start")
            for i, (what, how) in enumerate(rows):
                yy = y + 36 + i * 29
                s.box(22, yy, 676, 25, "plain", rx=5)
                s.text(36, yy + 12.5, what, 13, False, INK, "start", maxw=300)
                s.text(370, yy + 12.5, how, 13, g == 0, INK, "start", maxw=320)
    else:
        s = new("gate-support", n, None, (400, 392))
        for g, (title, rows, style, col) in enumerate(groups):
            y = 8 + g * 194
            s.box(10, y, 380, 184, style)
            s.text(24, y + 20, title, 13.5, True, col, "start")
            for i, (what, how) in enumerate(rows):
                yy = y + 36 + i * 48
                s.box(20, yy, 360, 44, "plain", rx=5)
                s.text(32, yy + 14, what, 13, False, INK, "start", maxw=340)
                s.text(32, yy + 32, how, 12, g == 0, MUTED if g else TEAL_TX, "start", maxw=340)
    done(s)


# plan で決めたテストの種類と、tasks.md に作成されたテストのタスク（US1）。1行目は資料の例、2行目は結合テストも求めた実行
TEST_KINDS = [
    ("単体テスト", "tcp_port.h のスタブを使う", [("単体テスト", "T009、T010")]),
    ("単体テストと結合テスト", "結合テストは、模擬サーバーと実際に通信する", [("単体テスト", "T006、T007"), ("結合テスト", "T008")]),
    ("単体テストと E2E テスト", "E2E テストは、実行ファイルを起動して確認する", [("単体テスト", "T009、T010"), ("E2E テスト", "T011")]),
]


def test_kinds(n):
    # テストの種類は Spec Kit では決まっておらず、plan で決めた種類のテストがタスクになる
    if not n:
        s = new("test-kinds", n, (720, 250), None)
        s.text(10, 18, "plan で決めたテスト", 12.5, True, MUTED, "start")
        s.text(364, 18, "tasks.md に作成されたテストのタスク（US1）", 12.5, True, MUTED, "start")
        for r, (name, sub, tasks) in enumerate(TEST_KINDS):
            y = 34 + r * 72
            s.label(10, y, 310, 60, name, "gray", 14.5, sub=sub, subsize=12)
            s.arrow(322, y + 30, 358, y + 30, TEAL, 2)
            for i, (kind, ids) in enumerate(tasks):
                s.label(364 + i * 176, y, 166, 60, kind, "aiwhite", 14, sub=ids, subsize=12.5)
    else:
        s = new("test-kinds", n, None, (400, 474))
        for r, (name, sub, tasks) in enumerate(TEST_KINDS):
            y = 8 + r * 156
            s.text(10, y + 10, "plan で決めたテスト", 12, True, MUTED, "start")
            s.label(10, y + 22, 380, 52, name, "gray", 14, sub=sub, subsize=12)
            s.arrow(40, y + 76, 40, y + 92, TEAL, 2)
            s.text(56, y + 84, "tasks.md に作成されたテストのタスク（US1）", 12, True, MUTED, "start")
            for i, (kind, ids) in enumerate(tasks):
                s.label(10 + i * 195, y + 96, 185, 50, kind, "aiwhite", 13.5, sub=ids, subsize=12)
    done(s)


GATE_CHAIN = [("constitution.md", "f", ["原則 VI「テストを先に書く」と、VII「変更を終える前に", "make test と make lint」を追加した"]),
              ("plan.md", "f", ["Constitution Check に、VI と VII をタスクで守ると書かれた"]),
              ("tasks.md", "f", ["テストのタスクが実装のタスクの前に置かれ、最後に", "make test（T024）と make lint（T025）のタスクが入った"]),
              ("implement", "c", ["テストを先に作成し、92件の失敗を確認してから実装した。", "make test と make lint は成功した"]),
              ("converge", "c", ["原則 I〜VII への適合を確認した"])]
GATE_CHAIN_N = [["原則 VI「テストを先に書く」と、", "VII「変更を終える前に make test と", "make lint」を追加した"],
                ["Constitution Check に、VI と VII を", "タスクで守ると書かれた"],
                ["テストのタスクが実装のタスクの前に", "置かれ、最後に make test（T024）と", "make lint（T025）のタスクが入った"],
                ["テストを先に作成し、92件の失敗を", "確認してから実装した。make test と", "make lint は成功した"],
                ["原則 I〜VII への適合を確認した"]]


def gate_constitution(n):
    # テストの先行と、make test・make lint の実行を constitution の原則にした例。原則が、plan、tasks、implement、converge に引き継がれる
    if not n:
        s = new("gate-constitution", n, (720, 300), None)
        for i, (name, kind, lines) in enumerate(GATE_CHAIN):
            y = 8 + i * 60
            if kind == "f":
                s.file(10, y, 170, 44, name, 14)
            else:
                s.label(10, y, 170, 44, name, "ai", 14)
            s.left(200, y + 22 - (len(lines) - 1) * 10, lines, 13, lh=20, maxw=510)
            if i < 4:
                s.arrow(95, y + 46, 95, y + 58, MUTED, 1.8)
    else:
        s = new("gate-constitution", n, None, (400, 430))
        for i, (name, kind, _) in enumerate(GATE_CHAIN):
            y = 8 + i * 86
            lines = GATE_CHAIN_N[i]
            if kind == "f":
                s.file(10, y + 14, 132, 40, name, 12.5)
            else:
                s.label(10, y + 14, 132, 40, name, "ai", 13)
            s.left(154, y + 34 - (len(lines) - 1) * 9.5, lines, 12.5, lh=19, maxw=240)
            if i < 4:
                s.arrow(76, y + 58, 76, y + 96, MUTED, 1.8)
    done(s)


def gate_pr(n):
    # converge の後はプルリクエストを作成する。CI とコードレビューは、Spec Kit のコマンドの外で、プルリクエストで行う
    if not n:
        s = new("gate-pr", n, (720, 150), None)
        s.box(10, 8, 300, 134, "outline", dash=True)
        s.text(160, 28, "Spec Kit のコマンド", 12.5, False, MUTED)
        s.label(26, 58, 122, 50, "implement", "ai", 14)
        s.arrow(150, 83, 170, 83, TEAL, 2)
        s.label(174, 58, 122, 50, "converge", "ai", 14)
        s.arrow(312, 83, 346, 83, NAVY)
        s.box(350, 8, 360, 134, "gray")
        s.text(530, 28, "プルリクエスト", 14, True, NAVY)
        s.label(366, 48, 160, 80, "CI", "white", 14.5, sub=["ビルド、テスト、", "静的解析"], subsize=12)
        s.label(536, 48, 160, 80, "コードレビュー", "white", 14.5, sub=["人、AI"], subsize=12)
    else:
        s = new("gate-pr", n, None, (400, 274))
        s.box(10, 8, 380, 96, "outline", dash=True)
        s.text(200, 26, "Spec Kit のコマンド", 12.5, False, MUTED)
        s.label(30, 44, 150, 46, "implement", "ai", 14)
        s.arrow(182, 67, 216, 67, TEAL, 2)
        s.label(220, 44, 150, 46, "converge", "ai", 14)
        s.arrow(200, 106, 200, 128, NAVY)
        s.box(10, 132, 380, 134, "gray")
        s.text(200, 152, "プルリクエスト", 14, True, NAVY)
        s.label(24, 172, 170, 80, "CI", "white", 14.5, sub=["ビルド、テスト、", "静的解析"], subsize=12)
        s.label(206, 172, 170, 80, "コードレビュー", "white", 14.5, sub=["人、AI"], subsize=12)
    done(s)


# ---------- 10章（テンプレート） ----------

TEMPLATE_ROWS = [("constitution-template.md", "constitution", "constitution.md"),
                 ("spec-template.md", "specify", "spec.md"),
                 ("plan-template.md", "plan", "plan.md"),
                 ("tasks-template.md", "tasks", "tasks.md"),
                 ("checklist-template.md", "checklist", "checklists/ のチェックリスト")]


def templates_map(n):
    # 5つのテンプレートと、それをひな形にするコマンド、作成される文書
    if not n:
        s = new("templates-map", n, (720, 282), None)
        s.text(135, 20, ".specify/templates/ のテンプレート", 12.5, True, MUTED)
        s.text(370, 20, "コマンド", 12.5, True, MUTED)
        s.text(595, 20, "作成される文書", 12.5, True, MUTED)
        for i, (tpl, cmd, doc) in enumerate(TEMPLATE_ROWS):
            y = 38 + i * 48
            s.file(20, y, 230, 38, tpl, 14, "gray")
            s.arrow(256, y + 19, 296, y + 19)
            s.label(300, y, 140, 38, cmd, "ai", 14.5)
            s.arrow(446, y + 19, 486, y + 19, TEAL)
            s.file(490, y, 210, 38, doc, 13.5)
    else:
        s = new("templates-map", n, None, (400, 318))
        for i, (tpl, cmd, doc) in enumerate(TEMPLATE_ROWS):
            y = 10 + i * 61
            s.file(10, y, 380, 30, tpl, 13.5, "gray")
            s.arrow(40, y + 31, 40, y + 53, TEAL, 2)
            chip(s, 56, y + 42, cmd, "ai", 12)
            s.text(66 + tw(cmd, 12, True) + 16, y + 42, "が " + doc + " を作成", 12.5, False, INK, "start", maxw=250)
        s.h = 10 + 5 * 61
    done(s)


TEMPLATE_PAGES = {
    "tpl-constitution": ("constitution-template.md", [
        ("Core Principles", "原則の名前と説明（5つ分）", False),
        ("名前を自由に付ける節（2つ分）", "追加の制約、開発の進め方など", False),
        ("Governance", "改訂の手順など、constitution の扱い", False),
        ("Version の行", "バージョン、制定日、最終改訂日", False)]),
    "tpl-spec": ("spec-template.md", [
        ("User Scenarios & Testing", "ユーザーストーリー、Edge Cases", True),
        ("Requirements", "Functional Requirements、Key Entities", True),
        ("Success Criteria", "Measurable Outcomes", True),
        ("Assumptions", "AI エージェントが置いた前提", False)]),
    "tpl-plan": ("plan-template.md", [
        ("Summary", "主な要件と実現方法の要約", False),
        ("Technical Context", "言語、依存ライブラリ、テストなどの技術的な前提", False),
        ("Constitution Check", "constitution の原則ごとの確認結果", False),
        ("Project Structure", "機能の文書の一覧と、ソースコードのフォルダ構成", False),
        ("Complexity Tracking", "原則に違反する点とその理由（違反があるときだけ）", False)]),
    "tpl-tasks": ("tasks-template.md", [
        ("Format", "タスクの書式", False),
        ("Path Conventions", "フォルダ構成ごとのパスの書き方", False),
        ("Phase 1: Setup", "下準備のタスク", False),
        ("Phase 2: Foundational", "すべてのユーザーストーリーの前提になるタスク", False),
        ("Phase 3 以降: User Story", "ユーザーストーリーごとの、テストのタスクと実装のタスク", False),
        ("最後の Phase: Polish", "複数のユーザーストーリーにまたがる仕上げのタスク", False),
        ("Dependencies & Execution Order", "フェーズとタスクの依存関係", False),
        ("Parallel Example", "並行して実行できるタスクの例", False),
        ("Implementation Strategy", "ユーザーストーリーを実装する順序", False),
        ("Notes", "書式の補足", False)]),
    "tpl-checklist": ("checklist-template.md", [
        ("冒頭", "チェックリストの目的、作成日、対象の機能", False),
        ("Review Ownership、Marker Semantics", "チェックを付ける人と、印の意味", False),
        ("分類ごとの節", "CHK001 から番号を付けたチェック項目", False),
        ("Notes", "チェックの付け方の補足", False)]),
}


def template_page(key, n):
    # テンプレートの節と、書かれる内容
    title, rows = TEMPLATE_PAGES[key]
    if not n:
        rh = 38
        s = new(key, n, (720, 62 + len(rows) * rh), None)
        page(s, 10, 8, 700, 46 + len(rows) * rh)
        s.text(28, 30, title, 16, True, NAVY, "start")
        for i, (sec, desc, must) in enumerate(rows):
            y = 48 + i * rh
            s.label(24, y, 264, 31, sec, "gray", 13)
            s.text(304, y + 15.5, desc, 13.5, False, INK, "start", maxw=330 if must else 390)
            if must:
                chip(s, 648, y + 15.5, "必須", "ai", 12)
    else:
        rh = 56
        s = new(key, n, None, (400, 58 + len(rows) * rh))
        page(s, 10, 8, 380, 42 + len(rows) * rh)
        s.text(26, 30, title, 15.5, True, NAVY, "start")
        for i, (sec, desc, must) in enumerate(rows):
            y = 46 + i * rh
            s.box(22, y, 356, 49, "gray", rx=6)
            s.text(34, y + 16, sec, 13, True, INK, "start", maxw=290 if must else 336)
            s.text(34, y + 35, desc, 12, False, INK, "start", maxw=338)
            if must:
                chip(s, 328, y + 16, "必須", "ai", 11.5)
    done(s)


def _tpl(key):
    def f(n):
        template_page(key, n)
    f.__name__ = key.replace("-", "_")
    return f


TPL_FIGS = [_tpl(k) for k in TEMPLATE_PAGES]


# ---------- 11章、12章 ----------

COMMITS = [("Spec Kit を導入", ".github/skills/、.specify/", "d"),
           ("constitution を作成", "constitution.md", "d"),
           ("spec を作成", "spec.md、checklists/requirements.md", "d"),
           ("clarify の回答を spec に反映", "spec.md", "d"),
           ("plan を作成", "plan.md、research.md など5ファイル", "d"),
           ("checklist を作成", "checklists/communication-errors.md", "d"),
           ("checklist の指摘を spec と plan に反映", "spec.md、plan.md など7ファイル", "d"),
           ("tasks を作成", "tasks.md", "d"),
           ("analyze の指摘を反映", "tasks.md、plan.md など5ファイル", "d"),
           ("Modbus TCP クライアントを実装", "src/、tests/、Makefile、tasks.md", "c"),
           ("converge が T028 を追記", "tasks.md", "d"),
           ("T028 を実装", "src/、tests/、tasks.md", "c")]


EXT_ROWS = [(0, "meter-gateway/", "d", "bold"),
            (1, ".github/skills/", "d", None),
            (2, "speckit-git-feature/", "d", "new"),
            (2, "speckit-git-commit/", "d", "new"),
            (2, "…（ほか3個）", "-", "new"),
            (2, "speckit-specify/ など", "d", "dim"),
            (1, ".specify/", "d", None),
            (2, "extensions/git/", "d", "new"),
            (2, "extensions.yml", "f", "new")]


def ext_install(n):
    # 拡張機能をインストールすると、コマンドはスキルとして、フックは extensions.yml に追加される。git の拡張機能の例
    if not n:
        s = new("ext-install", n, (720, 300), None)
        s.label(10, 112, 190, 60, ["specify extension", "add git"], "gray", 14.5, bold=False)
        s.arrow(204, 142, 236, 142)
        ys = tree(s, 246, 22, EXT_ROWS, 29, 14)
        brace(s, 450, ys[2] - 10, ys[4] + 10, color=TEAL)
        s.line(458, ys[3], 486, ys[3], TEAL, 1.3)
        s.label(490, ys[3] - 26, 220, 52, "追加：コマンド 5個", "ai", 14, sub="/speckit-git-feature など", subsize=12)
        s.line(438, ys[7], 486, ys[7], TEAL, 1.3)
        s.label(490, ys[7] - 30, 220, 36, "追加：拡張機能のファイル", "ai", 13.5)
        s.line(430, ys[8], 486, ys[8], TEAL, 1.3)
        s.label(490, ys[8] - 14, 220, 52, "追加：フックの登録", "ai", 13.5, sub="specify の前にブランチを作成、など", subsize=11.5)
    else:
        s = new("ext-install", n, None, (400, 340))
        s.label(10, 8, 380, 40, "specify extension add git", "gray", 14, bold=False)
        s.arrow(200, 50, 200, 66)
        ys = tree(s, 10, 86, EXT_ROWS, 28, 13.5, 20)
        chip(s, 232, ys[3], "追加：コマンド 5個", "ai")
        chip(s, 196, ys[7], "追加：拡張機能のファイル", "ai")
        chip(s, 196, ys[8], "追加：フックの登録", "ai")
        s.h = ys[8] + 22
    done(s)


def ext_catalogs(n):
    # 公式のカタログの拡張機能は名前でインストールでき、コミュニティのカタログの拡張機能は、コードを確認してから URL でインストールする
    rows = [("公式のカタログ", "5件。specify CLI に同梱", None, ["specify extension add git"]),
            ("コミュニティのカタログ", "219件。コードは審査されていない", "コードを確認する",
             ["specify extension add v-model", "--from アーカイブの URL"])]
    if not n:
        s = new("ext-catalogs", n, (720, 162), None)
        for i, (name, sub, check, cmd) in enumerate(rows):
            y = 10 + i * 82
            s.label(10, y, 210, 62, name, "gray", 14.5, sub=sub, subsize=12)
            if check:
                s.arrow(222, y + 31, 248, y + 31)
                s.label(252, y + 6, 130, 50, check, "human", 14)
                s.arrow(384, y + 31, 410, y + 31)
            else:
                s.arrow(222, y + 31, 410, y + 31)
            s.label(414, y, 296, 62, cmd, "aiwhite", 13.5, bold=False, color=INK)
    else:
        s = new("ext-catalogs", n, None, (400, 400))
        y = 8
        for name, sub, check, cmd in rows:
            s.label(10, y, 380, 56, name, "gray", 14, sub=sub, subsize=12)
            y += 58
            if check:
                s.arrow(200, y, 200, y + 18)
                y += 22
                s.label(110, y, 180, 44, check, "human", 14)
                y += 46
            s.arrow(200, y, 200, y + 18)
            y += 22
            h = 40 if len(cmd) == 1 else 58
            s.label(10, y, 380, h, cmd, "aiwhite", 13.5, bold=False, color=INK)
            y += h + 26
        s.h = y - 18
    done(s)


def ext_own(n):
    # extension.yml とコマンドのファイルで、implement の後にコードレビューを実行する拡張機能を作成した。実行した結果
    rows = [(0, "review/", "d", "bold"), (1, "extension.yml", "f", None), (1, "commands/", "d", None), (2, "run.md", "f", None)]
    notes = {1: "コマンドとフックを定義", 3: "レビューの手順"}
    if not n:
        s = new("ext-own", n, (720, 256), None)
        s.text(10, 16, "作成した拡張機能", 12.5, True, MUTED, "start")
        ys = tree(s, 14, 50, rows, 32, 14)
        for i, t in notes.items():
            s.line(166 if i == 1 else 134, ys[i], 186, ys[i], LIGHT, 1.3)
            s.text(192, ys[i], t, 13, False, MUTED, "start")
        s.arrow(336, 132, 388, 132)
        x0, y0 = 400, 0
        s.text(x0, 16, "--dev でインストールし、implement を実行した結果", 12.5, True, MUTED, "start")
    else:
        s = new("ext-own", n, None, (400, 420))
        s.text(10, 16, "作成した拡張機能", 12.5, True, MUTED, "start")
        ys = tree(s, 14, 48, rows, 30, 13.5, 20)
        for i, t in notes.items():
            s.line(160 if i == 1 else 128, ys[i], 178, ys[i], LIGHT, 1.3)
            s.text(184, ys[i], t, 12.5, False, MUTED, "start")
        x0, y0 = 50, 168
        s.text(10, y0 + 16, "--dev でインストールし、implement を実行した結果", 12.5, True, MUTED, "start")
    w = 300
    cx = x0 + w / 2
    s.label(x0, y0 + 32, w, 44, "/speckit-implement", "ai", 14)
    s.arrow(cx, y0 + 78, cx, y0 + 110)
    s.text(cx + 12, y0 + 94, "after_implement のフック", 12.5, False, MUTED, "start")
    s.label(x0, y0 + 114, w, 52, "/speckit-review-run", "ai", 14, sub="拡張機能のコマンド", subsize=12)
    s.arrow(cx, y0 + 168, cx, y0 + 196)
    s.file(cx - 80, y0 + 200, 160, 48, "review.md", 14, sub="指摘 LOW 2件")
    done(s)


def commits(n):
    # 例のコミットの履歴。コマンドごとにコミットした
    def dot(x, y, kind):
        col = NAVY if kind == "c" else TEAL
        s.add(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
    if not n:
        s = new("commits", n, (720, 386), None)
        s.text(44, 16, "コミット", 12, True, MUTED, "start")
        s.text(380, 16, "変更されたファイル", 12, True, MUTED, "start")
        s.line(24, 40, 24, 40 + 11 * 27, LIGHT, 2)
        for i, (msg, files, kind) in enumerate(COMMITS):
            y = 40 + i * 27
            dot(24, y, kind)
            s.text(44, y, msg, 13.5, kind == "c", INK, "start", maxw=326)
            s.text(380, y, files, 12.5, False, MUTED, "start", maxw=330)
        dot(200, 370, "d")
        s.text(214, 370, "文書の変更", 12.5, False, INK, "start")
        dot(360, 370, "c")
        s.text(374, 370, "コードの変更", 12.5, False, INK, "start")
    else:
        s = new("commits", n, None, (400, 536))
        s.line(20, 20, 20, 20 + 11 * 41, LIGHT, 2)
        for i, (msg, files, kind) in enumerate(COMMITS):
            y = 20 + i * 41
            dot(20, y, kind)
            s.text(38, y, msg, 13, kind == "c", INK, "start", maxw=354)
            s.text(38, y + 17, files, 11.5, False, MUTED, "start", maxw=354)
        dot(70, 520, "d")
        s.text(84, 520, "文書の変更", 12.5, False, INK, "start")
        dot(220, 520, "c")
        s.text(234, 520, "コードの変更", 12.5, False, INK, "start")
    done(s)


def pr_review(n):
    # プルリクエストに、文書とコードを一緒に入れる
    docs = "spec.md、plan.md、tasks.md など"
    code = "src/、tests/、Makefile"
    if not n:
        s = new("pr-review", n, (720, 216), None)
        s.label(10, 78, 120, 60, "レビュアー", "human", 15)
        s.box(300, 8, 410, 200, "white")
        s.text(505, 28, "プルリクエスト", 15, True, NAVY)
        s.label(316, 44, 378, 70, "文書", "gray", 14.5, sub=docs, subsize=12.5)
        s.label(316, 124, 378, 70, "コード", "gray", 14.5, sub=code, subsize=12.5)
        s.arrow(134, 96, 312, 80, NAVY)
        s.text(216, 70, "意図と設計を確認", 12.5, False, INK)
        s.arrow(134, 120, 312, 158, NAVY)
        s.text(216, 158, "実装を確認", 12.5, False, INK)
    else:
        s = new("pr-review", n, None, (400, 300))
        s.label(130, 8, 140, 44, "レビュアー", "human", 15)
        s.arrow(150, 56, 110, 126, NAVY)
        s.arrow(250, 56, 290, 126, NAVY)
        s.text(118, 84, ["意図と設計", "を確認"], 12, False, INK, "end", lh=16)
        s.text(282, 84, ["実装を", "確認"], 12, False, INK, "start", lh=16)
        s.box(10, 104, 380, 188, "white")
        s.text(200, 118, "プルリクエスト", 14.5, True, NAVY)
        s.label(22, 130, 174, 150, "文書", "gray", 14.5, sub=["spec.md、", "plan.md、", "tasks.md など"], subsize=12.5)
        s.label(204, 130, 174, 150, "コード", "gray", 14.5, sub=["src/、tests/、", "Makefile"], subsize=12.5)
    done(s)


# 仕様の変更の2つの進め方と、例のプロジェクトで実行した結果（待ち時間を、500 ms の固定値から、指定できる値に変更）
CHANGE = [
    ("新しい機能のフォルダに書く", "Flow-forward spec", "specify", "ai",
     [("specs/001-em300-modbus-client/", None, ["変更されない"]),
      ("specs/002-configurable-response-timeout/", "new", ["新しく作成される（8ファイル、タスク16件）"])],
     "001 と 002 の spec.md に分かれる"),
    ("既存の文書を直す", "Living spec", "spec.md を直す", "amber",
     [("specs/001-em300-modbus-client/", "new",
       ["spec.md の要件を変更し、FR-019 を追加", "plan.md など5ファイルを更新", "tasks.md に T029〜T035 を追記"])],
     "001 の spec.md にまとまる"),
]


def spec_change(n):
    # リリース後に仕様を変更するときの2つの進め方。変更を書く場所が違い、その後のコマンドの順は同じ
    rest = ["plan", "tasks", "implement", "converge"]
    if not n:
        s = new("spec-change", n, (720, 370), None)
        y = 8
        for title, model, first, fstyle, rows, note in CHANGE:
            h = 84 + sum(20 * len(r[2]) + 8 for r in rows) + 26
            s.box(10, y, 700, h, "outline")
            s.text(24, y + 20, title, 14.5, True, INK, "start")
            chip(s, 24 + tw(title, 14.5, True) + 12, y + 20, model, "gray")
            for i, c in enumerate([first] + rest):
                x = 24 + i * 122
                s.label(x, y + 36, 108, 36, c, fstyle if i == 0 else "ai", 12.5 if fstyle == "amber" and i == 0 else 13.5)
                if i < 4:
                    s.arrow(x + 109, y + 54, x + 120, y + 54, TEAL, 2)
            yy = y + 84
            for path, look, lines in rows:
                col, ic, fill = (TEAL_TX, TEAL, TEAL_BG) if look == "new" else (INK, MUTED, "#ffffff")
                icon(s, 24, yy + 10, "d", ic, fill)
                s.text(45, yy + 10, path, 13, look == "new", col, "start")
                s.left(360, yy + 10, lines, 12.5, lh=20, maxw=340)
                yy += 20 * len(lines) + 8
            w = chip(s, 24, yy + 12, "変更後の仕様", "navy")
            s.text(24 + w + 10, yy + 12, note, 13, True, INK, "start")
            y += h + 10
    else:
        s = new("spec-change", n, None, (400, 424))
        y = 8
        for title, model, first, fstyle, rows, note in CHANGE:
            h = 86 + sum(20 + 18 * len(r[2]) + 8 for r in rows) + 26
            s.box(10, y, 380, h, "outline")
            s.text(22, y + 20, title, 14, True, INK, "start")
            chip(s, 22 + tw(title, 14, True) + 10, y + 20, model, "gray", 11)
            for i, c in enumerate([first] + rest):
                x = 14 + i * 76
                lab = ["spec.md", "を直す"] if c == "spec.md を直す" else c
                s.label(x, y + 36, 68, 38, lab, fstyle if i == 0 else "ai", 11)
                if i < 4:
                    s.arrow(x + 69, y + 55, x + 75, y + 55, TEAL, 1.6)
            yy = y + 86
            for path, look, lines in rows:
                col, ic, fill = (TEAL_TX, TEAL, TEAL_BG) if look == "new" else (INK, MUTED, "#ffffff")
                icon(s, 22, yy + 10, "d", ic, fill)
                s.text(43, yy + 10, path, 12, look == "new", col, "start", maxw=340)
                s.left(43, yy + 30, lines, 12, lh=18, maxw=340)
                yy += 20 + 18 * len(lines) + 8
            w = chip(s, 22, yy + 12, "変更後の仕様", "navy", 11)
            s.text(22 + w + 8, yy + 12, note, 12.5, True, INK, "start")
            y += h + 10
    done(s)


# ---------- 13章 ----------

BARS = [("文書（Markdown、9ファイル）", 840, True), ("ソースコード（src/）", 496, False), ("テストコード（tests/）", 926, False)]


def volume(n):
    # 例の機能追加で作成された文書と、コードの行数
    if not n:
        s = new("volume", n, (720, 156), None)
        s.text(10, 16, "例の機能追加で、作成・変更された行数", 13, True, NAVY, "start")
        for i, (name, v, doc) in enumerate(BARS):
            y = 38 + i * 38
            s.text(10, y + 14, name, 13, doc, INK, "start")
            w = v * 0.42
            s.box(230, y, w, 28, "human" if doc else "gray", rx=4)
            s.text(230 + w + 10, y + 14, f"{v} 行", 13.5, True, INK, "start")
    else:
        s = new("volume", n, None, (400, 214))
        s.text(10, 16, "例の機能追加で、作成・変更された行数", 13, True, NAVY, "start")
        for i, (name, v, doc) in enumerate(BARS):
            y = 38 + i * 58
            s.text(10, y + 8, name, 13, doc, INK, "start")
            w = v * 0.33
            s.box(10, y + 20, w, 26, "human" if doc else "gray", rx=4)
            s.text(10 + w + 8, y + 33, f"{v} 行", 13.5, True, INK, "start")
    done(s)


FIT_NO = ["1つのファイルで済む小さな修正", "バグ修正"]
FIT_YES = ["複数のファイルにまたがる機能追加", "プロトコル仕様書など、外部の仕様に基づく機能", "異常時の振る舞いを、実装の前に決めたい機能"]


def fit(n):
    # 向かない変更と、向く変更
    if not n:
        s = new("fit", n, (720, 176), None)
        s.box(10, 8, 300, 160, "gray")
        s.mark(34, 32, False, 20)
        s.text(52, 32, "向かない変更", 15, True, INK, "start")
        s.left(34, 68, ["・" + x for x in FIT_NO], 13.5, False, INK, lh=30, maxw=270)
        s.box(330, 8, 380, 160, "ai")
        s.mark(354, 32, True, 20)
        s.text(372, 32, "向く変更", 15, True, TEAL_TX, "start")
        s.left(354, 68, ["・" + x for x in FIT_YES], 13.5, False, INK, lh=30, maxw=350)
    else:
        s = new("fit", n, None, (400, 290))
        s.box(10, 8, 380, 106, "gray")
        s.mark(32, 30, False, 18)
        s.text(48, 30, "向かない変更", 14.5, True, INK, "start")
        s.left(28, 62, ["・" + x for x in FIT_NO], 13, False, INK, lh=26)
        s.box(10, 124, 380, 158, "ai")
        s.mark(32, 146, True, 18)
        s.text(48, 146, "向く変更", 14.5, True, TEAL_TX, "start")
        s.left(28, 178, ["・複数のファイルにまたがる機能追加", "・プロトコル仕様書など、外部の仕様に", "　基づく機能", "・異常時の振る舞いを、実装の前に", "　決めたい機能"], 13, False, INK, lh=22, maxw=360)
    done(s)


FIGS = [sdd_compare, speckit_parts, artifacts, existing_docs,
        flow, review, feature_tree, increments,
        example, init_tree, share_clone, share_branch,
        constitution_use, constitution_agents, constitution_example,
        specify_io, spec_structure, spec_review, draft_file, split,
        plan_io, plan_files, plan_review,
        tasks_phases, implement_result, converge_loop, rework,
        gates, clarify_qa, checklist_target, analyze_scope,
        gate_support, test_kinds, test_first, gate_constitution, gate_pr,
        templates_map, *TPL_FIGS,
        ext_install, ext_catalogs, ext_own,
        commits, pr_review, spec_change,
        volume, fit]

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    for f in FIGS:
        if only and f.__name__ not in only:
            continue
        f(False)
        f(True)
    print(len(FIGS), "figures")
    for w in WARN:
        print("幅の警告", w)
