# 図の SVG を書き出す。横長と、狭い画面用の -narrow を作る。
# 使い方：python3 make_svg.py（このフォルダに SVG を書き出す）
# PNG は render.js で書き出す：node render.js tiers.svg ../docs/img/tiers.png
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


def seg(s, x, y, w, h, text, kind, size=12, bold=False):
    # 棒の区分。kind: fixed（指示など）、msg（メッセージ）、free（空き）、sum（要約）、prompt（新しいプロンプト）
    fill, stroke, color, dash = {
        "fixed": (GRAY_BG, LIGHT, INK, False),
        "msg": (TEAL_BG, TEAL, TEAL_TX, False),
        "free": ("#ffffff", LIGHT, MUTED, True),
        "sum": (AMBER_BG, AMBER, "#7a4d0f", False),
        "prompt": ("#ffffff", NAVY, INK, False),
        "think": (TEAL_BG, TEAL, TEAL_TX, False),
    }[kind]
    d = ' stroke-dasharray="5 4"' if dash else ""
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>')
    if text:
        s.text(x + w / 2, y + h / 2, text, size, bold, color, maxw=w - 6)


def hl(t):
    # 入力の末尾に加えたトークンの強調
    return f'<tspan font-weight="700" fill="{TEAL_TX}">{t}</tspan>'


# ================================================================ 1章 LLM とは
def next_token(n):
    # LLM は、入力の続きのトークンを1つずつ予測し、入力の末尾に加えて繰り返す
    base = "CAN の受信フィルタを"
    rows = [(base, "追加"), (base + hl("追加"), "してください"), (base + "追加" + hl("してください"), "。")]
    if not n:
        s = new("next-token", n, (720, 250), None)
        s.text(215, 14, "入力", 14, True, MUTED)
        s.text(656, 14, "次のトークン", 14, True, MUTED)
        for i, (inp, out) in enumerate(rows):
            y = 30 + i * 78
            s.box(10, y, 410, 52, "plain")
            s.text(26, y + 26, inp, 15, False, INK, "start")
            s.arrow(424, y + 26, 462, y + 26)
            s.label(466, y, 90, 52, "LLM", "ai", 16)
            s.arrow(560, y + 26, 598, y + 26, TEAL)
            s.label(602, y, 108, 52, out, "aiwhite", 15)
            if i < 2:
                s.path(f"M656 {y + 54} V{y + 65} H330 V{y + 75}", TEAL, 1.8, dash=True)
                s.text(488, y + 65, "入力の末尾に加える", 12, False, TEAL_TX)
                s.add(f'<rect x="430" y="{y + 57}" width="116" height="16" fill="#ffffff"/>')
                s.text(488, y + 65, "入力の末尾に加える", 12, False, TEAL_TX)
    else:
        s = new("next-token", n, None, (400, 336))
        for i, (inp, out) in enumerate(rows):
            y = 8 + i * 112
            s.box(10, y, 380, 40, "plain")
            s.text(22, y + 20, inp, 14, False, INK, "start")
            s.arrow(115, y + 42, 115, y + 52)
            s.label(70, y + 54, 90, 36, "LLM", "ai", 15)
            s.arrow(164, y + 72, 206, y + 72, TEAL)
            s.label(210, y + 54, 130, 36, out, "aiwhite", 14)
            if i < 2:
                s.path(f"M275 {y + 92} V{y + 109}", TEAL, 1.8, dash=True)
                s.text(284, y + 100, "入力の末尾に加える", 11, False, TEAL_TX, "start")
    done(s)


def tokens(n):
    # テキストは、トークンに区切って処理される。OpenAI の o200k_base での区切り
    rows = [("受信フィルタを追加して", "11文字", ["受", "信", "フィ", "ル", "タ", "を", "追加", "して"]),
            ("Add a receive filter", "20文字", ["Add", "a", "receive", "filter"])]
    if not n:
        s = new("tokens", n, (720, 142), None)
        for i, (t, cnt, toks) in enumerate(rows):
            y = 8 + i * 74
            s.label(10, y, 236, 52, t, "plain", 15, sub=cnt, subsize=12)
            s.arrow(250, y + 26, 284, y + 26)
            x = 290
            for tok in toks:
                w = max(28, tw(tok, 15) + 14)
                seg(s, x, y + 8, w, 36, tok, "msg", 15)
                x += w + 5
            s.text(x + 9, y + 26, f"{len(toks)}トークン", 14, True, TEAL_TX, "start")
    else:
        s = new("tokens", n, None, (400, 226))
        for i, (t, cnt, toks) in enumerate(rows):
            y = 8 + i * 116
            s.label(10, y, 380, 42, f"{t}（{cnt}）", "plain", 14)
            s.arrow(200, y + 44, 200, y + 56)
            x = 10
            for tok in toks:
                w = max(28, tw(tok, 15) + 14)
                seg(s, x, y + 60, w, 36, tok, "msg", 15)
                x += w + 5
            s.text(x + 5, y + 78, f"{len(toks)}トークン", 13, True, TEAL_TX, "start")
    done(s)


