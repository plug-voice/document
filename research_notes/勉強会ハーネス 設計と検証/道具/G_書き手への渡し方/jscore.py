"""基準（依頼者が認めた章、依頼者が30点とした章）を渡して、章を採点する。使い方：jscore.py 出力.jsonl 名前=パス ..."""
import json, sys, shutil, itertools
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import roles, j2

def score(items, models=('opus', 'fable'), reps=1, tag='x'):
    S = Path('/tmp/claude-0/s/479490131189/scratchpad')
    mats = {}
    for k, p in items.items():
        d = S / 'jp/items_s' / tag / k
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
        (d / 'text.md').write_text(roles.clean(Path(p).read_text(encoding='utf-8')), encoding='utf-8')
        (d / 'good.md').write_text(roles.clean(j2.GOOD.read_text(encoding='utf-8')), encoding='utf-8')
        (d / 'bad.md').write_text(roles.clean(j2.BAD.read_text(encoding='utf-8')), encoding='utf-8')
        mats[k] = d
    jobs, keys = [], []
    for k, m, r in itertools.product(items, models, range(reps)):
        jobs.append((j2.PROMPT, j2.SCHEMA, str(mats[k]), m)); keys.append((k, m, r))
    res = roles.ask_many(jobs, workers=8)
    return [dict(item=k, model=m, rep=r, **(a or {'score': None})) for (k, m, r), a in zip(keys, res)]

if __name__ == '__main__':
    out = sys.argv[1]
    items = dict(a.split('=', 1) for a in sys.argv[2:])
    rows = score(items, tag=Path(out).stem)
    Path(out).write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in rows), encoding='utf-8')
    for k in items:
        print(f'{k:<18}' + '  '.join(f"{x['model']}: {x['score']}{'○' if x.get('closer') == 'good' else '×'}" for x in rows if x['item'] == k))
    print('cost', round(roles.spent(), 1))
