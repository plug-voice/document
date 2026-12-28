# 使い方: python scripts/check_structure.py <フォルダ名> [--summary]
# 章ごとに骨組み（冒頭の文、節ごとの1文目と図・表・文の数、章末の結論）を出力し、
# 構成（S）、図（Z）、正確さ（T）の候補を抜き出す。骨組みは、続けて読んで筋が通るかを確かめるために使う。
#   「直す」の候補    すべて直す
#   「確かめる」の候補  1件ずつ読み、直すか、直さない理由を言えるかを判断する
# 型の記号は references/structure-patterns.md の表に対応する。
#   --summary  骨組みを出力せず、型ごとの件数だけを出力する
import re
import sys
from collections import Counter
from pathlib import Path

WORD = r"[一-龠々]{2,}|[ァ-ヶー]{3,}"
DEFINE = [
    r"「([^「」]{2,24})」(?:と呼ぶ|と呼ばれる|という[。、])",
    r"を\s?`?([A-Za-z一-龠々ァ-ヶー・ ]{2,24}?)`?\s?と呼ぶ",
    r"^`?([A-Za-z一-龠々ァ-ヶー・ ]{2,24}?)`?\s?とは、",
]
STRONG = r"できない|不可能|必ず|絶対|常に|すべての|あらゆる|だけである|(?<!に)しかない|決まる。|破綻|成り立たない|不要である"
NUMBER = r"\d+(?:\.\d+)?\s?(?:%|％|倍|割)"


