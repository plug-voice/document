# 図の SVG を書き出す。横長と、狭い画面用の -narrow を作る。
# 使い方：python3 make_svg.py（このフォルダに SVG を書き出す）
# PNG は render_all.sh で書き出す：sh render_all.sh
import re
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



def wrap(s, size, maxw, bold=False):
    # 「、」「。」の後で折り返す。それでも収まらないときは、文字の単位で折り返す
    lines, cur = [], ""
    for t in re.findall(r"[^、。]*[、。]?", s):
        if not t:
            continue
        if tw(cur + t, size, bold) <= maxw:
            cur += t
        elif cur and tw(t, size, bold) <= maxw:
            lines.append(cur)
            cur = t
        else:
            for ch in t:
                if tw(cur + ch, size, bold) > maxw and ch not in "、。）」":
                    lines.append(cur)
                    cur = ch
                else:
                    cur += ch
    if cur:
        lines.append(cur)
    return lines


def para(s, x, y, text, size, maxw, color=INK, bold=False, lh=None):
    # 左ぞろえの段落。y は 1 行目の中央。行数を返す
    lines = text if isinstance(text, list) else wrap(text, size, maxw, bold)
    s.left(x, y, lines, size, bold, color, lh or size * 1.5, maxw=maxw)
    return len(lines)


def cpara(s, cx, cy, text, size, maxw, color=INK, bold=False, lh=None):
    # 中央ぞろえの段落。cy は、行のまとまりの中央
    lines = text if isinstance(text, list) else wrap(text, size, maxw, bold)
    s.text(cx, cy, lines, size, bold, color, lh=lh or size * 1.45, maxw=maxw)


def tri(s, x, y, color=MUTED, r=5):
    # 右向きの小さな三角。箱と箱の間が狭いときの矢印
    s.add(f'<path d="M{x - r} {y - r} L{x + r} {y} L{x - r} {y + r} Z" fill="{color}"/>')


def tri_down(s, x, y, color=MUTED, r=5):
    s.add(f'<path d="M{x - r} {y - r} L{x + r} {y - r} L{x} {y + r} Z" fill="{color}"/>')


def note(s, x, y, ok, text, size=13, color=None, maxw=None):
    # ○ か × の印と、その右の文。y は文の中央
    s.mark(x + 8, y, ok, 18)
    s.text(x + 24, y, text, size, True, color or (TEAL_TX if ok else RED), "start", maxw=maxw)


# ================================================================ 1章 AI 駆動開発実践ガイドブック
GB_ROWS = [
    ("1. 考え方とルール", None, True),
    ("1.1 はじめに", "1章", False),
    ("1.2 目的と基本原則", "1章、2章", False),
    ("1.3 利用できる AI ツールと入力する情報", "", False),
    ("1.4 責任体制とガバナンス", "2章", False),
    ("1.5 成果物管理", "", False),
    ("1.6 セキュリティ・品質・倫理の考え方", "4章、5章、6章", False),
    ("1.7 開発工程と AI 活用の考え方", "2章、3章、4章", False),
    ("1.8 ツールの選定・調達の考え方", "", False),
    ("2. 実践のための参考例とチェックリスト", None, True),
    ("2.1 AI エージェント設定ファイルの考え方", "7章", False),
    ("2.2 工程別 AI 活用とプロンプト例", "5章", False),
    ("2.3 セキュリティ・CI/CD の設定の考え方", "5章、7章", False),
    ("2.4 チェックリスト", "3章、6章", False),
]


def guidebook_map(n):
    # ガイドブックの節と、この資料の章の対応
    if not n:
        s = new("guidebook-map", n, (720, 432), None)
        s.text(20, 14, "ガイドブックの構成", 13, True, MUTED, "start")
        s.text(600, 14, "この資料の章", 13, True, MUTED)
        y = 30
        for name, ch, group in GB_ROWS:
            if group:
                s.text(20, y + 14, name, 14, True, NAVY, "start")
                y += 28
                continue
            if ch:
                s.box(36, y, 404, 24, "ai", rx=5)
                s.text(48, y + 12, name, 13, False, TEAL_TX, "start", maxw=384)
                s.arrow(444, y + 12, 506, y + 12, TEAL, 1.8)
                s.label(510, y, 180, 24, ch, "plain", 13, rx=5)
            else:
                s.box(36, y, 404, 24, "outline", rx=5, dash=True)
                s.text(48, y + 12, name, 13, False, MUTED, "start", maxw=384)
                s.text(600, y + 12, "扱わない", 12, False, MUTED)
            y += 29
    else:
        s = new("guidebook-map", n, None, (400, 432))
        s.text(10, 14, "ガイドブックの構成", 12.5, True, MUTED, "start")
        s.text(334, 14, "この資料の章", 12.5, True, MUTED)
        y = 30
        for name, ch, group in GB_ROWS:
            if group:
                s.text(10, y + 14, name, 13, True, NAVY, "start")
                y += 28
                continue
            if ch:
                s.box(10, y, 262, 24, "ai", rx=5)
                s.text(18, y + 12, name, 11.5, False, TEAL_TX, "start", maxw=250)
                s.label(280, y, 110, 24, ch, "plain", 11.5, rx=5)
            else:
                s.box(10, y, 262, 24, "outline", rx=5, dash=True)
                s.text(18, y + 12, name, 11.5, False, MUTED, "start", maxw=250)
                s.text(335, y + 12, "扱わない", 11.5, False, MUTED)
            y += 29
    done(s)


def definition(n):
    # コード補完やチャットを部分的に使う開発と、AI 駆動開発の違い
    if not n:
        s = new("definition", n, (720, 236), None)
        s.text(10, 14, "コード補完やチャットを部分的に使う開発（AI 駆動開発の中心ではない）", 13, True, MUTED, "start")
        s.label(10, 30, 250, 60, "AI", "outline", 16, sub="補完、質問への回答")
        s.arrow(264, 60, 446, 60, MUTED, dash=True)
        s.text(355, 46, "補助する", 12.5, False, MUTED)
        s.label(450, 30, 260, 60, "人", "human", 16, sub="作業を実行する")
        s.line(10, 110, 710, 110, GRAY_LN)
        s.text(10, 132, "AI 駆動開発", 14, True, TEAL_TX, "start")
        s.label(10, 150, 250, 76, "AI コーディングエージェント", "ai", 15, sub="作業の多くを実行する")
        s.arrow(264, 188, 446, 188, TEAL)
        s.text(355, 174, "成果", 12.5, True, TEAL_TX)
        s.label(450, 150, 260, 76, "人", "human", 16, sub=["成果を確認し、", "採用、修正、却下を判断する"])
    else:
        s = new("definition", n, None, (400, 348))
        s.text(10, 14, "コード補完やチャットを部分的に使う開発", 12.5, True, MUTED, "start")
        s.text(10, 32, "（AI 駆動開発の中心ではない）", 12, False, MUTED, "start")
        s.label(10, 46, 150, 60, "AI", "outline", 15, sub=["補完、", "質問への回答"], subsize=12)
        s.arrow(164, 76, 236, 76, MUTED, dash=True)
        s.text(200, 62, "補助する", 12, False, MUTED)
        s.label(240, 46, 150, 60, "人", "human", 15, sub="作業を実行する", subsize=12)
        s.line(10, 124, 390, 124, GRAY_LN)
        s.text(10, 146, "AI 駆動開発", 13.5, True, TEAL_TX, "start")
        s.label(10, 162, 380, 60, "AI コーディングエージェント", "ai", 15, sub="作業の多くを実行する")
        s.arrow(200, 226, 200, 262, TEAL)
        s.text(214, 244, "成果", 12.5, True, TEAL_TX, "start")
        s.label(10, 266, 380, 72, "人", "human", 15, sub=["成果を確認し、", "採用、修正、却下を判断する"])
    done(s)