def knowledge(n):
    # 学習は、開発元の企業がリリース前に行う。利用は、ユーザーがリリース後に行い、学習した知識は変わらない
    know = ["学習した知識", "（パラメータ）"]
    if not n:
        s = new("knowledge", n, (720, 216), None)
        # 学習
        s.box(8, 8, 296, 200, "outline", rx=10)
        s.text(22, 30, "学習", 16, True, NAVY, "start")
        s.text(22, 52, "リリース前に、開発元の企業が行う", 12.5, False, MUTED, "start", maxw=272)
        s.label(18, 74, 132, 84, "大量のテキスト", "gray", 15, sub=["学習の時点", "までのもの"], subsize=12)
        s.arrow(154, 116, 190, 116)
        s.label(194, 74, 100, 84, "LLM", "ai", 17, sub=know, subsize=12)
        # リリース
        s.arrow(308, 116, 360, 116, NAVY)
        s.text(334, 100, "リリース", 12.5, True, NAVY)
        # 利用
        s.box(364, 8, 348, 200, "outline", rx=10)
        s.text(378, 30, "利用", 16, True, NAVY, "start")
        s.text(378, 52, "リリース後に、ユーザーが行う", 12.5, False, MUTED, "start", maxw=320)
        s.label(374, 74, 96, 84, "入力", "white", 15, sub=["プロンプト、", "社内の情報など"], subsize=11.5)
        s.arrow(474, 116, 500, 116)
        s.label(504, 74, 100, 84, "LLM", "ai", 17, sub=know, subsize=12)
        s.arrow(608, 116, 634, 116, TEAL)
        s.label(638, 74, 64, 84, "出力", "aiwhite", 15)
        s.text(554, 184, "利用しても、学習した知識は変わらない", 12.5, True, TEAL_TX, maxw=330)
    else:
        s = new("knowledge", n, None, (400, 386))
        # 学習
        s.box(8, 8, 384, 150, "outline", rx=10)
        s.text(22, 28, "学習", 15, True, NAVY, "start")
        s.text(22, 48, "リリース前に、開発元の企業が行う", 12, False, MUTED, "start", maxw=360)
        s.label(36, 66, 144, 80, "大量のテキスト", "gray", 14, sub=["学習の時点", "までのもの"], subsize=12)
        s.arrow(184, 106, 220, 106)
        s.label(224, 66, 140, 80, "LLM", "ai", 16, sub=know, subsize=12)
        # リリース
        s.arrow(200, 162, 200, 198, NAVY)
        s.text(212, 179, "リリース", 12.5, True, NAVY, "start")
        # 利用
        s.box(8, 202, 384, 176, "outline", rx=10)
        s.text(22, 222, "利用", 15, True, NAVY, "start")
        s.text(22, 242, "リリース後に、ユーザーが行う", 12, False, MUTED, "start", maxw=360)
        s.label(18, 260, 112, 80, "入力", "white", 14, sub=["プロンプト、", "社内の情報など"], subsize=11.5)
        s.arrow(134, 300, 160, 300)
        s.label(164, 260, 122, 80, "LLM", "ai", 16, sub=know, subsize=12)
        s.arrow(290, 300, 316, 300, TEAL)
        s.label(320, 260, 62, 80, "出力", "aiwhite", 14)
        s.text(200, 358, "利用しても、学習した知識は変わらない", 12.5, True, TEAL_TX, maxw=360)
    done(s)


def history(n):
    # 会話の履歴は、リクエストのたびに、まとめて送り直される
    reqs = [["プロンプト1"], ["プロンプト1", "回答1", "プロンプト2"], ["プロンプト1", "回答1", "プロンプト2", "回答2", "プロンプト3"]]
    if not n:
        s = new("history", n, (720, 268), None)
        for i, items in enumerate(reqs):
            x0 = 10 + i * 240
            s.text(x0 + 110, 14, f"{i + 1}回目のリクエスト", 14, True, MUTED)
            top = 198 - len(items) * 30
            s.box(x0, top - 6, 220, 204 - top + 6, "plain")
            for j, it in enumerate(items):
                last = j == len(items) - 1
                seg(s, x0 + 12, top + j * 30, 196, 26, it, "prompt" if last else "fixed", 13, last)
            s.arrow(x0 + 60, 206, x0 + 60, 219)
            s.label(x0 + 20, 222, 80, 38, "LLM", "ai", 15)
            s.arrow(x0 + 104, 241, x0 + 128, 241, TEAL)
            s.label(x0 + 132, 222, 80, 38, f"回答{i + 1}", "aiwhite", 14)
    else:
        s = new("history", n, None, (400, 306))
        for i, items in enumerate(reqs):
            x0 = 8 + i * 130
            s.text(x0 + 62, 14, f"{i + 1}回目", 14, True, MUTED)
            top = 192 - len(items) * 28
            s.box(x0, top - 6, 124, 198 - top + 6, "plain")
            for j, it in enumerate(items):
                last = j == len(items) - 1
                seg(s, x0 + 6, top + j * 28, 112, 24, it, "prompt" if last else "fixed", 12, last)
            s.arrow(x0 + 62, 200, x0 + 62, 213)
            s.label(x0 + 22, 216, 80, 34, "LLM", "ai", 14)
            s.arrow(x0 + 62, 252, x0 + 62, 265, TEAL)
            s.label(x0 + 17, 268, 90, 32, f"回答{i + 1}", "aiwhite", 13)
    done(s)


