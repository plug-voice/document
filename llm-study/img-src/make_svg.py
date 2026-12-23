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


def parameters(n):
    # LLM は、入力を、ノード間の接続ごとのパラメータで計算して、次のトークンを予測する
    def net(s, pts, weights, r, vertical):
        # pts[層][ノード] = (x, y)。線を先に、ノードを後に描く
        for a, b in zip(pts, pts[1:]):
            for x1, y1 in a:
                for x2, y2 in b:
                    s.line(x1, y1, x2, y2, "#b9c7d3", 1.1)
        for (la, na, nb, val) in weights:
            x1, y1 = pts[la][na]
            x2, y2 = pts[la + 1][nb]
            s.line(x1, y1, x2, y2, TEAL, 2.4)
        for layer in pts:
            for x, y in layer:
                s.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{TEAL}" stroke-width="1.8"/>')
        for (la, na, nb, val) in weights:
            x1, y1 = pts[la][na]
            x2, y2 = pts[la + 1][nb]
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
            s.add(f'<rect x="{mx - 17}" y="{my - 9}" width="34" height="18" rx="9" fill="#ffffff" stroke="{TEAL}" stroke-width="1.2"/>')
            s.text(mx, my, val, 10.5, True, TEAL_TX)
        for layer in pts:
            (xa, ya), (xb, yb) = layer[-2], layer[-1]
            s.text((xa + xb) / 2, (ya + yb) / 2, "…" if vertical else "⋮", 14, True, TEAL_TX)

    weights = [(0, 0, 1, "0.8"), (1, 2, 0, "−1.2"), (2, 1, 3, "0.3")]
    if not n:
        s = new("parameters", n, (720, 254), None)
        s.label(10, 92, 144, 68, "入力", "white", 14, sub=["「CAN の受信", "フィルタを」"], subsize=11.5)
        s.arrow(158, 126, 196, 126, NAVY)
        s.box(200, 8, 370, 238, "ai")
        s.text(385, 27, "LLM", 15, True, TEAL_TX)
        s.text(385, 46, "大量のパラメータを持つニューラルネットワーク", 12, False, TEAL_TX)
        pts = [[(x, y) for y in (76, 108, 140, 200)] for x in (250, 340, 430, 520)]
        net(s, pts, weights, 9, False)
        s.add(f'<circle cx="262" cy="229" r="6" fill="#ffffff" stroke="{TEAL}" stroke-width="1.8"/>')
        s.text(274, 229, "ノード", 12, False, INK, "start")
        s.line(334, 229, 360, 229, TEAL, 2.4)
        s.text(368, 229, "パラメータ（接続ごとの数値）", 12, False, INK, "start")
        s.arrow(574, 126, 612, 126, TEAL)
        s.label(616, 92, 94, 68, "次のトークン", "aiwhite", 12.5, sub="「追加」", subsize=12)
    else:
        s = new("parameters", n, None, (400, 436))
        s.label(80, 8, 240, 48, "入力", "white", 13.5, sub="「CAN の受信フィルタを」", subsize=11.5)
        s.arrow(200, 60, 200, 84, NAVY)
        s.box(10, 88, 380, 262, "ai")
        s.text(200, 107, "LLM", 15, True, TEAL_TX)
        s.text(200, 126, "大量のパラメータを持つニューラルネットワーク", 11.5, False, TEAL_TX)
        pts = [[(x, y) for x in (80, 150, 220, 320)] for y in (156, 204, 252, 300)]
        net(s, pts, weights, 9, True)
        s.add(f'<circle cx="62" cy="331" r="6" fill="#ffffff" stroke="{TEAL}" stroke-width="1.8"/>')
        s.text(74, 331, "ノード", 12, False, INK, "start")
        s.line(132, 331, 158, 331, TEAL, 2.4)
        s.text(166, 331, "パラメータ（接続ごとの数値）", 12, False, INK, "start")
        s.arrow(200, 354, 200, 378, TEAL)
        s.label(100, 382, 200, 46, "次のトークン", "aiwhite", 13, sub="「追加」", subsize=12)
    done(s)