# ================================================================ 2章 AI の作業の範囲
AI_SCOPE = [
    ("調査・整理", "類似事例の調査、要件の曖昧さの洗い出し、既存コードと影響範囲の調査"),
    ("生成", "反復的・定型的なコーディング、テスト・ドキュメント・仕様書の草案、リファクタリング"),
    ("比較・提案", "複数の設計案の比較、トレードオフの整理"),
    ("検証の支援", "コードレビュー、テストケースとエッジケースの洗い出し、実装とは別の立場での検証"),
    ("運用・保守の支援", "変更の影響の要約、障害や問い合わせへの対応案の作成"),
]
HUMAN_SCOPE = [
    ["利用者・ステークホルダーとの対話"],
    ["セキュリティ・法令遵守・", "倫理的判断の責任"],
    ["アーキテクチャ設計の最終判断"],
    ["成果物の品質に対する説明責任"],
    ["AI が担った作業の成果の", "確認と採否の判断"],
]


def scope(n):
    # AI が担う領域と、人が担う領域
    if not n:
        s = new("scope", n, (720, 380), None)
        s.label(10, 10, 440, 34, "AI が担う領域", "ai", 15)
        s.label(470, 10, 240, 34, "人が担う領域", "human", 15)
        for i, (name, desc) in enumerate(AI_SCOPE):
            y = 52 + i * 66
            s.box(10, y, 440, 60, "aiwhite")
            lines = wrap(desc, 11.5, 414)
            s.text(24, y + (19 if len(lines) == 1 else 15), name, 13.5, True, TEAL_TX, "start")
            s.left(24, y + (41 if len(lines) == 1 else 34), lines, 11.5, False, INK, 15.5, maxw=414)
        for i, name in enumerate(HUMAN_SCOPE):
            y = 52 + i * 66
            s.box(470, y, 240, 60, "white")
            cpara(s, 590, y + 30, name, 12.5, 216, INK, True)
    else:
        s = new("scope", n, None, (400, 664))
        s.label(10, 10, 380, 32, "AI が担う領域", "ai", 14.5)
        y = 50
        for name, desc in AI_SCOPE:
            lines = wrap(desc, 11.5, 356)
            h = 34 + len(lines) * 16
            s.box(10, y, 380, h, "aiwhite")
            s.text(22, y + 16, name, 13, True, TEAL_TX, "start")
            s.left(22, y + 36, lines, 11.5, False, INK, 16, maxw=356)
            y += h + 6
        y += 8
        s.label(10, y, 380, 32, "人が担う領域", "human", 14.5)
        y += 40
        for name in HUMAN_SCOPE:
            s.box(10, y, 380, 36, "white")
            s.text(200, y + 18, "".join(name), 12.5, True, INK, maxw=360)
            y += 42
        s.h = y + 4
    done(s)


STEPS = [
    ("① 調査", ["変更対象と影響範囲を", "調査する"], ["手戻りの原因になる", "見落としを、", "着手前に洗い出す"]),
    ("② 方針確認", ["どう実装し、", "どう検証するかを", "提示する"], ["想定と違う方向へ", "進むのを防ぐ"]),
    ("③ 実装", ["承認された方針に", "沿って実装する"], ["合意済みの範囲に", "作業を限定する"]),
    ("④ 検証", ["①〜③の出力が", "指示どおりかどうかを", "検証する"], ["意図しない文脈の混入、", "省略、偽陽性などを", "検知する"]),
]


def steps(n):
    # 調査、方針確認、実装、検証の順に進め、実装の前に人が方針を承認する
    if not n:
        s = new("steps", n, (720, 306), None)
        s.text(26, 86, "AI", 14, True, TEAL_TX)
        s.text(26, 176, "人", 14, True, NAVY)
        s.text(26, 258, "目的", 13, True, MUTED)
        s.line(50, 136, 710, 136, GRAY_LN, dash=True)
        s.line(50, 214, 710, 214, GRAY_LN, dash=True)
        for i, (name, ai, why) in enumerate(STEPS):
            x = 54 + i * 166
            s.text(x + 75, 16, name, 14, True, NAVY)
            if i < 3:
                s.box(x, 36, 150, 92, "ai")
                cpara(s, x + 75, 82, ai, 12.5, 134, TEAL_TX, True)
            else:
                s.box(x, 36, 150, 92, "aiwhite")
                s.text(x + 75, 54, "別の AI エージェントなど", 11.5, False, MUTED)
                cpara(s, x + 75, 92, ai, 12.5, 134, TEAL_TX, True)
            if i < 3:
                tri(s, x + 158, 82, TEAL)
            s.left(x + 4, 258 - (len(why) - 1) * 8, why, 11.5, False, INK, 16, maxw=150)
        x = 54 + 166
        s.label(x, 150, 150, 52, "方針を承認する", "human", 13)
        s.arrow(x + 75, 130, x + 75, 147, NAVY, 1.8)
    else:
        s = new("steps", n, None, (400, 520))
        y = 8
        for i, (name, ai, why) in enumerate(STEPS):
            s.text(10, y + 10, name, 14, True, NAVY, "start")
            if i < 3:
                s.box(10, y + 24, 380, 40, "ai")
                s.text(200, y + 44, "AI が、" + "".join(ai), 12.5, True, TEAL_TX, maxw=368)
                y += 70
            else:
                s.box(10, y + 24, 380, 56, "aiwhite")
                s.text(200, y + 52, ["別の AI エージェントなどが、", "".join(ai)], 12.5, True, TEAL_TX, maxw=368)
                y += 86
            if i == 1:
                s.arrow(200, y - 5, 200, y + 9, NAVY, 1.8)
                s.label(10, y + 12, 380, 36, "人が、方針を承認する", "human", 12.5)
                y += 54
            lines = wrap("目的：" + "".join(why), 11.5, 376)
            s.left(12, y + 6, lines, 11.5, False, INK, 16, maxw=376)
            y += len(lines) * 16 + 4
            if i < 3:
                tri_down(s, 200, y + 6, MUTED)
                y += 22
        s.h = y + 6
    done(s)


def accountability(n):
    # AI が生成したコードでも、採用した開発者と PM が説明責任を負う
    q1, q2 = "「AI が生成したから確認していない」", "「AI が正しいと言ったから」"
    if not n:
        s = new("accountability", n, (720, 204), None)
        s.label(10, 10, 190, 70, "AI が生成したコード", "ai", 14)
        s.arrow(204, 45, 266, 45, MUTED)
        s.text(235, 31, "採用する", 12, False, MUTED)
        s.label(270, 10, 190, 70, "開発者と PM", "human", 15)
        s.arrow(464, 45, 526, 45, NAVY)
        s.text(495, 31, "説明する", 12, True, NAVY)
        s.label(530, 10, 180, 70, ["品質、セキュリティ、", "機能"], "white", 13.5)
        s.line(10, 100, 710, 100, GRAY_LN)
        s.box(10, 118, 310, 40, "plain", rx=20)
        s.text(165, 138, q1, 13, False, INK, maxw=290)
        s.mark(340, 138, False, 22)
        s.box(380, 118, 270, 40, "plain", rx=20)
        s.text(515, 138, q2, 13, False, INK, maxw=250)
        s.mark(670, 138, False, 22)
        s.text(360, 184, "免責の理由にならない", 14, True, RED)
    else:
        s = new("accountability", n, None, (400, 372))
        s.label(60, 10, 280, 46, "AI が生成したコード", "ai", 14)
        s.arrow(200, 60, 200, 92, MUTED)
        s.text(214, 76, "採用する", 12, False, MUTED, "start")
        s.label(60, 96, 280, 46, "開発者と PM", "human", 15)
        s.arrow(200, 146, 200, 178, NAVY)
        s.text(214, 162, "説明する", 12, True, NAVY, "start")
        s.label(60, 182, 280, 46, "品質、セキュリティ、機能", "white", 13.5)
        s.line(10, 244, 390, 244, GRAY_LN)
        s.box(10, 258, 330, 36, "plain", rx=18)
        s.text(175, 276, q1, 12.5, False, INK, maxw=312)
        s.mark(366, 276, False, 22)
        s.box(10, 302, 330, 36, "plain", rx=18)
        s.text(175, 320, q2, 12.5, False, INK, maxw=312)
        s.mark(366, 320, False, 22)
        s.text(200, 358, "免責の理由にならない", 13.5, True, RED)
    done(s)


