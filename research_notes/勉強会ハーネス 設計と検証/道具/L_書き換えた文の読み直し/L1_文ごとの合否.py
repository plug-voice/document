"""K3：文ごとの確認。章を文の単位に分け、すべての単位に合否を付けさせる。依頼者が認めた章の文を「問題のない例」として渡す。"""
import json, re, sys, shutil
from pathlib import Path
sys.dont_write_bytecode = True
SK = Path('/home/user/document/skill-study/skills/study-material')
sys.path.insert(0, str(SK / 'scripts'))
import roles
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
sys.path.insert(0, str(S / 'crit'))
from crit import SPOTS

EX9 = ('同じ章の最初の版。テンプレートの英語の原文（`### Edge Cases` など）を引用し、図の項目名も英語のままにしていた。日本語の意味は書かれていなかった。', '英語のままで読ませているところは、確かに問題がある。')


def units(md):
    """章を、確認する単位（文、表の行、箇条書きの項目、図の中の語句）に分ける。[(番号, 種類, 文字列)]。見出しは文脈として残す。"""
    t = roles.clean(md)
    t = re.sub(r"^\[\^[^\]]+\]:.*$", "", t, flags=re.M)
    out, n, lead = [], 0, True
    code = False
    for line in t.splitlines():
        s = line.strip()
        if s.startswith("```"):
            code = not code
            continue
        if code or not s or re.fullmatch(r"</?div[^>]*>", s) or re.fullmatch(r"\|[\s:|-]+\|", s):
            continue
        if s.startswith("#"):
            out.append((0, "見出し", s)); lead = True
            continue
        if s.startswith("|"):
            n += 1; out.append((n, "表の行", s)); continue
        if re.match(r"([-*]|\d+\.)\s", s):
            n += 1; out.append((n, "箇条書き", s)); continue
        for sent in re.findall(r"[^。]+。?", s):
            sent = sent.strip()
            if len(sent) < 4:
                continue
            n += 1; out.append((n, "節の最初の文" if lead else "文", sent)); lead = False
    return out


def units_md(us):
    lines = []
    for i, kind, s in us:
        lines.append(f"\n{s}\n" if kind == "見出し" else f"[{i}]（{kind}）{s}")
    return "\n".join(lines)


PROMPT = """あなたは、ある依頼者の代わりに、技術勉強会の資料を1文ずつ確認する。依頼者は日本人で、資料を初めて読む開発者の立場で読む。

material フォルダに、3つのファイルがある。

- good.md：依頼者が認めた資料の1章。依頼者は、この章の文に問題を指摘していない
- examples.md：依頼者が別の章で指摘した箇所と、依頼者の言葉
- units.md：これから確認する章。文、表の行、箇条書きの項目に番号が付いている

先に good.md と examples.md を読み、依頼者がどの程度の文を問題にし、どの程度の文を問題にしないのかを把握する。次に units.md を先頭から読み、番号の付いたすべての単位に、次の3つの確認を行う。

1. 指す対象：指示語（その、そこ、これ）と、広い意味の名詞（場所、内容、項目、もの、部分、点 など）が指す対象を、具体的な名前で言えるか。その単位と、それより前の文だけを使って言えなければ、不合格とする
2. 実物との一致：主語と述語の組み合わせ、呼び名が、実物の動作や状態と合っているか。合っていなければ、不合格とする
3. 必要性：その単位、またはその一部を削除したとき、読む人が困るか。困らない語句が付いていれば、不合格とする。章の目的に合わない節も、不合格とする

good.md の文と同程度の文は、合格とする。言い回しの好みや、軽い違和感だけの文は、合格とする。

- verdicts：番号の付いたすべての単位の判定。id は番号、ok は合格なら true、why は不合格の理由を依頼者の言葉で1文（合格なら空文字）、fix は不合格の単位を修正した文（合格なら空文字。削除する場合は「削除」）"""
SCHEMA = roles.obj({"verdicts": {"type": "array", "items": roles.obj({"id": {"type": "integer"}, "ok": {"type": "boolean"}, "why": roles.STR, "fix": roles.STR})}})


def examples(ids):
    out = ['# 依頼者が別の章で指摘した箇所', '']
    for i, q, w in SPOTS:
        if i in ids:
            out += ['## 箇所', q, '', f'依頼者の言葉：{w}', '']
    if 9 in ids:
        out += ['## 箇所', EX9[0], '', f'依頼者の言葉：{EX9[1]}', '']
    return '\n'.join(out)


def run(tag, ids, items, models=('opus', 'fable'), prompt=PROMPT):
    jobs, keys, us = [], [], {}
    for k, p in items.items():
        d = S / 'k3/items' / tag / k
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
        us[k] = units(Path(p).read_text(encoding='utf-8'))
        (d / 'units.md').write_text(units_md(us[k]), encoding='utf-8')
        (d / 'good.md').write_text((SK / 'assets/judge/good.md').read_text(encoding='utf-8'), encoding='utf-8')
        (d / 'examples.md').write_text(examples(ids), encoding='utf-8')
        for m in models:
            jobs.append((prompt, SCHEMA, str(d), m)); keys.append((k, m))
    res = roles.ask_many(jobs, workers=8)
    rows = []
    for (k, m), a in zip(keys, res):
        text = {i: s for i, _, s in us[k] if i}
        v = (a or {}).get('verdicts') or []
        rows.append(dict(item=k, model=m, n=len(text), got=len(v), ng=[dict(id=x['id'], unit=text.get(x['id'], '?'), why=x['why'], fix=x['fix']) for x in v if not x['ok']]))
    return rows


if __name__ == '__main__':
    tag, ids = sys.argv[1], set(int(x) for x in sys.argv[2].split(',') if x)
    items = dict(a.split('=', 1) for a in sys.argv[3:])
    rows = run(tag, ids, items)
    Path(f'{tag}.jsonl').write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in rows), encoding='utf-8')
    for r in rows:
        print('==', r['item'], r['model'], f"単位 {r['n']}、判定 {r['got']}、不合格 {len(r['ng'])}")
        for x in r['ng']:
            print(f"  [{x['id']}] {x['unit'][:60]} | {x['why'][:90]} → {x['fix'][:60]}")
    print('cost', round(roles.spent(), 1))
