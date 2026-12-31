#!/usr/bin/env python3
"""資料を、書いた経緯を知らない別の AI に読ませ、読んでいて止まる所の候補を出す。資料は変えない。

使い方:
    python review.py <資料のフォルダ> [章のファイル名 ...]

2つの読み方をさせる。
1. 文：章を最初から読み、止まった文を挙げる（意味が取れない、だれが何をするのかがわからない、
   不自然な言い回し、日本語の説明がない英語）
2. 筋：見出しと、各節の最初の文だけを読み、話の順と、節の入り方を見る

出るのは、候補である。依頼者が過去に直させた文で試したとき、1 が挙げたのは、直すべき文のおよそ半分で、
直さなくてよい文も、6つに1つは挙がった。2 は、良い章にも同じくらい挙がる。件数を、合否にしない。
"""
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "study-material" / "scripts"))
import roles  # noqa: E402

PERSONA = "あなたは、次の読む人です：" + roles.READER

SENTENCE = PERSONA + """

material フォルダの「{name}」は、勉強会の資料の1つの章です。先頭から最後まで、初めて読むつもりで読んでください。本文の「［図：〜］」は、そこに図が表示されるという印です。その画像ファイルがあれば、開いて見てください。ほかの章のファイルは、前に読んだ章として、必要なときだけ参照します。

読んでいて止まった文だけを、読んだ順に挙げてください。止まるとは、次のどれかです。
- 二度読まないと、意味がとれない
- だれが、何を、どうするのかが、1つに決まらない。または、書かれていない
- 日本語の言い回しが不自然で、読む流れが止まる（英語を訳したような言い方、名詞が続く言い方、据わりの悪い言葉、回りくどい言い方）
- 英語の文や語が、日本語の説明なしに置かれていて、意味がわからない

止まらない文は、挙げないでください。もっと良くできるというだけの文や、好みの違いだけの文も、挙げないでください。止まる文が1つもなければ、空のままで構いません。

quote には、止まった文を、そのまま写します。why には、何に止まったのかを1文で書きます。fix には、こう書けば止まらない、という文を書きます。fix では、元の文にある主語、条件、理由、数値を落とさないでください。"""
SENTENCE_SCHEMA = roles.obj({"flagged": {"type": "array", "items": roles.obj({"quote": roles.STR, "why": roles.STR, "fix": roles.STR})}})

STORY = PERSONA + """

勉強会の資料の、骨格だけを見せます。骨格とは、章の題、節の見出し、各節の最初の1文です。本文と図は、まだ読んでいません。

__SKELETON__

骨格だけを上から順に読んで、次の2つに答えてください。

1. story：この資料は、何を、どんな順で話そうとしているか。2〜3文で書く。骨格から読み取れなければ「読み取れない」
2. issues：次のどれかに当たる所だけを挙げる
   - 最初の文：節の最初の文が、見出しに答えていない。補足や前置きから始まっている
   - 飛び：前の節から、なぜこの節に進むのかがわからない
   - 役割：何のための節なのかがわからない。当たり前のことしか言っていない
   - 見出し：見出しだけを見ても、何の話かがわからない

当たらない所は、挙げないでください。無理に探す必要はありません。where には見出しを、what には、何がどう当たるのかを1〜2文で書きます。"""
STORY_SCHEMA = roles.obj({"story": roles.STR, "issues": {"type": "array", "items": roles.obj({
    "where": roles.STR, "kind": {"type": "string", "enum": ["最初の文", "飛び", "役割", "見出し"]}, "what": roles.STR})}})


def first_sentence(block):
    block = re.sub(r"\*\*|`", "", block.strip())
    block = re.sub(r"^[-*]\s+|^\d+\.\s+", "", block)
    m = re.match(r".*?。", block, flags=re.S)
    return (m.group(0) if m else block.split("\n")[0]).replace("\n", "")[:200]


def skeleton(text):
    """章の題、節の見出し、各節の最初の1文を取り出す。"""
    out, in_code, want = [], False, False
    for line in text.split("\n"):
        s = line.strip()
        if s.startswith(("```", "~~~")):
            in_code = not in_code
            continue
        if in_code:
            continue
        h = re.match(r"^(#{1,3})\s+(.*)", line)
        if h:
            out.append(f"{'  ' * (len(h.group(1)) - 1)}{h.group(1)} {h.group(2)}")
            want = True
        elif want and s and not s.startswith(("［図", "|", "<", "!!!", "===", ">", "---", "[^")):
            out.append("      " + first_sentence(s))
            want = False
    return "\n".join(out)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    roles.need_claude()
    folder = Path(sys.argv[1])
    with tempfile.TemporaryDirectory() as tmp:
        names = roles.package(folder / "docs", tmp)
        targets = [n for n in (sys.argv[2:] or names) if n in names and n != "index.md"]
        skel = "\n\n".join(skeleton((Path(tmp) / n).read_text(encoding="utf-8")) for n in targets)
        jobs = [(SENTENCE.format(name=n), SENTENCE_SCHEMA, tmp, "opus") for n in targets]
        jobs.append((STORY.replace("__SKELETON__", skel), STORY_SCHEMA, None, "opus"))
        results = roles.ask_many(jobs)
    total = 0
    print("# 文：読んでいて止まった文の候補")
    for name, res in zip(targets, results):
        print(f"\n## {name}")
        if res is None:
            print("（読ませられなかった。もう一度実行する）")
            continue
        if not res["flagged"]:
            print("止まった文はない")
        for i, f in enumerate(res["flagged"], 1):
            total += 1
            print(f"{i}. 「{f['quote']}」\n   - 止まった点：{f['why']}\n   - 直す案：{f['fix']}")
    story = results[-1]
    print("\n# 筋：見出しと最初の文だけを読んだ結果")
    if story is None:
        print("（読ませられなかった。もう一度実行する）")
    else:
        print(f"\n読み取った話：{story['story']}\n")
        for i in story["issues"]:
            total += 1
            print(f"- {i['where']}（{i['kind']}）：{i['what']}")
    print(f"\n候補は {total} 件。1件ずつ、画面で読んで確かめる。件数を、合否にしない。")


if __name__ == "__main__":
    main()