# ================================================================ 3章 AI-Ready
def ai_ready(n):
    # AI は、成果物を読み取って、生成、レビュー、保守を行う
    if not n:
        s = new("ai-ready", n, (720, 214), None)
        s.box(10, 10, 280, 150, "gray")
        s.text(150, 30, "成果物", 14, True, INK)
        for i, name in enumerate(["仕様書", "設計書", "コード"]):
            s.file(26 + i * 86, 50, 76, 58, name, 13.5)
        s.text(150, 134, "AI に正確に理解できる形 ＝ AI-Ready", 12.5, True, TEAL_TX)
        s.arrow(294, 85, 366, 85, TEAL)
        s.text(330, 71, "読み取る", 12, False, TEAL_TX)
        s.label(370, 50, 120, 70, "AI", "ai", 17)
        for i, name in enumerate(["生成", "レビュー", "保守"]):
            y = 14 + i * 50
            s.arrow(494, 85, 556, y + 21, TEAL, 1.8)
            s.label(560, y, 150, 42, name, "aiwhite", 14.5)
        s.text(360, 192, "成果物が AI-Ready であるほど、生成、レビュー、保守の品質が上がる", 13.5, True, NAVY)
    else:
        s = new("ai-ready", n, None, (400, 372))
        s.box(10, 10, 380, 128, "gray")
        s.text(200, 30, "成果物", 14, True, INK)
        for i, name in enumerate(["仕様書", "設計書", "コード"]):
            s.file(42 + i * 110, 48, 96, 50, name, 13.5)
        s.text(200, 118, "AI に正確に理解できる形 ＝ AI-Ready", 12.5, True, TEAL_TX)
        s.arrow(200, 142, 200, 178, TEAL)
        s.text(214, 160, "読み取る", 12, False, TEAL_TX, "start")
        s.label(130, 182, 140, 52, "AI", "ai", 17)
        for i, name in enumerate(["生成", "レビュー", "保守"]):
            x = 10 + i * 130
            s.arrow(200, 238, x + 60, 272, TEAL, 1.8)
            s.label(x, 276, 120, 42, name, "aiwhite", 14)
        s.text(200, 346, ["成果物が AI-Ready であるほど、", "生成、レビュー、保守の品質が上がる"], 13, True, NAVY)
    done(s)


def num(s, x, y, k, size=12):
    # 丸で囲んだ番号
    s.add(f'<circle cx="{x}" cy="{y}" r="{size * 0.82}" fill="{TEAL}"/>')
    s.text(x, y, str(k), size, True, "#ffffff")


def grid(s, x, y, widths, rows, h=24, size=12, head=True, fills=None):
    # 表。rows は行のリスト。fills は (行, 列) → 色
    tw_ = sum(widths)
    for r, row in enumerate(rows):
        cx = x
        for c, cell in enumerate(row):
            fill = (fills or {}).get((r, c), GRAY_BG if (head and r == 0) else "#ffffff")
            s.add(f'<rect x="{cx}" y="{y + r * h}" width="{widths[c]}" height="{h}" fill="{fill}" stroke="{LIGHT}" stroke-width="1"/>')
            s.text(cx + widths[c] / 2, y + r * h + h / 2, cell, size, head and r == 0, INK, maxw=widths[c] - 4)
            cx += widths[c]
    return tw_


PRINCIPLES = [
    ("構造化", "見出しと表で書く"),
    ("文脈の明示", "何を、なぜ、何でないかを書く"),
    ("トレーサビリティ", "要件とテストの ID で、相互に参照する"),
    ("機械可読性", "「すぐに」などの曖昧語を避ける"),
]
WARN_ROWS = [["ID", "警告", "優先度"], ["W-01", "センサー異常", "1"], ["W-02", "通信異常", "2"], ["W-03", "フィルター交換時期", "3"]]


def principles_example(n):
    # 警告表示の設計書に、4つの原則がどう表れるか
    def doc(s, x, y, w, size, lh, gx):
        # 設計書の中身。gx は番号を置く x
        h = lh * 9 + 4 * 24 + 40
        s.file(x, y, w, h, "", size)
        tx, ty = x + 40, y + 24
        s.text(tx, ty, "# 警告表示 設計書", size + 1, True, INK, "start")
        num(s, gx, ty, 1)
        s.text(tx, ty + lh, "## 目的", size, True, INK, "start")
        s.text(tx, ty + lh * 2, "複数の警告が同時に発生したときに、", size, False, INK, "start")
        s.text(tx, ty + lh * 3, "対応を急ぐ警告を見落とさないようにする。", size, False, INK, "start", maxw=w - 50)
        s.text(tx, ty + lh * 4, "対象外：警告の履歴の表示", size, False, INK, "start")
        num(s, gx, ty + lh * 3, 2)
        s.text(tx, ty + lh * 5.2, "## 優先順位", size, True, INK, "start")
        s.text(tx, ty + lh * 6.2, "要件：REQ-021　テスト：TC-021", size, False, INK, "start")
        num(s, gx, ty + lh * 6.2, 3)
        gy = ty + lh * 7
        grid(s, tx, gy, [56, 150, 60], WARN_ROWS, 24, size - 0.5)
        num(s, gx, gy + 48, 1)
        s.text(tx, gy + 96 + lh * 0.9, "優先度 1 の警告は、発生から 200 ms 以内に表示する。", size, False, INK, "start", maxw=w - 50)
        num(s, gx, gy + 96 + lh * 0.9, 4)
        return h

    if not n:
        s = new("principles-example", n, (720, 356), None)
        h = doc(s, 10, 10, 420, 12.5, 22, 30)
        for i, (name, desc) in enumerate(PRINCIPLES):
            y = 14 + i * 84
            s.box(460, y, 250, 72, "ai")
            num(s, 484, y + 24, i + 1)
            s.text(504, y + 24, name, 14, True, TEAL_TX, "start")
            s.left(476, y + 50, wrap(desc, 12, 222), 12, False, INK, 16, maxw=222)
        s.h = h + 20
    else:
        s = new("principles-example", n, None, (400, 600))
        h = doc(s, 10, 10, 380, 12, 21, 28)
        y = h + 24
        for i, (name, desc) in enumerate(PRINCIPLES):
            s.box(10, y, 380, 50, "ai")
            num(s, 32, y + 17, i + 1)
            s.text(52, y + 17, name, 13.5, True, TEAL_TX, "start")
            s.text(52, y + 36, desc, 12, False, INK, "start", maxw=330)
            y += 56
        s.h = y + 4
    done(s)


def formats(n):
    # Office 文書とテキスト形式を、情報の性質と用途に応じて併用する
    a = ("Office 文書", "Word、Excel、PowerPoint", ["人による理解と合意形成が", "中心になる文書"], "例：企画、業務要件")
    b = ("Markdown などのテキスト形式", "", ["差分管理、レビュー、機械的な検証が", "重要になる文書"], "例：詳細設計、設計判断の記録（ADR）")
    foot = "どちらの形式でも、AI-Ready の4つの原則を満たすようにする"
    if not n:
        s = new("formats", n, (720, 226), None)
        for x, (name, sub, use, ex) in [(10, a), (370, b)]:
            s.box(x, 10, 340, 152, "gray")
            s.text(x + 170, 34, name, 15.5, True, NAVY)
            if sub:
                s.text(x + 170, 56, sub, 12, False, MUTED)
            s.text(x + 170, 96, use, 13.5, True, INK, lh=20, maxw=320)
            s.text(x + 170, 140, ex, 12.5, False, INK, maxw=320)
        s.label(10, 176, 700, 40, foot, "ai", 14)
    else:
        s = new("formats", n, None, (400, 350))
        for y, (name, sub, use, ex) in [(10, a), (150, b)]:
            s.box(10, y, 380, 130, "gray")
            s.text(200, y + 24, name, 15, True, NAVY)
            if sub:
                s.text(200, y + 44, sub, 12, False, MUTED)
            s.text(200, y + 78, use, 13, True, INK, lh=19, maxw=360)
            s.text(200, y + 112, ex, 12.5, False, INK, maxw=360)
        s.label(10, 290, 380, 52, ["どちらの形式でも、", "AI-Ready の4つの原則を満たすようにする"], "ai", 13)
    done(s)


