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


# ================================================================ 2章 コード補完
def ghost_text(n):
    # 入力したコードの続きが、薄い文字の候補として表示される。Tab で受け入れ、Esc で却下する
    typed = ["/* バッファが空のとき true を返す */", "bool rb_is_empty(const ring_buffer_t *rb)", "{"]
    ghost = ["    return rb->count == 0u;", "}"]
    if not n:
        s = new("ghost-text", n, (720, 244), None)
        panel(s, 10, 10, 440, 224, "ring_buffer.c")
        for i, l in enumerate(typed):
            code(s, 26, 66 + i * 28, l)
        for i, l in enumerate(ghost):
            code(s, 26, 150 + i * 28, l, color=LIGHT, italic=True)
        s.line(466, 54, 466, 134, MUTED, 2)
        s.text(478, 94, "入力したコード", 14, True, INK, "start")
        s.line(466, 140, 466, 190, TEAL, 2)
        s.text(478, 156, "候補", 14, True, TEAL_TX, "start")
        s.text(478, 176, "薄い文字で表示される", 12.5, False, MUTED, "start")
        key(s, 478, 216, "Tab", "受け入れる")
        key(s, 602, 216, "Esc", "却下する")
    else:
        s = new("ghost-text", n, None, (400, 268))
        panel(s, 8, 8, 384, 176, "ring_buffer.c")
        for i, l in enumerate(typed):
            code(s, 20, 60 + i * 24, l, 12)
        for i, l in enumerate(ghost):
            code(s, 20, 132 + i * 24, l, 12, LIGHT, True)
        s.line(232, 122, 232, 166, TEAL, 2)
        s.text(242, 144, "候補（薄い文字）", 12.5, True, TEAL_TX, "start")
        key(s, 52, 216, "Tab", "受け入れる")
        key(s, 222, 216, "Esc", "却下する")
        s.text(200, 250, "黒い文字は、入力したコード", 12, False, MUTED)
    done(s)


# ================================================================ 3章 質問
def ask_agent(n):
    # Ask はファイルを読むだけで、Agent はファイルを編集する
    rows = [("Ask", "質問に回答する", "読む", ["ファイルは", "変更されない"], False),
            ("Agent", "変更を実装する", "読む・編集する", ["ファイルが", "変更される"], True)]
    if not n:
        s = new("ask-agent", n, (720, 196), None)
        for i, (name, sub, act, note, edit) in enumerate(rows):
            y = 10 + i * 98
            s.label(10, y, 170, 78, name, "ai", 17, sub=sub, subsize=12.5)
            if edit:
                s.arrow(184, y + 39, 396, y + 39, TEAL, 2.6)
            else:
                s.arrow(184, y + 39, 396, y + 39, MUTED, 2.2, dash=True)
            s.text(290, y + 24, act, 13.5, True, TEAL_TX if edit else MUTED)
            s.label(400, y, 180, 78, "プロジェクトのファイル", "gray", 14, bold=False)
            s.text(596, y + 39, note, 13.5, edit, TEAL_TX if edit else MUTED, "start")
    else:
        s = new("ask-agent", n, None, (400, 232))
        for i, (name, sub, act, note, edit) in enumerate(rows):
            y = 8 + i * 116
            s.label(8, y, 124, 66, name, "ai", 16, sub=sub, subsize=11.5)
            if edit:
                s.arrow(136, y + 33, 228, y + 33, TEAL, 2.6)
            else:
                s.arrow(136, y + 33, 228, y + 33, MUTED, 2.2, dash=True)
            s.text(182, y + 18, act, 11.5, True, TEAL_TX if edit else MUTED)
            s.label(232, y, 160, 66, ["プロジェクトの", "ファイル"], "gray", 13.5, bold=False)
            s.text(312, y + 84, "".join(note), 13, edit, TEAL_TX if edit else MUTED)
    done(s)


# ================================================================ 4章 編集の依頼
def approval(n):
    # コマンドを実行する前に、人が内容を読み、実行するかどうかを選ぶ
    if not n:
        s = new("approval", n, (720, 172), None)
        s.label(10, 41, 210, 90, "Copilot", "ai", 16, sub=["コマンドを実行する前に、", "承認を求める"], subsize=12.5)
        s.arrow(224, 86, 258, 86, TEAL)
        s.label(262, 41, 170, 90, "人", "human", 16, sub=["コマンドの内容を", "読む"], subsize=12.5)
        s.path("M436 72 H462 V46 H486", NAVY)
        s.path("M436 100 H462 V126 H486", NAVY)
        s.label(490, 12, 220, 68, "Allow Once", "aiwhite", 15, sub="この1回だけ実行する", subsize=12.5)
        s.label(490, 92, 220, 68, "Skip", "outline", 15, color=INK, sub="実行しない", subsize=12.5)
    else:
        s = new("approval", n, None, (400, 290))
        s.label(50, 8, 300, 70, "Copilot", "ai", 16, sub="コマンドを実行する前に、承認を求める", subsize=12)
        s.arrow(200, 82, 200, 102, TEAL)
        s.label(50, 106, 300, 66, "人", "human", 16, sub="コマンドの内容を読む", subsize=12)
        s.path("M150 176 V196 H102 V212", NAVY)
        s.path("M250 176 V196 H298 V212", NAVY)
        s.label(8, 216, 188, 66, "Allow Once", "aiwhite", 15, sub="この1回だけ実行する", subsize=12)
        s.label(204, 216, 188, 66, "Skip", "outline", 15, color=INK, sub="実行しない", subsize=12)
    done(s)


