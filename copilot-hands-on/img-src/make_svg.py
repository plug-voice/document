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


# ---------------------------------------------------------------- この資料の部品
GREEN_BG, GREEN = "#e7f5ea", "#2f855a"                      # 追加された行
MONO = "'JetBrains Mono', 'DejaVu Sans Mono', 'Noto Sans JP', monospace"


def code(s, x, y, line, size=13, color=INK, italic=False):
    # コードの1行。y は行の中央
    from html import escape
    st = ' font-style="italic"' if italic else ""
    s.add(f'<text x="{x}" y="{y + size * 0.35:.1f}" font-family="{MONO}" font-size="{size}" fill="{color}"{st} style="font-variant-ligatures:none" xml:space="preserve">{escape(line)}</text>')


def key(s, x, y, name, text, size=13):
    # キーと、その動作。y は中央
    s.add(f'<rect x="{x}" y="{y - 13}" width="44" height="26" rx="5" fill="#ffffff" stroke="{MUTED}" stroke-width="1.5"/>')
    s.text(x + 22, y, name, 12.5, True, INK)
    s.text(x + 52, y, text, size, False, INK, "start")


def panel(s, x, y, w, h, title):
    # エディタを表す枠。上にファイル名を書く
    s.box(x, y, w, h, "plain")
    s.text(x + 14, y + 17, title, 12.5, True, MUTED, "start")
    s.line(x, y + 34, x + w, y + 34, GRAY_LN)