def ssot(n):
    # 正本は1つ。派生物は、正本から変換して作成し、手作業で修正しない
    keep = "変換元、版、確認者、原本との対応関係を管理する"
    ng = "手作業で修正して、正本と食い違わせない"
    if not n:
        s = new("ssot", n, (720, 190), None)
        s.label(10, 20, 200, 80, "正本", "white", 16, sub="Office 文書")
        s.arrow(214, 60, 286, 60, NAVY)
        s.text(250, 46, "変換する", 12, False, INK)
        s.label(290, 20, 220, 80, "派生物", "gray", 16, sub="Markdown、CSV、JSON")
        s.arrow(514, 60, 586, 60, TEAL)
        s.text(550, 46, "読み取る", 12, False, TEAL_TX)
        s.label(590, 20, 120, 80, "AI", "ai", 17)
        s.line(400, 102, 400, 116, LIGHT)
        s.text(400, 130, keep, 13, False, INK)
        note(s, 248, 164, False, ng, 13)
    else:
        s = new("ssot", n, None, (400, 372))
        s.label(90, 10, 220, 64, "正本", "white", 16, sub="Office 文書")
        s.arrow(200, 78, 200, 114, NAVY)
        s.text(214, 96, "変換する", 12, False, INK, "start")
        s.label(90, 118, 220, 64, "派生物", "gray", 16, sub="Markdown、CSV、JSON")
        s.arrow(200, 186, 200, 222, TEAL)
        s.text(214, 204, "読み取る", 12, False, TEAL_TX, "start")
        s.label(130, 226, 140, 52, "AI", "ai", 17)
        s.line(10, 294, 390, 294, GRAY_LN)
        s.text(200, 316, "派生物は、" + keep, 12, False, INK, maxw=380)
        note(s, 50, 348, False, ng, 12.5)
    done(s)


def office_example(n):
    # Excel で書いた警告の一覧の、悪い例と良い例
    RED_F, AMB_F = "#f6cfcf", "#fbe7b0"

    def bad(s, x, y, w):
        a, b = 84, w - 84
        hh = 28
        for c, (cx, cw, name) in enumerate([(x, a, "区分"), (x + a, b, "警告")]):
            s.add(f'<rect x="{cx}" y="{y}" width="{cw}" height="{hh}" fill="{GRAY_BG}" stroke="{LIGHT}"/>')
            s.text(cx + cw / 2, y + hh / 2, name, 12.5, True, INK)
        s.add(f'<rect x="{x}" y="{y + hh}" width="{a}" height="{hh * 2}" fill="#ffffff" stroke="{LIGHT}"/>')
        s.text(x + a / 2, y + hh * 2, "重要", 12.5, False, INK)
        s.add(f'<rect x="{x}" y="{y + hh * 3}" width="{a}" height="{hh}" fill="#ffffff" stroke="{LIGHT}"/>')
        s.text(x + a / 2, y + hh * 3.5, "通常", 12.5, False, INK)
        for r, (name, fill) in enumerate([("センサー異常", RED_F), ("通信異常", AMB_F), ("フィルター交換時期", "#ffffff")]):
            s.add(f'<rect x="{x + a}" y="{y + hh * (r + 1)}" width="{b}" height="{hh}" fill="{fill}" stroke="{LIGHT}"/>')
            s.text(x + a + 12, y + hh * (r + 1.5), name, 12.5, False, INK, "start")
        return hh * 4

    def good(s, x, y, w):
        ws = [56, w - 56 - 64 - 64, 64, 64]
        rows = [["ID", "警告", "優先度", "表示色"], ["W-01", "センサー異常", "1", "赤"], ["W-02", "通信異常", "2", "黄"], ["W-03", "フィルター交換時期", "3", "白"]]
        grid(s, x, y, ws, rows, 28, 12.5)
        return 28 * 4

    if not n:
        s = new("office-example", n, (720, 226), None)
        s.text(10, 16, "悪い例", 15, True, RED, "start")
        bad(s, 10, 34, 330)
        note(s, 10, 168, False, "区分のセルを結合している", 12.5)
        note(s, 10, 196, False, "優先度を、セルの色だけで表している", 12.5)
        s.text(380, 16, "良い例", 15, True, TEAL_TX, "start")
        good(s, 380, 34, 330)
        note(s, 380, 168, True, "1行に1件を書いている", 12.5)
        note(s, 380, 196, True, "優先度を、列の値で書いている", 12.5)
    else:
        s = new("office-example", n, None, (400, 452))
        s.text(10, 16, "悪い例", 15, True, RED, "start")
        bad(s, 10, 34, 380)
        note(s, 10, 168, False, "区分のセルを結合している", 12.5)
        note(s, 10, 196, False, "優先度を、セルの色だけで表している", 12.5)
        s.line(10, 220, 390, 220, GRAY_LN)
        s.text(10, 244, "良い例", 15, True, TEAL_TX, "start")
        good(s, 10, 262, 380)
        note(s, 10, 396, True, "1行に1件を書いている", 12.5)
        note(s, 10, 424, True, "優先度を、列の値で書いている", 12.5)
    done(s)


# ================================================================ 4章 品質の考え方
def two_risks(n):
    # 検証が実装に追いつかないリスクと、人が内容を把握しないまま進むリスク
    def p1(s, x, y, w, h):
        s.box(x, y, w, h, "gray")
        s.text(x + 14, y + 22, "1. 実装と検証の速度と量の差", 14, True, NAVY, "start")
        s.text(x + 14, y + 62, "実装", 13, True, INK, "start")
        s.label(x + 60, y + 44, w - 80, 36, "AI が、速く大量に進める", "ai", 12.5)
        s.text(x + 14, y + 108, "検証", 13, True, INK, "start")
        s.label(x + 60, y + 90, 96, 36, "追いつかない", "plain", 12.5, bold=False)
        s.label(x + 14, y + h - 56, w - 28, 42, "確認が形式的になる", "amber", 13.5)

    def p2(s, x, y, w, h):
        s.box(x, y, w, h, "gray")
        s.text(x + 14, y + 22, "2. 人が内容を把握しないまま進む", 14, True, NAVY, "start")
        s.label(x + 14, y + 44, w - 28, 42, "人が確認しないまま採用する", "amber", 13.5)
        s.label(x + 14, y + 96, w - 28, h - 110, "差分に現れない作業が把握されない", "amber", 13.5,
                sub="依存関係の変更、設定の変更")

    if not n:
        s = new("two-risks", n, (720, 216), None)
        p1(s, 10, 10, 340, 196)
        p2(s, 370, 10, 340, 196)
    else:
        s = new("two-risks", n, None, (400, 420))
        p1(s, 10, 10, 380, 196)
        p2(s, 10, 216, 380, 196)
    done(s)