def knowledge(n):
    # 学習は、開発元の企業がリリース前に行う。利用は、ユーザーがリリース後に行い、学習した知識は変わらない
    if not n:
        s = new("knowledge", n, (720, 320), None)
        know = "学習した知識（パラメータ）"
        # 学習
        s.box(8, 8, 704, 118, "outline", rx=10)
        s.text(22, 28, "学習（リリース前）", 15, True, NAVY, "start")
        s.label(24, 44, 120, 70, "開発元の企業", "human", 14)
        s.arrow(148, 79, 196, 79)
        s.text(172, 66, "渡す", 12.5, False, MUTED)
        s.label(200, 44, 180, 70, "大量のテキスト", "gray", 15, sub="学習の時点までのもの", subsize=12)
        s.arrow(384, 79, 432, 79)
        s.text(408, 66, "学習", 12.5, False, MUTED)
        s.label(436, 44, 176, 70, "LLM", "ai", 17, sub=know, subsize=12)
        # リリース
        s.arrow(524, 130, 524, 166, NAVY)
        s.text(536, 148, "リリース", 12.5, True, NAVY, "start")
        # 利用
        s.box(8, 170, 704, 142, "outline", rx=10)
        s.text(22, 190, "利用（リリース後）", 15, True, NAVY, "start")
        s.label(24, 206, 120, 70, "ユーザー", "human", 14)
        s.arrow(148, 241, 196, 241)
        s.text(172, 228, "渡す", 12.5, False, MUTED)
        s.label(200, 206, 180, 70, "入力", "white", 15, sub="プロンプト、社内の情報など", subsize=12)
        s.arrow(384, 241, 432, 241)
        s.label(436, 206, 176, 70, "LLM", "ai", 17, sub=know, subsize=12)
        s.arrow(616, 241, 640, 241, TEAL)
        s.label(644, 206, 58, 70, "出力", "aiwhite", 14)
        s.text(524, 295, "利用しても、学習した知識は変わらない", 12.5, True, TEAL_TX)
    else:
        s = new("knowledge", n, None, (400, 356))
        know = ["学習した知識", "（パラメータ）"]
        # 学習
        s.box(4, 6, 392, 112, "outline", rx=10)
        s.text(16, 24, "学習（リリース前）", 14, True, NAVY, "start")
        s.label(14, 40, 86, 68, ["開発元の", "企業"], "human", 13)
        s.arrow(103, 74, 129, 74)
        s.text(116, 61, "渡す", 11.5, False, MUTED)
        s.label(132, 40, 112, 68, "大量のテキスト", "gray", 13, sub=["学習の時点", "までのもの"], subsize=11)
        s.arrow(247, 74, 273, 74)
        s.text(260, 61, "学習", 11.5, False, MUTED)
        s.label(276, 40, 110, 68, "LLM", "ai", 15, sub=know, subsize=11)
        # リリース
        s.arrow(331, 122, 331, 154, NAVY)
        s.text(322, 138, "リリース", 12, True, NAVY, "end")
        # 利用
        s.box(4, 158, 392, 190, "outline", rx=10)
        s.text(16, 176, "利用（リリース後）", 14, True, NAVY, "start")
        s.label(14, 192, 86, 68, "ユーザー", "human", 13)
        s.arrow(103, 226, 129, 226)
        s.text(116, 213, "渡す", 11.5, False, MUTED)
        s.label(132, 192, 112, 68, "入力", "white", 13, sub=["プロンプト、", "社内の情報など"], subsize=11)
        s.arrow(247, 226, 273, 226)
        s.label(276, 192, 110, 68, "LLM", "ai", 15, sub=know, subsize=11)
        s.arrow(331, 264, 331, 290, TEAL)
        s.label(276, 294, 110, 44, "出力", "aiwhite", 14)
        s.text(140, 316, ["利用しても、", "学習した知識は変わらない"], 12, True, TEAL_TX, lh=17)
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
def multimodal(n):
    # マルチモーダル LLM は、テキストと画像をどちらもトークンに変換して入力にし、テキストを出力する
    prompt = ["この図の受信フィルタの", "動作を説明して"]

    def picture(s, x, y, w, h):
        # 仕様書の図（ブロック図）と、小さな領域に分ける線
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#ffffff" stroke="{LIGHT}" stroke-width="1.5"/>')
        bw, bh = w * 0.26, h * 0.34
        for i in range(2):
            bx = x + w * 0.12 + i * w * 0.5
            s.add(f'<rect x="{bx:.1f}" y="{y + h * 0.33:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" fill="{GRAY_BG}" stroke="{MUTED}" stroke-width="1.5"/>')
        s.add(f'<line x1="{x + w * 0.38:.1f}" y1="{y + h * 0.5:.1f}" x2="{x + w * 0.62:.1f}" y2="{y + h * 0.5:.1f}" stroke="{MUTED}" stroke-width="1.5"/>')
        for i in range(1, 4):
            gx = x + w * i / 4
            s.add(f'<line x1="{gx:.1f}" y1="{y}" x2="{gx:.1f}" y2="{y + h}" stroke="{TEAL}" stroke-width="1" stroke-dasharray="3 3"/>')
        for i in range(1, 3):
            gy = y + h * i / 3
            s.add(f'<line x1="{x}" y1="{gy:.1f}" x2="{x + w}" y2="{gy:.1f}" stroke="{TEAL}" stroke-width="1" stroke-dasharray="3 3"/>')

    def toks(s, x, y, cols, rows, size=18, gap=4):
        for r in range(rows):
            for c in range(cols):
                seg(s, x + c * (size + gap), y + r * (size + gap), size, size, "", "msg")

    if not n:
        s = new("multimodal", n, (720, 236), None)
        s.label(8, 88, 76, 60, "ユーザー", "human", 13.5)
        s.path("M84 118 H112 V46 H124", MUTED)
        s.path("M84 118 H112 V166 H124", MUTED)
        s.text(97, 106, "渡す", 12, False, MUTED)
        # テキスト
        s.label(128, 12, 186, 68, "テキスト", "white", 15, sub=prompt, subsize=12)
        s.arrow(318, 46, 346, 46)
        toks(s, 352, 37, 6, 1)
        s.text(416, 70, "テキストのトークン", 12, False, MUTED)
        # 画像
        s.box(128, 100, 186, 128, "white")
        s.text(221, 116, "画像", 15, True, INK)
        picture(s, 173, 130, 96, 66)
        s.text(221, 212, "仕様書の図", 12, False, MUTED)
        s.arrow(318, 166, 346, 166)
        toks(s, 374, 135, 4, 3)
        s.text(416, 212, "画像のトークン", 12, False, MUTED)
        # LLM と出力
        s.arrow(486, 46, 506, 46, TEAL)
        s.arrow(486, 166, 506, 166, TEAL)
        s.label(510, 12, 124, 216, ["マルチモーダル", "LLM"], "ai", 15)
        s.arrow(638, 120, 652, 120, TEAL)
        s.label(656, 86, 56, 68, "出力", "aiwhite", 14, sub="テキスト", subsize=11.5)
    else:
        s = new("multimodal", n, None, (400, 462))
        s.label(140, 6, 120, 40, "ユーザー", "human", 14)
        s.path("M200 46 V66 H100 V82", MUTED)
        s.path("M200 46 V66 H300 V82", MUTED)
        s.text(212, 55, "渡す", 12, False, MUTED, "start")
        # テキスト
        s.label(8, 86, 186, 128, "テキスト", "white", 15, sub=prompt, subsize=12)
        s.arrow(100, 218, 100, 238)
        toks(s, 36, 244, 6, 1)
        s.text(100, 278, "テキストのトークン", 12, False, MUTED)
        # 画像
        s.box(206, 86, 186, 128, "white")
        s.text(299, 102, "画像", 15, True, INK)
        picture(s, 251, 116, 96, 66)
        s.text(299, 198, "仕様書の図", 12, False, MUTED)
        s.arrow(300, 218, 300, 238)
        toks(s, 258, 244, 4, 3)
        s.text(300, 322, "画像のトークン", 12, False, MUTED)
        # LLM と出力
        s.arrow(100, 292, 100, 354, TEAL)
        s.arrow(300, 336, 300, 354, TEAL)
        s.label(8, 358, 384, 44, "マルチモーダル LLM", "ai", 15)
        s.arrow(200, 404, 200, 418, TEAL)
        s.label(120, 422, 160, 32, "出力（テキスト）", "aiwhite", 14)
    done(s)


