# 図の SVG を書き出す。横長と、狭い画面用の -narrow を作る。
# 使い方：python3 make_svg.py（このフォルダに SVG を書き出す）
# PNG は render.js で書き出す：node render.js modes.svg ../docs/img/modes.png
from pathlib import Path

OUT = Path(__file__).resolve().parent

# 色（ほかの資料の図と同じ）
TEAL_BG, TEAL, TEAL_TX = "#e6f3f2", "#0b7a75", "#0b5f5b"   # Quick、エージェント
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


# ================================================================ 1章 AWS Quick とは
def overview(n):
    s = new("overview", n, (720, 208), (400, 400))
    info = ["スペース", "SharePoint", "Outlook、Teams"]
    tools = ["Web 検索", "文書の作成", "データの分析"]
    if not n:
        s.label(10, 64, 104, 80, "人", "human", 18)
        s.arrow(118, 104, 186, 104)
        s.text(152, 82, ["チャットで", "依頼"], 13, False, MUTED)
        s.box(192, 8, 336, 192, "ai")
        s.text(360, 32, "エージェント「Quick」", 17, True, TEAL_TX)
        for i, (t, ls) in enumerate([("社内の情報", info), ("ツール", tools)]):
            x = 206 + i * 158
            s.box(x, 54, 150, 134, "aiwhite")
            s.text(x + 75, 74, t, 15, True, TEAL_TX)
            s.line(x + 12, 88, x + 138, 88, TEAL_BG, 1.5)
            s.text(x + 75, 136, ls, 14, False, INK, lh=26)
        s.arrow(532, 104, 600, 104)
        s.box(606, 54, 104, 100, "gray")
        s.text(658, 104, ["回答", "文書"], 16, True, INK, lh=28)
    else:
        s.label(10, 8, 380, 44, "人", "human", 17)
        s.arrow(200, 54, 200, 92)
        s.text(212, 72, "チャットで依頼", 13, False, MUTED, "start")
        s.box(10, 98, 380, 206, "ai")
        s.text(200, 122, "エージェント「Quick」", 17, True, TEAL_TX)
        for i, (t, ls) in enumerate([("社内の情報", info), ("ツール", tools)]):
            x = 22 + i * 182
            s.box(x, 144, 174, 148, "aiwhite")
            s.text(x + 87, 166, t, 15, True, TEAL_TX)
            s.line(x + 12, 182, x + 162, 182, TEAL_BG, 1.5)
            s.text(x + 87, 236, ls, 14, False, INK, lh=28)
        s.arrow(200, 306, 200, 342)
        s.label(10, 348, 380, 44, "回答、文書", "gray", 16)
    done(s)


def history(n):
    steps = [("2016年11月", "Amazon QuickSight", "BI サービス", "gray"),
             ("2025年10月", "Amazon Quick Suite", ["AI エージェントの", "機能を追加"], "gray"),
             ("2026年2月", "Amazon Quick", "名称を変更", "gray"),
             ("2026年11月", "AWS Quick", "名称を変更", "ai")]
    if not n:
        s = new("history", n, (720, 150), None)
        bw = 156
        for i, (when, name, what, st) in enumerate(steps):
            x = 10 + i * 181
            s.text(x + bw / 2, 16, when, 14, True, MUTED)
            s.label(x, 34, bw, 108, name, st, 14, sub=what, subsize=13)
            if i < 3:
                s.arrow(x + bw + 3, 88, x + 178, 88)
    else:
        s = new("history", n, None, (400, 372))
        for i, (when, name, what, st) in enumerate(steps):
            y = 8 + i * 92
            s.text(58, y + 34, when, 14, True, MUTED)
            sub = "".join(what) if isinstance(what, list) else what
            s.label(120, y, 270, 68, name, st, 16, sub=sub, subsize=13)
            if i < 3:
                s.arrow(255, y + 70, 255, y + 89)
    done(s)


def building_blocks(n):
    # 人は、チャット、拡張機能、フローからエージェントに依頼する。エージェントは、スペース、コネクタ、スキルを使う
    entry = [("チャット", "2章", "対話で依頼"), ("拡張機能", "8章", ["Office とブラウザ", "から依頼"]), ("フロー", "7章", ["決めたステップで", "実行"])]
    res = [("スペース", "3章", "チームの資料"), ("コネクタ", "4章", "外部のサービス"), ("スキル", "5章", "作業の手順")]
    if not n:
        s = new("building-blocks", n, (720, 300), None)
        s.label(10, 104, 74, 92, "人", "human", 18)
        for i, (t, ch, sub) in enumerate(entry):
            y = 8 + i * 98
            subl = (sub if isinstance(sub, list) else [sub])
            s.label(122, y, 156, 88, f"{t}（{ch}）", "white", 15, sub=subl, subsize=13)
            s.arrow(87, 150 + (i - 1) * 22, 118, y + 44)
            s.arrow(282, y + 44, 318, 150 + (i - 1) * 26)
        s.label(322, 98, 140, 104, "エージェント", "ai", 17, sub="6章", subsize=13)
        s.text(514, 138, "使う", 13, False, MUTED)
        for i, (t, ch, sub) in enumerate(res):
            y = 8 + i * 98
            s.label(560, y, 150, 88, f"{t}（{ch}）", "gray", 15, sub=sub, subsize=13)
            s.arrow(466, 150 + (i - 1) * 26, 556, y + 44)
    else:
        s = new("building-blocks", n, None, (400, 468))
        s.label(10, 8, 380, 44, "人", "human", 17)
        for i, (t, ch, sub) in enumerate(entry):
            x = 10 + i * 130
            subl = (sub if isinstance(sub, list) else [sub])
            subl = {"拡張機能": ["Office と", "ブラウザから依頼"], "フロー": ["決めたステップ", "で実行"]}.get(t, subl)
            s.label(x, 86, 120, 100, [t, f"（{ch}）"], "white", 14, sub=subl, subsize=12)
            s.arrow(200 + (i - 1) * 60, 54, x + 60, 82)
            s.arrow(x + 60, 188, 200 + (i - 1) * 60, 216)
        s.label(70, 220, 260, 64, "エージェント（6章）", "ai", 16)
        s.text(346, 308, "使う", 13, False, MUTED)
        for i, (t, ch, sub) in enumerate(res):
            x = 10 + i * 130
            subl = {"コネクタ": ["外部の", "サービス"]}.get(t, [sub])
            s.label(x, 336, 120, 100, [t, f"（{ch}）"], "gray", 14, sub=subl, subsize=12)
            s.arrow(200 + (i - 1) * 60, 286, x + 60, 332)
    done(s)


def screen(n):
    # ホームの画面の模式図。左のメニューと、中央の入力欄
    menu = ["新しいチャット", "検索", "フィード", "ライブラリ", "カスタマイズ", "スペース", "リサーチ"]
    notes = {"新しいチャット": ["チャットを始める（2章）"], "フィード": ["ルーチンの結果が届く（7章）"],
             "カスタマイズ": ["スキル、エージェント、フロー、", "コネクタを管理する（4〜7章）"],
             "スペース": ["資料をまとめる（3章）"], "リサーチ": ["調査を依頼する（2章）"]}

    def mock(x, y, w, h, nav):
        s.box(x, y, w, h, "plain", rx=10)
        s.add(f'<path d="M{x + 10} {y} H{x + nav} V{y + h} H{x + 10} Q{x} {y + h} {x} {y + h - 10} V{y + 10} Q{x} {y} {x + 10} {y} Z" fill="{GRAY_BG}" stroke="{GRAY_LN}" stroke-width="1.5"/>')
        for i, m in enumerate(menu):
            s.text(x + 16, y + 28 + i * 30, m, 13, m in notes, INK if m in notes else MUTED, "start")
        s.text(x + 16, y + 28 + 7 * 30, "…", 13, False, MUTED, "start")
        mx, mw = x + nav + 18, w - nav - 36
        s.box(mx, y + h / 2 - 44, mw, 88, "plain", rx=14)
        s.text(mx + 14, y + h / 2 - 22, "Quick ⌄", 13, True, INK, "start")
        s.text(mx + 16, y + h / 2 + 22, "＋", 16, False, INK)
        s.text(mx + mw - 88, y + h / 2 + 22, "スマート ⌄", 12, False, INK)
        s.add(f'<rect x="{mx + mw - 40}" y="{y + h / 2 + 9}" width="28" height="26" rx="7" fill="{NAVY}"/>')
        s.text(mx + mw - 26, y + h / 2 + 22, "↑", 14, True, "#ffffff")
        s.text(mx + mw / 2, y + h / 2 + 64, "チャットの入力欄", 13, True, NAVY)

    if not n:
        s = new("screen", n, (720, 280), None)
        mock(300, 8, 410, 264, 140)
        for i, m in enumerate(menu):
            if m in notes:
                yy = 36 + i * 30
                s.text(284, yy - (5 if len(notes[m]) > 1 else 0), notes[m], 13, False, INK, "end", lh=18)
                s.line(290, yy, 310, yy, NAVY, 1.5)
    else:
        s = new("screen", n, None, (400, 468))
        mock(10, 8, 380, 264, 140)
        y = 300
        for m in menu:
            if m in notes:
                s.text(10, y, m, 13, True, INK, "start")
                s.text(124, y, notes[m], 12, False, INK, "start", lh=17, maxw=270)
                y += 36
    done(s)


