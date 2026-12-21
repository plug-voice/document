# 使い方: python scripts/check_japanese.py <フォルダ名> [--summary | --sentences]
# 資料の本文、表のセル、章末の結論、画像の alt、SVG の図の語から、
# 不自然な日本語と無駄な文の候補を抜き出す。
#   「直す」の候補    すべて直す
#   「確かめる」の候補  1件ずつ読み、直すか、直さない理由を言えるかを判断する
# 型の記号は references/japanese-patterns.md の表に対応する。
#   --summary    型ごとの件数だけを出力する
#   --sentences  本文を節ごとに1文1行で、ファイルの行番号と字数を付けて出力する（1文ずつ確かめるときに使う）
import re
import sys
from collections import Counter
from pathlib import Path

NOUN = "一-龠々ァ-ヶーA-Za-z0-9"

# (水準, 型, 正規表現, 直し方)
PATTERNS = [
    # A 読点と語順
    ("直す", "A3 「の」が3つ続く", rf"(?:[{NOUN} ]{{1,12}}の){{3}}[{NOUN}]{{0,8}}", "動詞を使って言い換える（コマンドの実行の結果 → コマンドを実行した結果）"),
    # B 英語の形
    ("直す", "B1 同格の修飾", rf"である\s?[「『`{NOUN}]", "「X という Y」「Y を書いた X」と書くか、2文に分ける"),
    ("確かめる", "B2 名詞＋を行う", rf"[{NOUN}]を行[うっいわえ]", "「〜する」と動詞で書く。並べた名詞は、動詞ごとに分ける"),
    ("直す", "B3 とともに", r"とともに|と共に", "2つの動詞に分けて書く"),
    ("確かめる", "B4 分裂文", r"^(?![^。]*(?:だけ|のみ))[^。]*のは、[^。]*?(?:である|だ)$", "強調が要らないなら、主語と動詞の文にする（X は A を返す）"),
    ("確かめる", "B6 するもので", r"(?:する|した|れる)もの(?:で、|であり、)", "定義と説明を2文に分けるか、「〜には〜があり」と書く"),
    ("直す", "B7 のどれも", r"、[^、。（）]{1,10}の(?:どれも|どれか)", "「〜のもの、〜のもののいずれも」と、何を指すかを補う"),
    ("確かめる", "B8 翻訳の動詞", r"を提供(?:する|し)|を可能に(?:する|し)|を再利用|を促進|を強化(?:する|し)", "何をするのかを、具体的な動詞で書く（まとめている、使える、沿っている）"),
    ("直す", "B9 ことができる", r"ことができ|ことが可能|が可能(?:である|になる|となる|だ)", "「〜できる」と書く"),
    ("確かめる", "B10 することで", r"することで、|することにより|ことによって", "「〜すると、」「〜ので、」と書く"),
    # C 誤読される書き方
    ("直す", "C1 させられる", r"させられ", "「任せられる」「依頼できる」と書く"),
    ("直す", "C2 かは", r"^(?![^。]*(?:か、|どう|何|なに|どの|どこ|いつ|誰|どれ|どちら|なぜ|いくつ))[^。]*(?<!ほ)(?<!し)かは(?!ん)", "「〜かどうかは」と書く"),
    ("直す", "C3 自分で", r"自分で|自ら", "AI や道具には「自律的に」と書く"),
    ("直す", "C7 組み合わせない語", r"結果が足り|[上下]の段階のモデル|ウィンドウを空け|コンテキストを空け|と[^、。]{1,12}を照らして|を照らす", "普通に組み合わせる語で書く（期待した結果が得られない、上位のモデル、空きを作る、照らし合わせる）"),
    # D 硬い書き方（規格、官公庁の文書、論文の文をそのまま使った文）
    ("直す", "D1 硬い語", r"及び|並びに|又は|若しくは|および|ならびに|もしくは|当該|に係る|に資する|を踏まえ|を図る|を有する|に鑑み|に留意|を遵守|委ね|[^」同均対平何]等[のをがにはで、）]|ものとする|こととする", "普段の言葉で書く（と、または、その、〜をもとに、〜に役立つ、〜に注意して、任せる、など）"),
    ("確かめる", "D2 硬い言い回し", r"において|における|にあたって|に際して|に伴い|に関して、|に基づ[くきい]|ものではな|とする。|とせず|と位置付け|と位置づけ", "「〜で」「〜での」「〜のとき」「〜から」「〜ではない」「〜にする」と書く"),
    ("直す", "D3 となる", r"(?<!こ)となる$|となっている|となり、|となった", "「〜になる」「〜である」と書く"),
    ("確かめる", "D4 べき・必要", r"(?:こと|の)が(?:必要|重要|不可欠|大切|求められ)|する必要があ|べきである|すべき|なければならない|てはならない", "誰が何をするのかを、動詞で言い切る"),
    ("確かめる", "D5 名詞化", rf"[{NOUN}]の[一-龠]{{2,3}}化(?![一-龠すしさ])", "「〜を〜にする」と動詞で書く（検証基準の明確化 → 検証基準を決める）"),
    ("確かめる", "D6 和語にしすぎ", r"(?<!空きを)作[るっりら](?!方)|確かめ|(?<![ぁ-ん見])直[すしせ]|頼[むんま]", "技術文書で普通に使う語で書く（作成する、確認する、修正する、依頼する）。和語のほうが自然な箇所は残す"),
    # E 無駄な文
    ("確かめる", "E1 前置き", r"ここでは|本章では|この章では|本節では|この節では|本資料では|この資料では|以下に|以下の|下記|上記|前述|後述|次に示す|次のよう|次のとおりである|次の表は|上の図|下の図|について説明する|について述べる|を紹介する|を見ていく|を解説する|を整理する$|を示す$|を挙げる$", "前置きを消し、伝えたいことから書く。表や図の前には、そこから読み取ってほしい結論を書く"),
    ("確かめる", "E2 つなぎの語", r"^(?:また|なお|さらに|ちなみに|一方|そのため|このため|したがって|つまり|すなわち|このように|これにより|具体的には|加えて|ただし|そして|そこで|特に|例えば|たとえば|まず|次に|最後に)、", "つなぎの語を足さず、前の文の語を受けて書く。「なお」「ちなみに」「ただし」で始まる文は補足なので、消すか補足の枠に分ける"),
    ("確かめる", "E3 弱い文末", r"と言える|といえる|と考えられる|ことがわかる|と思われる|かもしれない|注意が必要|に注意する|ことに注意", "言い切る。言い切れない文は書かない"),
    # F 用語
    ("直す", "F1 訳しすぎた語", r"埋め込み|第二の意見|接続の方式|レビュー担当者|推奨の書き方|整形して表示|配置する|への配置", "日本の実務者が使う語で書く（ベクトル化、セカンドオピニオン、トランスポート、レビュアー、ベストプラクティス、レンダリング、デプロイ）"),
    # G 形式
    ("直す", "G1 です・ます", r"(?:です|ます|ました|でした|ません|でしょう)$", "常体（〜である、〜する）で書く"),
]

