#!/usr/bin/env python3
"""公開してよいことを記録する。公開の操作（main へのマージ）は、この記録がないと止められる。

使い方:
    python .claude/hooks/publish_ok.py --shown "<依頼者に見せたもの>"
        依頼者に実物を見せたときに実行する。今の変更の中身と、時刻を記録する
    python .claude/hooks/publish_ok.py --approved "<依頼者の返事>"
        依頼者が公開してよいと答えたときに実行する。返事が、見せた後に届いた発言にあることを確かめる
    python .claude/hooks/publish_ok.py --instructed "<依頼者の指示>"
        依頼者が、見ずに公開するよう指示していたときに実行する。指示は、前の公開より後のものに限る
    python .claude/hooks/publish_ok.py --status
        今の変更に、確認が要るかどうかを表示する

見せた後で変更を足したら、もう一度見せる。記録は、変更の中身が同じ間だけ有効である。
"""
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import common  # noqa: E402

WORDS = r"公開|マージ|反映|デプロイ|リリース|merge|publish"


def norm(s):
    return re.sub(r"\s+", "", s)


NO = r"いいえ|だめ|ダメ|待って|まだ|やめ|しないで|止めて|直して|違う|ちがう"


def said(quote, after=0):
    """quote を含む、after より後に届いた依頼者の発言を返す。なければ ""。発言の記録がないときは None。"""
    ps = common.prompts()
    if ps is None:
        return None
    q = norm(quote)
    for p in reversed(ps):
        if p["t"] > after and not p.get("auto") and q and q in norm(p["text"]):
            return p["text"]
    return ""


def is_yes(text):
    """発言が、公開の承認と読めるか。短い返事（はい、OK など）か、公開するという言葉を含む。否定の言葉を含まず、長すぎない。"""
    t = norm(text)
    if re.search(NO, t) or len(t) > 300:
        return False
    return len(t) <= 20 or bool(re.search(WORDS, t))


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("--shown", "--approved", "--instructed", "--status"):
        sys.exit(__doc__)
    mode = sys.argv[1]
    text = sys.argv[2] if len(sys.argv) > 2 else ""
    cur = common.digest()
    is_small, why = common.small()
    if mode == "--status":
        if not cur:
            print("確認が要る変更はない。公開できる")
        elif is_small:
            print(f"小さな訂正（{why}）。確認なしで公開できる。公開したら、直した所を1行で知らせる")
        elif (common.load("publish_ok.json") or {}).get("digest") == cur:
            print("依頼者の確認の記録がある。公開できる")
        else:
            print(f"依頼者の確認が要る（{why}）")
        return
    if not text.strip():
        sys.exit("内容を「」の中に書く")
    if mode == "--shown":
        common.save("shown.json", {"digest": cur, "t": common.now(), "what": text})
        print("見せたことを記録した。依頼者の返事を待つ")
        return
    if mode == "--approved":
        shown = common.load("shown.json")
        if not shown or shown.get("digest") != cur:
            sys.exit("今の変更は、まだ依頼者に見せていない（見せた後で、変更を足していないか）。見せてから `--shown` を実行する")
        found = said(text, shown["t"])
        if found == "":
            sys.exit("その返事は、見せた後に届いた依頼者の発言の中にない。依頼者の返事を、そのまま書く")
        if found and not is_yes(found):
            sys.exit("その発言は、公開の承認とは読み取れない。「公開してよいですか」とだけ聞き直し、返事を待つ")
    else:
        if not re.search(WORDS, text):
            sys.exit("その指示には、公開するという言葉がない。見せてから公開する")
        last = (common.load("publish_ok.json") or {}).get("t", 0)
        found = said(text, last)
        if found == "":
            sys.exit("その指示は、前の公開より後に届いた依頼者の発言の中にない。依頼者の指示を、そのまま書く。指示は、公開のたびに要る")
    common.save("publish_ok.json", {"digest": cur, "t": common.now(), "by": mode[2:], "words": text, "verified": bool(found)})
    print("記録した。公開できる" + ("" if found else "（依頼者の発言の記録がないので、返事は確かめていない）"))


if __name__ == "__main__":
    main()