def approach(n):
    # 人の確認を一律に増やすのではなく、人が判断する範囲を決めて、ほかは自動化する
    if not n:
        s = new("approach", n, (720, 150), None)
        note(s, 10, 24, False, "人の確認作業を、一律に増やす", 14)
        s.mark(18, 96, True, 18)
        s.label(40, 56, 290, 80, "人の判断が必要な範囲", "human", 15, sub="品質要求とリスクに応じて、明確にする", subsize=12)
        s.label(340, 56, 370, 80, "それ以外の作業", "ai", 15, sub="自動化を積極的に活用する", subsize=12.5)
    else:
        s = new("approach", n, None, (400, 214))
        note(s, 10, 22, False, "人の確認作業を、一律に増やす", 13.5)
        s.mark(18, 126, True, 18)
        s.label(40, 50, 350, 72, "人の判断が必要な範囲", "human", 15, sub="品質要求とリスクに応じて、明確にする", subsize=12)
        s.label(40, 132, 350, 72, "それ以外の作業", "ai", 15, sub="自動化を積極的に活用する", subsize=12.5)
    done(s)


def chips(s, x, y, names, maxw, size=12.5, h=26, gap=6, style="plain", color=INK):
    # 小さな箱を横に並べる。幅を超えたら折り返す。使った高さを返す
    cx, cy = x, y
    for name in names:
        w = tw(name, size, True) + 18
        if cx + w > x + maxw and cx > x:
            cx, cy = x, cy + h + gap
        s.label(cx, cy, w, h, name, style, size, True, color, rx=5)
        cx += w + gap
    return cy + h - y


# ================================================================ 5章 品質ゲート
def gate(n):
    # 決定的な手段、生成 AI、人の役割
    tools = ["Lint", "SAST", "型検査", "テスト", "差分照合"]
    if not n:
        s = new("gate", n, (720, 262), None)
        s.label(10, 10, 150, 100, "決定的な手段", "white", 14.5)
        s.box(170, 10, 540, 100, "plain")
        chips(s, 184, 20, tools, 516)
        s.text(184, 66, "規則、型、期待値、正解データで判定できる事項を確認する", 13, False, INK, "start", maxw=516)
        s.text(184, 92, "SAST：脆弱性を検出する静的解析", 11.5, False, MUTED, "start")
        s.label(10, 120, 150, 76, "生成 AI", "ai", 14.5)
        s.box(170, 120, 540, 76, "aiwhite")
        s.text(184, 143, "意味的なレビューと、人が確認すべき事項の整理に使う", 13, False, INK, "start", maxw=516)
        note(s, 184, 173, False, "生成 AI による評価だけを、通過条件にしない", 13)
        s.label(10, 206, 150, 46, "人", "human", 14.5)
        s.box(170, 206, 540, 46, "plain")
        s.text(184, 229, "最終的な採否と、リスクの受容を判断する", 13, True, NAVY, "start", maxw=516)
    else:
        s = new("gate", n, None, (400, 362))
        s.label(10, 10, 380, 30, "決定的な手段", "white", 13.5)
        s.box(10, 44, 380, 112, "plain")
        chips(s, 22, 54, tools, 356, 12)
        s.left(22, 98, ["規則、型、期待値、正解データで", "判定できる事項を確認する"], 12.5, False, INK, 18, maxw=356)
        s.text(22, 140, "SAST：脆弱性を検出する静的解析", 11.5, False, MUTED, "start")
        s.label(10, 168, 380, 30, "生成 AI", "ai", 13.5)
        s.box(10, 202, 380, 82, "aiwhite")
        s.left(22, 220, ["意味的なレビューと、", "人が確認すべき事項の整理に使う"], 12.5, False, INK, 18, maxw=356)
        note(s, 22, 266, False, "生成 AI による評価だけを、通過条件にしない", 12.5, maxw=340)
        s.label(10, 296, 380, 30, "人", "human", 13.5)
        s.text(200, 344, "最終的な採否と、リスクの受容を判断する", 12.5, True, NAVY, maxw=376)
    done(s)


TDD = [
    ("①", "AI", ["仕様からテストを", "作成する"], "仕様からテストを作成する（実装はまだしない）"),
    ("②", "人", ["期待結果を、", "要求・仕様と", "照合して確定する"], "期待結果を、要求・仕様と照合して確定する"),
    ("③", "AI", ["テストを実行し、", "失敗することを", "確認する"], "テストを実行し、失敗することを確認する"),
    ("④", "AI", ["テストは変更せず、", "最小限の実装を", "作成する"], "テストは変更せず、最小限の実装を作成する"),
    ("⑤", "AI", ["テストが成功する", "状態を保ったまま、", "コードを整理する"], "テストが成功する状態を保ち、コードを整理する"),
]
SPEC = "複数の警告が同時に発生したときは、優先度が最も高い警告を表示する"


def criteria(n):
    # テスト駆動開発での AI と人の分担。期待結果は人が確定する
    if not n:
        s = new("criteria", n, (720, 262), None)
        s.box(10, 10, 700, 38, "plain")
        s.text(24, 29, "仕様の例", 12.5, True, MUTED, "start")
        s.text(94, 29, SPEC, 13, False, INK, "start", maxw=606)
        for i, (k, who, lines, _) in enumerate(TDD):
            x = 10 + i * 142.5
            human = who == "人"
            s.box(x, 62, 130, 112, "human" if human else "ai")
            s.text(x + 65, 80, f"{k} {who}", 13.5, True, "#ffffff" if human else TEAL_TX)
            cpara(s, x + 65, 122 if i else 114, lines, 12.5, 122, "#ffffff" if human else INK, human)
            if i == 0:
                s.text(x + 65, 156, "実装はまだしない", 11.5, False, MUTED)
            if i < 4:
                tri(s, x + 136.5, 118, MUTED)
        s.line(217.5, 174, 217.5, 196, NAVY, 2)
        s.box(10, 196, 700, 56, "white")
        s.text(24, 214, "期待結果の例", 12.5, True, NAVY, "start")
        s.text(24, 236, "センサー異常（優先度 1）と通信異常（優先度 2）が同時に発生 → センサー異常を表示する", 13, False, INK, "start", maxw=676)
    else:
        s = new("criteria", n, None, (400, 372))
        s.box(10, 10, 380, 66, "plain")
        s.text(22, 26, "仕様の例", 12, True, MUTED, "start")
        s.left(22, 46, ["複数の警告が同時に発生したときは、", "優先度が最も高い警告を表示する"], 12.5, False, INK, 18, maxw=356)
        y = 86
        for i, (k, who, _, line) in enumerate(TDD):
            human = who == "人"
            s.box(10, y, 380, 36, "human" if human else "ai")
            s.text(22, y + 18, f"{k} {who}", 12.5, True, "#ffffff" if human else TEAL_TX, "start")
            s.text(70, y + 18, line, 12, human, "#ffffff" if human else INK, "start", maxw=314)
            y += 36
            if human:
                s.line(40, y, 40, y + 8, NAVY, 2)
                s.box(10, y + 8, 380, 72, "white")
                s.text(22, y + 24, "期待結果の例", 12, True, NAVY, "start")
                s.left(22, y + 44, ["センサー異常（優先度 1）と通信異常（優先度 2）が", "同時に発生 → センサー異常を表示する"], 12, False, INK, 17, maxw=360)
                y += 80
            if i < 4:
                tri_down(s, 200, y + 8, MUTED)
                y += 16
        s.h = y + 10
    done(s)


VERIFY = [
    ("実装のときに提示しないテストケース", None, "plain"),
    ("ミューテーションテスト", ["プログラムに意図的に小さな誤りを加え、", "テストがそれを検出できるかどうかを確かめる"], "plain"),
    ("検証専用の AI", ["人が仕様から定めた期待結果をもとに、テストを設計する"], "aiwhite"),
]