# ================================================================ 2章 基本操作
def context_size(n):
    # コンテキストサイズは、1回の依頼でモデルが扱える情報の上限。指示、会話の履歴、ファイル、ツールの出力、依頼が入る
    parts = [("指示", "fixed", 70), ("会話の履歴", "msg", 110), ("ファイル", "msg", 90), ("ツールの出力", "msg", 110), ("依頼", "prompt", 60)]
    if not n:
        s = new("context-size", n, (720, 196), None)
        rows = [("通常", 520, None), ("長いコンテキスト", 690, "料金が増えることがある")]
        for i, (name, total, note) in enumerate(rows):
            y = 36 + i * 86
            s.text(10, y - 16, name, 14, True, NAVY, "start")
            x = 10
            for t, kind, w in parts:
                seg(s, x, y, w - 4, 40, t, kind, 12.5)
                x += w
            seg(s, x, y, 10 + total - x, 40, "空き", "free", 12.5)
            s.line(10 + total, y - 8, 10 + total, y + 48, AMBER, 2)
            if note:
                s.text(10 + total, y + 62, note, 12.5, True, "#7a4d0f", "end")
        s.text(530, 20, "上限（コンテキストサイズ）", 12.5, True, "#7a4d0f", "end")
    else:
        s = new("context-size", n, None, (400, 300))
        rows = [("通常", 250, None), ("長いコンテキスト", 384, "料金が増えることがある")]
        for i, (name, total, note) in enumerate(rows):
            y = 34 + i * 92
            s.text(8, y - 16, name, 13.5, True, NAVY, "start")
            x = 8
            for t, kind, w in parts:
                seg(s, x, y, w * 0.42 - 3, 34, "", kind, 11)
                x += w * 0.42
            seg(s, x, y, 8 + total - x, 34, "空き", "free", 11.5)
            s.line(8 + total, y - 6, 8 + total, y + 40, AMBER, 2)
            if note:
                s.text(392, y + 54, note, 12, True, "#7a4d0f", "end")
        s.text(392, 26, "上限", 12, True, "#7a4d0f", "end")
        # 凡例
        for i, (t, kind, w) in enumerate(parts):
            x, y = 8 + (i % 3) * 130, 228 + (i // 3) * 30
            seg(s, x, y, 24, 20, "", kind)
            s.text(x + 32, y + 10, t, 12.5, False, INK, "start")
    done(s)


def modes(n):
    # 質問は依頼ごとに次の依頼を待ち、計画はファイルを変更せずに計画を作成して承認を待ち、自律は完了まで次の依頼を待たない
    rows = [("質問", "Interactive", [("h", "依頼する"), ("c", ["回答する、", "変更する"]), ("h", ["次の依頼を", "する"])]),
            ("計画", "Plan", [("h", "依頼する"), ("c", ["計画を作成する", "（ファイルは変更しない）"]), ("h", "承認する"), ("c", "実装する")]),
            ("自律", "Autopilot", [("h", "依頼する"), ("c", "作業する"), ("c", "作業する"), ("c", ["完了と", "判断する"])])]
    notes = {"質問": "依頼ごとに、次の依頼を待つ", "計画": "承認まで、ファイルは変更されない", "自律": "次の依頼を待たずに、作業を続ける"}
    if not n:
        s = new("modes", n, (720, 290), None)
        for i, (name, en, steps) in enumerate(rows):
            y = 8 + i * 94
            s.box(8, y, 704, 84, "outline", rx=10)
            s.text(70, y + 32, name, 16, True, NAVY)
            s.text(70, y + 54, en, 12.5, False, MUTED)
            x, bw = 140, 132
            for j, (who, t) in enumerate(steps):
                if isinstance(t, list) and len(t[1]) > 8:
                    t = ["計画を", "作成する"]
                bx = x + j * 144
                s.label(bx, y + 10, bw, 44, t, "human" if who == "h" else "ai", 13 if not isinstance(t, list) else 12.5)
                if j < len(steps) - 1:
                    s.arrow(bx + bw + 1, y + 32, bx + 143, y + 32, NAVY if who == "h" else TEAL)
            s.text(140, y + 70, notes[name], 12.5, False, MUTED, "start")
    else:
        s = new("modes", n, None, (400, 414))
        for i, (name, en, steps) in enumerate(rows):
            y = 8 + i * 136
            s.box(8, y, 384, 126, "outline", rx=10)
            s.text(20, y + 20, name, 15, True, NAVY, "start")
            s.text(20 + tw(name, 15, True) + 8, y + 20, en, 12, False, MUTED, "start")
            bw = 82 if len(steps) == 4 else 112
            gap = (360 - bw * len(steps)) / (len(steps) - 1)
            for j, (who, t) in enumerate(steps):
                bx = 20 + j * (bw + gap)
                if isinstance(t, list) and len(t[1]) > 8:
                    t = ["計画を", "作成する"]
                lines = t if isinstance(t, list) else ([t[:2], t[2:]] if len(t) > 4 else [t])
                s.label(bx, y + 40, bw, 50, lines, "human" if who == "h" else "ai", 12)
                if j < len(steps) - 1:
                    s.arrow(bx + bw + 1, y + 65, bx + bw + gap - 1, y + 65, NAVY if who == "h" else TEAL, 2)
            s.text(200, y + 108, notes[name], 12, False, MUTED)
    done(s)


# ================================================================ 3章 コード実装
def approval(n):
    # 承認を求められる操作と選択肢。VS Code はコマンドの実行、Copilot CLI はファイルの編集とコマンドの実行
    rows = [("VS Code", ["コマンドを", "実行する前"], ("Allow Once", "この1回だけ実行する"), ("Skip", "実行しない")),
            ("Copilot CLI", ["ファイルを編集する前、", "コマンドを実行する前"], ("Yes", "この1回だけ許可する"), ("No", "別の方法を伝える"))]
    if not n:
        s = new("approval", n, (720, 216), None)
        s.text(300, 14, "人が内容を読み、選ぶ", 13, True, MUTED)
        for i, (tool, when, ok, ng) in enumerate(rows):
            y = 30 + i * 94
            s.box(8, y, 704, 80, "outline", rx=10)
            s.text(24, y + 40, tool, 14.5, True, NAVY, "start")
            s.label(140, y + 12, 190, 56, when, "ai", 13, bold=False)
            s.arrow(334, y + 40, 362, y + 40, TEAL)
            s.label(366, y + 12, 166, 56, ok[0], "aiwhite", 14.5, sub=ok[1], subsize=12)
            s.label(540, y + 12, 162, 56, ng[0], "outline", 14.5, color=INK, sub=ng[1], subsize=12)
    else:
        s = new("approval", n, None, (400, 328))
        for i, (tool, when, ok, ng) in enumerate(rows):
            y = 8 + i * 162
            s.box(8, y, 384, 150, "outline", rx=10)
            s.text(20, y + 20, tool, 14.5, True, NAVY, "start")
            s.label(20, y + 34, 360, 40, "".join(when), "ai", 12.5, bold=False)
            s.arrow(200, y + 76, 200, y + 90, TEAL)
            s.label(20, y + 92, 176, 50, ok[0], "aiwhite", 14, sub=ok[1], subsize=11.5)
            s.label(204, y + 92, 176, 50, ng[0], "outline", 14, color=INK, sub=ng[1], subsize=11.5)
    done(s)


def keep_undo(n):
    # 変更されたファイルを開くと差分が表示され、Keep で残すか、Undo で戻すかを選ぶ
    before = ["bool rb_get(ring_buffer_t *rb, uint8_t *data)", "{"]
    add = ["    if ((rb == NULL) || (data == NULL)) {", "        return false;", "    }"]
    after = ["    if (rb->count == 0u) {"]
    if not n:
        s = new("keep-undo", n, (720, 226), None)
        panel(s, 10, 10, 426, 206, "ring_buffer.c")
        for i, l in enumerate(before):
            code(s, 44, 62 + i * 24, l, 12.5, MUTED)
        s.add(f'<rect x="11" y="98" width="424" height="{3 * 24}" fill="{GREEN_BG}"/>')
        for i, l in enumerate(add):
            code(s, 24, 110 + i * 24, "+", 12.5, GREEN)
            code(s, 44, 110 + i * 24, l, 12.5, INK)
        for i, l in enumerate(after):
            code(s, 44, 182 + i * 24, l, 12.5, MUTED)
        s.path("M440 100 H462 V58 H486", NAVY)
        s.path("M440 128 H462 V170 H486", NAVY)
        s.label(490, 24, 220, 68, "Keep", "aiwhite", 15, sub="変更を残す", subsize=12.5)
        s.label(490, 136, 220, 68, "Undo", "outline", 15, color=INK, sub="変更前に戻す", subsize=12.5)
    else:
        s = new("keep-undo", n, None, (400, 318))
        panel(s, 8, 8, 384, 200, "ring_buffer.c")
        for i, l in enumerate(before):
            code(s, 30, 58 + i * 23, l, 11.5, MUTED)
        s.add(f'<rect x="9" y="93" width="382" height="{3 * 23}" fill="{GREEN_BG}"/>')
        for i, l in enumerate(add):
            code(s, 16, 104 + i * 23, "+", 11.5, GREEN)
            code(s, 30, 104 + i * 23, l, 11.5, INK)
        for i, l in enumerate(after):
            code(s, 30, 173 + i * 23, l, 11.5, MUTED)
        s.path("M150 212 V228 H102 V242", NAVY)
        s.path("M250 212 V228 H298 V242", NAVY)
        s.label(8, 246, 188, 64, "Keep", "aiwhite", 15, sub="変更を残す", subsize=12)
        s.label(204, 246, 188, 64, "Undo", "outline", 15, color=INK, sub="変更前に戻す", subsize=12)
    done(s)


def checkpoint(n):
    # Restore Checkpoint と /undo は、選んだ依頼より前の状態に、会話とファイルを戻す
    def chip(s, x, y, w, h, t, kind, size=13):
        if kind == "gone":
            s.label(x, y, w, h, t, "outline", size, bold=False, color=LIGHT, dash=True)
        elif kind == "file":
            s.label(x, y, w, h, t, "ai", size, bold=False)
        else:
            s.label(x, y, w, h, t, "white", size, bold=False, rx=14)
    if not n:
        s = new("checkpoint", n, (720, 204), None)
        s.text(300, 14, "会話", 13, True, MUTED)
        s.text(578, 14, "ファイル", 13, True, MUTED)
        for i, (name, gone) in enumerate([("戻す前", False), ("戻した後", True)]):
            y = 30 + i * 100
            s.box(8, y, 704, 72, "outline", rx=10)
            s.text(24, y + 36, name, 14.5, True, NAVY, "start")
            chip(s, 170, y + 14, 124, 44, "依頼1", "say")
            chip(s, 306, y + 14, 124, 44, "依頼2", "gone" if gone else "say")
            chip(s, 452, y + 14, 122, 44, "依頼1の変更", "file", 12.5)
            chip(s, 582, y + 14, 122, 44, "依頼2の変更", "gone" if gone else "file", 12.5)
        s.arrow(368, 104, 368, 126, NAVY)
        s.text(380, 115, "依頼2 の前に戻す（Restore Checkpoint、/undo）", 12.5, True, NAVY, "start")
    else:
        s = new("checkpoint", n, None, (400, 268))
        for i, (name, gone) in enumerate([("戻す前", False), ("戻した後", True)]):
            y = 8 + i * 140
            s.box(8, y, 384, 112, "outline", rx=10)
            s.text(20, y + 18, name, 14, True, NAVY, "start")
            s.text(104, y + 42, "会話", 12, True, MUTED)
            s.text(296, y + 42, "ファイル", 12, True, MUTED)
            chip(s, 16, y + 58, 84, 40, "依頼1", "say", 12.5)
            chip(s, 106, y + 58, 84, 40, "依頼2", "gone" if gone else "say", 12.5)
            chip(s, 204, y + 58, 88, 40, "依頼1の変更", "file", 11.5)
            chip(s, 298, y + 58, 88, 40, "依頼2の変更", "gone" if gone else "file", 11.5)
        s.arrow(60, 122, 60, 144, NAVY)
        s.text(72, 134, "依頼2 の前に戻す（Restore Checkpoint、/undo）", 11.5, True, NAVY, "start")
    done(s)


def prompt_compare(n):
    # あいまいな依頼は Copilot が推測で補い、具体的な依頼は目的、対象、制約、確認の方法を伝える
    qs = ["どの関数に？", "どのエラーを？", "どう処理する？"]
    items = [("目的", "ポインタが NULL のときは false を返す"),
             ("対象", "変更するのは ring_buffer.c と docs/spec.md"),
             ("制約", "引数と戻り値の型は変えない"),
             ("確認の方法", "変更した関数を表で報告する")]
    if not n:
        s = new("prompt-compare", n, (720, 250), None)
        s.box(8, 8, 250, 234, "outline", rx=10)
        s.text(133, 28, "あいまいな依頼", 15, True, NAVY)
        s.say(22, 46, 222, 56, "エラー処理を追加して。", 13.5)
        for i, q in enumerate(qs):
            s.text(133, 124 + i * 24, q, 13.5, False, MUTED)
        s.label(22, 194, 222, 36, "Copilot が推測で決める", "amber", 13.5)
        s.box(274, 8, 438, 234, "outline", rx=10)
        s.text(493, 28, "具体的な依頼", 15, True, NAVY)
        for i, (tag, t) in enumerate(items):
            y = 48 + i * 36
            s.label(288, y, 100, 28, tag, "ai", 13)
            s.text(398, y + 14, t, 13, False, INK, "start", maxw=306)
        s.label(288, 194, 410, 36, "Copilot が推測する部分が減る", "aiwhite", 13.5)
    else:
        s = new("prompt-compare", n, None, (400, 440))
        s.box(8, 8, 384, 186, "outline", rx=10)
        s.text(200, 28, "あいまいな依頼", 15, True, NAVY)
        s.say(22, 46, 356, 52, "エラー処理を追加して。", 13.5)
        s.text(200, 120, "　".join(qs), 12.5, False, MUTED)
        s.label(22, 144, 356, 36, "Copilot が推測で決める", "amber", 13.5)
        s.box(8, 206, 384, 226, "outline", rx=10)
        s.text(200, 226, "具体的な依頼", 15, True, NAVY)
        for i, (tag, t) in enumerate(items):
            y = 246 + i * 34
            s.label(20, y, 88, 26, tag, "ai", 12)
            s.text(116, y + 13, t, 11.5, False, INK, "start", maxw=270)
        s.label(22, 386, 356, 34, "Copilot が推測する部分が減る", "aiwhite", 13.5)
    done(s)


# ================================================================ 4章 コードレビュー
def review_flow(n):
    # 観点を書いてレビューを依頼し、指摘をコードと照らし合わせて採否を決め、採用した指摘だけ修正を依頼する
    steps = [("h", "レビューを依頼する", ["対象、観点、制約、", "報告の形式を書く"]),
             ("c", "指摘を報告する", ["関数、観点、問題、", "修正案の表"]),
             ("h", "採否を決める", ["指摘をコードと", "照らし合わせる"]),
             ("c", "修正する", ["採用した指摘だけ"])]
    if not n:
        s = new("review-flow", n, (720, 112), None)
        bw, step = 162, 180
        for i, (who, t, sub) in enumerate(steps):
            x = 8 + i * step
            s.label(x, 10, bw, 92, t, "human" if who == "h" else "ai", 14.5, sub=sub, subsize=12)
            if i < len(steps) - 1:
                s.arrow(x + bw + 2, 56, x + step - 2, 56, NAVY if who == "h" else TEAL)
    else:
        s = new("review-flow", n, None, (400, 360))
        for i, (who, t, sub) in enumerate(steps):
            y = 8 + i * 88
            s.label(50, y, 300, 70, t, "human" if who == "h" else "ai", 14.5, sub="".join(sub), subsize=12)
            if i < len(steps) - 1:
                s.arrow(200, y + 72, 200, y + 86, NAVY if who == "h" else TEAL)
    done(s)


# ================================================================ 5章 AGENTS.md
def agents_md(n):
    # AGENTS.md を置く前と後で、同じ依頼の結果を比べる
    req = "次に読み出すデータを、取り出さずに返す関数 rb_peek() を追加して。"
    items = ["コメント", "docs/spec.md", "報告"]
    after = ["Doxygen 形式", "rb_peek() を追加", "3列の表"]

    def col(s, x, y, w, with_md):
        s.box(x, y, w, 214, "outline", rx=10)
        s.text(x + w / 2, y + 20, "AGENTS.md あり（5.4）" if with_md else "AGENTS.md なし（5.2）", 14, True, NAVY, maxw=w - 10)
        if with_md:
            s.text(x + w / 2, y + 42, "AGENTS.md が自動で読み込まれる", 12, True, TEAL_TX, maxw=w - 10)
        else:
            s.text(x + w / 2, y + 42, "決まりを、どこにも書いていない", 12, False, MUTED, maxw=w - 10)
        for i, it in enumerate(items):
            yy = y + 60 + i * 50
            s.label(x + 14, yy, 112, 40, it, "gray", 12.5, bold=False)
            if with_md:
                s.label(x + 136, yy, w - 150, 40, after[i], "ai", 13)
            else:
                s.label(x + 136, yy, w - 150, 40, "Copilot が決める", "outline", 13, bold=False)
    if not n:
        s = new("agents-md", n, (720, 306), None)
        s.say(8, 8, 704, 56, req, 14)
        for x in (180, 540):
            s.arrow(x, 66, x, 82, NAVY)
        col(s, 8, 84, 344, False)
        col(s, 368, 84, 344, True)
    else:
        s = new("agents-md", n, None, (400, 552))
        s.say(8, 8, 384, 72, ["次に読み出すデータを、取り出さずに", "返す関数 rb_peek() を追加して。"], 14)
        s.arrow(200, 82, 200, 98, NAVY)
        col(s, 8, 100, 384, False)
        col(s, 8, 330, 384, True)
    done(s)


# ================================================================ 6章 スキル
def instructions_skill(n):
    # カスタム指示は依頼のたびに読み込まれ、スキルの本文は、そのスキルを使うときだけ読み込まれる
    cols = [("関数の追加を依頼したとき", False), ("/code-review を実行したとき", True)]

    def col(s, x, y, w, title, used, size=13):
        s.box(x, y, w, 222, "outline", rx=10)
        s.text(x + w / 2, y + 20, title, 14, True, NAVY, maxw=w - 10)
        s.label(x + 14, y + 40, w - 28, 50, "AGENTS.md", "ai", size, sub="読み込まれる", subsize=12)
        s.label(x + 14, y + 98, w - 28, 50, "スキルの名前と説明", "ai", size, sub="読み込まれる", subsize=12)
        if used:
            s.label(x + 14, y + 156, w - 28, 50, "SKILL.md の本文", "ai", size, sub="読み込まれる", subsize=12)
        else:
            s.label(x + 14, y + 156, w - 28, 50, "SKILL.md の本文", "outline", size, color=LIGHT, sub="読み込まれない", subsize=12, dash=True)
    if not n:
        s = new("instructions-skill", n, (720, 238), None)
        for i, (t, used) in enumerate(cols):
            col(s, 8 + i * 360, 8, 344, t, used)
    else:
        s = new("instructions-skill", n, None, (400, 472))
        for i, (t, used) in enumerate(cols):
            col(s, 8, 8 + i * 234, 384, t, used)
    done(s)


def skill_output(n):
    # SKILL.md の手順のとおりにレビューされたかを、回答の対応する箇所で確かめる
    steps = ["1 確認した仕様を示す", "3 表で報告する", "4 指摘のない観点を書く", "5 件数を書く"]
    outs = [["確認した仕様", "（箇条書き）"], ["表：ID、関数、観点、", "重要度、問題、修正案"], ["R2：指摘なし"], ["高 0 件、中 1 件、", "低 0 件"]]

    def draw(s, lx, lw, rx, rw, size):
        s.box(lx, 8, lw, 252, "plain")
        s.text(lx + 14, 25, "SKILL.md の手順", 12.5, True, MUTED, "start")
        s.line(lx, 42, lx + lw, 42, GRAY_LN)
        s.box(rx, 8, rw, 252, "plain")
        s.text(rx + 14, 25, "回答", 12.5, True, MUTED, "start")
        s.line(rx, 42, rx + rw, 42, GRAY_LN)
        for i in range(4):
            y = 56 + i * 50
            s.label(lx + 12, y, lw - 24, 40, steps[i], "gray", size, bold=False)
            s.label(rx + 12, y, rw - 24, 40, outs[i], "ai", size)
            s.arrow(lx + lw - 10, y + 20, rx + 8, y + 20, TEAL)
    if not n:
        s = new("skill-output", n, (720, 268), None)
        draw(s, 8, 300, 400, 312, 13)
    else:
        s = new("skill-output", n, None, (400, 268))
        draw(s, 8, 176, 212, 180, 11.5)
    done(s)


# ================================================================ 4章 コードレビュー
def rb_full(n):
    # 満杯のときの rb_put() の判定。> では最も古いデータを上書きし、>= では書き込まない
    W, H = (400, 292) if n else (720, 214)
    s = new("rb-full", n, (720, 214), (400, 292))
    cw, ch = (22, 30) if n else (36, 36)
    x0, y0 = (W - cw * 16) / 2, 34
    s.text(W / 2, 16, "満杯のとき（count が 16）。数字は書き込んだ順", 12.5 if n else 13.5, True, MUTED, maxw=W - 16)
    for i in range(16):
        order = (i - 4) % 16 + 1
        style = "red" if order == 1 else "gray"
        s.box(x0 + i * cw, y0, cw, ch, style, rx=3)
        s.text(x0 + i * cw + cw / 2, y0 + ch / 2, str(order), 11 if n else 13, order == 1, RED if order == 1 else INK)
    px = x0 + 4 * cw + cw / 2
    s.arrow(px, y0 + ch + 30, px, y0 + ch + 6, MUTED)
    s.text(px - 8, y0 + ch + 42, "head と tail が同じ位置（最も古いデータ）", 12 if n else 13, False, INK, "start", maxw=W - px)
    cases = [("red", "rb->count > RB_SIZE（誤り）", ["16 > 16 は偽なので書き込み、", "最も古いデータを上書きする"]),
             ("ai", "rb->count >= RB_SIZE（正しい）", ["16 >= 16 は真なので、", "書き込まずに false を返す"])]
    top = y0 + ch + 62
    for i, (st, t, sub) in enumerate(cases):
        if n:
            x, y, w = 8, top + i * 84, W - 16
        else:
            x, y, w = 8 + i * 356, top, 348
        s.label(x, y, w, 74, t, st, 14 if n else 15, sub=sub, subsize=12.5 if n else 13)
    done(s)


FIGS = [context_size, modes, approval, keep_undo, checkpoint, prompt_compare, review_flow, agents_md, instructions_skill, skill_output, rb_full]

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