# ================================================================ 2章 各社の LLM
def tiers(n):
    # Anthropic と OpenAI の4段階と、GitHub Copilot の分類
    a = [("Fable", "Claude Fable 5.2"), ("Opus", "Claude Opus 5.5"), ("Sonnet", "Claude Sonnet 5.5"), ("Haiku", "Claude Haiku 5.5")]
    o = [("Astra", "GPT-6.3 Astra"), ("Sol", "GPT-6.2 Sol"), ("Terra", "GPT-6.1 Terra"), ("Luna", "GPT-6 Luna")]
    if not n:
        s = new("tiers", n, (720, 262), None)
        s.path("M40 250 V62", MUTED, 2.2)
        s.text(74, 76, ["単価が", "高い"], 13, False, MUTED, lh=18)
        s.text(74, 234, ["単価が", "低い"], 13, False, MUTED, lh=18)
        for x, t in [(110, "Anthropic"), (310, "OpenAI"), (520, "GitHub Copilot の分類")]:
            s.label(x, 8, 190, 34, t, "gray", 14)
        for i in range(4):
            y = 50 + i * 52
            s.label(110, y, 190, 46, a[i][0], "plain", 16, sub=a[i][1], subsize=12)
            s.label(310, y, 190, 46, o[i][0], "plain", 16, sub=o[i][1], subsize=12)
        s.label(520, 50, 190, 98, "Powerful", "aiwhite", 15)
        s.label(520, 154, 190, 46, "Versatile", "aiwhite", 15)
        s.label(520, 206, 190, 46, "Lightweight", "aiwhite", 15)
    else:
        s = new("tiers", n, None, (400, 296))
        s.text(22, 30, "単価", 11, False, MUTED)
        s.text(22, 64, "高", 12, True, MUTED)
        s.path("M22 268 V78", MUTED, 2)
        s.text(22, 284, "低", 12, True, MUTED)
        for x, t in [(44, "Anthropic"), (162, "OpenAI"), (280, ["GitHub Copilot", "の分類"])]:
            s.label(x, 8, 112, 40, t, "gray", 12)
        for i in range(4):
            y = 56 + i * 60
            s.label(44, y, 112, 54, a[i][0], "plain", 15, sub=a[i][1], subsize=10)
            s.label(162, y, 112, 54, o[i][0], "plain", 15, sub=o[i][1], subsize=10)
        s.label(280, 56, 112, 114, "Powerful", "aiwhite", 14)
        s.label(280, 176, 112, 54, "Versatile", "aiwhite", 14)
        s.label(280, 236, 112, 54, "Lightweight", "aiwhite", 14)
    done(s)


def effort(n):
    # エフォートレベルを上げると、思考のトークンが増える（概念図）
    lv = ["低", "中", "高"]
    if not n:
        s = new("effort", n, (720, 176), None)
        s.text(10, 14, "エフォートレベル", 13, True, MUTED, "start")
        s.text(150, 14, "出力のトークン", 13, True, MUTED, "start")
        seg(s, 470, 5, 18, 18, "", "think")
        s.text(494, 14, "思考", 13, False, INK, "start")
        seg(s, 540, 5, 18, 18, "", "fixed")
        s.text(564, 14, "回答", 13, False, INK, "start")
        for i, w in enumerate([44, 160, 330]):
            y = 34 + i * 46
            s.text(64, y + 17, lv[i], 17, True, INK)
            seg(s, 150, y, w, 34, "思考", "think", 13)
            seg(s, 150 + w, y, 150, 34, "回答", "fixed", 13)
        s.path("M660 40 V150", MUTED, 2.2)
        s.text(690, 95, ["料金と", "時間が", "増える"], 12, False, MUTED, lh=17)
    else:
        s = new("effort", n, None, (400, 198))
        s.text(10, 14, "エフォートレベルと、出力のトークン", 12, True, MUTED, "start")
        seg(s, 268, 5, 16, 16, "", "think")
        s.text(289, 13, "思考", 12, False, INK, "start")
        seg(s, 330, 5, 16, 16, "", "fixed")
        s.text(351, 13, "回答", 12, False, INK, "start")
        for i, w in enumerate([36, 110, 200]):
            y = 34 + i * 44
            s.text(26, y + 16, lv[i], 16, True, INK)
            seg(s, 52, y, w, 32, "思考", "think", 12)
            seg(s, 52 + w, y, 96, 32, "回答", "fixed", 12)
        s.text(200, 182, "下ほど、料金と時間が増える", 12, False, MUTED)
    done(s)