def separate(n):
    # 作る手段と、確かめる手段を分ける
    if not n:
        s = new("separate", n, (720, 262), None)
        s.box(10, 10, 210, 216, "gray")
        s.text(115, 30, "作る手段", 14, True, NAVY)
        s.label(28, 88, 174, 64, "実装を担う AI", "ai", 14.5)
        s.line(250, 10, 250, 96, MUTED, 2, dash=True)
        s.line(250, 140, 250, 226, MUTED, 2, dash=True)
        s.text(250, 118, "分ける", 13.5, True, NAVY)
        s.box(280, 10, 430, 216, "gray")
        s.text(495, 30, "確かめる手段（実装とは独立した検証）", 14, True, NAVY)
        y = 48
        for name, sub, style in VERIFY:
            h = 34 if not sub else (50 if len(sub) == 1 else 68)
            s.box(292, y, 406, h, style)
            s.text(306, y + 17, name, 13, True, TEAL_TX if style == "aiwhite" else INK, "start")
            if sub:
                s.left(306, y + 38, sub, 11.5, False, MUTED, 17, maxw=384)
            y += h + 6
        s.text(495, 246, "検証専用の AI の結果も、人による確認の対象である", 13, True, NAVY)
    else:
        s = new("separate", n, None, (400, 400))
        s.box(10, 10, 380, 84, "gray")
        s.text(200, 28, "作る手段", 13.5, True, NAVY)
        s.label(100, 42, 200, 42, "実装を担う AI", "ai", 14)
        s.line(10, 112, 160, 112, MUTED, 2, dash=True)
        s.line(240, 112, 390, 112, MUTED, 2, dash=True)
        s.text(200, 112, "分ける", 13.5, True, NAVY)
        s.box(10, 130, 380, 232, "gray")
        s.text(200, 148, "確かめる手段（実装とは独立した検証）", 13.5, True, NAVY)
        y = 164
        subs = [None, ["プログラムに意図的に小さな誤りを加え、", "テストがそれを検出できるかどうかを確かめる"],
                ["人が仕様から定めた期待結果をもとに、", "テストを設計する"]]
        for (name, _, style), sub in zip(VERIFY, subs):
            h = 34 if not sub else 68
            s.box(20, y, 360, h, style)
            s.text(32, y + 17, name, 12.5, True, TEAL_TX if style == "aiwhite" else INK, "start")
            if sub:
                s.left(32, y + 38, sub, 11.5, False, MUTED, 17, maxw=340)
            y += h + 6
        s.text(200, 382, "検証専用の AI の結果も、人による確認の対象である", 12.5, True, NAVY, maxw=384)
    done(s)


CHECKS = ["Lint", "SAST", "シークレットスキャン", "依存関係の脆弱性スキャン", "テストとカバレッジ計測"]


def pr_checks(n):
    # 変更は、プルリクエストでの自動チェックとレビューを経て、main ブランチに反映する
    if not n:
        s = new("pr-checks", n, (720, 284), None)
        s.label(10, 70, 136, 70, ["AI コーディング", "エージェント"], "ai", 13.5)
        s.arrow(150, 105, 196, 105, TEAL)
        s.text(173, 91, "変更", 12, True, TEAL_TX)
        s.box(200, 10, 330, 190, "gray")
        s.text(365, 30, "プルリクエスト", 14, True, NAVY)
        s.box(212, 46, 196, 142, "plain")
        s.text(310, 64, "自動チェック（CI）", 13, True, INK)
        for i, c in enumerate(CHECKS):
            s.text(226, 88 + i * 20, "・" + c, 12, False, INK, "start", maxw=176)
        s.label(418, 46, 100, 142, ["人の", "レビュー"], "human", 13.5)
        s.arrow(534, 105, 586, 105, NAVY)
        s.label(590, 70, 120, 70, "main ブランチ", "white", 13.5)
        s.path("M78 144 V226 H650 V146", RED, 2, dash=True)
        s.add(f'<rect x="272" y="212" width="290" height="28" fill="#ffffff"/>')
        note(s, 284, 226, False, "直接のプッシュは禁止（ブランチ保護）", 13)
        s.text(360, 264, "自動チェックの合格とレビューを経たときだけ、main ブランチを更新できる", 13, True, NAVY, maxw=700)
    else:
        s = new("pr-checks", n, None, (400, 432))
        s.label(80, 10, 240, 44, "AI コーディングエージェント", "ai", 13.5)
        s.arrow(200, 58, 200, 90, TEAL)
        s.text(214, 74, "変更", 12, True, TEAL_TX, "start")
        s.box(10, 94, 380, 186, "gray")
        s.text(200, 112, "プルリクエスト", 13.5, True, NAVY)
        s.box(22, 128, 230, 140, "plain")
        s.text(137, 146, "自動チェック（CI）", 12.5, True, INK)
        for i, c in enumerate(CHECKS):
            s.text(34, 170 + i * 20, "・" + c, 12, False, INK, "start", maxw=210)
        s.label(262, 128, 116, 140, ["人の", "レビュー"], "human", 13.5)
        s.arrow(200, 284, 200, 316, NAVY)
        s.label(110, 320, 180, 44, "main ブランチ", "white", 13.5)
        s.text(200, 388, ["自動チェックの合格とレビューを経たときだけ、", "main ブランチを更新できる"], 12.5, True, NAVY, lh=18, maxw=384)
        s.h = 446
        note(s, 62, 428, False, "直接のプッシュは禁止（ブランチ保護）", 12.5)
    done(s)


HSCOPE = [
    (["確認の方法", "（対象に応じて選ぶ）"], ["個々の内容を直接確認する", "生成する方法の妥当性を確認する", "検証する仕組みの妥当性を確認する"]),
    (["人が判断する事項"], ["重要な設計判断", "未解決のリスクの受容", "成果物の受入れ判断"]),
    (["担当者が説明できることを", "条件にする事項"], ["依存関係の変更", "設定の変更", "セキュリティ", "差分に現れない作業"]),
]


def human_scope(n):
    # 人の確認の方法、人が判断する事項、担当者の説明を条件にする事項
    if not n:
        s = new("human-scope", n, (720, 230), None)
        for i, (head, items) in enumerate(HSCOPE):
            x = 10 + i * 237
            s.label(x, 10, 226, 50, head, "human", 13.5)
            for j, it in enumerate(items):
                s.label(x, 68 + j * 40, 226, 34, it, "plain", 12.5, False)
    else:
        s = new("human-scope", n, None, (400, 500))
        y = 10
        for head, items in HSCOPE:
            s.label(10, y, 380, 34, "".join(head), "human", 13)
            y += 40
            for it in items:
                s.label(10, y, 380, 30, it, "plain", 12.5, False)
                y += 35
            y += 8
        s.h = y
    done(s)


# ================================================================ 6章 ユーザビリティ
USE = [("利用者", "機器を操作する人"), ("利用状況", "ほかの作業をしながら画面を見る"),
       ("制約", "画面から離れた位置で見ることがある"), ("利用目的", "対応を急ぐ警告に気づいて対処する")]


