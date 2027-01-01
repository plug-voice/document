#!/usr/bin/env python3
"""資料の中にある、日本語の説明が付いていない可能性のある英語を一覧で表示する。

使い方:
    python find_english.py <資料のフォルダ> [章のファイル名 ...]

合否は判定しない。1件ずつ確認し、日本語の説明を追加するか、意図して英語のままにするかを決める。
表示する項目：
- 日本語が1字もないコードブロック（英単語が15語以上。コマンドの例は除く）と、直後に説明があるか
- 英単語だけの表のセルが並ぶ行、英単語が続く見出しと本文
- 図の部品（class="fig"）、Mermaid、SVG の中の、英語だけの語句
"""
import re
import sys
from pathlib import Path

JA = re.compile(r"[ぁ-んァ-ヶ一-龠々]")
WORD = re.compile(r"[A-Za-z][A-Za-z'\-]*")
FILE = re.compile(r"[\w./\-]+\.(?:md|py|js|ts|c|h|yml|yaml|json|toml|txt|sh|png|svg|html|css)\b|[\w\-]+/[\w./\-]*")
RUN = re.compile(r"(?:[A-Za-z][A-Za-z'\-]*[,:]? +){2,}[A-Za-z][A-Za-z'\-]*")
FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
COMMAND_LANG = {"bash", "sh", "shell", "console", "powershell", "text"}


def strip_inline(s):
    s = re.sub(r"`[^`]*`", "", s)
    s = re.sub(r"\[[^\]]*\]\(https?://[^)]*\)", "", s)
    s = re.sub(r"\]\([^)]*\)", "]", s)
    s = re.sub(r"https?://\S+", "", s)
    return re.sub(r"<[^>]+>", " ", s)


def scan_md(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    out, i, in_fig = [], 0, False
    while i < len(lines):
        line = lines[i]
        if re.search(r'<div[^>]*class="[^"]*\bfig\b', line):
            in_fig = True
        elif line.strip() == "</div>":
            in_fig = False
        m = FENCE.match(line)
        if m:
            mark, info = m.group(2), m.group(3).strip()
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith(mark):
                j += 1
            body = lines[i + 1:j]
            lang = info.split()[0].strip("{}.") if info else ""
            text = "\n".join(body)
            words = [w for w in WORD.findall(text) if len(w) > 1]
            if lang == "mermaid":
                for k, b in enumerate(body, i + 2):
                    for label in re.findall(r'[\[\(\{|":]\s*([^\[\]\(\)\{\}|"]+?)\s*(?:[\]\)\}|"]|$)', b):
                        if not JA.search(label) and len(WORD.findall(label)) >= 2:
                            out.append((k, "図の中の英語", label.strip()))
            elif lang not in COMMAND_LANG and len(words) >= 15 and not JA.search(text):
                after = "\n".join(lines[j + 1:j + 8])
                explained = bool(re.search(r"^\s*(\d+\.|\||:\s|`[^`]+`\s*$)", after, re.M))
                out.append((i + 1, "英語だけのコード" + ("（直後に説明らしいものあり）" if explained else "（直後に説明なし）"), f"{len(body)}行、英単語{len(words)}語"))
            i = j + 1
            continue
        s = strip_inline(line)
        if line.lstrip().startswith("|"):
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            if cells and not re.match(r"^[\s:\-|]+$", line) and not any(JA.search(c) for c in cells) and sum(len(WORD.findall(c)) for c in cells) >= 3:
                out.append((i + 1, "日本語のない表の行", " | ".join(cells)))
        else:
            for r in RUN.findall(s):
                kind = "図の中の英語" if in_fig else "見出しの英語" if line.startswith("#") else "地の文の英語"
                if kind == "地の文の英語" and len(WORD.findall(r)) < 4:
                    continue
                out.append((i + 1, kind, r.strip()))
        i += 1
    return out


def scan_svg(path):
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?s)<(style|script)[^>]*>.*?</\1>|<!--.*?-->", lambda m: "\n" * m[0].count("\n"), text)
    out = []
    for n, line in enumerate(text.split("\n"), 1):
        for seg in re.split(r"<[^>]*>", line):
            seg = seg.strip()
            if len(WORD.findall(FILE.sub("", seg))) >= 2 and not JA.search(seg):
                out.append((n, "図の中の英語", seg))
    return out


def scan(folder, only=None):
    """only に章のファイル名を渡した場合は、その章だけを調べる（画像の元の SVG は調べない）。"""
    folder = Path(folder)
    rows = []
    for f in sorted((folder / "docs").rglob("*.md")):
        if only and f.name not in only:
            continue
        rows += [(f.relative_to(folder), n, k, t) for n, k, t in scan_md(f)]
    if only:
        return rows
    for f in sorted(folder.rglob("*.svg")):
        if {"site", ".draft", ".preview"} & set(f.parts) or f.name.endswith("-narrow.svg"):
            continue
        rows += [(f.relative_to(folder), n, k, t) for n, k, t in scan_svg(f)]
    return rows


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    found = scan(sys.argv[1], [Path(a).name for a in sys.argv[2:]] or None)
    for f, n, kind, text in found:
        print(f"{f}:{n}\t{kind}\t{text}")
    print(f"\n{len(found)} 件。1件ずつ、日本語の説明を追加するか、英語のままでよい理由があるかを確認する。")