def availability(n):
    ok = [["チャット、スペース、スキル、エージェント、フロー"],
          ["拡張機能：Word、Excel、PowerPoint、ブラウザ"],
          ["コネクタ：SharePoint、Outlook、Teams の読み取り"]]
    okn = [["チャット、スペース、スキル、", "エージェント、フロー"],
           ["拡張機能：Word、Excel、", "PowerPoint、ブラウザ"],
           ["コネクタ：SharePoint、Outlook、", "Teams の読み取り"]]
    ng = ["コネクタでの書き込み", "Outlook の拡張機能", "ナレッジ", "デスクトップ版"]
    if not n:
        s = new("availability", n, (720, 226), None)
        s.box(10, 8, 440, 210, "ai")
        s.text(230, 30, "使える", 17, True, TEAL_TX)
        for i, r in enumerate(ok):
            s.label(24, 50 + i * 54, 412, 46, r, "aiwhite", 14, bold=False, color=INK)
        s.box(470, 8, 240, 210, "gray")
        s.text(590, 30, "制限されている", 17, True, MUTED)
        for i, r in enumerate(ng):
            s.label(484, 50 + i * 40, 212, 34, r, "outline", 14, bold=False, color=INK)
    else:
        s = new("availability", n, None, (400, 440))
        s.box(10, 8, 380, 214, "ai")
        s.text(200, 30, "使える", 17, True, TEAL_TX)
        for i, r in enumerate(okn):
            s.label(22, 48 + i * 57, 356, 51, r, "aiwhite", 14, bold=False, color=INK)
        s.box(10, 232, 380, 200, "gray")
        s.text(200, 254, "制限されている", 17, True, MUTED)
        for i, r in enumerate(ng):
            s.label(22, 272 + i * 39, 356, 33, r, "outline", 14, bold=False, color=INK)
    done(s)


# ================================================================ 2章 チャット
def chat_input(n):
    # 入力欄の模式図
    if not n:
        s = new("chat-input", n, (720, 236), None)
        bx, by, bw, bh = 110, 62, 500, 112
        s.box(bx, by, bw, bh, "plain", rx=18)
        s.text(bx + 22, by + 26, "Quick ⌄", 15, True, INK, "start")
        s.text(bx + 22, by + 58, "議事録と不具合管理表から、今週の週報を作成して", 15, False, MUTED, "start")
        s.text(bx + 26, by + 90, "＋", 20, False, INK)
        s.text(bx + bw - 112, by + 90, "スマート ⌄", 15, False, INK)
        s.add(f'<rect x="{bx + bw - 54}" y="{by + 74}" width="34" height="30" rx="8" fill="{NAVY}"/>')
        s.text(bx + bw - 37, by + 89, "↑", 16, True, "#ffffff")
        # 引き出し線
        s.text(40, 26, "エージェントの選択", 14, True, NAVY, "start")
        s.line(150, 36, 150, by + 14, NAVY, 1.5)
        s.text(60, 212, "ファイルの添付、スペースの指定", 14, True, NAVY, "start")
        s.line(bx + 26, by + 104, bx + 26, 198, NAVY, 1.5)
        s.text(420, 212, "モードと Thinking effort の選択", 14, True, NAVY, "start")
        s.line(bx + bw - 112, by + 104, bx + bw - 112, 198, NAVY, 1.5)
        s.text(600, 26, "送信", 14, True, NAVY, "start")
        s.line(bx + bw - 37, by + 72, bx + bw - 37, 44, NAVY, 1.5)
        s.line(bx + bw - 37, 44, 596, 30, NAVY, 1.5)
    else:
        s = new("chat-input", n, None, (400, 300))
        bx, by, bw, bh = 10, 64, 380, 118
        s.box(bx, by, bw, bh, "plain", rx=18)
        s.text(bx + 18, by + 26, "Quick ⌄", 15, True, INK, "start")
        s.text(bx + 18, by + 58, "今週の週報を作成して", 15, False, MUTED, "start")
        s.text(bx + 24, by + 94, "＋", 20, False, INK)
        s.text(bx + bw - 108, by + 94, "スマート ⌄", 15, False, INK)
        s.add(f'<rect x="{bx + bw - 50}" y="{by + 78}" width="34" height="30" rx="8" fill="{NAVY}"/>')
        s.text(bx + bw - 33, by + 93, "↑", 16, True, "#ffffff")
        s.text(10, 22, "エージェントの選択", 14, True, NAVY, "start")
        s.line(56, 32, 56, by + 14, NAVY, 1.5)
        s.text(388, 22, "送信", 14, True, NAVY, "end")
        s.line(bx + bw - 33, 32, bx + bw - 33, by + 76, NAVY, 1.5)
        s.text(10, 222, ["ファイルの添付、", "スペースの指定"], 14, True, NAVY, "start", lh=20)
        s.line(bx + 24, by + 108, bx + 24, 204, NAVY, 1.5)
        s.text(390, 262, ["モードと", "Thinking effort の選択"], 14, True, NAVY, "end", lh=20)
        s.line(bx + bw - 108, by + 108, bx + bw - 108, 244, NAVY, 1.5)
    done(s)


def modes(n):
    cols = [("高速", ["Haiku、GPT Luna、", "または同等モデル"], ["短い質問", "簡単な作業"]),
            ("バランス", ["Sonnet、GPT Terra、", "または同等モデル"], ["文書の作成、要約", "日々の大半の作業"]),
            ("スマート", ["Opus、GPT Sol、", "または同等モデル"], ["複雑な分析", "正確さが要る作業"])]
    if not n:
        s = new("modes", n, (720, 330), None)
        for i, (name, model, use) in enumerate(cols):
            x = 124 + i * 200
            s.label(x, 8, 186, 44, name, "ai", 18)
            s.label(x, 62, 186, 68, model, "plain", 14, bold=False)
            s.label(x, 140, 186, 68, use, "plain", 14, bold=False)
        s.text(112, 30, "モード", 14, True, MUTED, "end")
        s.text(112, 96, ["画面に表示", "されるモデル"], 14, True, MUTED, "end", lh=20)
        s.text(112, 174, ["向いている", "依頼"], 14, True, MUTED, "end", lh=20)
        for j, (lab, a, b) in enumerate([("応答", "速い", "遅い"), ("推論", "浅い", "深い"), ("エージェント時間の消費", "少ない", "多い")]):
            y = 240 + j * 32
            if j < 2:
                s.text(112, y, lab, 14, True, MUTED, "end")
            else:
                s.text(112, y, ["エージェント", "時間の消費"], 13, True, MUTED, "end", lh=17)
            s.text(134, y, a, 14, False, INK, "start")
            s.arrow(190, y, 640, y, NAVY, 2)
            s.text(700, y, b, 14, False, INK, "end")
    else:
        s = new("modes", n, None, (400, 486))
        for i, (name, model, use) in enumerate(cols):
            y = 8 + i * 124
            s.label(10, y, 108, 112, name, "ai", 17)
            s.box(126, y, 264, 112, "plain")
            s.text(138, y + 30, model, 14, False, INK, "start", lh=20)
            s.line(138, y + 56, 378, y + 56, GRAY_LN)
            s.text(138, y + 82, use, 14, False, INK, "start", lh=20)
        s.arrow(64, 390, 64, 470, NAVY, 2)
        s.text(84, 402, "応答は遅く、推論は深くなる", 14, False, INK, "start")
        s.text(84, 430, ["エージェント時間の消費が", "多くなる"], 14, False, INK, "start", lh=20)
    done(s)


def thinking_effort(n):
    levels = ["オフ", "低", "中", "高"]
    if not n:
        s = new("thinking-effort", n, (720, 238), None)
        s.text(118, 20, "モード", 14, True, MUTED, "end")
        s.text(420, 20, "Thinking effort", 14, True, MUTED)
        for r, name in enumerate(["高速", "バランス", "スマート"]):
            y = 40 + r * 58
            s.label(10, y, 118, 48, name, "ai", 16)
            if r == 0:
                s.label(140, y, 570, 48, "設定できない。推論を行わずに回答する", "outline", 14, bold=False, dash=True)
            else:
                for c, lv in enumerate(levels):
                    s.label(140 + c * 144, y, 138, 48, lv, "plain", 15, bold=False)
        s.text(140, 224, "推論を行わない", 13, False, MUTED, "start")
        s.arrow(250, 224, 590, 224, NAVY, 2)
        s.text(710, 224, "推論の量が多い", 13, False, MUTED, "end")
    else:
        s = new("thinking-effort", n, None, (400, 250))
        s.text(48, 16, "モード", 13, True, MUTED)
        s.text(244, 16, "Thinking effort", 13, True, MUTED)
        for r, name in enumerate(["高速", "バランス", "スマート"]):
            y = 32 + r * 58
            s.label(10, y, 88, 48, name, "ai", 14)
            if r == 0:
                s.label(104, y, 286, 48, ["設定できない。", "推論を行わずに回答する"], "outline", 13, bold=False, dash=True)
            else:
                for c, lv in enumerate(levels):
                    s.label(104 + c * 72, y, 68, 48, lv, "plain", 14, bold=False)
        s.arrow(120, 224, 380, 224, NAVY, 2)
        s.text(250, 242, "右ほど、推論の量が多い", 13, False, MUTED)
    done(s)