# ================================================================ 3章 コンテキストウィンドウ
def context_window(n):
    # LLM は、コンテキストウィンドウにある情報だけを参照する
    if not n:
        s = new("context-window", n, (720, 196), None)
        s.label(10, 62, 100, 72, "LLM", "ai", 18)
        s.arrow(114, 98, 150, 98, TEAL)
        s.text(132, 82, "参照", 12.5, False, MUTED)
        s.box(154, 8, 356, 180, "white")
        s.text(332, 30, "コンテキストウィンドウ", 16, True, NAVY)
        s.text(332, 51, "トークン数に上限がある", 12.5, False, MUTED)
        s.label(168, 66, 206, 108, "入力", "gray", 15, sub=["指示、会話の履歴、", "ファイルの内容 など"], subsize=12.5)
        s.label(384, 66, 112, 108, "出力", "aiwhite", 15, sub="回答", subsize=12.5)
        s.box(540, 30, 170, 108, "outline", dash=True)
        s.text(625, 58, ["コンテキストウィンドウ", "にない情報"], 13, True, MUTED, lh=18)
        s.text(625, 104, ["読み込んでいないファイル", "別のセッションの会話"], 12, False, MUTED, lh=18)
        s.mark(585, 164, False, 18)
        s.text(598, 164, "参照できない", 13, True, RED, "start")
    else:
        s = new("context-window", n, None, (400, 366))
        s.label(150, 8, 100, 46, "LLM", "ai", 17)
        s.arrow(200, 58, 200, 84, TEAL)
        s.text(212, 71, "参照", 12.5, False, MUTED, "start")
        s.box(10, 88, 380, 172, "white")
        s.text(200, 110, "コンテキストウィンドウ", 16, True, NAVY)
        s.text(200, 131, "トークン数に上限がある", 12.5, False, MUTED)
        s.label(22, 146, 226, 102, "入力", "gray", 15, sub=["指示、会話の履歴、", "ファイルの内容 など"], subsize=12.5)
        s.label(258, 146, 120, 102, "出力", "aiwhite", 15, sub="回答", subsize=12.5)
        s.box(10, 274, 380, 84, "outline", dash=True)
        s.text(200, 292, "コンテキストウィンドウにない情報", 13, True, MUTED)
        s.text(200, 313, "読み込んでいないファイル、別のセッションの会話", 12, False, MUTED)
        s.mark(150, 338, False, 18)
        s.text(163, 338, "参照できない", 13, True, RED, "start")
    done(s)


CONTENTS = [(["システム", "プロンプト"], "System Prompt", 110, "fixed"), ("カスタム指示", "Custom Instructions", 120, "fixed"),
            ("ツールの定義", "System Tools、MCP Tools", 150, "fixed"), ("メッセージ", "Messages", 180, "msg"),
            ("空き", "Free Space", 90, "free"), ("バッファ", "Buffer", 50, "free")]


def context_contents(n):
    # コンテキストウィンドウの中身。Copilot CLI の /context の項目
    if not n:
        s = new("context-contents", n, (720, 182), None)
        s.line(10, 24, 710, 24, MUTED, 1.5)
        s.line(10, 18, 10, 30, MUTED, 1.5)
        s.line(710, 18, 710, 30, MUTED, 1.5)
        s.add('<rect x="250" y="4" width="220" height="18" fill="#ffffff"/>')
        s.text(360, 13, "コンテキストウィンドウ（上限まで）", 13, True, MUTED)
        x = 10
        for name, eng, w, kind in CONTENTS:
            seg(s, x, 38, w, 56, name, kind, 10.5 if w < 60 else 13, True)
            s.text(x + w / 2, 108, eng, 10.5, False, MUTED)
            x += w
        s.line(12, 126, 388, 126, MUTED, 1.5)
        s.text(200, 144, "プロンプトを入力する前から入っている", 13, False, INK)
        s.line(392, 126, 568, 126, TEAL, 1.5)
        s.text(480, 144, "会話が続くと増える", 13, True, TEAL_TX)
        s.text(480, 164, "プロンプト、回答、ツールの実行結果", 11.5, False, MUTED)
    else:
        s = new("context-contents", n, None, (400, 356))
        s.text(243, 14, "コンテキストウィンドウ（上限まで）", 13, True, MUTED)
        y = 28
        for name, eng, w, kind in CONTENTS:
            h = 62 if kind == "msg" else 44
            seg(s, 96, y, 294, h, "", kind)
            c = TEAL_TX if kind == "msg" else (MUTED if kind == "free" else INK)
            s.text(108, y + (20 if kind == "msg" else h / 2), "".join(name) if isinstance(name, list) else name, 13, True, c, "start")
            s.text(380, y + (20 if kind == "msg" else h / 2), eng, 10.5, False, MUTED, "end")
            if kind == "msg":
                s.text(108, y + 42, "プロンプト、回答、ツールの実行結果", 11.5, False, MUTED, "start")
            y += h + 6
        s.line(86, 30, 86, 176, MUTED, 1.5)
        s.text(44, 103, ["プロンプトを", "入力する前", "から", "入っている"], 11.5, False, INK, lh=16)
        s.line(86, 180, 86, 238, TEAL, 1.5)
        s.text(44, 209, ["会話が続くと", "増える"], 11.5, True, TEAL_TX, lh=16)
    done(s)