def use_context(n):
    # 利用像と利用時品質の目標は、実装の前に人が決め、利用像を AI に前提として渡す
    if not n:
        s = new("use-context", n, (720, 254), None)
        s.box(10, 10, 380, 234, "gray")
        s.text(26, 30, "実装の前", 13, True, MUTED, "start")
        s.text(96, 30, "人が決める", 14, True, NAVY, "start")
        s.box(22, 46, 356, 136, "white")
        s.text(36, 64, "利用像", 13.5, True, NAVY, "start")
        for i, (k, v) in enumerate(USE):
            s.text(36, 90 + i * 24, k, 12, True, MUTED, "start")
            s.text(110, 90 + i * 24, v, 12.5, False, INK, "start", maxw=262)
        s.label(22, 190, 356, 42, "利用時品質の目標", "white", 13.5, color=NAVY)
        s.arrow(382, 114, 496, 114, NAVY)
        s.text(439, 100, "前提として渡す", 12, True, NAVY)
        s.text(605, 54, "実装", 13, True, MUTED)
        s.label(500, 70, 210, 88, "AI", "ai", 16, sub="利用像を前提に、実装する")
        s.arrow(605, 162, 605, 192, MUTED)
        s.box(500, 196, 210, 48, "plain")
        s.text(605, 220, ["リリースの後も、利用時品質を", "計測して改善に反映する"], 12, False, INK, lh=17, maxw=200)
    else:
        s = new("use-context", n, None, (400, 470))
        s.box(10, 10, 380, 234, "gray")
        s.text(26, 30, "実装の前", 13, True, MUTED, "start")
        s.text(96, 30, "人が決める", 14, True, NAVY, "start")
        s.box(22, 46, 356, 136, "white")
        s.text(36, 64, "利用像", 13.5, True, NAVY, "start")
        for i, (k, v) in enumerate(USE):
            s.text(36, 90 + i * 24, k, 12, True, MUTED, "start")
            s.text(110, 90 + i * 24, v, 12.5, False, INK, "start", maxw=262)
        s.label(22, 190, 356, 42, "利用時品質の目標", "white", 13.5, color=NAVY)
        s.arrow(200, 248, 200, 284, NAVY)
        s.text(214, 266, "前提として渡す", 12, True, NAVY, "start")
        s.text(26, 306, "実装", 13, True, MUTED, "start")
        s.label(70, 288, 320, 60, "AI", "ai", 16, sub="利用像を前提に、実装する")
        s.arrow(200, 352, 200, 384, MUTED)
        s.box(10, 388, 380, 52, "plain")
        s.text(200, 414, ["リリースの後も、利用時品質を", "計測して改善に反映する"], 12.5, False, INK, lh=18, maxw=364)
        s.h = 450
    done(s)


def user_eval(n):
    # 第三者が、説明なしで主要な操作を最後まで行い、完了できるかどうかでリリースを決める
    if not n:
        s = new("user-eval", n, (720, 180), None)
        s.label(10, 45, 170, 90, "第三者", "human", 15, sub=["開発担当者以外で、", "想定利用者に近い人"], subsize=12)
        s.arrow(184, 90, 296, 90, NAVY)
        s.text(240, 76, "説明なしで操作する", 11.5, True, NAVY)
        s.label(300, 45, 200, 90, "主要な操作を最後まで行う", "white", 13.5, sub=["例：警告の内容を確認し、", "対処の手順を表示する"], subsize=11.5)
        s.arrow(504, 80, 556, 44, TEAL, 2)
        s.arrow(504, 100, 556, 136, RED, 2)
        s.label(560, 10, 150, 66, "完了できる", "ai", 13.5, sub="リリースする", subsize=12)
        s.label(560, 104, 150, 66, "完了できない", "red", 13.5, sub=["リリースを差し止めて", "対処する"], subsize=11.5)
    else:
        s = new("user-eval", n, None, (400, 350))
        s.label(40, 10, 320, 66, "第三者", "human", 15, sub="開発担当者以外で、想定利用者に近い人", subsize=12)
        s.arrow(200, 80, 200, 116, NAVY)
        s.text(214, 98, "説明なしで操作する", 12, True, NAVY, "start")
        s.label(40, 120, 320, 78, "主要な操作を最後まで行う", "white", 14, sub=["例：警告の内容を確認し、", "対処の手順を表示する"], subsize=12)
        s.arrow(170, 202, 104, 244, TEAL, 2)
        s.arrow(230, 202, 296, 244, RED, 2)
        s.label(10, 248, 185, 76, "完了できる", "ai", 13.5, sub="リリースする", subsize=12)
        s.label(205, 248, 185, 76, "完了できない", "red", 13.5, sub=["リリースを差し止めて", "対処する"], subsize=12)
        s.h = 334
    done(s)


# ================================================================ 7章 AI エージェント設定ファイル
def config_load(n):
    # AI コーディングエージェントは、作業の開始時に AGENTS.md を読み込む
    if not n:
        s = new("config-load", n, (720, 170), None)
        s.box(10, 10, 340, 150, "gray")
        s.text(180, 30, "リポジトリ", 14, True, NAVY)
        s.file(24, 50, 96, 60, "ソースコード", 12.5)
        s.file(128, 50, 96, 60, "ドキュメント", 12.5)
        s.file(232, 50, 104, 60, "AGENTS.md", 13, "ai")
        s.text(338, 132, "プロジェクト固有のルール", 11.5, True, TEAL_TX, "end")
        s.arrow(354, 85, 486, 85, TEAL)
        s.text(420, 62, ["作業の開始時に", "読み込む"], 12, True, TEAL_TX, lh=16)
        s.label(490, 40, 220, 90, "AI コーディングエージェント", "ai", 14, sub=["プロジェクト固有のルールを", "踏まえて作業する"], subsize=12)
    else:
        s = new("config-load", n, None, (400, 300))
        s.box(10, 10, 380, 140, "gray")
        s.text(200, 30, "リポジトリ", 14, True, NAVY)
        s.file(22, 48, 112, 56, "ソースコード", 12.5)
        s.file(144, 48, 112, 56, "ドキュメント", 12.5)
        s.file(266, 48, 112, 56, "AGENTS.md", 13, "ai")
        s.text(378, 126, "プロジェクト固有のルール", 11.5, True, TEAL_TX, "end")
        s.arrow(322, 154, 322, 196, TEAL)
        s.text(310, 175, "作業の開始時に読み込む", 12, True, TEAL_TX, "end")
        s.label(10, 200, 380, 80, "AI コーディングエージェント", "ai", 14.5, sub="プロジェクト固有のルールを踏まえて作業する", subsize=12)
        s.h = 290
    done(s)


AGENTS = [
    ("h", "## 概要", None),
    ("i", "リポジトリの目的、関連文書の場所", None),
    ("h", "## 構成・コマンド", None),
    ("i", "テストと静的解析のコマンド", None),
    ("h", "## テスト・品質", "5.2"),
    ("i", "先にテストを書き、失敗を確かめてから実装する", "5.2"),
    ("h", "## セキュリティ", None),
    ("i", "認証情報を、コード、ログ、出力に含めない", None),
    ("h", "## してはならないこと", None),
    ("i", "人が期待結果を確定したテストを変更する", "5.2"),
    ("i", "承認なく依存関係を追加する", None),
    ("h", "## 作業を止める条件", "2.3"),
    ("i", "同じ失敗を繰り返した場合、仕様が曖昧な場合", "2.3"),
    ("h", "## プルリクエスト", None),
    ("i", "変更の目的、AI を利用した範囲、実施したテスト", None),
]
REFS = {"5.2": "5.2 検証基準", "2.3": "2.3 作業の進め方"}


def agents_md(n):
    # AGENTS.md に書く内容と、この資料の節との対応
    rh = 21
    if not n:
        s = new("agents-md", n, (720, 366), None)
        x, w, c = 10, 450, 14
        s.add(f'<path d="M{x} 10 H{x + w - c} L{x + w} {10 + c} V356 H{x} Z" fill="#ffffff" stroke="{LIGHT}" stroke-width="1.5" stroke-linejoin="round"/>')
        s.add(f'<path d="M{x + w - c} 10 V{10 + c} H{x + w}" fill="none" stroke="{LIGHT}" stroke-width="1.5"/>')
        s.text(28, 30, "# AGENTS.md", 13.5, True, NAVY, "start")
        ys = {}
        for i, (kind, t, ref) in enumerate(AGENTS):
            y = 30 + (i + 1) * rh
            if ref:
                s.add(f'<rect x="20" y="{y - rh / 2}" width="{w - 20}" height="{rh}" fill="{TEAL_BG}"/>')
                ys.setdefault(ref, []).append(y)
            if kind == "h":
                s.text(28, y, t, 13, True, NAVY, "start")
            else:
                s.text(44, y, "- " + t, 12.5, False, INK, "start", maxw=400)
        s.text(615, 140, "この資料の節", 12, True, MUTED)
        s.label(520, 172, 190, 44, REFS["5.2"], "ai", 14)
        s.label(520, 271, 190, 44, REFS["2.3"], "ai", 14)
        s.line(452, 146, 520, 186, TEAL, 1.8)
        s.line(452, 240, 520, 204, TEAL, 1.8)
        s.line(452, 293, 520, 293, TEAL, 1.8)
    else:
        s = new("agents-md", n, None, (400, 366))
        x, w, c = 10, 380, 14
        s.add(f'<path d="M{x} 10 H{x + w - c} L{x + w} {10 + c} V356 H{x} Z" fill="#ffffff" stroke="{LIGHT}" stroke-width="1.5" stroke-linejoin="round"/>')
        s.add(f'<path d="M{x + w - c} 10 V{10 + c} H{x + w}" fill="none" stroke="{LIGHT}" stroke-width="1.5"/>')
        s.text(22, 30, "# AGENTS.md", 13, True, NAVY, "start")
        for i, (kind, t, ref) in enumerate(AGENTS):
            y = 30 + (i + 1) * rh
            if ref:
                s.add(f'<rect x="16" y="{y - rh / 2}" width="{w - 12}" height="{rh}" fill="{TEAL_BG}"/>')
            if kind == "h":
                s.text(22, y, t, 12.5, True, NAVY, "start")
                if ref:
                    s.text(380, y, "→ " + REFS[ref], 11.5, True, TEAL_TX, "end")
            else:
                s.text(30, y, "- " + t, 11.5, False, INK, "start", maxw=300 if ref == "5.2" else 354)
                if ref == "5.2" and "確定" in t:
                    s.text(380, y, "→ 5.2", 11.5, True, TEAL_TX, "end")
    done(s)


