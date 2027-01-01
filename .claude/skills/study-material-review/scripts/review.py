#!/usr/bin/env python3
"""資料の作成経緯を知らない別の AI に資料を読ませ、理解しにくい箇所の候補を表示する。資料は変更しない。

使い方:
    python review.py <資料のフォルダ> [章のファイル名 ...]

次の2つの方法で読ませる。
1. 文：章を最初から読み、理解しにくい文を挙げる（意味がわからない、だれが何をするのかがわからない、
   不自然な言い回し、日本語の説明がない英語）
2. 構成：見出しと各節の最初の文だけを読み、説明の順序と節の書き出しを確認する

表示されるのは候補である。依頼者が過去に修正させた文で試した結果、1 は修正が必要な文の約半分を挙げ、
修正が不要な文も6つに1つの割合で挙げた。2 は、良い章でも同程度の件数を挙げる。件数で合否を判定しない。
"""
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "study-material" / "scripts"))
import roles  # noqa: E402

PERSONA = "あなたは、次の読む人である：" + roles.READER

SENTENCE = PERSONA + """

material フォルダの「{name}」は、勉強会資料の1つの章である。初めて読む人の立場で、先頭から最後まで読む。本文の「［図：〜］」は、その位置に図が表示されることを示す。該当する画像ファイルがあれば、開いて確認する。ほかの章のファイルは、すでに読んだ章として、必要な場合だけ参照する。

理解しにくい文だけを、読んだ順に挙げる。理解しにくい文とは、次のいずれかに該当する文である。
- 二度読まないと意味を理解できない
- だれが、何を、どうするのかが1つに決まらない。または、書かれていない
- 日本語の言い回しが不自然で、読み進めにくい（英語を訳したような言い方、名詞が続く言い方、文脈に合わない語、回りくどい言い方）
- 英語の文や語に日本語の説明がなく、意味がわからない

該当しない文は挙げない。改善の余地があるだけの文や、好みの違いだけの文も挙げない。該当する文が1つもなければ、空のリストを返す。

quote には、該当する文をそのまま写す。why には、理解しにくい理由を1文で書く。fix には、理解しやすく修正した文を書く。fix では、元の文にある主語、条件、理由、数値を削除しない。"""
SENTENCE_SCHEMA = roles.obj({"flagged": {"type": "array", "items": roles.obj({"quote": roles.STR, "why": roles.STR, "fix": roles.STR})}})

STORY = PERSONA + """

次に示すのは、勉強会資料の骨格である。骨格は、章の題名、節の見出し、各節の最初の1文で構成される。本文と図は、まだ読んでいない。

__SKELETON__

骨格だけを上から順に読み、次の2つに回答する。

1. story：この資料が、何を、どのような順序で説明しようとしているかを2〜3文で書く。骨格から読み取れない場合は「読み取れない」とする
2. issues：次のいずれかに該当する箇所だけを挙げる
   - 最初の文：節の最初の文が、見出しに対応していない。補足や前置きから始まっている
   - 飛び：前の節からこの節に進む理由がわからない
   - 役割：何のための節なのかがわからない。当然の内容しか書かれていない
   - 見出し：見出しだけを見ても、何についての節かがわからない

該当しない箇所は挙げない。無理に探す必要はない。where には見出しを、what には該当する理由を1〜2文で書く。"""
STORY_SCHEMA = roles.obj({"story": roles.STR, "issues": {"type": "array", "items": roles.obj({
    "where": roles.STR, "kind": {"type": "string", "enum": ["最初の文", "飛び", "役割", "見出し"]}, "what": roles.STR})}})


def first_sentence(block):
    block = re.sub(r"\*\*|`", "", block.strip())
    block = re.sub(r"^[-*]\s+|^\d+\.\s+", "", block)
    m = re.match(r".*?。", block, flags=re.S)
    return (m.group(0) if m else block.split("\n")[0]).replace("\n", "")[:200]


def skeleton(text):
    """章の題名、節の見出し、各節の最初の1文を取り出す。"""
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
    print("# 文：理解しにくい文の候補")
    for name, res in zip(targets, results):
        print(f"\n## {name}")
        if res is None:
            print("（結果を得られなかった。もう一度実行する）")
            continue
        if not res["flagged"]:
            print("理解しにくい文はない")
        for i, f in enumerate(res["flagged"], 1):
            total += 1
            print(f"{i}. 「{f['quote']}」\n   - 理解しにくい理由：{f['why']}\n   - 修正案：{f['fix']}")
    story = results[-1]
    print("\n# 構成：見出しと最初の文だけを読んだ結果")
    if story is None:
        print("（結果を得られなかった。もう一度実行する）")
    else:
        print(f"\n読み取った内容：{story['story']}\n")
        for i in story["issues"]:
            total += 1
            print(f"- {i['where']}（{i['kind']}）：{i['what']}")
    print(f"\n候補は {total} 件。1件ずつ、画面で読んで確認する。件数で合否を判定しない。")


if __name__ == "__main__":
    main()
