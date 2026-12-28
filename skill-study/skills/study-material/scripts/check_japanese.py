# 使い方: python scripts/check_japanese.py <フォルダ名> [--summary | --sentences | --words [手本のフォルダ]]
# 資料の本文、表のセル、章末の結論、画像の alt、SVG の図の語から、
# 不自然な日本語と無駄な文の候補を抜き出す。
#   「直す」の候補    すべて直す
#   「確かめる」の候補  1件ずつ読み、直すか、直さない理由を言えるかを判断する
# 型の記号は references/japanese-patterns.md の表に対応する。
# 候補の後に、文体の数値（文の長さ、読点の数）を、手本の資料の値と並べて出力する。
# 手本の値を超えた項目は「直す」で、資料の文を書き直す。
#   --summary    型ごとの件数と、文体の数値だけを出力する
#   --sentences  本文を節ごとに1文1行で、ファイルの行番号、字数、読点の数を付けて出力する（1文ずつ確かめるときに使う）
#   --words      本文、表、図で使っている漢字の語のうち、手本の資料にない語を、多い順に出力する
#                （出典の硬い語が残っていないかどうかを、文から離れて語だけで確かめるときに使う）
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
    ("直す", "D7 出典の硬い語", r"担[うっいわえ]|(?<![止意])事項|可否|受容|精読|仰[ぐいがげ]|充て[るたて、]|設け[るたてら、]|講じ|生じ|一律|を用い|[一-龠]し得|[含あ起な]り得|み得|を要する|適宜|随時|極力|勘案|所定の|所要の|の旨|に則|に準じ", "同僚に口頭で説明するときの語で書く（担う → 行う、任せる。事項 → こと、点、項目。可否 → 〜してよいかどうか。受容 → 受け入れる。精読 → 細かく読む。仰ぐ → 求める。充てる → 使う。設ける → 用意する。生じる → 起きる、出る。一律に → すべて同じように）"),
    ("確かめる", "D8 出典の語", r"採否|に応じ|に対する|に対して|個々の|懸念|従来|記載|異な[るりっ]|妥当|を経[てた]|のもと[でに]|(?<!実)際[にはの、]|是正|担保|有無|遵守|準拠|に関する|に関わる|を行わせ|させない操作", "出典の語のままになっていないかを確かめる。普段の言葉で言えるなら言い換える（採否 → 採用するかどうか。〜に応じて → 〜に合わせて。〜に対する → 〜への。個々の → 1つ1つの。従来 → これまで。記載 → 書いた内容。異なる → 違う）。題材の用語として定着している語は残す"),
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


def all_commas(s):
    # 「」と（）の中を除いた、文の読点の数
    return re.sub(r"（[^（）]*）", "", re.sub(r"「[^「」]*」", "「」", s)).count("、")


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
    total = all_commas(plain)
    if kind in ("body", "key") and (total >= 5 or (total == 4 and n >= 2)):
        hits.append(("直す", "A7 読点が4つ以上の文", f"読点 {total} 個／{len(plain)} 字", "1文の読点は2つまでにする。文を分ける。3つ以上並べたものは、箇条書き、表、図に出し、文ではまとめた語で受ける"))
    elif kind in ("body", "key") and total >= 3:
        hits.append(("確かめる", "A7 読点が3つ以上の文", f"読点 {total} 個／{len(plain)} 字", "1文の読点は2つまでにする。読点が3つ以上の文は、資料全体で5%までにする"))
    elif kind != "alt" and (n >= 4 or (n >= 3 and len(plain) / (n + 1) < 9.5)):
        hits.append(("確かめる", "A1 読点が多い", f"読点 {n} 個／{len(plain)} 字", "短い語句の後の読点を取る。語順を入れ替える。2文に分ける"))
    if kind != "alt":
        m = SHORT_COMMA.search(plain)
        if m and not ADVERB.search(m.group(1)):
            hits.append(("確かめる", "A1 短い語句の後の読点", m.group(1) + "、", "読点を取るか、語順を入れ替えて動詞に近づける（機能ごとに、〜を実行する → 機能ごとに〜を実行する）"))
    for m in re.finditer(rf"([^、。]*[{NOUN}）」`X])(?:や|と)、([^、。]*)", re.sub(r"（[^（）]*）", "", plain)):
        if len(m.group(2)) <= 12 or len(m.group(1)) <= 6:
            hits.append(("確かめる", "A2 並列の後の読点", m.group(0)[-26:], "短い語句を並べる「や」「と」の後の読点を取る"))
            break
    if kind in ("body", "key") and len(plain) >= 90:
        hits.append(("直す", "A4 90字以上の文", f"{len(plain)} 字", "2文に分けるか、並べたものを箇条書きにする"))
    elif kind in ("body", "key") and len(plain) >= 60:
        hits.append(("確かめる", "A4 60字以上の文", f"{len(plain)} 字", "名詞の前の長い修飾を、別の文にする。60字以上の文は、資料全体で15%までにする"))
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


# 手本の資料（Markdown 勉強会）の本文で数えた値と、上限。上限は、手本の値と、
# 同じく手本にしているスキル勉強会の値（4.0%、1.3 個、43.0 字、12.0%）から決めた
STYLE = [
    # (項目, 手本の値, 上限, 水準)
    ("読点が3つ以上の文の割合（%）", 4.0, 5.0, "直す"),
    ("1文あたりの読点の数", 0.8, 1.5, "直す"),
    ("1文の平均の字数", 32.7, 45.0, "確かめる"),
    ("60字以上の文の割合（%）", 12.5, 15.0, "確かめる"),
]