def tiers(n):
    # Anthropic と OpenAI の4段階
    a = [("Fable", "Claude Fable 5.2"), ("Opus", "Claude Opus 5.5"), ("Sonnet", "Claude Sonnet 5.5"), ("Haiku", "Claude Haiku 5.5")]
    o = [("Astra", "GPT-6.3 Astra"), ("Sol", "GPT-6.2 Sol"), ("Terra", "GPT-6.1 Terra"), ("Luna", "GPT-6 Luna")]
    if not n:
        s = new("tiers", n, (720, 262), None)
        s.path("M24 250 V58", MUTED, 2.2)
        s.text(74, 64, "上位", 14, True, NAVY)
        s.text(74, 84, "単価が高い", 12, False, MUTED)
        s.text(74, 220, "下位", 14, True, NAVY)
        s.text(74, 240, "単価が低い", 12, False, MUTED)
        for x, t in [(116, "Anthropic"), (418, "OpenAI")]:
            s.label(x, 8, 292, 34, t, "gray", 14)
        for i in range(4):
            y = 50 + i * 52
            s.label(116, y, 292, 46, a[i][0], "plain", 16, sub=a[i][1], subsize=12)
            s.label(418, y, 292, 46, o[i][0], "plain", 16, sub=o[i][1], subsize=12)
    else:
        s = new("tiers", n, None, (400, 296))
        s.text(22, 22, "上位", 12, True, NAVY)
        s.text(22, 43, ["単価が", "高い"], 10, False, MUTED, lh=13)
        s.path("M22 246 V62", MUTED, 2)
        s.text(22, 262, "下位", 12, True, NAVY)
        s.text(22, 281, ["単価が", "低い"], 10, False, MUTED, lh=13)
        for x, t in [(48, "Anthropic"), (224, "OpenAI")]:
            s.label(x, 8, 168, 40, t, "gray", 13)
        for i in range(4):
            y = 56 + i * 60
            s.label(48, y, 168, 54, a[i][0], "plain", 15, sub=a[i][1], subsize=11)
            s.label(224, y, 168, 54, o[i][0], "plain", 15, sub=o[i][1], subsize=11)
    done(s)


