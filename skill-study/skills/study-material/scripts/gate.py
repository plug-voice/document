#!/usr/bin/env python3
"""依頼者の評価を基準にして、章の日本語を判定する。

使い方:
    python gate.py <資料のフォルダ> [章のファイル名 ...]

判定は2つある。どちらも、資料を書いた文脈とは別の AI（Opus と Fable）が行う。

1. 文体の判定：依頼者が自然だと認めた章（assets/judge/good.md）と、依頼者が30点と評価した章
   （assets/judge/bad.md）を基準として渡し、対象の章がどちらに近いかを判定させる。
   すべての判定が「良いほうに近い」で、平均が60点以上なら合格とする
2. 伝わらない箇所の指摘：依頼者が過去に指摘した箇所（assets/judge/spots.md）を例として渡し、
   同じ種類の箇所を挙げさせる

基準を渡さない AI は、依頼者が30点と評価した章に70〜88点を付けた。基準を渡すと、30〜48点を付けた。
判定は不合格の候補を見つけるためのもので、合格は「依頼者が良いと言う」ことを意味しない。
文体の判定が合格の章にも、不自然な文は残る。判定役が挙げた文は、依頼者が認めた章でも同じ程度に挙がるため、
挙がった数は合否に使用しない。編集者が書き換えた文が挙がった場合だけ、その文を修正の対象にする（draft.py）。
結果は <資料のフォルダ>/.draft/gate.md に保存する。
"""
import difflib
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import roles  # noqa: E402

JUDGE = HERE.parent / "assets" / "judge"
MODELS = ("opus", "fable")
PASS = 60
LIMIT = 2000  # 1章の本文の上限（字）。目安は1,000〜1,500字

NATURAL = """あなたは、ある依頼者の代わりに、技術勉強会の資料の日本語を評価する。依頼者は日本人で、社内の開発者に配布する資料の日本語に厳しい。

material フォルダに、3つのファイルがある。

- good.md：依頼者が、日本語として自然だと認めた資料の1章
- bad.md：依頼者が、100点中30点と評価した資料の1章。依頼者の言葉：「{words}」
- text.md：これから評価する章

good.md と bad.md は題材が異なる。評価するのは、日本語の文章としての自然さだけである。内容の正しさ、説明の詳しさ、題材は評価に含めない。

最初に good.md と bad.md を読み比べ、依頼者が bad.md の日本語のどこを不自然だと感じたのかを、自分の言葉で書き出す（difference）。
次に text.md を読み、依頼者がこの章の日本語に付ける点数を答える。good.md と同程度に自然なら80点以上、bad.md と同程度に不自然なら30点前後とする。

- difference：依頼者が bad.md を不自然だと感じた理由（good.md と比べて、3〜6項目）
- score：0〜100 の整数
- closer：text.md の日本語は、good.md と bad.md のどちらに近いか（"good" か "bad"）
- reason：そう判断した理由を2〜3文で
- worst：text.md の中で、依頼者が不自然だと感じそうな文を、一字一句そのまま、最大6個と、その理由"""
NATURAL_SCHEMA = roles.obj({
    "difference": {"type": "array", "items": roles.STR}, "score": {"type": "integer"},
    "closer": {"type": "string", "enum": ["good", "bad"]}, "reason": roles.STR,
    "worst": {"type": "array", "items": roles.obj({"quote": roles.STR, "why": roles.STR})}})

SPOTS = """material/text.md は、技術勉強会の資料の1章である。material/examples.md には、依頼者が別の章を読んで指摘した箇所と、依頼者の言葉が書かれている。先に examples.md を読み、次に text.md を読む。

依頼者は日本人で、資料を初めて読む開発者の立場で読む。依頼者が text.md を読んだときに指摘しそうな箇所を挙げる。探すのは、次の種類の箇所である。

1. 何を指しているのかが1つに決まらない語や文
2. 語句を詰め込みすぎて、意味が取れない説明（表のセルや図の中の語句を含む）
3. 読む人が実物を見て思い浮かべる名前と、説明に使っている語が合っていない箇所
4. なくても読む人が困らない補足
5. 章の目的に合わない節や文
6. 文章量が多すぎる箇所
7. 英語の見出し、用語、引用に、日本語の意味が添えられていない箇所

examples.md と似た言い回しを探すのではない。初めて読む人の立場で先頭から1文ずつ読み、表のセルや図の中の語句も1つずつ読む。意味を自分の言葉で言い直せない箇所と、読む人の役に立たない箇所を挙げる。問題のない箇所は挙げない。指摘がなければ、空のリストを返す。

- items：指摘の一覧。quote は本文の該当箇所（一字一句そのまま。節全体を指すときは見出し）、kind は上の種類の番号、why は依頼者が言いそうな指摘を1文で"""
SPOTS_SCHEMA = roles.obj({"items": {"type": "array", "items": roles.obj({"quote": roles.STR, "kind": {"type": "integer"}, "why": roles.STR})}})


def _material(path, extra):
    d = Path(tempfile.mkdtemp(prefix="gate_"))
    (d / "text.md").write_text(roles.clean(Path(path).read_text(encoding="utf-8")), encoding="utf-8")
    for name in extra:
        shutil.copy(JUDGE / name, d / ("examples.md" if name == "spots.md" else name))
    return d


def natural(files, models=MODELS):
    """files: {名前: 章のパス}。名前ごとに、判定（model、score、closer、reason、worst）のリストを返す。"""
    prompt = NATURAL.format(words=(JUDGE / "bad.txt").read_text(encoding="utf-8").strip())
    mats = {k: _material(p, ("good.md", "bad.md")) for k, p in files.items()}
    keys = [(k, m) for k in files for m in models]
    res = roles.ask_many([(prompt, NATURAL_SCHEMA, str(mats[k]), m) for k, m in keys])
    out = {k: [] for k in files}
    for (k, m), a in zip(keys, res):
        if a:
            out[k].append({"model": m, **a})
    for d in mats.values():
        shutil.rmtree(d, ignore_errors=True)
    return out