COMPARE = r"より(?:大き|小さ|高[いくけ度]|低[いく]|多[いく]|少な|速[いく]|遅[いく]|良[いく]|よ[いく]|強[いく力]|弱[いく]|新し|古[いく]|複雑|単純|詳し|正確|安全|適切|広[いく範]|狭[いく]|長[いく]|短[いく]|深[いく]|簡単|難し|重要|効率|柔軟|厳密|具体|明確|確実|上位|下位|優れ|小型|大型)"
# 短い語句（8字まで）＋「を」「に」「が」の後の読点。「〜するが、」の接続と、副詞は除く
SHORT_COMMA = re.compile(rf"(?:^|、)([^、。]{{1,7}}(?:[{NOUN}）」`X]|ごと)(?:を|に|が))、")
ADVERB = re.compile(r"(?:的|一般|ほか|同時|確実|実際|順|逆|次|最後|最初|特|さら|すで|とき|たび|場合|ため|よう|うち)に$")
REF_ONLY = re.compile(r"^(?:[\d.]+\s?(?:章|節)?|[\d.、 ]+|[A-Za-z0-9 ._/\-+*#`:=<>%、]+|[^、。]{1,6})$")


def clean(s):
    s = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\[\^[^\]]+\]", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"\*\*|__", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    return s.strip()


def sentences(text):
    return [p.strip().rstrip("。") for p in re.split(r"(?<=。)", text) if p.strip().rstrip("。")]


def clause_commas(s):
    # 並べた語句の間の読点（名詞、、〜も、）は数えない。助詞や活用語尾の後の読点だけを数える
    return len(re.findall(r"[ぁ-ん]、", s)) - len(re.findall(r"も、|など、", s))