def keep_undo(n):
    # 変更されたファイルを開くと差分が表示され、Keep で残すか、Undo で戻すかを選ぶ
    ctx = ["    return true;", "}", ""]
    add = ["uint16_t rb_count(const ring_buffer_t *rb)", "{", "    return rb->count;", "}"]
    if not n:
        s = new("keep-undo", n, (720, 226), None)
        panel(s, 10, 10, 426, 206, "ring_buffer.c")
        for i, l in enumerate(ctx):
            code(s, 44, 62 + i * 22, l, 12.5, MUTED)
        s.add(f'<rect x="11" y="{117}" width="424" height="{4 * 22}" fill="{GREEN_BG}"/>')
        for i, l in enumerate(add):
            code(s, 24, 128 + i * 22, "+", 12.5, GREEN)
            code(s, 44, 128 + i * 22, l, 12.5, INK)
        s.path("M440 100 H462 V58 H486", NAVY)
        s.path("M440 128 H462 V170 H486", NAVY)
        s.label(490, 24, 220, 68, "Keep", "aiwhite", 15, sub="変更を残す", subsize=12.5)
        s.label(490, 136, 220, 68, "Undo", "outline", 15, color=INK, sub="変更前に戻す", subsize=12.5)
    else:
        s = new("keep-undo", n, None, (400, 318))
        panel(s, 8, 8, 384, 200, "ring_buffer.c")
        for i, l in enumerate(ctx):
            code(s, 34, 58 + i * 21, l, 11.5, MUTED)
        s.add(f'<rect x="9" y="{111}" width="382" height="{4 * 21 + 2}" fill="{GREEN_BG}"/>')
        for i, l in enumerate(add):
            code(s, 18, 123 + i * 21, "+", 11.5, GREEN)
            code(s, 34, 123 + i * 21, l, 11.5, INK)
        s.path("M150 212 V228 H102 V242", NAVY)
        s.path("M250 212 V228 H298 V242", NAVY)
        s.label(8, 246, 188, 64, "Keep", "aiwhite", 15, sub="変更を残す", subsize=12)
        s.label(204, 246, 188, 64, "Undo", "outline", 15, color=INK, sub="変更前に戻す", subsize=12)
    done(s)


def checkpoint(n):
    # Restore Checkpoint は、選んだ依頼より前の状態に、会話とファイルを戻す
    def chip(s, x, y, w, h, t, kind, size=13):
        if kind == "gone":
            s.label(x, y, w, h, t, "outline", size, bold=False, color=LIGHT, dash=True)
        elif kind == "file":
            s.label(x, y, w, h, t, "ai", size, bold=False)
        else:
            s.label(x, y, w, h, t, "white", size, bold=False, rx=14)
    if not n:
        s = new("checkpoint", n, (720, 204), None)
        s.text(300, 14, "チャットの会話", 13, True, MUTED)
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
        s.text(380, 115, "依頼2 で Restore Checkpoint を選ぶ", 12.5, True, NAVY, "start")
    else:
        s = new("checkpoint", n, None, (400, 268))
        for i, (name, gone) in enumerate([("戻す前", False), ("戻した後", True)]):
            y = 8 + i * 140
            s.box(8, y, 384, 112, "outline", rx=10)
            s.text(20, y + 18, name, 14, True, NAVY, "start")
            s.text(104, y + 42, "チャットの会話", 12, True, MUTED)
            s.text(296, y + 42, "ファイル", 12, True, MUTED)
            chip(s, 16, y + 58, 84, 40, "依頼1", "say", 12.5)
            chip(s, 106, y + 58, 84, 40, "依頼2", "gone" if gone else "say", 12.5)
            chip(s, 204, y + 58, 88, 40, "依頼1の変更", "file", 11.5)
            chip(s, 298, y + 58, 88, 40, "依頼2の変更", "gone" if gone else "file", 11.5)
        s.arrow(60, 122, 60, 144, NAVY)
        s.text(72, 134, "依頼2 で Restore Checkpoint を選ぶ", 12, True, NAVY, "start")
    done(s)