def passed(rows):
    """文体の判定の合否と、平均点。判定が1つも得られなかったときは、不合格とする。"""
    if not rows:
        return False, 0
    mean = sum(r["score"] for r in rows) / len(rows)
    return all(r["closer"] == "good" for r in rows) and mean >= PASS, round(mean)


def spots(files, models=MODELS):
    """files: {名前: 章のパス}。名前ごとに、指摘（quote、kind、why）のリストを返す。同じ箇所への指摘は1つにまとめる。"""
    mats = {k: _material(p, ("spots.md",)) for k, p in files.items()}
    keys = [(k, m) for k in files for m in models]
    res = roles.ask_many([(SPOTS, SPOTS_SCHEMA, str(mats[k]), m) for k, m in keys])
    out = {k: [] for k in files}
    for (k, m), a in zip(keys, res):
        for it in (a or {}).get("items") or []:
            q = it["quote"].strip()
            if q and not any(q[:25] == x["quote"][:25] for x in out[k]):
                out[k].append({"quote": q, "kind": it["kind"], "why": it["why"]})
    for d in mats.values():
        shutil.rmtree(d, ignore_errors=True)
    return out


GLOSS = re.compile(r"(?:<br>)?（[^（）\n]{1,40}）")
_FUNC = re.compile(r"[ぁ-ゖー、。\s\d|.\-*`#:：<>/brBR]*")


def deletion_only(before, after, gloss=False):
    """after が、before から語句を削除しただけの文章であることを確かめる。
    追加を認めるのは、文末を整えるひらがなと句読点、番号の数字、記号だけである。漢字やカタカナの語句が追加されていれば、言い換えと見なす。
    gloss を True にすると、「Requirements（要件）」のように括弧で添えた日本語の意味の追加も認める。"""
    if gloss:
        had = set(GLOSS.findall(before))
        after = GLOSS.sub(lambda m: m.group(0) if m.group(0) in had else "", after)
    added = "".join(after[j1:j2] for tag, _, _, j1, j2 in difflib.SequenceMatcher(None, before, after, autojunk=False).get_opcodes()
                    if tag in ("insert", "replace"))
    return bool(_FUNC.fullmatch(added)) and len(re.sub(r"[\s\d|.\-*`#:：<>/]", "", added)) <= 8 * (1 + before.count("\n"))


def _norm(s):
    return re.sub(r"[\s*`「」|]|<br>|\[\^[^\]]+\]", "", s)


def hits(line, quotes):
    """章の1行（line）が、挙げられた箇所（quotes）のどれかに当たるか。当たった箇所を返す。
    判定役は文を少し変えて写すことがあるため、記号を除いて、12字以上の同じ並びがあれば当たりとする。"""
    a = _norm(line)
    for q in quotes:
        b = _norm(q)
        if len(b) < 6 or len(a) < 6:
            continue
        if b in a or a in b:
            return q
        m = difflib.SequenceMatcher(None, a, b, autojunk=False).find_longest_match(0, len(a), 0, len(b))
        if m.size >= 12 and m.size >= 0.5 * min(len(a), len(b)):
            return q
    return None


def chars(path):
    """本文の字数（コード、脚注、タグ、表の罫線、空白を除く）。"""
    t = roles.clean(Path(path).read_text(encoding="utf-8"))
    t = re.sub(r"^---\n.*?\n---\n", "", t, flags=re.S)
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", t)  # タグを除き、リンクは文字だけを残す
    return len(re.sub(r"[\s|*`#:-]", "", t))


def natural_md(res):
    lines = []
    for k, rows in res.items():
        ok, mean = passed(rows)
        lines += [f"## {k}：{'合格' if ok else '不合格'}（平均 {mean} 点）", ""]
        for r in rows:
            lines.append(f"- {r['model']}：{r['score']} 点、{'良いほう' if r['closer'] == 'good' else '悪いほう'}に近い。{r['reason']}")
            for w in r["worst"]:
                lines.append(f"    - 「{w['quote']}」：{w['why']}")
        lines.append("")
    return "\n".join(lines)


def spots_md(res):
    lines = []
    for k, items in res.items():
        lines += [f"## {k}", ""]
        for it in items:
            lines += [f"- 「{it['quote']}」", f"    - {it['why']}"]
        if not items:
            lines.append("指摘なし")
        lines.append("")
    return "\n".join(lines)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    roles.need_claude()
    folder = Path(args[0])
    names = [Path(a).name for a in args[1:]] or sorted(p.name for p in (folder / "docs").glob("*.md") if p.name != "index.md")
    files = {n: folder / "docs" / n for n in names}
    missing = [n for n, p in files.items() if not p.is_file()]
    if missing:
        sys.exit(f"章のファイルがない：{'、'.join(missing)}")
    nat, sp = natural(files), spots(files)
    text = "# 文体の判定\n\n" + natural_md(nat) + "\n# 伝わらない可能性のある箇所\n\n" + spots_md(sp)
    out = folder / ".draft" / "gate.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    bad = 0
    for n in names:
        ok, mean = passed(nat[n])
        bad += not ok
        print(f"- {n}　文体：{'合格' if ok else '不合格'}（平均 {mean} 点）　伝わらない可能性のある箇所：{len(sp[n])} 件　本文 {chars(files[n])} 字")
    print(f"詳細：{out}")
    if bad:
        print(f"文体が不合格の章が {bad} つある。依頼者に見せる前に、gate.md の理由を読み、依頼書を見直して書き直す")


if __name__ == "__main__":
    main()