def check_sentence(s, kind):
    hits = []
    body = re.sub(r"`[^`]*`", "X", s)
    plain = re.sub(r"「[^「」]*」", "「」", body) if kind != "fig" else body
    for level, name, rx, fix in PATTERNS:
        if kind in ("alt", "fig") and name[0] in "EG":
            continue
        if kind == "cell" and name[:2] in ("E1", "E2"):
            continue
        target = s if name[0] == "G" else plain
        m = re.search(rx, target)
        if m:
            hits.append((level, name, m.group(0)[-30:], fix))
    for m in re.finditer(COMPARE, plain):
        before = plain[: m.start()].rstrip()
        if not before or before[-1] in "、をがはにもで（「":
            hits.append(("直す", "B5 相手のない比較", m.group(0), "何と比べてかを書く（Haiku より大きな）。比べないなら「より」を取る"))
    if kind == "fig":
        return hits
    n = clause_commas(plain)
    if kind != "alt" and (n >= 4 or (n >= 3 and len(plain) / (n + 1) < 9.5)):
        hits.append(("確かめる", "A1 読点が多い", f"読点 {n} 個／{len(plain)} 字", "短い語句の後の読点を取る。語順を入れ替える。2文に分ける"))
    if kind != "alt":
        m = SHORT_COMMA.search(plain)
        if m and not ADVERB.search(m.group(1)):
            hits.append(("確かめる", "A1 短い語句の後の読点", m.group(1) + "、", "読点を取るか、語順を入れ替えて動詞に近づける（機能ごとに、〜を実行する → 機能ごとに〜を実行する）"))
    for m in re.finditer(rf"([^、。]*[{NOUN}）」`X])(?:や|と)、([^、。]*)", re.sub(r"（[^（）]*）", "", plain)):
        if len(m.group(2)) <= 12 or len(m.group(1)) <= 6:
            hits.append(("確かめる", "A2 並列の後の読点", m.group(0)[-26:], "短い語句を並べる「や」「と」の後の読点を取る"))
            break
    if kind in ("body", "key") and len(plain) > 90:
        hits.append(("確かめる", "A4 長い文", f"{len(plain)} 字", "2文に分けるか、並べたものを箇条書きにする"))
    if kind in ("body", "key", "cell"):
        for m in re.finditer(r"（([^（）]{1,60})）", s):
            if not REF_ONLY.match(m.group(1)):
                hits.append(("確かめる", "E4 文中の括弧書き", m.group(0), "括弧を取る。必要な説明は、別の文、表の列、脚注に分ける"))
                break
        words = re.findall(r"[一-龠々]{2,}|[ァ-ヶー]{3,}", plain)
        for w, c in Counter(words).items():
            if c >= 4 or re.search(rf"{re.escape(w)}[一-龠]{{0,3}}(?:で|を|に){re.escape(w)}(?:する|し)", plain):
                hits.append(("確かめる", "C4 同じ語の重複", f"{w} ×{c}", "同じ語を重ねない。主語を省くか、言い方を変える"))
                break
    return hits