def body_sentences(path):
    # 本文、箇条書き、章末の結論の文（表、図の alt、脚注、コードを除く）
    out = []
    in_code = False
    for raw in path.read_text(encoding="utf-8").split("\n"):
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or not line.strip() or line.startswith(("|", "<", "[^", "---", "![", "  <", "#", "!!!", "???", "===")):
            continue
        out += sentences(clean(re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", line)))
    return out


def style_values(sents):
    n = len(sents)
    chars = sum(len(s) for s in sents)
    if not n or not chars:
        return None
    commas = [all_commas(s) for s in sents]
    return [
        100 * sum(c >= 3 for c in commas) / n,
        sum(commas) / n,
        chars / n,
        100 * sum(len(s) >= 60 for s in sents) / n,
    ]


def style_over(sents):
    # 上限を超えた項目の (項目, 値, 上限, 水準) を返す。文の少ない章でも使えるように、
    # 割合の項目は、当てはまる文が2文以上のときだけ、平均の項目は、8文以上のときだけ数える
    values = style_values(sents)
    if values is None:
        return []
    many = [sum(all_commas(s) >= 3 for s in sents) >= 2, len(sents) >= 8,
            len(sents) >= 8, sum(len(s) >= 60 for s in sents) >= 2]
    return [(name, v, limit, level) for (name, _, limit, level), v, ok in zip(STYLE, values, many)
            if ok and v > limit]


def print_style(paths):
    # 文体の数値を、手本の値と並べて出力する。上限を超えた「直す」の項目の数を返す
    per_file = [(p.name, body_sentences(p)) for p in paths]
    whole = [s for _, sents in per_file for s in sents]
    values = style_values(whole)
    if values is None:
        return 0
    over_names = {name: level for name, _, _, level in style_over(whole)}
    print(f"\n== 文体（本文 {len(whole)} 文。手本は Markdown 勉強会の資料）==")
    for (name, model, limit, _), v in zip(STYLE, values):
        mark = f"{over_names[name]}（上限 {limit:g}）" if name in over_names else "よい"
        print(f"  {name:<18} この資料 {v:5.1f}　手本 {model:5.1f}　{mark}")
    over = sum(level == "直す" for level in over_names.values())
    if len(per_file) > 1:
        print("  章ごと（読点が3つ以上の文の数／文の数、1文あたりの読点の数）")
        for name, sents in per_file:
            v = style_values(sents)
            if v:
                bad = "　直す" if any(level == "直す" for *_, level in style_over(sents)) else ""
                print(f"    {name:<28} {sum(all_commas(s) >= 3 for s in sents):>2}／{len(sents):<3} {v[1]:4.1f}{bad}")
    if over:
        print("  上限を超えた項目は、文を足したり言い換えたりして合わせない。読点の多い文を、主語と動詞の短い文に書き直す")
    return over


def visible_words(root):
    # 読む人の目に入る語（本文、表、SVG の図の語）から、漢字の語を数える
    texts = []
    for p in sorted((root / "docs").glob("*.md")) if root.is_dir() else [root]:
        t = re.sub(r"```.*?```", "", p.read_text(encoding="utf-8"), flags=re.S)
        t = re.sub(r"^\[\^[^\]]+\]:.*$", "", t, flags=re.M)
        t = re.sub(r'alt="[^"]*"', "", t)
        texts.append(clean(re.sub(r"\[\^[^\]]+\]", "", t)))
    if root.is_dir():
        for p in sorted((root / "img-src").glob("*.svg")) + sorted((root / "docs" / "img").glob("*.svg")):
            if not p.stem.endswith("-narrow"):
                texts += [re.sub(r"<[^>]+>", "", m) for m in re.findall(r"<text[^>]*>(.*?)</text>", p.read_text(encoding="utf-8"), flags=re.S)]
    words = Counter()
    for m in re.finditer(r"[一-龠々]+[ぁ-ん]?", "\n".join(texts)):
        kanji = re.match(r"[一-龠々]+", m.group(0)).group(0)
        words[kanji if len(kanji) >= 2 else m.group(0)] += 1
    return words


def list_words(root, model):
    words = visible_words(root)
    known = visible_words(model) if model else Counter()
    rows = [(w, c) for w, c in words.most_common() if w not in known and c >= 2]
    print(f"手本（{model if model else 'なし'}）にない語のうち、2回以上使っている語（{len(rows)} 語。多い順）")
    print("1語ずつ、題材の用語か、出典から持ち込んだ硬い語かを判断する。硬い語は、同僚に口頭で説明するときの語に直す")
    for i in range(0, len(rows), 8):
        print("  " + "　".join(f"{w} {c}" for w, c in rows[i : i + 8]))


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
            print(f"  {lineno:>3}行 {len(s):>3}字 読点{all_commas(s)}  {s}。")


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
    if "--words" in sys.argv and len(args) in (1, 2):
        here = Path(__file__).resolve().parent.parent
        defaults = [here / "assets/example/markdown-study", here.parent / "study-material/assets/example/markdown-study"]
        model = Path(args[1]) if len(args) == 2 else next((d for d in defaults if d.is_dir()), None)
        list_words(Path(args[0]), model)
        return
    if len(args) != 1:
        sys.exit("使い方: python scripts/check_japanese.py <フォルダ名> [--summary | --sentences | --words [手本のフォルダ]]")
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
    over = print_style([p for p, scan in targets if scan is scan_markdown])
    if over:
        print(f"文体で直す項目: {over} 件")


if __name__ == "__main__":
    main()