def context_growth(n):
    # 会話が続くと、1回のリクエストで送る入力が増え、上限に近づく
    names = ["1回目", "2回目", "3回目", "続けると"]
    if not n:
        s = new("context-growth", n, (720, 206), None)
        s.text(112, 14, "1回のリクエストで送る入力", 13, True, MUTED, "start")
        s.line(660, 26, 660, 198, RED, 1.8, dash=True)
        s.text(660, 14, "上限", 13, True, RED)
        for i, w in enumerate([30, 110, 190, 420]):
            y = 30 + i * 40 + (16 if i == 3 else 0)
            s.text(100, y + 16, names[i], 14, True, INK, "end")
            seg(s, 112, y, 112, 32, "指示、ツールの定義", "fixed", 11)
            seg(s, 224, y, w, 32, "メッセージ" if w >= 80 else "", "msg", 12.5)
        s.text(168, 152, "⋮", 16, True, MUTED)
    else:
        s = new("context-growth", n, None, (400, 210))
        s.text(72, 14, "1回のリクエストで送る入力", 12.5, True, MUTED, "start")
        s.line(380, 26, 380, 202, RED, 1.8, dash=True)
        s.text(376, 14, "上限", 12.5, True, RED)
        for i, w in enumerate([18, 60, 104, 226]):
            y = 30 + i * 40 + (16 if i == 3 else 0)
            s.text(64, y + 16, names[i], 13, True, INK, "end")
            seg(s, 72, y, 70, 32, "指示など", "fixed", 11)
            seg(s, 142, y, w, 32, "メッセージ" if w >= 80 else "", "msg", 12)
        s.text(107, 152, "⋮", 16, True, MUTED)
    done(s)


# ================================================================ 4章 コンテキストの管理
def session_switch(n):
    # 新しいセッションは、履歴のないコンテキストウィンドウで始まる
    if not n:
        s = new("session-switch", n, (720, 192), None)
        s.text(10, 14, "セッション1：受信フィルタの追加", 14, True, INK, "start")
        seg(s, 10, 28, 112, 40, "指示、ツールの定義", "fixed", 11)
        seg(s, 122, 28, 520, 40, "受信フィルタの調査、実装、テストの履歴", "msg", 13)
        seg(s, 642, 28, 68, 40, "空き", "free", 12)
        s.arrow(360, 72, 360, 112, NAVY)
        s.text(374, 92, "別の作業に移るので、新しいセッションを始める", 13, False, INK, "start")
        s.text(10, 128, "セッション2：ビルドスクリプトの修正", 14, True, INK, "start")
        seg(s, 10, 142, 112, 40, "指示、ツールの定義", "fixed", 11)
        seg(s, 122, 142, 84, 40, "プロンプト", "prompt", 13, True)
        seg(s, 206, 142, 504, 40, "空き（セッション1の履歴は入らない）", "free", 13)
    else:
        s = new("session-switch", n, None, (400, 226))
        s.text(10, 14, "セッション1：受信フィルタの追加", 13, True, INK, "start")
        seg(s, 10, 28, 70, 40, "指示など", "fixed", 11)
        seg(s, 80, 28, 268, 40, "調査、実装、テストの履歴", "msg", 12.5)
        seg(s, 348, 28, 42, 40, "空き", "free", 11.5)
        s.arrow(60, 72, 60, 142, NAVY)
        s.text(74, 107, ["別の作業に移るので、", "新しいセッションを始める"], 12.5, False, INK, "start", lh=18)
        s.text(10, 160, "セッション2：ビルドスクリプトの修正", 13, True, INK, "start")
        seg(s, 10, 174, 70, 40, "指示など", "fixed", 11)
        seg(s, 80, 174, 76, 40, "プロンプト", "prompt", 12, True)
        seg(s, 156, 174, 234, 40, "空き（履歴は入らない）", "free", 12)
    done(s)


