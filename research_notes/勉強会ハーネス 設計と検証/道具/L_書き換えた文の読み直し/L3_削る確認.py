"""K6：削る確認。文を少数ずつ渡し、削除しても伝わる内容が減らない語句を削った文を作らせる。"""
import json, sys, shutil
from pathlib import Path
sys.dont_write_bytecode = True
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
sys.path.insert(0, str(S / 'k3')); sys.path.insert(0, str(S / 'k4'))
import k3, k4
roles = k4.roles

PROMPT = """material/units.md は、技術勉強会の資料の1章を、文、表の行、箇条書きの項目に分けて番号を付けたものである。読む人は、この題材を初めて読む開発者である。

番号の付いた単位を1つずつ読み、その単位から語句や節を削除して、短くできるかどうかを調べる。削除するのは、次の語句である。

- 同じ文の前半や、直前の文ですでに伝えた内容を、言い直している語句
- 「その下」「内容」「項目」「もの」のように、指す対象を具体的な名前で言えない語句
- 削除しても、読む人が理解と作業に困らない語句

削除するだけで、言い換えはしない。文末だけは、削除に合わせて整える。削除できる語句がなければ、その単位は答えに含めない。迷う場合は含めない。

- cuts：短くできる単位の一覧。id は番号、short は削除後の文（単位の全体を削除する場合は空文字）、removed は削除した語句、why は削除しても困らない理由を1文で"""
SCHEMA = roles.obj({"cuts": {"type": "array", "items": roles.obj({"id": {"type": "integer"}, "short": roles.STR, "removed": roles.STR, "why": roles.STR})}})


def run(tag, items, models=('opus', 'fable')):
    jobs, keys, us = [], [], {}
    for k, p in items.items():
        d = S / 'k4/mat6' / tag / k
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
        us[k] = k3.units(Path(p).read_text(encoding='utf-8'))
        (d / 'units.md').write_text(k3.units_md(us[k]), encoding='utf-8')
        for m in models:
            jobs.append((PROMPT, SCHEMA, str(d), m)); keys.append((k, m))
    res = roles.ask_many(jobs, workers=8)
    rows = []
    for (k, m), a in zip(keys, res):
        text = {i: s for i, _, s in us[k] if i}
        rows.append(dict(item=k, model=m, n=len(text), cuts=[dict(id=x['id'], unit=text.get(x['id'], '?'), short=x['short'], removed=x['removed'], why=x['why']) for x in (a or {}).get('cuts') or []]))
    return rows


if __name__ == '__main__':
    tag = sys.argv[1]
    items = dict(a.split('=', 1) for a in sys.argv[2:])
    rows = run(tag, items)
    Path(f'k6_{tag}.jsonl').write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in rows), encoding='utf-8')
    for r in rows:
        print('==', r['item'], r['model'], f"単位 {r['n']}、短くできる {len(r['cuts'])}")
        for x in r['cuts']:
            print(f"  [{x['id']}] {x['unit'][:90]}\n      → {x['short'][:90] or '（削除）'} | {x['why'][:80]}")
    print('cost', round(roles.spent(), 1))