def artifact(n):
    out = ["Word", "Excel", "PowerPoint", "PDF"]
    if not n:
        s = new("artifact", n, (720, 190), None)
        s.say(10, 16, 250, 74, ["議事録と不具合管理表から、", "今週の週報を作成して"], 14)
        s.file(22, 110, 108, 46, "議事録.docx", 13)
        s.file(142, 110, 118, 46, "不具合管理表.xlsx", 12)
        s.arrow(264, 80, 306, 80)
        s.label(312, 40, 110, 80, "Quick", "ai", 18)
        s.arrow(426, 80, 462, 80)
        s.file(468, 36, 122, 88, "週報", 16, "ai", sub="アーティファクト")
        s.arrow(594, 80, 620, 80)
        s.text(664, 22, "ダウンロード", 13, True, MUTED)
        for i, o in enumerate(out):
            s.label(624, 36 + i * 38, 86, 32, o, "plain", 13, bold=False)
    else:
        s = new("artifact", n, None, (400, 416))
        s.say(10, 8, 380, 70, ["議事録と不具合管理表から、", "今週の週報を作成して"], 14)
        s.file(40, 90, 150, 44, "議事録.docx", 13)
        s.file(210, 90, 150, 44, "不具合管理表.xlsx", 13)
        s.arrow(200, 140, 200, 166)
        s.label(110, 172, 180, 50, "Quick", "ai", 17)
        s.arrow(200, 226, 200, 252)
        s.file(110, 258, 180, 64, "週報", 16, "ai", sub="アーティファクト")
        s.arrow(200, 326, 200, 352)
        s.text(200, 364, "ダウンロード", 13, True, MUTED)
        for i, o in enumerate(out):
            s.label(10 + i * 96, 378, 92, 32, o, "plain", 12, bold=False)
    done(s)