# ================================================================ 5章 依頼の書き方
def prompt_compare(n):
    # あいまいな依頼は Copilot が推測で補い、具体的な依頼は目的、対象、制約、確認の方法を伝える
    qs = ["どの関数に？", "どのエラーを？", "どう処理する？"]
    items = [("目的", "ポインタが NULL のときは false を返す"),
             ("対象", "変更するのは ring_buffer.c だけ"),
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
            s.text(398, y + 14, t, 13.5, False, INK, "start", maxw=306)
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
            s.text(116, y + 13, t, 12, False, INK, "start", maxw=270)
        s.label(22, 386, 356, 34, "Copilot が推測する部分が減る", "aiwhite", 13.5)
    done(s)


def chat_switch(n):
    # 同じ作業の修正や追加は同じチャットで依頼し、関係のない作業は新しいチャットで始める
    a, b, c = "NULL のときは、false を返すようにして。", "rb_init() も、NULL のときは何もしないようにして。", "上書きするモードを追加して。"
    note = "前の作業の会話は引き継がれない"
    if not n:
        s = new("chat-switch", n, (720, 226), None)
        s.box(8, 8, 400, 210, "outline", rx=10)
        s.text(208, 28, "同じチャット", 15, True, NAVY)
        s.say(22, 46, 372, 52, a, 13.5)
        s.say(22, 106, 372, 52, b, 13.5, who="追加の依頼")
        s.label(22, 170, 372, 36, "同じ作業の修正や追加", "aiwhite", 13.5)
        s.box(416, 8, 296, 210, "outline", rx=10)
        s.text(564, 28, "新しいチャット", 15, True, NAVY)
        s.say(430, 46, 268, 52, c, 13.5)
        s.text(564, 132, note, 13.5, False, MUTED)
        s.label(430, 170, 268, 36, "関係のない作業", "amber", 13.5)
    else:
        s = new("chat-switch", n, None, (400, 372))
        s.box(8, 8, 384, 202, "outline", rx=10)
        s.text(200, 28, "同じチャット", 15, True, NAVY)
        s.say(22, 46, 356, 50, a, 13)
        s.say(22, 104, 356, 50, b, 13, who="追加の依頼")
        s.label(22, 164, 356, 34, "同じ作業の修正や追加", "aiwhite", 13.5)
        s.box(8, 222, 384, 142, "outline", rx=10)
        s.text(200, 242, "新しいチャット", 15, True, NAVY)
        s.say(22, 260, 356, 50, c, 13)
        s.label(22, 318, 356, 34, "関係のない作業", "amber", 13.5)
    done(s)


# ================================================================ 6章 計画
def plan_flow(n):
    # /plan で始めると、人が計画を承認するまで、プロジェクトのファイルは変更されない
    steps = [("h", ["/plan で", "依頼する"]), ("c", ["コードを調べ、", "質問する"]), ("h", ["質問に", "回答する"]),
             ("c", ["計画を", "提示する"]), ("h", ["計画を確認し、", "承認する"]), ("c", ["実装する"]),
             ("h", ["差分を", "確認する"])]
    if not n:
        s = new("plan-flow", n, (720, 236), None)
        s.text(40, 45, "人", 15, True, NAVY)
        s.text(40, 145, "Copilot", 14, True, TEAL_TX)
        bw, step, x0 = 144, 81, 80
        for i, (who, t) in enumerate(steps):
            x = x0 + i * step
            if who == "h":
                s.label(x, 14, bw, 62, t, "human", 13.5)
            else:
                s.label(x, 114, bw, 62, t, "ai", 13.5)
            if i < len(steps) - 1:
                ax = x + step + (bw - step) / 2
                if who == "h":
                    s.arrow(ax, 80, ax, 110, NAVY)
                else:
                    s.arrow(ax, 110, ax, 80, TEAL)
        # 承認の前後
        bx = x0 + 5 * step - 9
        s.line(bx, 100, bx, 226, AMBER, 1.5, dash=True)
        s.line(x0, 196, bx - 12, 196, LIGHT)
        s.text((x0 + bx - 12) / 2, 214, "プロジェクトのファイルは変更されない", 13, False, MUTED)
        s.line(bx + 12, 196, 710, 196, TEAL)
        s.text((bx + 12 + 710) / 2, 214, "ファイルが変更される", 13, True, TEAL_TX)
    else:
        s = new("plan-flow", n, None, (400, 440))
        s.text(98, 16, "人", 15, True, NAVY)
        s.text(302, 16, "Copilot", 14, True, TEAL_TX)
        y0, step, bh, gap = 34, 52, 42, 44
        ys = [y0 + i * step + (gap if i >= 5 else 0) for i in range(len(steps))]
        for i, (who, t) in enumerate(steps):
            y = ys[i]
            t1 = "".join(t)
            if who == "h":
                s.label(8, y, 180, bh, t1, "human", 13.5)
            else:
                s.label(212, y, 180, bh, t1, "ai", 13.5)
            if i < len(steps) - 1:
                if who == "h":
                    s.path(f"M192 {y + bh / 2} H302 V{ys[i + 1] - 4}", NAVY)
                else:
                    s.path(f"M208 {y + bh / 2} H98 V{ys[i + 1] - 4}", TEAL)
        # 承認の前後
        by = ys[4] + bh + (gap + step - bh) / 2
        s.line(8, by, 392, by, AMBER, 1.5, dash=True)
        s.text(8, by - 13, "プロジェクトのファイルは変更されない", 12, False, MUTED, "start")
        s.text(8, by + 14, "ファイルが変更される", 12, True, TEAL_TX, "start")
    done(s)


# ================================================================ 7章 カスタム指示
def agents_md(n):
    # 依頼のたびに書いていた決まりを AGENTS.md に書くと、どの依頼にも自動で読み込まれる
    rule = "ビルドとテストは実行しない"
    reqs = ["rb_peek() を追加して。", "rb_put() のコメントを直して。"]
    if not n:
        s = new("agents-md", n, (720, 230), None)
        s.box(8, 8, 300, 214, "outline", rx=10)
        s.text(158, 28, "依頼に毎回書く", 15, True, NAVY)
        for i, r in enumerate(reqs):
            y = 46 + i * 86
            s.box(22, y, 272, 74, "white", rx=14)
            s.text(36, y + 22, r, 13, False, INK, "start")
            s.label(34, y + 38, 248, 26, rule, "amber", 12.5, bold=False)
        s.box(324, 8, 388, 214, "outline", rx=10)
        s.text(518, 28, "AGENTS.md に書く", 15, True, NAVY)
        s.file(338, 66, 150, 92, "", 13.5, "plain")
        s.text(413, 90, "AGENTS.md", 13.5, True, INK)
        s.add(f'<rect x="346" y="112" width="134" height="36" rx="6" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>')
        s.text(413, 130, ["ビルドとテストは", "実行しない"], 11.5, False, "#7a4d0f", lh=15)
        for i in range(2):
            y = 46 + i * 72
            s.box(528, y, 172, 58, "white", rx=14)
            t = ["rb_peek() を", "追加して。"] if i == 0 else ["rb_put() の", "コメントを直して。"]
            s.text(614, y + 29, t, 12.5, False, INK)
            s.arrow(492, 112, 524, y + 29, TEAL)
        s.text(518, 202, "依頼のたびに、自動で読み込まれる", 12.5, True, TEAL_TX)
    else:
        s = new("agents-md", n, None, (400, 452))
        s.box(8, 8, 384, 214, "outline", rx=10)
        s.text(200, 28, "依頼に毎回書く", 15, True, NAVY)
        for i, r in enumerate(reqs):
            y = 46 + i * 86
            s.box(22, y, 356, 74, "white", rx=14)
            s.text(36, y + 22, r, 13, False, INK, "start")
            s.label(34, y + 38, 332, 26, rule, "amber", 12.5, bold=False)
        s.box(8, 234, 384, 210, "outline", rx=10)
        s.text(200, 254, "AGENTS.md に書く", 15, True, NAVY)
        s.file(22, 296, 150, 86, "", 13.5, "plain")
        s.text(97, 318, "AGENTS.md", 13.5, True, INK)
        s.add(f'<rect x="30" y="338" width="134" height="36" rx="6" fill="{AMBER_BG}" stroke="{AMBER}" stroke-width="1.5"/>')
        s.text(97, 356, ["ビルドとテストは", "実行しない"], 11.5, False, "#7a4d0f", lh=15)
        for i in range(2):
            y = 272 + i * 76
            s.box(212, y, 166, 58, "white", rx=14)
            t = ["rb_peek() を", "追加して。"] if i == 0 else ["rb_put() の", "コメントを直して。"]
            s.text(295, y + 29, t, 12.5, False, INK)
            s.arrow(176, 339, 208, y + 29, TEAL)
        s.text(200, 428, "依頼のたびに、自動で読み込まれる", 12.5, True, TEAL_TX)
    done(s)


# ================================================================ 8章 スキル
def instructions_skill(n):
    # カスタム指示は依頼のたびに読み込まれ、スキルの本文は、そのスキルを使うときだけ読み込まれる
    cols = [("関数の追加を依頼したとき", False), ("/test-cases を実行したとき", True)]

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


FIGS = [ghost_text, ask_agent, approval, keep_undo, checkpoint, prompt_compare, chat_switch, plan_flow, agents_md, instructions_skill]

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