def clean(s):
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", "", s)
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\*\*|__|`", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    return s.strip()


def sentences(text):
    return [p.strip() for p in re.split(r"(?<=。)", text) if p.strip()]


def read_chapter(path):
    """章を、冒頭、節、結論に分ける。節は [見出し, 見出しの行, 文の一覧, 図の数, 表の数, 箇条書きやコードの数, 見出しの階層]"""
    lines = path.read_text(encoding="utf-8").split("\n")
    title, lead, key, uses = "", [], [], []
    sections = []
    cur = None
    in_code = in_key = in_sup = in_table = False
    for i, raw in enumerate(lines, 1):
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            in_code = not in_code
            if in_code and cur:
                cur[3 if "mermaid" in line else 5] += 1
            continue
        if in_code:
            continue
        if 'class="key-message"' in line:
            in_key = True
            continue
        if 'class="supplement"' in line:
            in_sup = True
            continue
        if line.startswith("</div>"):
            in_key = in_sup = False
            continue
        if line.startswith("# "):
            title = line[2:]
            continue
        if line.startswith("##"):
            cur = [line.lstrip("# "), i, [], 0, 0, 0, len(line) - len(line.lstrip("#"))]
            sections.append(cur)
            in_table = False
            continue
        figures = len(re.findall(r"<img |!\[", line))
        for alt in re.findall(r'alt="([^"]*)"', line) + re.findall(r"!\[([^\]]*)\]", line):
            uses.append((i, "図の alt", alt))
        if figures:
            if cur:
                cur[3] += figures
            continue
        if line.startswith("|"):
            if not in_table and cur:
                cur[4] += 1
            in_table = True
            uses.append((i, "表", clean(line)))
            continue
        in_table = False
        if not line.strip() or line.startswith(("<", "  <", "---", "[^", "!!!", "???", "===")):
            continue
        is_list = re.match(r"^\s*(?:[-*]|\d+\.)\s+", line)
        text = clean(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line))
        if not text:
            continue
        if in_key:
            key += sentences(text)
            continue
        uses.append((i, "補足" if in_sup else "本文", text))
        if is_list or raw.startswith("    "):
            if cur:
                cur[5] += 1
            elif not in_sup:
                lead += sentences(text)
            continue
        if in_sup:
            continue
        if cur is None:
            lead += sentences(text)
        else:
            cur[2] += sentences(text)
    return title, lead, sections, key, uses, lines


def svg_words(root, name):
    for folder in (root / "img-src", root / "docs" / "img"):
        path = folder / f"{name}.svg"
        if path.exists():
            text = path.read_text(encoding="utf-8")
            return [re.sub(r"<[^>]+>", "", m).strip() for m in re.findall(r"<text[^>]*>(.*?)</text>", text, flags=re.S)]
    return []


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit("使い方: python scripts/check_structure.py <フォルダ名> [--summary]")
    root = Path(args[0])
    summary = "--summary" in sys.argv
    paths = [p for p in sorted((root / "docs").glob("*.md")) if p.name != "index.md"]
    chapters = [(p, read_chapter(p)) for p in paths]
    found = []  # (ファイル, 行, 水準, 型, 見つかった箇所, 直し方)

    def add(path, lineno, level, name, hit, fix):
        found.append((path.name, lineno, level, name, hit, fix))

    has_key = sum(1 for _, c in chapters if c[3])
    everything = "".join(re.sub(r"\s", "", t) for _, c in chapters for _, _, t in c[4])
    everything += "".join(re.sub(r"\s", "", s) for _, c in chapters for s in c[3])

    # 語の定義（資料の中で最初に定義した箇所）
    defined = {}
    for order, (path, c) in enumerate(chapters):
        for lineno, kind, text in c[4]:
            if kind != "本文":
                continue
            for rx in DEFINE:
                for m in re.finditer(rx, text):
                    term = m.group(1).strip()
                    if len(term) >= 3 and term not in defined:
                        defined[term] = (order, lineno, path.name)

    for order, (path, (title, lead, sections, key, uses, lines)) in enumerate(chapters):
        chars = len(re.sub(r"\s", "", "".join(lead) + "".join("".join(s[2]) for s in sections)))
        figs = sum(s[3] for s in sections)
        ratio = f"{chars / figs:.0f}" if figs else "-"
        if not summary:
            print(f"\n#### {path.name}  {title}  （本文 {chars} 字、図 {figs} 枚、図1枚あたり {ratio} 字）")
            print(f"  冒頭  {lead[0] if lead else '（文がない）'}")
            for head, _, sents, f, t, o, _ in sections:
                print(f"  {head}  ［図{f} 表{t} 文{len(sents)}］")
                print(f"        {sents[0] if sents else '（文がない）'}")
            print(f"  結論  {''.join(key) if key else '（結論がない）'}")

        # S 構成
        if not lead:
            add(path, 1, "確かめる", "S5 章の冒頭に文がない", title, "章は、伝えたいことの1文で始める")
        elif re.search(r"(?:か。|？|\?)$", lead[0]):
            add(path, 1, "直す", "S5 冒頭が問いかけ", lead[0], "問いかけと答えの2文にせず、伝えたいことを1文で言い切る")
        elif re.search(r"(?:説明する|紹介する|述べる|見ていく|解説する|扱う)。$", lead[0]):
            add(path, 1, "直す", "S5 冒頭が章の案内", lead[0], "何を説明するかではなく、伝えたいことを書く")
        if has_key * 2 >= len(chapters) and not key and sections:
            add(path, len(lines), "確かめる", "S7 章末の結論がない", title, "章は、章全体を総括した結論で終える")
        if key and lead:
            shared = set(re.findall(WORD, "".join(lead))) & set(re.findall(WORD, "".join(key)))
            if not shared:
                add(path, len(lines), "確かめる", "S7 冒頭と結論に同じ語がない", "".join(key)[:60], "章の冒頭と章末の結論を対応させる")
        # S13 章と節の1文目は、そこで一番伝えたいことを書く。打ち消しや補足から始めない
        firsts = ([(1, "章の冒頭", lead[0])] if lead else []) + [(ln, h, ss[0]) for h, ln, ss, *_ in sections if ss]
        for ln, where, first in firsts:
            if re.search(r"(?:ではない|ていない|[しせ]ない|限らない|ならない|せず)。?$|のではなく|ではなく、|だけではない", first):
                add(path, ln, "直す", "S13 1文目が打ち消し", f"{where}：{first[:70]}", "1文目には、見出しを受けて、その節で一番伝えたいことを肯定の文で書く。打ち消しは補足なので、後に回すか消す")
            elif re.search(r"^[^、。]{2,30}(?:ても|でも)、|でもよ[いく]|^[^、。]{2,20}も、", first):
                add(path, ln, "確かめる", "S13 1文目が補足", f"{where}：{first[:70]}", "「〜ても」「〜でもよい」「〜も」は補足の形である。1文目は、何の話か、何を一番伝えたいかから書く")
        for n, (head, lineno, sents, f, t, o, depth) in enumerate(sections):
            parent = n + 1 < len(sections) and sections[n + 1][6] > depth
            if not sents and not (f or t or o) and not parent:
                add(path, lineno, "直す", "S5 節に中身がない", head, "節で伝えたいことを1文で書く。書けない節は作らない")
        if lead:
            earlier = "".join(t for _, c in chapters[:order] for _, _, t in c[4])
            for head, lineno, *_ in sections:
                term = re.sub(r"^[\d.]+\s*", "", head).strip()
                if not re.fullmatch(r"[A-Za-z一-龠々ァ-ヶー・.\- ]{3,20}", term) or term in title:
                    continue
                if term in "".join(lead) and term not in earlier:
                    add(path, 1, "確かめる", "S10 説明より前に使っている語", f"{term}（章の冒頭。説明は {lineno} 行の節）", "章の冒頭の文は、その時点で読む人が知っている語だけで書く")
        for term, (d_order, d_line, d_file) in defined.items():
            for lineno, kind, text in uses:
                if (order, lineno) >= (d_order, d_line):
                    break
                if term in text:
                    add(path, lineno, "確かめる", "S10 説明より前に使っている語", f"{term}（{kind}。説明は {d_file}:{d_line}）", "語が何であるかを説明してから使う。章の冒頭、図、表でも同じ")
                    break

        # Z 図・表・画面
        if figs and chars / figs > 300 or (not figs and chars > 300):
            add(path, 1, "確かめる", "Z1 図が少ない章", f"図1枚あたり {ratio} 字", "節は、伝えたいことの1文と図で書く。目安は図1枚あたり約200字")
        for head, lineno, sents, f, t, o, _ in sections:
            if len(sents) >= 3 and not (f or t or o):
                add(path, lineno, "確かめる", "Z1 文だけの節", f"{head}（{len(sents)} 文）", "図か表で示せないかを確かめる。示せる内容は、1文と図にする")
        for lineno, raw in enumerate(lines, 1):
            for name in re.findall(r'<img [^>]*src="img/([^"./]+)\.(?:png|svg)"', raw) + re.findall(r"!\[[^\]]*\]\(img/([^)./]+)\.(?:png|svg)\)", raw):
                missing = []
                for label in svg_words(root, name):
                    if re.sub(r"\s", "", label) in everything:
                        continue
                    missing += [w for w in re.findall(WORD, label) if w not in everything and w not in missing]
                if missing:
                    add(path, lineno, "確かめる", "Z6 図にあって本文にない語", f"{name}：{'、'.join(missing[:8])}", "図の語を本文の語と一致させる。本文で説明していない語を図で使わない")

        # T 正確さ
        for lineno, kind, text in uses:
            if kind not in ("本文", "補足"):
                continue
            raw = lines[lineno - 1]
            for s in sentences(text):
                m = re.search(STRONG, s)
                if m:
                    add(path, lineno, "確かめる", "T3 言い切りの強い語", f"{m.group(0)}：{s[:70]}", "出典にその強さで書かれているか、ほかの手段や環境でも成り立つかを確かめる")
            m = re.search(NUMBER, text)
            if m and "[^" not in raw:
                add(path, lineno, "確かめる", "T2 出典のない数値", f"{m.group(0)}：{text[:70]}", "数値には出典を脚注で付け、何のうちの割合かと公表の時期を書く")

    for level in ("直す", "確かめる"):
        rows = [r for r in found if r[2] == level]
        if not summary and rows:
            print(f"\n== {level}（{len(rows)} 件）==")
            for name, lineno, _, pattern, hit, fix in rows:
                print(f"{name}:{lineno} [{pattern}] {hit}\n    直し方: {fix}")
    print()
    count = Counter((r[2], r[3]) for r in found)
    for level in ("直す", "確かめる"):
        print(f"{level}: {sum(c for (l, _), c in count.items() if l == level)} 件")
        for (l, pattern), c in sorted(count.items()):
            if l == level:
                print(f"{c:>5}  {pattern}")


if __name__ == "__main__":
    main()