def compaction(n):
    # 圧縮は、会話の履歴を要約に置き換える
    if not n:
        s = new("compaction", n, (720, 208), None)
        s.text(10, 14, "圧縮の前", 14, True, INK, "start")
        seg(s, 10, 28, 112, 40, "指示、ツールの定義", "fixed", 11)
        seg(s, 122, 28, 500, 40, "メッセージ（プロンプト、回答、ツールの実行結果）", "msg", 13)
        seg(s, 622, 28, 88, 40, "空き", "free", 12)
        s.arrow(360, 72, 360, 112, NAVY)
        s.text(374, 92, "圧縮（/compact、または自動）", 13, False, INK, "start")
        s.text(10, 128, "圧縮の後", 14, True, INK, "start")
        seg(s, 10, 142, 112, 40, "指示、ツールの定義", "fixed", 11)
        seg(s, 122, 142, 130, 40, "履歴の要約", "sum", 13, True)
        seg(s, 252, 142, 458, 40, "空き", "free", 12)
        s.text(187, 197, "細部は含まれないことがある", 12, False, "#7a4d0f")
    else:
        s = new("compaction", n, None, (400, 226))
        s.text(10, 14, "圧縮の前", 13, True, INK, "start")
        seg(s, 10, 28, 70, 40, "指示など", "fixed", 11)
        seg(s, 80, 28, 262, 40, "メッセージ", "msg", 12.5)
        seg(s, 342, 28, 48, 40, "空き", "free", 11.5)
        s.arrow(60, 72, 60, 124, NAVY)
        s.text(74, 98, "圧縮（/compact、または自動）", 12.5, False, INK, "start")
        s.text(10, 142, "圧縮の後", 13, True, INK, "start")
        seg(s, 10, 156, 70, 40, "指示など", "fixed", 11)
        seg(s, 80, 156, 90, 40, "履歴の要約", "sum", 12, True)
        seg(s, 170, 156, 220, 40, "空き", "free", 12)
        s.text(125, 212, "細部は含まれないことがある", 11.5, False, "#7a4d0f")
    done(s)


def subagent(n):
    # サブエージェントは、別のコンテキストウィンドウで作業し、結果だけを返す
    if not n:
        s = new("subagent", n, (720, 236), None)
        s.box(10, 8, 300, 220, "white")
        s.text(160, 28, "メインのコンテキストウィンドウ", 14, True, NAVY)
        seg(s, 22, 46, 276, 30, "会話の履歴", "fixed", 13)
        seg(s, 22, 82, 276, 30, "依頼「送信処理を調査して」", "prompt", 13)
        s.text(160, 150, ["調査で読み込んだファイルは", "入らない"], 12, False, MUTED, lh=17)
        seg(s, 22, 190, 276, 30, "調査の結果", "msg", 13, True)
        s.box(410, 8, 300, 220, "ai")
        s.text(560, 28, "サブエージェントのコンテキストウィンドウ", 13, True, TEAL_TX)
        seg(s, 422, 82, 276, 30, "依頼された作業", "prompt", 13)
        seg(s, 422, 118, 276, 30, "読み込んだファイルの内容", "fixed", 13)
        seg(s, 422, 154, 276, 30, "検索の結果", "fixed", 13)
        seg(s, 422, 190, 276, 30, "調査の結果", "msg", 13, True)
        s.arrow(314, 97, 406, 97, NAVY)
        s.text(360, 84, "作業を依頼", 12.5, False, INK)
        s.arrow(406, 205, 314, 205, TEAL)
        s.text(360, 192, "結果だけを返す", 12.5, False, TEAL_TX)
    else:
        s = new("subagent", n, None, (400, 420))
        s.box(10, 8, 380, 146, "white")
        s.text(200, 28, "メインのコンテキストウィンドウ", 14, True, NAVY)
        seg(s, 22, 44, 356, 30, "会話の履歴", "fixed", 13)
        seg(s, 22, 80, 356, 30, "依頼「送信処理を調査して」", "prompt", 13)
        seg(s, 22, 116, 356, 30, "調査の結果", "msg", 13, True)
        s.arrow(110, 158, 110, 212, NAVY)
        s.text(120, 185, "作業を依頼", 12.5, False, INK, "start")
        s.arrow(250, 212, 250, 158, TEAL)
        s.text(260, 185, "結果だけを返す", 12.5, False, TEAL_TX, "start")
        s.box(10, 216, 380, 196, "ai")
        s.text(200, 236, "サブエージェントのコンテキストウィンドウ", 13, True, TEAL_TX)
        seg(s, 22, 252, 356, 30, "依頼された作業", "prompt", 13)
        seg(s, 22, 288, 356, 30, "読み込んだファイルの内容", "fixed", 13)
        seg(s, 22, 324, 356, 30, "検索の結果", "fixed", 13)
        seg(s, 22, 372, 356, 30, "調査の結果", "msg", 13, True)
    done(s)