def citations(n):
    if not n:
        s = new("citations", n, (720, 200), None)
        s.box(10, 10, 400, 180, "plain", rx=14)
        s.text(26, 32, "Quick の回答", 12, True, MUTED, "start")
        s.left(26, 66, ["通信モジュールの結合試験は、", "部品の納期遅れで 1 週間遅れている。"], 15)
        s.add(f'<rect x="298" y="78" width="26" height="22" rx="6" fill="{TEAL_BG}" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(311, 89, "1", 13, True, TEAL_TX)
        s.left(26, 126, ["未解決の不具合は 12 件である。"], 15)
        s.add(f'<rect x="250" y="115" width="26" height="22" rx="6" fill="{TEAL_BG}" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(263, 126, "2", 13, True, TEAL_TX)
        s.text(26, 166, "ソース ⌄", 14, True, NAVY, "start")
        s.arrow(328, 89, 446, 60, TEAL, 2)
        s.box(452, 10, 258, 180, "ai", rx=14)
        s.text(468, 32, "番号を選ぶと表示される内容", 12, True, TEAL_TX, "start")
        for i, (k, v) in enumerate([("題名", "議事録.docx"), ("URL", "資料へのリンク"), ("抜粋", "「納期が 1 週間遅れる」")]):
            y = 70 + i * 40
            s.text(468, y, k, 14, True, TEAL_TX, "start")
            s.text(520, y, v, 14, False, INK, "start", maxw=186)
    else:
        s = new("citations", n, None, (400, 380))
        s.box(10, 8, 380, 180, "plain", rx=14)
        s.text(26, 30, "Quick の回答", 12, True, MUTED, "start")
        s.left(26, 62, ["通信モジュールの結合試験は、", "部品の納期遅れで 1 週間遅れている。"], 15)
        s.add(f'<rect x="298" y="74" width="26" height="22" rx="6" fill="{TEAL_BG}" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(311, 85, "1", 13, True, TEAL_TX)
        s.left(26, 122, ["未解決の不具合は 12 件である。"], 15)
        s.add(f'<rect x="250" y="111" width="26" height="22" rx="6" fill="{TEAL_BG}" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(263, 122, "2", 13, True, TEAL_TX)
        s.text(26, 164, "ソース ⌄", 14, True, NAVY, "start")
        s.arrow(311, 98, 311, 214, TEAL, 2)
        s.box(10, 220, 380, 152, "ai", rx=14)
        s.text(26, 242, "番号を選ぶと表示される内容", 12, True, TEAL_TX, "start")
        for i, (k, v) in enumerate([("題名", "議事録.docx"), ("URL", "資料へのリンク"), ("抜粋", "「納期が 1 週間遅れる」")]):
            y = 276 + i * 34
            s.text(26, y, k, 14, True, TEAL_TX, "start")
            s.text(82, y, v, 14, False, INK, "start")
    done(s)


def research(n):
    steps = [("目的の入力", ["調べたいことを", "数文で書く"]), ("資料の選択", ["Web 検索、", "ファイル、スペース"]),
             ("計画の確認", ["Quick の計画を", "修正する"]), ("レポート", ["引用付き。", "PDF、Word で出力"])]
    if not n:
        s = new("research", n, (720, 132), None)
        for i, (t, sub) in enumerate(steps):
            x = 10 + i * 182
            s.label(x, 10, 154, 112, t, "ai" if i == 3 else "gray", 16, sub=sub, subsize=13)
            if i < 3:
                s.arrow(x + 157, 66, x + 178, 66)
    else:
        s = new("research", n, None, (400, 352))
        for i, (t, sub) in enumerate(steps):
            y = 8 + i * 88
            s.label(10, y, 380, 64, t, "ai" if i == 3 else "gray", 16, sub="".join(sub), subsize=13)
            if i < 3:
                s.arrow(200, y + 66, 200, y + 85)
    done(s)


# ================================================================ 3章 スペース
def space_effect(n):
    files = ["議事録.docx", "開発計画書.docx", "不具合管理表.xlsx"]
    convs = ["自分の会話 1", "自分の会話 2", "メンバーの会話"]
    if not n:
        s = new("space-effect", n, (720, 246), None)
        s.box(10, 8, 320, 230, "gray")
        s.text(170, 30, "ファイルの添付", 16, True, INK)
        for i in range(2):
            y = 56 + i * 72
            s.file(28, y, 124, 46, "議事録.docx", 13)
            s.arrow(156, y + 23, 196, y + 23)
            s.label(202, y - 1, 112, 48, f"会話 {i + 1}", "white", 15)
        s.text(170, 214, "会話ごとに添付する", 13, False, MUTED)
        s.box(390, 8, 320, 230, "ai")
        s.text(550, 30, "スペース", 16, True, TEAL_TX)
        s.box(404, 50, 140, 176, "aiwhite")
        s.text(474, 68, "PM-200 開発", 14, True, TEAL_TX)
        for i, f in enumerate(files):
            s.file(414, 86 + i * 46, 120, 38, f, 12)
        for i, c in enumerate(convs):
            y = 52 + i * 60
            s.label(590, y, 108, 48, c, "white", 13)
            s.arrow(548, 138, 586, y + 24)
    else:
        s = new("space-effect", n, None, (400, 478))
        s.box(10, 8, 380, 186, "gray")
        s.text(200, 30, "ファイルの添付", 16, True, INK)
        for i in range(2):
            y = 50 + i * 58
            s.file(28, y, 150, 44, "議事録.docx", 13)
            s.arrow(182, y + 22, 232, y + 22)
            s.label(238, y - 1, 134, 46, f"会話 {i + 1}", "white", 15)
        s.text(200, 174, "会話ごとに添付する", 13, False, MUTED)
        s.box(10, 204, 380, 266, "ai")
        s.text(200, 226, "スペース", 16, True, TEAL_TX)
        s.box(24, 246, 166, 210, "aiwhite")
        s.text(107, 266, "PM-200 開発", 14, True, TEAL_TX)
        for i, f in enumerate(files):
            s.file(34, 288 + i * 54, 146, 44, f, 13)
        for i, c in enumerate(convs):
            y = 262 + i * 66
            s.label(244, y, 132, 48, c, "white", 13)
            s.arrow(194, 351, 240, y + 24)
    done(s)


def space_share(n):
    files = ["開発計画書.docx", "議事録（週次）", "不具合管理表.xlsx", "週報のひな形.docx", "過去の週報"]
    if not n:
        s = new("space-share", n, (720, 214), None)
        s.label(10, 58, 176, 98, "Owner", "human", 17, sub=["ファイルの追加、削除", "スペースの共有"], subsize=13)
        s.arrow(190, 107, 246, 107)
        s.box(252, 8, 216, 198, "ai")
        s.text(360, 30, "スペース「PM-200 開発」", 15, True, TEAL_TX)
        s.box(266, 48, 188, 146, "aiwhite")
        s.text(360, 121, files, 13, False, INK, lh=26)
        s.arrow(530, 107, 474, 107)
        s.label(534, 58, 176, 98, "Viewer", "white", 17, sub=["資料への質問", "ファイルのダウンロード"], subsize=13)
    else:
        s = new("space-share", n, None, (400, 340))
        s.label(10, 8, 184, 88, "Owner", "human", 16, sub=["ファイルの追加、削除", "スペースの共有"], subsize=12)
        s.label(206, 8, 184, 88, "Viewer", "white", 16, sub=["資料への質問", "ファイルのダウンロード"], subsize=12)
        s.arrow(102, 98, 150, 128)
        s.arrow(298, 98, 250, 128)
        s.box(60, 134, 280, 198, "ai")
        s.text(200, 156, "スペース「PM-200 開発」", 15, True, TEAL_TX)
        s.box(74, 174, 252, 146, "aiwhite")
        s.text(200, 247, files, 13, False, INK, lh=26)
    done(s)


def space_chat(n):
    files = [("開発計画書.docx", False), ("議事録.docx", True), ("不具合管理表.xlsx", False)]

    def ask(x, y, w):
        s.box(x, y, w, 132, "white", rx=14)
        s.text(x + 14, y + 18, "依頼", 12, True, MUTED, "start")
        s.add(f'<rect x="{x + 14}" y="{y + 32}" width="118" height="26" rx="13" fill="{TEAL_BG}" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(x + 73, y + 45, "PM-200 開発", 13, True, TEAL_TX)
        s.left(x + 14, y + 82, ["通信モジュールの結合試験が", "遅れている原因は？"], 14, maxw=w - 24)

    def space(x, y, w, fw):
        s.box(x, y, w, 196, "ai")
        s.text(x + w / 2, y + 22, "スペース「PM-200 開発」", 14, True, TEAL_TX, maxw=w - 8)
        for i, (f, hit) in enumerate(files):
            s.file(x + (w - fw) / 2, y + 42 + i * 50, fw, 40, f, 13, "ai" if hit else "plain")

    def answer(x, y, w):
        s.box(x, y, w, 132, "plain", rx=14)
        s.text(x + 14, y + 18, "回答", 12, True, MUTED, "start")
        s.left(x + 14, y + 48, ["部品の納期が 1 週間", "遅れたためである。"], 14)
        s.add(f'<rect x="{x + 146}" y="{y + 58}" width="24" height="22" rx="6" fill="{TEAL_BG}" stroke="{TEAL}" stroke-width="1.5"/>')
        s.text(x + 158, y + 69, "1", 13, True, TEAL_TX)
        s.line(x + 14, y + 94, x + w - 14, y + 94, GRAY_LN)
        s.text(x + 14, y + 112, "ソース：議事録.docx", 13, False, MUTED, "start")

    if not n:
        s = new("space-chat", n, (720, 212), None)
        ask(10, 40, 218)
        s.arrow(232, 106, 268, 106)
        space(274, 8, 190, 162)
        s.arrow(468, 106, 504, 106)
        answer(510, 40, 200)
    else:
        s = new("space-chat", n, None, (400, 540))
        ask(40, 8, 320)
        s.arrow(200, 144, 200, 168)
        space(40, 174, 320, 220)
        s.arrow(200, 374, 200, 398)
        answer(40, 404, 320)
    done(s)


# ================================================================ 4章 コネクタ
def connector(n):
    sv = [("SharePoint", "サイトのファイル、リスト"), ("Outlook", "メール、予定"), ("Teams", "チャット、チャネル、会議")]
    if not n:
        s = new("connector", n, (720, 236), None)
        s.label(10, 82, 80, 72, "人", "human", 18)
        s.arrow(93, 118, 124, 118)
        s.label(130, 82, 104, 72, "Quick", "ai", 18)
        s.arrow(238, 118, 270, 118)
        s.label(276, 52, 150, 132, "コネクタ", "ai", 16, sub=["自分のアカウント", "でサインイン"], subsize=13)
        s.box(500, 8, 210, 220, "gray")
        s.text(605, 30, "Microsoft 365", 15, True, INK)
        for i, (t, sub) in enumerate(sv):
            y = 48 + i * 60
            s.label(510, y, 190, 52, t, "plain", 15, sub=sub, subsize=12)
            s.arrow(430, 118 + (i - 1) * 24, 506, y + 26)
        s.text(462, 52, "読み取り", 13, False, MUTED)
    else:
        s = new("connector", n, None, (400, 470))
        s.label(10, 8, 380, 42, "人", "human", 17)
        s.arrow(200, 52, 200, 74)
        s.label(110, 80, 180, 46, "Quick", "ai", 17)
        s.arrow(200, 128, 200, 150)
        s.label(80, 156, 240, 60, "コネクタ", "ai", 16, sub="自分のアカウントでサインイン", subsize=13)
        s.arrow(200, 218, 200, 244)
        s.text(212, 230, "読み取り", 13, False, MUTED, "start")
        s.box(10, 250, 380, 212, "gray")
        s.text(200, 272, "Microsoft 365", 15, True, INK)
        for i, (t, sub) in enumerate(sv):
            s.label(24, 290 + i * 56, 352, 48, t, "plain", 15, sub=sub, subsize=12)
    done(s)


def connector_write(n):
    rd = ["メールの一覧、閲覧", "予定の一覧", "SharePoint のファイルの検索", "チャネルのメッセージの一覧"]
    wr = ["メールの送信", "予定の作成", "SharePoint へのアップロード", "チャネルへの投稿"]

    def col(x, y, w, title, items, ok):
        s.box(x, y, w, 186, "ai" if ok else "gray", dash=not ok)
        s.mark(x + 26, y + 24, ok)
        s.text(x + 46, y + 24, title, 16, True, TEAL_TX if ok else INK, "start")
        for i, it in enumerate(items):
            s.label(x + 14, y + 44 + i * 34, w - 28, 28, it, "aiwhite" if ok else "outline", 13, bold=False, color=INK)

    if not n:
        s = new("connector-write", n, (720, 202), None)
        col(10, 8, 340, "読み取り", rd, True)
        col(370, 8, 340, "書き込み（社内では制限）", wr, False)
    else:
        s = new("connector-write", n, None, (400, 400))
        col(10, 8, 380, "読み取り", rd, True)
        col(10, 206, 380, "書き込み（社内では制限）", wr, False)
    done(s)


# ================================================================ 5章 スキル
def skill_effect(n):
    long = ["週報を作成して。ひな形は週報のひな形.docx を使って。", "進捗は議事録から、不具合の件数は不具合管理表から", "取って。順序は、進捗、不具合、来週の予定にして。"]
    longn = ["週報を作成して。ひな形は", "週報のひな形.docx を使って。", "進捗は議事録から、不具合の", "件数は不具合管理表から取って。", "順序は、進捗、不具合、", "来週の予定にして。"]
    if not n:
        s = new("skill-effect", n, (720, 236), None)
        s.text(10, 56, "スキルなし", 15, True, MUTED, "start")
        s.say(100, 8, 420, 96, long, 14)
        s.arrow(524, 56, 580, 56)
        s.label(586, 26, 124, 60, "Quick", "ai", 17)
        s.line(10, 118, 710, 118, GRAY_LN, dash=True)
        s.text(10, 180, "スキルあり", 15, True, TEAL_TX, "start")
        s.say(100, 150, 200, 60, ["週報を作成して"], 14)
        s.text(318, 180, "＋", 18, True, MUTED)
        s.label(338, 138, 182, 84, "スキル", "ai", 15, sub=["weekly-report", "週報の作成手順"], subsize=13)
        s.arrow(524, 180, 580, 180)
        s.label(586, 150, 124, 60, "Quick", "ai", 17)
    else:
        s = new("skill-effect", n, None, (400, 480))
        s.text(10, 20, "スキルなし", 15, True, MUTED, "start")
        s.say(10, 36, 380, 156, longn, 14)
        s.arrow(200, 194, 200, 216)
        s.label(110, 222, 180, 44, "Quick", "ai", 16)
        s.line(10, 282, 390, 282, GRAY_LN, dash=True)
        s.text(10, 304, "スキルあり", 15, True, TEAL_TX, "start")
        s.say(10, 320, 176, 76, ["週報を作成して"], 14)
        s.text(200, 358, "＋", 18, True, MUTED)
        s.label(214, 320, 176, 76, "スキル", "ai", 15, sub=["weekly-report", "週報の作成手順"], subsize=12)
        s.arrow(200, 400, 200, 422)
        s.label(110, 428, 180, 44, "Quick", "ai", 16)
    done(s)


def skill_folder(n):
    if not n:
        s = new("skill-folder", n, (720, 190), None)
        s.label(20, 12, 190, 40, "weekly-report/", "white", 15)
        s.line(48, 52, 48, 150, LIGHT, 2)
        s.line(48, 92, 84, 92, LIGHT, 2)
        s.line(48, 150, 84, 150, LIGHT, 2)
        s.file(88, 70, 170, 44, "SKILL.md", 15, "ai")
        s.file(88, 128, 170, 44, "週報のひな形.docx", 13)
        s.arrow(300, 92, 262, 92, TEAL, 2)
        s.left(310, 82, ["説明（description）：何のスキルか", "手順（instructions）：スキルが有効なときに従う手順"], 14, lh=22, maxw=404)
        s.arrow(300, 150, 262, 150, MUTED, 2)
        s.left(310, 150, ["参照ファイル：手順で使うひな形、例、スクリプト"], 14, maxw=404)
    else:
        s = new("skill-folder", n, None, (400, 306))
        s.label(10, 8, 190, 40, "weekly-report/", "white", 15)
        s.line(36, 48, 36, 214, LIGHT, 2)
        s.line(36, 82, 70, 82, LIGHT, 2)
        s.line(36, 214, 70, 214, LIGHT, 2)
        s.file(74, 60, 170, 44, "SKILL.md", 15, "ai")
        s.left(74, 124, ["説明（description）：何のスキルか", "手順（instructions）：従う手順"], 13, lh=22, color=TEAL_TX)
        s.file(74, 192, 170, 44, "週報のひな形.docx", 13)
        s.left(74, 256, ["参照ファイル：手順で使うひな形、例、", "スクリプト"], 13, lh=22, color=MUTED)
    done(s)


def skill_create(n):
    ways = [("チャットで作成", ["作りたいスキルを", "チャットで説明する"]), ("ファイルから作成", [".md か .zip の", "ファイルを選ぶ"]), ("フォルダから作成", ["SKILL.md のある", "フォルダを選ぶ"])]
    if not n:
        s = new("skill-create", n, (720, 190), None)
        for i, (t, sub) in enumerate(ways):
            y = 8 + i * 60
            s.label(10, y, 250, 52, t, "white", 15, sub="".join(sub), subsize=12)
            s.arrow(264, y + 26, 316, 95 + (i - 1) * 22)
        s.label(322, 55, 150, 80, "スキル", "ai", 16, sub="下書き", subsize=13)
        s.arrow(476, 95, 524, 95)
        s.text(500, 78, "Try it", 13, False, MUTED)
        s.label(530, 55, 180, 80, "会話で確認", "gray", 15, sub=["スキルを読み込んだ", "状態で始まる"], subsize=12)
    else:
        s = new("skill-create", n, None, (400, 330))
        for i, (t, sub) in enumerate(ways):
            x = 10 + i * 130
            s.label(x, 8, 120, 110, [t[:-2], "作成"], "white", 14, sub=sub, subsize=11)
            s.arrow(x + 60, 120, 200 + (i - 1) * 50, 148)
        s.label(90, 152, 220, 60, "スキル", "ai", 16, sub="下書き", subsize=13)
        s.arrow(200, 214, 200, 246)
        s.text(212, 230, "Try it", 13, False, MUTED, "start")
        s.label(60, 252, 280, 70, "会話で確認", "gray", 15, sub="スキルを読み込んだ状態で始まる", subsize=12)
    done(s)


def skill_loading(n):
    skills = [("weekly-report", "週報を作成する", True), ("minutes", "議事録を整形する", False), ("Presentations", "スライドを作成する", False)]

    def stage1(x, y, w):
        s.box(x, y, w, 200, "gray")
        s.text(x + w / 2, y + 22, "Discovery", 15, True, INK)
        s.text(x + w / 2, y + 42, "名前と説明だけを見る", 13, False, MUTED)
        for i, (nm, d, hit) in enumerate(skills):
            s.label(x + 14, y + 58 + i * 46, w - 28, 40, nm, "aiwhite" if hit else "plain", 14, sub=d, subsize=12, color=TEAL_TX if hit else INK)

    def stage2(x, y, w):
        s.box(x, y, w, 200, "ai")
        s.text(x + w / 2, y + 22, "Activation", 15, True, TEAL_TX)
        s.text(x + w / 2, y + 42, "合うスキルの手順を読み込む", 13, False, MUTED, maxw=w - 8)
        s.file(x + 20, y + 62, w - 40, 56, "SKILL.md の手順", 14, "plain")
        s.file(x + 20, y + 130, w - 40, 56, "週報のひな形.docx", 14, "plain")

    if not n:
        s = new("skill-loading", n, (720, 216), None)
        s.say(10, 74, 150, 68, ["週報を作成して"], 14)
        s.arrow(164, 108, 196, 108)
        stage1(202, 8, 226)
        s.arrow(432, 108, 468, 108)
        stage2(474, 8, 236)
    else:
        s = new("skill-loading", n, None, (400, 540))
        s.say(60, 8, 280, 60, ["週報を作成して"], 14)
        s.arrow(200, 70, 200, 94)
        stage1(40, 100, 320)
        s.arrow(200, 302, 200, 326)
        stage2(40, 332, 320)
    done(s)


def skill_publish(n):
    st = [("下書き", ["編集する版。", "実行には使われない"], "gray"), ("公開版", ["実行に使われる版"], "ai"), ("共有", ["相手は Viewer。", "公開版が届く"], "white")]
    if not n:
        s = new("skill-publish", n, (720, 124), None)
        for i, (t, sub, style) in enumerate(st):
            x = 10 + i * 252
            s.label(x, 22, 196, 94, t, style, 16, sub=sub, subsize=13)
            if i < 2:
                s.arrow(x + 200, 69, x + 248, 69)
                s.text(x + 224, 50, ["公開", "共有"][i], 13, True, NAVY)
    else:
        s = new("skill-publish", n, None, (400, 318))
        for i, (t, sub, style) in enumerate(st):
            y = 8 + i * 108
            s.label(60, y, 280, 70, t, style, 16, sub="".join(sub), subsize=13)
            if i < 2:
                s.arrow(200, y + 72, 200, y + 104)
                s.text(214, y + 88, ["公開", "共有"][i], 13, True, NAVY, "start")
    done(s)


# ================================================================ 6章 エージェント
def agent_parts(n):
    parts = [("指示", ["役割、目標、", "進め方"]), ("参照ドキュメント", ["週報のひな形"]), ("スペース", ["PM-200 開発"]),
             ("コネクタ", ["SharePoint、", "Outlook、Teams"]), ("スキル", ["weekly-report"]), ("Web 検索", ["オン、オフ"])]
    if not n:
        s = new("agent-parts", n, (720, 250), None)
        s.box(10, 8, 700, 234, "ai")
        s.text(360, 32, "エージェント「PM-200 アシスタント」", 17, True, TEAL_TX)
        for i, (t, sub) in enumerate(parts):
            x = 24 + (i % 3) * 228
            y = 54 + (i // 3) * 92
            s.label(x, y, 216, 82, t, "aiwhite", 15, sub="".join(sub), subsize=13)
    else:
        s = new("agent-parts", n, None, (400, 330))
        s.box(10, 8, 380, 314, "ai")
        s.text(200, 32, "エージェント「PM-200 アシスタント」", 15, True, TEAL_TX)
        for i, (t, sub) in enumerate(parts):
            x = 22 + (i % 2) * 180
            y = 54 + (i // 2) * 88
            s.label(x, y, 172, 78, t, "aiwhite", 14, sub=sub, subsize=12)
    done(s)


def agent_create(n):
    if not n:
        s = new("agent-create", n, (720, 170), None)
        s.say(10, 30, 226, 110, ["PM-200 の進捗と不具合の", "質問に答えるエージェントを", "作成して"], 14)
        s.arrow(240, 85, 276, 85)
        s.label(282, 20, 170, 130, "下書き", "gray", 16, sub=["Quick が名前、説明、", "指示を提案する"], subsize=12)
        s.arrow(456, 85, 492, 85)
        s.text(474, 66, "試す", 13, False, MUTED)
        s.label(498, 20, 100, 130, "公開", "ai", 16)
        s.arrow(602, 85, 620, 85)
        s.label(624, 20, 86, 130, "共有", "white", 16)
    else:
        s = new("agent-create", n, None, (400, 420))
        s.say(40, 8, 320, 100, ["PM-200 の進捗と不具合の", "質問に答えるエージェントを", "作成して"], 14)
        s.arrow(200, 110, 200, 134)
        s.label(60, 140, 280, 70, "下書き", "gray", 16, sub="Quick が名前、説明、指示を提案する", subsize=12)
        s.arrow(200, 212, 200, 244)
        s.text(214, 228, "試す", 13, False, MUTED, "start")
        s.label(60, 250, 280, 60, "公開", "ai", 16)
        s.arrow(200, 312, 200, 346)
        s.label(60, 352, 280, 60, "共有", "white", 16)
    done(s)


def agent_context(n):
    cols = [("指示", ["役割と目標"], ["すべての会話に", "適用される"], ["開発メンバーの質問に、", "スペースの資料で答える"]),
            ("参照ドキュメント", ["変えてはいけない", "内容"], ["書かれたとおりに", "使われる"], ["週報のひな形、", "用語集"]),
            ("スペース", ["変わる知識"], ["必要なときに", "検索される"], ["議事録、", "不具合管理表"])]
    rows = ["書く内容", "使われ方", "例"]
    if not n:
        s = new("agent-context", n, (720, 262), None)
        for i, (name, a, b, c) in enumerate(cols):
            x = 100 + i * 208
            s.label(x, 8, 196, 44, name, "ai", 16)
            for j, cell in enumerate([a, b, c]):
                s.label(x, 62 + j * 66, 196, 58, cell, "plain", 13, bold=(j == 0))
        for j, r in enumerate(rows):
            s.text(88, 91 + j * 66, r, 14, True, MUTED, "end")
    else:
        s = new("agent-context", n, None, (400, 520))
        for i, (name, a, b, c) in enumerate(cols):
            y = 8 + i * 172
            s.label(10, y, 380, 38, name, "ai", 15)
            for j, cell in enumerate([a, b, c]):
                yy = y + 44 + j * 40
                s.text(22, yy + 17, rows[j], 12, True, MUTED, "start")
                s.label(92, yy, 298, 34, "".join(cell), "plain", 13, bold=(j == 0))
    done(s)


def agent_share(n):
    if not n:
        s = new("agent-share", n, (720, 206), None)
        s.label(10, 66, 110, 74, "作成者", "human", 16)
        s.arrow(124, 103, 170, 103)
        s.text(147, 84, "共有", 13, True, NAVY)
        s.box(176, 8, 346, 190, "ai")
        s.text(349, 30, "エージェント「PM-200 アシスタント」", 15, True, TEAL_TX, maxw=336)
        s.label(190, 50, 318, 40, "指示、参照ドキュメント", "aiwhite", 14, bold=False, color=INK)
        s.label(190, 100, 318, 40, "スペース：共有されない", "outline", 14, bold=False, color=INK, dash=True)
        s.label(190, 148, 318, 40, "コネクタ：共有されない", "outline", 14, bold=False, color=INK, dash=True)
        s.arrow(526, 103, 572, 103)
        s.label(578, 66, 132, 74, "メンバー", "white", 16)
        s.text(644, 172, ["スペースの共有と、", "コネクタの", "サインインが要る"], 12, False, MUTED, lh=17)
    else:
        s = new("agent-share", n, None, (400, 400))
        s.label(110, 8, 180, 42, "作成者", "human", 16)
        s.arrow(200, 52, 200, 84)
        s.text(214, 68, "共有", 13, True, NAVY, "start")
        s.box(10, 90, 380, 190, "ai")
        s.text(200, 112, "エージェント「PM-200 アシスタント」", 15, True, TEAL_TX)
        s.label(24, 132, 352, 40, "指示、参照ドキュメント", "aiwhite", 14, bold=False, color=INK)
        s.label(24, 182, 352, 40, "スペース：共有されない", "outline", 14, bold=False, color=INK, dash=True)
        s.label(24, 230, 352, 40, "コネクタ：共有されない", "outline", 14, bold=False, color=INK, dash=True)
        s.arrow(200, 282, 200, 308)
        s.label(110, 314, 180, 42, "メンバー", "white", 16)
        s.text(200, 380, "スペースの共有とコネクタのサインインが要る", 12, False, MUTED)
    done(s)


# ================================================================ 7章 フロー
def flow_example(n):
    steps = [("エージェントステップ", ["Teams とメールから", "今週の動きを集める"], "ai"),
             ("決定論的ステップ", ["不具合管理表の", "件数を集計する"], "amber"),
             ("エージェントステップ", ["ひな形に沿って", "週報の下書きを書く"], "ai")]
    if not n:
        s = new("flow-example", n, (720, 180), None)
        s.text(360, 18, "フロー「週報の作成」", 16, True, NAVY)
        s.label(10, 62, 72, 80, "入力", "white", 15, sub="対象の週", subsize=12)
        s.arrow(85, 102, 106, 102)
        for i, (t, d, style) in enumerate(steps):
            x = 110 + i * 176
            s.text(x + 73, 46, f"ステップ {i + 1}", 13, True, MUTED)
            s.label(x, 62, 146, 80, t, style, 13, sub=d, subsize=12)
            s.arrow(x + 149, 102, x + 172, 102)
        s.label(638, 62, 72, 80, "出力", "white", 15, sub="週報", subsize=12)
        s.text(360, 164, "ステップは、前のステップの結果を使う", 13, False, MUTED)
    else:
        s = new("flow-example", n, None, (400, 530))
        s.text(200, 18, "フロー「週報の作成」", 16, True, NAVY)
        s.label(90, 36, 220, 50, "入力", "white", 15, sub="対象の週", subsize=12)
        s.arrow(200, 88, 200, 108)
        for i, (t, d, style) in enumerate(steps):
            y = 114 + i * 108
            s.text(48, y + 42, ["ステップ", f"{i + 1}"], 13, True, MUTED, lh=18)
            s.label(90, y, 220, 84, t, style, 14, sub=d, subsize=12)
            s.arrow(200, y + 86, 200, y + 104)
        s.label(90, 438, 220, 50, "出力", "white", 15, sub="週報", subsize=12)
        s.text(200, 512, "ステップは、前のステップの結果を使う", 13, False, MUTED)
    done(s)


def step_types(n):
    cols = [("エージェントステップ", "ai", ["指示を読んだエージェントが、", "進め方を判断する"], ["要約、文章の作成、分類"]),
            ("決定論的ステップ", "amber", ["Quick が書いたコードを実行する。", "毎回同じ処理になる"], ["集計、計算、データの整形"])]
    rows = ["進め方", "向いている作業"]
    if not n:
        s = new("step-types", n, (720, 196), None)
        for i, (name, style, a, b) in enumerate(cols):
            x = 130 + i * 296
            s.label(x, 8, 284, 44, name, style, 16)
            s.label(x, 62, 284, 62, a, "plain", 13, bold=False)
            s.label(x, 134, 284, 54, b, "plain", 13, bold=False)
        s.text(118, 93, rows[0], 14, True, MUTED, "end")
        s.text(118, 161, ["向いている", "作業"], 14, True, MUTED, "end", lh=20)
    else:
        s = new("step-types", n, None, (400, 372))
        for i, (name, style, a, b) in enumerate(cols):
            y = 8 + i * 184
            s.label(10, y, 380, 40, name, style, 15)
            s.text(22, y + 78, rows[0], 12, True, MUTED, "start")
            s.label(92, y + 48, 298, 60, a, "plain", 13, bold=False)
            s.text(22, y + 138, ["向いている", "作業"], 12, True, MUTED, "start", lh=16)
            s.label(92, y + 116, 298, 44, b, "plain", 13, bold=False)
    done(s)


def flow_lifecycle(n):
    st = [("作成", ["チャットで手順を", "説明する"], "white"), ("確認", ["実行して結果を見る。", "チャットで直す"], "gray"),
          ("公開", ["公開版が", "実行に使われる"], "ai"), ("共有、ルーチン", ["メンバーに渡す。", "決めた時刻に実行する"], "white")]
    if not n:
        s = new("flow-lifecycle", n, (720, 122), None)
        for i, (t, sub, style) in enumerate(st):
            x = 10 + i * 182
            s.label(x, 10, 154, 102, t, style, 16, sub=sub, subsize=12)
            if i < 3:
                s.arrow(x + 157, 61, x + 178, 61)
    else:
        s = new("flow-lifecycle", n, None, (400, 360))
        for i, (t, sub, style) in enumerate(st):
            y = 8 + i * 90
            s.label(40, y, 320, 66, t, style, 16, sub="".join(sub), subsize=12)
            if i < 3:
                s.arrow(200, y + 68, 200, y + 87)
    done(s)


def validation(n):
    if not n:
        s = new("validation", n, (720, 166), None)
        s.label(10, 40, 168, 86, "エージェントステップ", "ai", 14, sub="週報の下書きを書く", subsize=12)
        s.arrow(182, 83, 222, 83)
        s.text(202, 64, "出力", 13, False, MUTED)
        s.label(228, 26, 250, 114, "バリデーション", "amber", 16, sub=["ルール：進捗、不具合、", "来週の予定の 3 つの見出しがある"], subsize=12)
        s.arrow(482, 83, 540, 83)
        s.text(511, 64, "満たす", 13, True, TEAL_TX)
        s.label(546, 48, 164, 70, "次のステップ", "gray", 15)
        s.path("M 353 26 V 12 Q 353 6 347 6 H 100 Q 94 6 94 12 V 36", RED, 2)
        s.text(224, 154, "満たさないときは、ステップを再実行する", 13, False, RED)
    else:
        s = new("validation", n, None, (400, 372))
        s.label(80, 8, 240, 66, "エージェントステップ", "ai", 15, sub="週報の下書きを書く", subsize=12)
        s.arrow(200, 76, 200, 108)
        s.text(214, 92, "出力", 13, False, MUTED, "start")
        s.label(80, 114, 240, 110, "バリデーション", "amber", 16, sub=["ルール：進捗、不具合、", "来週の予定の", "3 つの見出しがある"], subsize=12)
        s.arrow(200, 226, 200, 262)
        s.text(214, 244, "満たす", 13, True, TEAL_TX, "start")
        s.label(80, 268, 240, 50, "次のステップ", "gray", 15)
        s.path("M 80 169 H 40 Q 30 169 30 159 V 51 Q 30 41 40 41 H 76", RED, 2)
        s.text(200, 346, "満たさないときは、ステップを再実行する", 13, False, RED)
    done(s)


def routine(n):
    tr = [("スケジュール", "毎週金曜の 16 時"), ("メールの受信", "専用のアドレスに届いたとき"), ("Quick のイベント", "スペースへのアップロードなど")]
    if not n:
        s = new("routine", n, (720, 196), None)
        s.text(125, 16, "きっかけ", 14, True, MUTED)
        for i, (t, sub) in enumerate(tr):
            y = 30 + i * 56
            s.label(10, y, 230, 48, t, "white" if i == 0 else "plain", 14, sub=sub, subsize=12)
            s.arrow(244, y + 24, 296, 110 + (i - 1) * 24)
        s.box(302, 30, 200, 160, "ai")
        s.text(402, 52, "ルーチン", 16, True, TEAL_TX)
        s.label(316, 72, 172, 48, "フロー「週報の作成」", "aiwhite", 13, color=INK)
        s.text(402, 148, ["クラウドで実行。", "PC の電源が切れていても動く"], 12, False, MUTED, lh=18, maxw=192)
        s.arrow(506, 110, 560, 110)
        s.label(566, 66, 144, 88, "フィード", "gray", 16, sub=["実行の結果が", "届く"], subsize=12)
    else:
        s = new("routine", n, None, (400, 500))
        s.text(200, 16, "きっかけ", 14, True, MUTED)
        for i, (t, sub) in enumerate(tr):
            y = 30 + i * 56
            s.label(40, y, 320, 48, t, "white" if i == 0 else "plain", 14, sub=sub, subsize=12)
        s.arrow(200, 196, 200, 222)
        s.box(40, 228, 320, 150, "ai")
        s.text(200, 250, "ルーチン", 16, True, TEAL_TX)
        s.label(64, 270, 272, 44, "フロー「週報の作成」", "aiwhite", 14, color=INK)
        s.text(200, 342, ["クラウドで実行。", "PC の電源が切れていても動く"], 12, False, MUTED, lh=18)
        s.arrow(200, 380, 200, 406)
        s.label(40, 412, 320, 80, "フィード", "gray", 16, sub="実行の結果が届く", subsize=12)
    done(s)


# ================================================================ 8章 拡張機能
def extension(n):
    def webapp(x, y, w):
        s.box(x, y, w, 196, "gray")
        s.text(x + w / 2, y + 22, "Web アプリ", 16, True, INK)
        cx = x + w / 2
        s.file(cx - 70, y + 42, 140, 38, "週報.docx", 13)
        s.arrow(cx, y + 82, cx, y + 100)
        s.text(cx + 12, y + 91, "添付", 12, False, MUTED, "start")
        s.label(cx - 70, y + 104, 140, 36, "Quick", "ai", 15)
        s.arrow(cx, y + 142, cx, y + 160)
        s.text(cx + 12, y + 151, "ダウンロード", 12, False, MUTED, "start")
        s.file(cx - 70, y + 164, 140, 26, "修正した週報.docx", 12)

    def ext(x, y, w):
        s.box(x, y, w, 196, "ai")
        s.text(x + w / 2, y + 22, "拡張機能", 16, True, TEAL_TX)
        dx, dw = x + 16, w - 32 - 122
        s.box(dx, y + 42, dw + 122, 146, "plain", rx=6)
        s.text(dx + 10, y + 56, "Word", 12, True, MUTED, "start")
        s.line(dx, y + 68, dx + dw + 122, y + 68, GRAY_LN)
        s.text(dx + dw / 2, y + 96, "週報.docx", 14, True, INK)
        for k in range(3):
            s.line(dx + 16, y + 120 + k * 18, dx + dw - 16, y + 120 + k * 18, GRAY_LN, 4)
        s.box(dx + dw, y + 68, 122, 120, "aiwhite", rx=0)
        s.text(dx + dw + 61, y + 88, "Quick", 14, True, TEAL_TX)
        s.text(dx + dw + 61, y + 128, ["開いている文書を", "読み、書き込む"], 12, False, INK, lh=18, maxw=116)
        s.arrow(dx + dw - 2, y + 160, dx + dw - 40, y + 160, TEAL, 2)

    if not n:
        s = new("extension", n, (720, 212), None)
        webapp(10, 8, 300)
        ext(330, 8, 380)
    else:
        s = new("extension", n, None, (400, 420))
        webapp(10, 8, 380)
        ext(10, 216, 380)
    done(s)


def ext_office(n):
    cols = [("Word", ["下書きの作成", "書き直し、要約", "変更履歴とコメントでのレビュー"], "週報のひな形に沿って下書きを書いて"),
            ("Excel", ["数式の説明と修正", "ピボットテーブル、グラフの作成", "表やモデルの作成"], "重要度ごとの件数を集計して"),
            ("PowerPoint", ["スライドの作成", "書き直し、並べ替え", "文書からのスライド化"], "この週報を 5 枚のスライドにして")]
    if not n:
        s = new("ext-office", n, (720, 252), None)
        for i, (name, can, ex) in enumerate(cols):
            x = 10 + i * 238
            s.label(x, 8, 224, 42, name, "ai", 16)
            s.box(x, 58, 224, 100, "plain")
            s.text(x + 112, 108, can, 12.5, False, INK, lh=26, maxw=216)
            s.box(x, 166, 224, 78, "white", rx=14)
            s.text(x + 14, 182, "依頼の例", 12, True, MUTED, "start")
            brk = {"Word": ["週報のひな形に沿って", "下書きを書いて"], "Excel": ["重要度ごとの件数を", "集計して"], "PowerPoint": ["この週報を", "5 枚のスライドにして"]}[name]
            s.left(x + 14, 204, brk, 13, lh=20)
    else:
        s = new("ext-office", n, None, (400, 606))
        for i, (name, can, ex) in enumerate(cols):
            y = 8 + i * 200
            s.label(10, y, 380, 38, name, "ai", 16)
            s.box(10, y + 44, 380, 88, "plain")
            s.text(200, y + 88, can, 13, False, INK, lh=24)
            s.box(10, y + 138, 380, 52, "white", rx=14)
            s.text(24, y + 154, "依頼の例", 12, True, MUTED, "start")
            s.text(24, y + 174, ex, 13, False, INK, "start")
    done(s)


def ext_browser(n):
    uses = [("開いているページ", "このページを要約して"), ("複数のタブ", "2 つのタブの仕様を比べて"), ("選択した範囲", "選んだ箇所を説明して")]
    if not n:
        s = new("ext-browser", n, (720, 214), None)
        s.box(10, 8, 330, 198, "plain", rx=8)
        s.add(f'<rect x="10" y="8" width="330" height="30" rx="8" fill="{GRAY_BG}" stroke="{GRAY_LN}" stroke-width="1.5"/>')
        s.label(20, 12, 110, 24, "規格の解説", "outline", 11, bold=False)
        s.label(134, 12, 110, 24, "部品の仕様", "outline", 11, bold=False)
        s.text(110, 66, "Web ページ", 13, True, MUTED)
        for k in range(5):
            s.line(28, 90 + k * 22, 192, 90 + k * 22, GRAY_LN, 4)
        s.box(212, 38, 128, 168, "aiwhite", rx=0)
        s.text(276, 60, "Quick", 14, True, TEAL_TX)
        s.text(276, 120, ["ページの内容を", "読み取る"], 12, False, INK, lh=18)
        for i, (t, ex) in enumerate(uses):
            y = 8 + i * 68
            s.label(380, y, 150, 60, t, "ai", 14)
            s.box(540, y, 170, 60, "white", rx=14)
            brk = {"複数のタブ": ["2 つのタブの", "仕様を比べて"], "開いているページ": ["このページを", "要約して"], "選択した範囲": ["選んだ箇所を", "説明して"]}[t]
            s.left(554, y + 21, brk, 13, lh=20)
    else:
        s = new("ext-browser", n, None, (400, 420))
        s.box(10, 8, 380, 190, "plain", rx=8)
        s.add(f'<rect x="10" y="8" width="380" height="30" rx="8" fill="{GRAY_BG}" stroke="{GRAY_LN}" stroke-width="1.5"/>')
        s.label(20, 12, 110, 24, "規格の解説", "outline", 11, bold=False)
        s.label(134, 12, 110, 24, "部品の仕様", "outline", 11, bold=False)
        s.text(126, 66, "Web ページ", 13, True, MUTED)
        for k in range(5):
            s.line(28, 90 + k * 22, 224, 90 + k * 22, GRAY_LN, 4)
        s.box(250, 38, 140, 160, "aiwhite", rx=0)
        s.text(320, 60, "Quick", 14, True, TEAL_TX)
        s.text(320, 116, ["ページの内容を", "読み取る"], 12, False, INK, lh=18)
        for i, (t, ex) in enumerate(uses):
            y = 212 + i * 68
            s.label(10, y, 150, 58, t, "ai", 14)
            s.box(170, y, 220, 58, "white", rx=14)
            s.text(184, y + 29, ex, 13, False, INK, "start")
    done(s)


# ================================================================ 9章 使い分け
def choose(n):
    rows = [("資料", "スペース", "3章"), ("作業の手順", "スキル", "5章"), ("役割", "エージェント", "6章"),
            ("ステップ", "フロー", "7章"), ("実行する時刻", "ルーチン", "7章")]
    if not n:
        s = new("choose", n, (720, 290), None)
        s.text(175, 18, "毎回同じにしたいもの", 14, True, MUTED)
        s.text(545, 18, "使う機能", 14, True, MUTED)
        for i, (a, b, ch) in enumerate(rows):
            y = 34 + i * 51
            s.label(10, y, 330, 43, a, "white", 15)
            s.arrow(344, y + 21.5, 376, y + 21.5)
            s.label(380, y, 330, 43, f"{b}（{ch}）", "ai", 15)
    else:
        s = new("choose", n, None, (400, 290))
        s.text(95, 18, ["毎回同じにしたいもの"], 13, True, MUTED)
        s.text(300, 18, "使う機能", 13, True, MUTED)
        for i, (a, b, ch) in enumerate(rows):
            y = 34 + i * 51
            s.label(10, y, 170, 43, a, "white", 14)
            s.arrow(183, y + 21.5, 206, y + 21.5)
            s.label(210, y, 180, 43, f"{b}（{ch}）", "ai", 14)
    done(s)


def skill_vs_flow(n):
    def skill(x, y, w):
        s.box(x, y, w, 190, "ai")
        s.text(x + w / 2, y + 22, "スキル", 16, True, TEAL_TX)
        s.text(x + w / 2, y + 42, "エージェントが、手順を読んで進め方を決める", 12, False, MUTED, maxw=w - 8)
        cx = x + w / 2
        s.file(cx - 150, y + 86, 110, 50, "手順", 14, "plain")
        s.arrow(cx - 36, y + 111, cx - 6, y + 111, TEAL, 2)
        s.label(cx, y + 62, 150, 98, "エージェント", "aiwhite", 14, sub=["集め方、書き方を", "その場で判断"], subsize=12)

    def flow(x, y, w):
        s.box(x, y, w, 190, "gray")
        s.text(x + w / 2, y + 22, "フロー", 16, True, INK)
        s.text(x + w / 2, y + 42, "人が、ステップを事前に決める", 12, False, MUTED, maxw=w - 8)
        bw = (w - 28 - 2 * 28) / 3
        for i, t in enumerate(["集める", "集計する", "書く"]):
            bx = x + 14 + i * (bw + 28)
            s.label(bx, y + 86, bw, 50, t, "white", 14, sub=f"ステップ {i + 1}", subsize=11)
            if i < 2:
                s.arrow(bx + bw + 3, y + 111, bx + bw + 25, y + 111)

    if not n:
        s = new("skill-vs-flow", n, (720, 206), None)
        skill(10, 8, 340)
        flow(370, 8, 340)
    else:
        s = new("skill-vs-flow", n, None, (400, 404))
        skill(10, 8, 380)
        flow(10, 206, 380)
    done(s)


def combined(n):
    chips = [("スキル", "weekly-report"), ("スペース", "PM-200 開発"), ("コネクタ", "Teams、Outlook")]
    if not n:
        s = new("combined", n, (720, 262), None)
        s.label(10, 10, 124, 92, "ルーチン", "white", 15, sub=["毎週金曜の", "16 時"], subsize=12)
        s.arrow(137, 56, 164, 56)
        s.label(168, 10, 238, 92, "フロー", "amber", 15, sub=["週報の作成", "集める → 集計する → 書く"], subsize=12)
        s.arrow(409, 56, 436, 56)
        s.label(440, 10, 116, 92, "フィード", "gray", 15, sub=["週報の", "下書き"], subsize=12)
        s.arrow(559, 56, 586, 56)
        s.label(590, 10, 120, 92, "拡張機能", "white", 15, sub=["Word で", "仕上げる"], subsize=12)
        s.arrow(287, 104, 287, 136)
        s.text(300, 120, "ステップで使う", 13, False, MUTED, "start")
        s.box(60, 140, 454, 114, "ai")
        s.text(287, 162, "エージェント「PM-200 アシスタント」", 15, True, TEAL_TX)
        for i, (t, sub) in enumerate(chips):
            s.label(74 + i * 144, 182, 138, 60, t, "aiwhite", 14, sub=sub, subsize=12)
    else:
        s = new("combined", n, None, (400, 548))
        s.label(60, 8, 280, 60, "ルーチン", "white", 15, sub="毎週金曜の 16 時", subsize=12)
        s.arrow(200, 70, 200, 94)
        s.label(60, 100, 280, 74, "フロー", "amber", 15, sub=["週報の作成", "集める → 集計する → 書く"], subsize=12)
        s.arrow(200, 176, 200, 208)
        s.text(214, 192, "ステップで使う", 13, False, MUTED, "start")
        s.box(10, 214, 380, 124, "ai")
        s.text(200, 236, "エージェント「PM-200 アシスタント」", 15, True, TEAL_TX)
        for i, (t, sub) in enumerate(chips):
            s.label(22 + i * 120, 262, 116, 62, t, "aiwhite", 14, sub=sub, subsize=11)
        s.arrow(200, 340, 200, 364)
        s.label(60, 370, 280, 60, "フィード", "gray", 15, sub="週報の下書き", subsize=12)
        s.arrow(200, 432, 200, 456)
        s.label(60, 462, 280, 60, "拡張機能", "white", 15, sub="Word で仕上げる", subsize=12)
    done(s)


def scene_flow(n):
    # (場面, 依頼する内容, レーン)。レーンは 0 が AWS Quick、1 が GitHub Copilot
    steps = [("打ち合わせ", "決定事項の整理", 0), ("実装", "コードの変更", 1), ("テスト", "作成と実行", 1),
             ("コードレビュー", "変更の確認", 1), ("報告", "週報の作成", 0)]
    if not n:
        s = new("scene-flow", n, (720, 250), None)
        s.box(10, 8, 700, 112, "ai")
        s.text(24, 26, "AWS Quick", 15, True, TEAL_TX, "start")
        s.box(10, 130, 700, 112, "gray")
        s.text(24, 224, "GitHub Copilot", 15, True, INK, "start")
        for i, (name, sub, lane) in enumerate(steps):
            x, y = 28 + i * 140, (164 if lane else 42)
            s.label(x, y, 104, 66, name, "white" if lane else "aiwhite", 13 if len(name) > 6 else 14, sub=sub, subsize=12)
        s.path("M80 110 V197 H164")
        s.arrow(275, 197, 305, 197)
        s.arrow(415, 197, 445, 197)
        s.path("M555 197 H640 V112")
    else:
        s = new("scene-flow", n, None, (400, 512))
        s.box(10, 8, 185, 496, "ai")
        s.text(102, 28, "AWS Quick", 15, True, TEAL_TX)
        s.box(205, 8, 185, 496, "gray")
        s.text(297, 28, "GitHub Copilot", 15, True, INK)
        for i, (name, sub, lane) in enumerate(steps):
            x, y = (219 if lane else 24), 46 + i * 96
            s.label(x, y, 157, 60, name, "white" if lane else "aiwhite", 14, sub=sub, subsize=12)
        s.path("M102 108 V172 H215")
        s.arrow(297, 205, 297, 235)
        s.arrow(297, 301, 297, 331)
        s.path("M297 397 V460 H185")
    done(s)


def _scenes(name, n, scenes, style):
    # 場面と、依頼の例を並べる。scenes は (場面, 使う機能, 依頼の文の行)
    tc = TEAL_TX if style == "ai" else INK
    if not n:
        s = new(name, n, (720, 8 + len(scenes) * 64), None)
        for i, (scene, sub, lines) in enumerate(scenes):
            y = 8 + i * 64
            s.label(10, y, 196, 56, scene, style, 15, color=tc, sub=sub, subsize=12)
            s.say(216, y, 494, 56, "".join(lines), 14, "依頼の例")
    else:
        lh, sh = (50 if scenes[0][1] else 40), 78
        s = new(name, n, None, (400, 8 + len(scenes) * (lh + sh + 20) - 6))
        for i, (scene, sub, lines) in enumerate(scenes):
            y = 8 + i * (lh + sh + 20)
            s.label(10, y, 380, lh, scene, style, 15, color=tc, sub=sub, subsize=12)
            s.say(10, y + lh + 6, 380, sh, lines, 14, "依頼の例")
    done(s)


def scene_quick(n):
    _scenes("scene-quick", n, [
        ("会議の後", "Teams のコネクタ", ["今日の定例の文字起こしから、", "決定事項と宿題をまとめて"]),
        ("休み明け", "Outlook、Teams のコネクタ", ["先週のメールと Teams の投稿から、", "対応が必要なものをまとめて"]),
        ("週次の報告", "スキル、スペース", ["今週の週報を作成して"]),
        ("報告資料の作成", "PowerPoint の拡張機能", ["この週報を、報告会用の 5 枚の", "スライドにして"]),
        ("技術の調査", "リサーチ", ["通信規格の改訂の内容を調べて、", "レポートにして"]),
    ], "ai")


def scene_copilot(n):
    _scenes("scene-copilot", n, [
        ("コードの調査", None, ["通信モジュールの受信処理の流れを", "説明して"]),
        ("実装と修正", None, ["通信モジュールに、", "再送の処理を追加して"]),
        ("テスト", None, ["追加した処理の単体テストを作成して、", "実行して"]),
        ("コードレビュー", None, ["変更したコードをレビューして"]),
    ], "gray")


def scene_split(n):
    # (場面, AWS Quick に依頼する内容, GitHub Copilot に依頼する内容)
    rows = [("仕様書のレビュー", ["Word の仕様書に、", "拡張機能でコメントを付ける"],
             ["リポジトリにある Markdown の", "仕様書を読み、指摘する"]),
            ("不具合の調査", ["不具合管理表と Teams の", "議論から経緯をまとめる"],
             ["コードから", "原因を調べる"]),
            ("試験結果の集計", ["Excel の試験結果の表を、", "拡張機能で集計する"],
             ["ログを集計するスクリプトを", "作成し、実行する"])]
    if not n:
        s = new("scene-split", n, (720, 262), None)
        s.label(160, 8, 270, 44, "AWS Quick", "ai", 16)
        s.label(440, 8, 270, 44, "GitHub Copilot", "gray", 16)
        for j, (name, a, b) in enumerate(rows):
            y = 62 + j * 66
            s.text(148, y + 29, name, 14, True, MUTED, "end")
            s.label(160, y, 270, 58, a, "aiwhite", 13, bold=False, color=INK)
            s.label(440, y, 270, 58, b, "plain", 13, bold=False)
    else:
        s = new("scene-split", n, None, (400, 492))
        for j, (name, a, b) in enumerate(rows):
            y = 8 + j * 166
            s.label(10, y, 380, 36, name, "gray", 15)
            s.text(22, y + 66, ["AWS", "Quick"], 12, True, TEAL_TX, "start", lh=16)
            s.label(92, y + 42, 298, 48, a, "aiwhite", 13, bold=False, color=INK)
            s.text(22, y + 120, ["GitHub", "Copilot"], 12, True, MUTED, "start", lh=16)
            s.label(92, y + 96, 298, 48, b, "plain", 13, bold=False)
    done(s)


FIGS = [overview, history, building_blocks, screen, availability,
        chat_input, modes, thinking_effort, artifact, citations, research,
        space_effect, space_share, space_chat,
        connector, connector_write,
        skill_effect, skill_folder, skill_create, skill_loading, skill_publish,
        agent_parts, agent_create, agent_context, agent_share,
        flow_example, step_types, flow_lifecycle, validation, routine,
        extension, ext_office, ext_browser,
        choose, skill_vs_flow, combined,
        scene_flow, scene_quick, scene_copilot, scene_split]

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