def choose(n):
    # 選び方の順序。Sonnet か Terra から始め、エフォートレベル、モデルの順に変える
    upper = "Opus、Sol、Fable、Astra"
    if not n:
        s = new("choose", n, (720, 212), None)
        s.text(105, 12, "ここから始める", 12.5, True, TEAL_TX)
        s.label(10, 26, 190, 76, "Sonnet か Terra", "ai", 16, sub="エフォートレベルは既定", subsize=12)
        s.arrow(204, 64, 276, 64)
        s.text(240, 48, "複雑な作業", 12, False, MUTED)
        s.label(280, 26, 160, 76, ["エフォートレベルを", "上げる"], "white", 14)
        s.arrow(444, 64, 546, 64)
        s.text(495, 40, ["期待した結果が", "得られない"], 12, False, MUTED, lh=16)
        s.label(550, 26, 160, 76, ["上位のモデルに", "変える"], "white", 14, sub=upper, subsize=11.5)
        s.arrow(105, 106, 105, 146)
        s.text(117, 126, "単純な作業、繰り返しの作業", 12, False, MUTED, "start")
        s.label(10, 150, 190, 52, "Haiku か Luna", "white", 15)
    else:
        s = new("choose", n, None, (400, 292))
        s.text(123, 12, "ここから始める", 12.5, True, TEAL_TX)
        s.label(10, 26, 226, 64, "Sonnet か Terra", "ai", 15, sub="エフォートレベルは既定", subsize=11.5)
        s.arrow(240, 58, 270, 58)
        s.label(274, 32, 118, 52, "Haiku か Luna", "white", 13.5)
        s.text(333, 104, ["単純な作業、", "繰り返しの作業"], 11.5, False, MUTED, lh=16)
        s.arrow(123, 94, 123, 126)
        s.text(135, 110, "複雑な作業", 12, False, MUTED, "start")
        s.label(10, 130, 226, 48, "エフォートレベルを上げる", "white", 14)
        s.arrow(123, 182, 123, 214)
        s.text(135, 198, "期待した結果が得られない", 12, False, MUTED, "start")
        s.label(10, 218, 226, 64, "上位のモデルに変える", "white", 14, sub=upper, subsize=11.5)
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
        s.text(625, 104, ["読み込んでいないファイル", "別の会話の履歴"], 12, False, MUTED, lh=18)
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
        s.text(200, 313, "読み込んでいないファイル、別の会話の履歴", 12, False, MUTED)
        s.mark(150, 338, False, 18)
        s.text(163, 338, "参照できない", 13, True, RED, "start")
    done(s)