def scan_markdown(path):
    results = []
    lines = path.read_text(encoding="utf-8").split("\n")
    in_code = in_key = in_sup = False
    para = []
    section = [0, 0, ""]  # 見出しの行、本文の文の数、見出し
    key = []

    def close_section():
        if section[1] >= 5:
            results.append((section[0], "確かめる", "E6 文が多い節", f"{section[1]} 文", "節は、伝えたいことの1文と図で書く。図や表と同じことを言う文、補足、注意書きを消す", section[2]))

    def flush(lineno):
        nonlocal para
        if len(para) >= 4:
            results.append((lineno - 1, "確かめる", "A5 段落が4文以上", f"{len(para)} 文", "1〜2文の段落に分ける。並べたものは箇条書きにする", "。".join(para)))
        if len(para) >= 2 and len(para[0]) <= 12:
            results.append((lineno - 1, "確かめる", "E5 短い結論の後に説明", para[0], "理由と結論を1文にまとめる（〜ので、〜する）", "。".join(para[:2])))
        para = []

    for i, raw in enumerate(lines, 1):
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            in_code = not in_code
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
            if in_key and len(key) > 2:
                results.append((i, "確かめる", "E7 長い結論", f"{len(key)} 文", "章末の結論は1〜2文にする。理由、前提、場合分けは本文に書く", "。".join(key)))
            in_key = in_sup = False
            key = []
            flush(i)
            continue
        items = []
        for alt in re.findall(r'alt="([^"]*)"', line):
            items += [("alt", s) for s in sentences(alt)]
        if "<img" in line or line.startswith(("<picture", "</picture", "<source", "  <source", "<div", "---", "[^")):
            pass
        elif line.startswith("#"):
            flush(i)
            close_section()
            section = [i, 0, line.lstrip("# ")]
        elif line.startswith("!["):
            m = re.match(r"!\[([^\]]*)\]", line)
            items += [("alt", s) for s in sentences(m.group(1))] if m else []
        elif line.startswith("|"):
            flush(i)
            if not re.match(r"^\|[\s:|-]+\|$", line):
                cells = [c.strip() for c in line.strip("|").split("|")]
                header = i < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i].rstrip())
                for c in cells:
                    if c in ("—", "-", "－", "") and len(cells) > 1 and not header:
                        results.append((i, "直す", "G2 空欄のセル", c or "（空欄）", "出典で確かめて書く。該当しないなら「なし」と書く", line))
                    for part in re.split(r"<br\s*/?>", c):
                        items += [("cell", s) for s in sentences(clean(part))]
        elif not line.strip():
            flush(i)
        else:
            is_list = re.match(r"^\s*(?:[-*]|\d+\.)\s+", line)
            text = clean(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line))
            sents = sentences(text)
            items += [("key" if in_key else "body", s) for s in sents]
            if in_key:
                key += sents
            elif not is_list and not line.startswith(("!!!", "???", "===", "    ")):
                para += sents
                if not in_sup:
                    section[1] += len(sents)
        for kind, s in items:
            for level, name, found, fix in check_sentence(s, kind):
                results.append((i, level, name, found, fix, s))
    flush(len(lines) + 1)
    close_section()
    return sorted(results, key=lambda r: r[0])


def list_sentences(path):
    # 本文、箇条書き、章末の結論を、節ごとに1文1行で出力する
    in_code = False
    print(f"\n#### {path.name}")
    for lineno, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or not line.strip() or line.startswith(("|", "<", "[^", "---", "![", "  <")):
            continue
        if line.startswith("#"):
            print(f"\n{line}")
            continue
        for s in sentences(clean(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line))):
            print(f"  {lineno:>3}行 {len(s):>3}字  {s}。")


def scan_svg(path):
    results = []
    text = path.read_text(encoding="utf-8")
    for m in re.finditer(r"<text[^>]*>(.*?)</text>", text, flags=re.S):
        s = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        if s:
            for level, name, found, fix in check_sentence(s, "fig"):
                results.append((text.count("\n", 0, m.start()) + 1, level, name, found, fix, s))
    return results


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit("使い方: python scripts/check_japanese.py <フォルダ名> [--summary | --sentences]")
    root = Path(args[0])
    if "--sentences" in sys.argv:
        for path in [root] if root.is_file() else sorted((root / "docs").glob("*.md")):
            list_sentences(path)
        return
    if root.is_file():
        targets = [(root, scan_markdown)]
    else:
        targets = [(p, scan_markdown) for p in sorted((root / "docs").glob("*.md"))]
        svgs = sorted((root / "img-src").glob("*.svg")) + sorted((root / "docs" / "img").glob("*.svg"))
        targets += [(p, scan_svg) for p in svgs if not p.stem.endswith("-narrow")]
    found = []
    for path, scan in targets:
        found += [(path.name,) + r for r in scan(path)]
    for level in ("直す", "確かめる"):
        rows = [r for r in found if r[2] == level]
        if "--summary" not in sys.argv and rows:
            print(f"== {level}（{len(rows)} 件）==")
            for name, lineno, _, pattern, hit, fix, sent in rows:
                print(f"{name}:{lineno} [{pattern}] {hit}\n    文: {sent[:140]}\n    直し方: {fix}")
            print()
    count = Counter((r[2], r[3]) for r in found)
    for level in ("直す", "確かめる"):
        print(f"{level}: {sum(c for (l, _), c in count.items() if l == level)} 件")
        for (l, pattern), c in sorted(count.items()):
            if l == level:
                print(f"{c:>5}  {pattern}")


if __name__ == "__main__":
    main()