# ================================================================ 5章 ハーネス
def harness(n):
    # 人は、ハーネスを介して LLM を使う。ハーネスは、LLM をコンテキストとツールにつなぐ
    if not n:
        s = new("harness", n, (720, 216), None)
        s.label(10, 40, 96, 72, "人", "human", 18)
        s.box(172, 8, 318, 200, "white")
        s.text(331, 30, "ハーネス", 17, True, NAVY)
        s.text(331, 51, "GitHub Copilot", 13, False, MUTED)
        s.text(331, 86, "LLM を、コンテキストとツールにつなぐ", 13, False, INK)
        s.line(257, 100, 257, 118, LIGHT, 1.5)
        s.line(405, 100, 405, 118, LIGHT, 1.5)
        s.label(184, 120, 146, 76, "コンテキスト", "gray", 14, sub=["ファイル、カスタム指示、", "会話の履歴"], subsize=11)
        s.label(332, 120, 146, 76, "ツール", "gray", 14, sub=["ファイルの読み書き、", "コマンドの実行"], subsize=11)
        s.label(580, 40, 130, 72, "LLM", "ai", 18)
        s.arrow(110, 62, 168, 62, NAVY)
        s.text(139, 49, "プロンプト", 12, False, INK)
        s.arrow(168, 92, 110, 92, MUTED)
        s.text(139, 107, "回答", 12, False, MUTED)
        s.arrow(494, 62, 576, 62, NAVY)
        s.text(535, 49, "リクエスト", 12, False, INK)
        s.arrow(576, 92, 494, 92, TEAL)
        s.text(535, 114, ["回答、ツール", "の呼び出し"], 11.5, False, TEAL_TX, lh=15)
    else:
        s = new("harness", n, None, (400, 388))
        s.label(150, 8, 100, 44, "人", "human", 17)
        s.arrow(170, 56, 170, 92, NAVY)
        s.text(160, 74, "プロンプト", 12, False, INK, "end")
        s.arrow(230, 92, 230, 56, MUTED)
        s.text(240, 74, "回答", 12, False, MUTED, "start")
        s.box(10, 96, 380, 180, "white")
        s.text(200, 118, "ハーネス", 17, True, NAVY)
        s.text(200, 139, "GitHub Copilot", 13, False, MUTED)
        s.text(200, 164, "LLM を、コンテキストとツールにつなぐ", 13, False, INK)
        s.label(22, 182, 172, 82, "コンテキスト", "gray", 14, sub=["ファイル、カスタム指示、", "会話の履歴"], subsize=11.5)
        s.label(206, 182, 172, 82, "ツール", "gray", 14, sub=["ファイルの読み書き、", "コマンドの実行"], subsize=11.5)
        s.arrow(170, 280, 170, 328, NAVY)
        s.text(160, 304, "リクエスト", 12, False, INK, "end")
        s.arrow(230, 328, 230, 280, TEAL)
        s.text(240, 304, "回答、ツールの呼び出し", 12, False, TEAL_TX, "start")
        s.label(140, 332, 120, 48, "LLM", "ai", 17)
    done(s)


def agent_loop(n):
    # プロンプトから回答までの流れ。LLM はツールの呼び出しを返し、実行するのはハーネス
    H, A, L = "h", "a", "l"
    if not n:
        steps = [(H, A, "「CAN の受信フィルタを追加して」"),
                 (A, L, "指示、コンテキスト、ツールの定義、プロンプト"),
                 (L, A, "ツールの呼び出し「can_driver.c を読む」"),
                 (A, A, "ファイルを読む"),
                 (A, L, "それまでの履歴、ファイルの内容"),
                 (L, A, "ツールの呼び出し「can_driver.c を編集する」"),
                 (A, A, "承認を確認し、ファイルを編集する"),
                 (A, L, "それまでの履歴、編集の結果"),
                 (L, A, "回答「受信フィルタを追加しました」"),
                 (A, H, "回答")]
        s = new("agent-loop", n, (720, 448), None)
        xs = {H: 70, A: 310, L: 620}
        s.label(20, 8, 100, 36, "人", "human", 16)
        s.label(220, 8, 180, 36, "ハーネス", "white", 16)
        s.label(560, 8, 120, 36, "LLM", "ai", 16)
        for k in xs:
            s.line(xs[k], 46, xs[k], 440, LIGHT, 1.5, dash=True)
        for i, (f, t, text) in enumerate(steps):
            y = 76 + i * 38
            if f == t:
                s.label(200, y - 14, 220, 28, text, "gray", 12.5, bold=False)
                continue
            col = TEAL if f == L else (MUTED if t == H else NAVY)
            pad = 4 if xs[t] > xs[f] else -4
            s.arrow(xs[f] + pad, y, xs[t] - pad, y, col)
            s.text((xs[f] + xs[t]) / 2, y - 11, text, 12.5, False, TEAL_TX if f == L else INK)
    else:
        steps = [(H, A, ["「CAN の受信フィルタ", "を追加して」"]),
                 (A, L, ["指示、コンテキスト、", "ツールの定義、プロンプト"]),
                 (L, A, ["ツールの呼び出し", "「can_driver.c を読む」"]),
                 (A, A, ["ファイルを読む"]),
                 (A, L, ["それまでの履歴、", "ファイルの内容"]),
                 (L, A, ["ツールの呼び出し", "「can_driver.c を編集」"]),
                 (A, A, ["承認を確認し、", "ファイルを編集する"]),
                 (A, L, ["それまでの履歴、", "編集の結果"]),
                 (L, A, ["回答「受信フィルタを", "追加しました」"]),
                 (A, H, ["回答"])]
        s = new("agent-loop", n, None, (400, 580))
        xs = {H: 40, A: 190, L: 356}
        s.label(6, 8, 68, 34, "人", "human", 15)
        s.label(132, 8, 116, 34, "ハーネス", "white", 15)
        s.label(322, 8, 68, 34, "LLM", "ai", 15)
        for k in xs:
            s.line(xs[k], 44, xs[k], 572, LIGHT, 1.5, dash=True)
        for i, (f, t, text) in enumerate(steps):
            y = 92 + i * 52
            if f == t:
                h = 26 if len(text) == 1 else 40
                s.label(110, y - h / 2 - 6, 160, h, text, "gray", 11.5, bold=False)
                continue
            col = TEAL if f == L else (MUTED if t == H else NAVY)
            pad = 4 if xs[t] > xs[f] else -4
            s.arrow(xs[f] + pad, y, xs[t] - pad, y, col)
            ty = y - 10 - (len(text) - 1) * 7.5
            s.text((xs[f] + xs[t]) / 2, ty, text, 11.5, False, TEAL_TX if f == L else INK, lh=15)
    done(s)