def single_source(n):
    # AGENTS.md を正本とし、ツール固有のファイルからは読み込みの機能で参照する
    if not n:
        s = new("single-source", n, (720, 200), None)
        s.file(40, 34, 210, 96, "AGENTS.md", 15, "ai", sub="指示の正本")
        s.box(450, 10, 260, 144, "gray")
        s.text(580, 30, "ツール固有のファイル", 13.5, True, NAVY)
        s.file(466, 46, 228, 44, "CLAUDE.md", 13.5)
        s.file(466, 98, 228, 44, "GEMINI.md", 13.5)
        s.arrow(446, 82, 256, 82, TEAL)
        s.text(351, 60, ["読み込みの機能で", "参照する"], 12, True, TEAL_TX, lh=16)
        note(s, 216, 182, False, "同じ内容を、複数のファイルに書き写さない", 13.5)
    else:
        s = new("single-source", n, None, (400, 340))
        s.file(90, 10, 220, 76, "AGENTS.md", 15, "ai", sub="指示の正本")
        s.arrow(200, 132, 200, 92, TEAL)
        s.text(214, 112, "読み込みの機能で参照する", 12, True, TEAL_TX, "start")
        s.box(10, 136, 380, 144, "gray")
        s.text(200, 156, "ツール固有のファイル", 13.5, True, NAVY)
        s.file(26, 172, 348, 44, "CLAUDE.md", 13.5)
        s.file(26, 224, 348, 44, "GEMINI.md", 13.5)
        note(s, 46, 306, False, "同じ内容を、複数のファイルに書き写さない", 13)
        s.h = 326
    done(s)


ENFORCE = [
    ("権限ルール", ["ファイルの読み書きやコマンドの実行などの、", "ツールの呼び出しごとに、拒否、確認、許可を定める"]),
    ("サンドボックス", ["AI が実行するコマンドのファイルアクセスと通信を、", "限られた範囲に閉じ込める"]),
    ("フック", ["ツールの実行の前後に確認の処理を実行し、", "条件に合わない操作を止める"]),
]


def instruct_enforce(n):
    # 設定ファイルは指示。権限ルール、サンドボックス、フックは、ツールが強制する
    if not n:
        s = new("instruct-enforce", n, (720, 276), None)
        s.box(10, 10, 230, 256, "gray")
        s.text(125, 32, "指示", 15, True, NAVY)
        s.text(125, 54, "AI が読んで従う", 12.5, False, MUTED)
        s.file(45, 80, 160, 70, "設定ファイル", 14, "plain", sub="AGENTS.md など")
        s.label(26, 180, 198, 56, "必ず従う保証はない", "amber", 13.5)
        s.box(256, 10, 454, 256, "gray")
        s.text(483, 32, "強制", 15, True, NAVY)
        s.text(483, 54, "ツールが強制する", 12.5, False, MUTED)
        for i, (name, desc) in enumerate(ENFORCE):
            y = 72 + i * 64
            s.box(270, y, 426, 58, "white")
            s.text(284, y + 29, name, 13, True, NAVY, "start")
            s.left(398, y + 20.5, desc, 11.5, False, INK, 17, maxw=292)
    else:
        s = new("instruct-enforce", n, None, (400, 490))
        s.box(10, 10, 380, 150, "gray")
        s.text(200, 30, "指示", 14.5, True, NAVY)
        s.text(200, 50, "AI が読んで従う", 12.5, False, MUTED)
        s.file(26, 68, 160, 70, "設定ファイル", 13.5, "plain", sub="AGENTS.md など")
        s.label(200, 76, 174, 54, "必ず従う保証はない", "amber", 13)
        s.box(10, 172, 380, 308, "gray")
        s.text(200, 192, "強制", 14.5, True, NAVY)
        s.text(200, 212, "ツールが強制する", 12.5, False, MUTED)
        for i, (name, desc) in enumerate(ENFORCE):
            y = 228 + i * 82
            s.box(22, y, 356, 76, "white")
            s.text(34, y + 18, name, 13, True, NAVY, "start")
            s.left(34, y + 40, desc, 11.5, False, INK, 17, maxw=336)
    done(s)


DAA = [
    ("拒否", "red", ["取り消せない操作、", "外部に情報が出る操作"], ["強制的な push", "変更履歴の破棄", "認証情報の読み取り"]),
    ("確認", "amber", ["影響は大きいが、", "元に戻せる操作"], ["ライブラリの追加"]),
    ("許可", "ai", ["読み取るだけの操作、", "手元で完結する操作"], ["差分の表示", "テスト", "静的解析"]),
]


def deny_ask_allow(n):
    # 拒否、確認、許可は、操作を取り消せるかどうかで分ける
    if not n:
        s = new("deny-ask-allow", n, (720, 236), None)
        for i, (name, style, desc, ex) in enumerate(DAA):
            x = 10 + i * 237
            s.label(x, 10, 226, 38, name, style, 15)
            s.box(x, 54, 226, 172, "plain")
            s.text(x + 113, 82, desc, 12.5, True, INK, lh=18, maxw=214)
            s.text(x + 113, 114, "例", 11.5, True, MUTED)
            for j, e in enumerate(ex):
                s.label(x + 28, 126 + j * 32, 170, 26, e, "gray", 12, False, rx=5)
    else:
        s = new("deny-ask-allow", n, None, (400, 400))
        y = 10
        for name, style, desc, ex in DAA:
            h = 62 + ((len(ex) + 1) // 2) * 32
            s.label(10, y, 70, h, name, style, 14.5)
            s.box(86, y, 304, h, "plain")
            s.text(98, y + 18, "".join(desc), 12, True, INK, "start", maxw=284)
            s.text(98, y + 42, "例", 11.5, True, MUTED, "start")
            for j, e in enumerate(ex):
                s.label(98 + (j % 2) * 142, y + 54 + (j // 2) * 32, 136, 26, e, "gray", 11.5, False, rx=5)
            y += h + 8
        s.h = y + 2
    done(s)


FIGS = [guidebook_map, definition, scope, steps, accountability,
        ai_ready, principles_example, formats, ssot, office_example,
        two_risks, approach,
        gate, criteria, separate, pr_checks, human_scope,
        use_context, user_eval,
        config_load, agents_md, single_source, instruct_enforce, deny_ask_allow]

if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    k = 0
    for f in FIGS:
        if only and f.__name__ not in only:
            continue
        f(False)
        f(True)
        k += 1
    print(k, "figures")
    for w in WARN:
        print("幅の警告", w)