CONTENTS = [("システムプロンプト", "AI ツールに組み込まれている指示", "fixed"),
            ("カスタム指示", "AGENTS.md など、利用者が用意した指示", "fixed"),
            ("ツールの定義", "ファイルの読み書きなど、LLM が使える操作の説明", "fixed"),
            ("メッセージ", "プロンプト、回答、ツールの実行結果", "msg"),
            ("空き", "まだ使っていない領域", "free"),
            ("バッファ", "回答の生成のために確保されている領域", "free")]


def context_contents(n):
    # コンテキストウィンドウの中身と、それぞれの内容。Copilot CLI の /context の項目
    def color(kind):
        return TEAL_TX if kind == "msg" else (MUTED if kind == "free" else INK)
    if not n:
        s = new("context-contents", n, (720, 306), None)
        s.text(450, 14, "コンテキストウィンドウ（上限まで）", 13, True, MUTED)
        y = 28
        for name, desc, kind in CONTENTS:
            seg(s, 190, y, 520, 40, "", kind)
            s.text(204, y + 20, name, 13.5, True, color(kind), "start")
            s.text(352, y + 20, desc, 12.5, False, MUTED, "start", maxw=350)
            y += 46
        s.line(176, 30, 176, 158, MUTED, 1.5)
        s.text(92, 94, ["プロンプトを入力する", "前から入っている"], 12.5, False, INK, lh=18)
        s.line(176, 168, 176, 204, TEAL, 1.5)
        s.text(92, 186, "会話が続くと増える", 12.5, True, TEAL_TX)
    else:
        s = new("context-contents", n, None, (400, 366))
        s.text(243, 14, "コンテキストウィンドウ（上限まで）", 13, True, MUTED)
        y = 28
        for name, desc, kind in CONTENTS:
            seg(s, 96, y, 294, 50, "", kind)
            s.text(108, y + 17, name, 13, True, color(kind), "start")
            s.text(108, y + 36, desc, 11, False, MUTED, "start", maxw=276)
            y += 56
        s.line(86, 30, 86, 188, MUTED, 1.5)
        s.text(44, 109, ["プロンプトを", "入力する前から", "入っている"], 11, False, INK, lh=16)
        s.line(86, 198, 86, 244, TEAL, 1.5)
        s.text(44, 221, ["会話が続くと", "増える"], 11.5, True, TEAL_TX, lh=16)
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
    # 作業をサブエージェントに分けると、作業ごとの履歴は別々のコンテキストウィンドウに入り、メインには結果だけが入る
    if not n:
        tasks = ["受信処理の調査", "送信処理の調査", "割り込み処理の調査"]
        s = new("subagent", n, (720, 330), None)
        lx, bx = 118, 126
        s.text(10, 14, "3つの調査を、1つのコンテキストウィンドウで進める", 14, True, INK, "start")
        s.text(lx, 46, "メイン", 13, True, INK, "end")
        seg(s, bx, 28, 64, 36, "指示など", "fixed", 11)
        for i, t in enumerate(tasks):
            seg(s, bx + 64 + i * 156, 28, 156, 36, t, "msg", 12.5)
        seg(s, bx + 532, 28, 52, 36, "空き", "free", 11.5)
        s.text(10, 98, "3つの調査を、サブエージェントに分ける", 14, True, INK, "start")
        s.text(lx, 130, "メイン", 13, True, INK, "end")
        seg(s, bx, 112, 64, 36, "指示など", "fixed", 11)
        for i in range(3):
            seg(s, bx + 64 + i * 48, 112, 48, 36, "結果", "msg", 11.5, True)
        seg(s, bx + 208, 112, 376, 36, "空き", "free", 11.5)
        s.arrow(300, 152, 300, 188, NAVY)
        s.text(290, 170, "作業を依頼", 12.5, False, INK, "end")
        s.arrow(430, 188, 430, 152, TEAL)
        s.text(440, 170, "結果だけを返す", 12.5, False, TEAL_TX, "start")
        s.box(4, 192, 712, 130, "aiwhite")
        for i, t in enumerate(tasks):
            y = 202 + i * 38
            s.text(lx, y + 16, f"サブエージェント{i + 1}", 12, True, TEAL_TX, "end")
            seg(s, bx, y, 64, 32, "指示など", "fixed", 11)
            seg(s, bx + 64, y, 156, 32, t, "msg", 12.5)
            seg(s, bx + 220, y, 364, 32, "空き", "free", 11.5)
    else:
        tasks = ["受信処理", "送信処理", "割り込み処理"]
        s = new("subagent", n, None, (400, 410))
        bx = 22
        s.text(10, 14, "3つの調査を、1つのコンテキストウィンドウで進める", 12.5, True, INK, "start")
        s.text(bx, 36, "メイン", 12, True, INK, "start")
        seg(s, bx, 46, 52, 32, "指示など", "fixed", 10.5)
        for i, t in enumerate(tasks):
            seg(s, bx + 52 + i * 82, 46, 82, 32, t, "msg", 11.5)
        seg(s, bx + 298, 46, 58, 32, "空き", "free", 11.5)
        s.text(10, 106, "3つの調査を、サブエージェントに分ける", 12.5, True, INK, "start")
        s.text(bx, 128, "メイン", 12, True, INK, "start")
        seg(s, bx, 138, 52, 32, "指示など", "fixed", 10.5)
        for i in range(3):
            seg(s, bx + 52 + i * 38, 138, 38, 32, "結果", "msg", 11, True)
        seg(s, bx + 166, 138, 190, 32, "空き", "free", 11.5)
        s.arrow(120, 174, 120, 210, NAVY)
        s.text(110, 192, "作業を依頼", 12, False, INK, "end")
        s.arrow(230, 210, 230, 174, TEAL)
        s.text(240, 192, "結果だけを返す", 12, False, TEAL_TX, "start")
        s.box(10, 214, 380, 188, "aiwhite")
        for i, t in enumerate(tasks):
            y = 224 + i * 60
            s.text(bx, y + 8, f"サブエージェント{i + 1}", 12, True, TEAL_TX, "start")
            seg(s, bx, y + 18, 52, 32, "指示など", "fixed", 10.5)
            seg(s, bx + 52, y + 18, 82, 32, t, "msg", 11.5)
            seg(s, bx + 134, y + 18, 222, 32, "空き", "free", 11.5)
    done(s)