def copilot_harness(n):
    # VS Code と GitHub Copilot CLI は、同じ Copilot ハーネスを使う
    funcs = [("リクエストの準備", "（5.2）"), ("ツールの実行と承認", "（5.2）"), ("会話の履歴の管理", "（1.4）"), ("圧縮", "（4.2）"), ("サブエージェント", "（4.3）")]
    if not n:
        s = new("copilot-harness", n, (720, 226), None)
        for x, t in [(60, "VS Code"), (270, "GitHub Copilot CLI"), (480, "GitHub Copilot app")]:
            s.label(x, 8, 180, 42, t, "white", 14)
            s.arrow(x + 90, 53, x + 90, 82, NAVY)
        s.box(10, 86, 700, 132, "ai")
        s.text(360, 108, "Copilot ハーネス（共通のランタイム）", 16, True, TEAL_TX)
        for i, (t, ch) in enumerate(funcs):
            s.label(20 + i * 138, 128, 128, 78, t, "aiwhite", 12.5, sub=ch, subsize=12)
    else:
        s = new("copilot-harness", n, None, (400, 336))
        for x, t in [(10, "VS Code"), (140, ["GitHub", "Copilot CLI"]), (270, ["GitHub", "Copilot app"])]:
            s.label(x, 8, 120, 48, t, "white", 12.5)
            s.arrow(x + 60, 59, x + 60, 84, NAVY)
        s.box(10, 88, 380, 240, "ai")
        s.text(200, 112, ["Copilot ハーネス", "（共通のランタイム）"], 15, True, TEAL_TX, lh=20)
        for i, (t, ch) in enumerate(funcs):
            x = 22 + (i % 2) * 182 if i < 4 else 113
            y = 142 + (i // 2) * 60
            s.label(x, y, 174, 52, t, "aiwhite", 13, sub=ch, subsize=11.5)
    done(s)


def model_harness(n):
    # モデルとハーネスは別に選ぶ。モデルを切り替えても、ハーネスは変わらない
    models = ["Claude Sonnet 5.5", "GPT-6.1 Terra", "Claude Opus 5.5", "GPT-6.3 Astra"]
    if not n:
        s = new("model-harness", n, (720, 196), None)
        s.box(10, 8, 700, 180, "white")
        s.text(130, 78, "Copilot ハーネス", 17, True, NAVY)
        s.text(130, 116, ["モデルを切り替えても、", "ハーネスは変わらない"], 13, False, MUTED, lh=19)
        s.box(250, 22, 446, 152, "gray")
        s.text(473, 42, "モデル（モデルピッカーで切り替える）", 13, True, INK)
        for i, m in enumerate(models):
            x, y = 262 + (i % 2) * 214, 60 + (i // 2) * 52
            if i == 0:
                s.label(x, y, 206, 42, m, "ai", 14, sub="選択中", subsize=11.5)
            else:
                s.label(x, y, 206, 42, m, "plain", 14, bold=False)
    else:
        s = new("model-harness", n, None, (400, 300))
        s.box(10, 8, 380, 284, "white")
        s.text(200, 32, "Copilot ハーネス", 17, True, NAVY)
        s.text(200, 56, "モデルを切り替えても、ハーネスは変わらない", 12.5, False, MUTED)
        s.box(22, 74, 356, 206, "gray")
        s.text(200, 94, "モデル（モデルピッカーで切り替える）", 12.5, True, INK)
        for i, m in enumerate(models):
            y = 110 + i * 42
            if i == 0:
                s.label(34, y, 332, 36, m + "（選択中）", "ai", 13.5)
            else:
                s.label(34, y, 332, 36, m, "plain", 13.5, bold=False)
    done(s)


FIGS = [next_token, tokens, knowledge, history,
        tiers, effort,
        context_window, context_contents, context_growth,
        session_switch, compaction, subagent,
        harness, agent_loop, copilot_harness, model_harness]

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