# ================================================================ 5章 ハーネス
def harness(n):
    # 人は、ハーネスを介して LLM を使う。ハーネスは、LLM をコンテキストとツールにつなぐ
    if not n:
        s = new("harness", n, (720, 216), None)
        s.label(10, 40, 96, 72, "人", "human", 18)
        s.box(172, 8, 318, 200, "white")
        s.text(331, 30, "ハーネス", 17, True, NAVY)
        s.text(331, 51, "GitHub Copilot、Claude Code など", 13, False, MUTED)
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
        s.text(200, 139, "GitHub Copilot、Claude Code など", 13, False, MUTED)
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
                 (A, A, "承認を得て、ファイルを編集する"),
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
                 (A, A, ["承認を得て、", "ファイルを編集する"]),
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
    # VS Code、Visual Studio、GitHub Copilot CLI は、同じ Copilot ハーネスを使う
    funcs = [("リクエストの準備", "（5.2）"), ("ツールの実行と承認", "（5.2）"), ("会話の履歴の管理", "（1.5）"), ("圧縮", "（4.2）"), ("サブエージェント", "（4.3）")]
    if not n:
        s = new("copilot-harness", n, (720, 226), None)
        for x, t in [(60, "VS Code"), (270, "Visual Studio"), (480, "GitHub Copilot CLI")]:
            s.label(x, 8, 180, 42, t, "white", 14)
            s.arrow(x + 90, 53, x + 90, 82, NAVY)
        s.box(10, 86, 700, 132, "ai")
        s.text(360, 108, "Copilot ハーネス（共通のランタイム）", 16, True, TEAL_TX)
        for i, (t, ch) in enumerate(funcs):
            s.label(20 + i * 138, 128, 128, 78, t, "aiwhite", 12.5, sub=ch, subsize=12)
    else:
        s = new("copilot-harness", n, None, (400, 336))
        for x, t in [(10, "VS Code"), (140, "Visual Studio"), (270, ["GitHub", "Copilot CLI"])]:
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


FIGS = [next_token, tokens, parameters, knowledge, history, multimodal,
        tiers, effort, choose,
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
