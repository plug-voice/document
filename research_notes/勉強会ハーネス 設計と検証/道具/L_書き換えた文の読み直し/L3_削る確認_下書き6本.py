import json, sys, tempfile, shutil
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import gate, roles
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
files = {}
for n in ('opus', 'fable'):
    src = S / f'e2e/t1v3b_{n}/repo/spec-kit-study'
    run = sorted((src / '.draft').glob('run-*'))[-1]
    for c in sorted((run / 'candidates').iterdir()):
        files[f'{n}_{c.name}'] = c / 'docs/13-templates.md'
jobs, keys, us = [], [], {}
for k, p in files.items():
    us[k] = gate.units(p.read_text(encoding='utf-8'))
    d = Path(tempfile.mkdtemp(prefix='k6c_')); (d / 'units.md').write_text(gate._units_md(us[k]), encoding='utf-8')
    for m in ('opus', 'fable'):
        for rep in (0, 1):
            jobs.append((gate.CUTS, gate.CUTS_SCHEMA, str(d), m)); keys.append((k, m, rep))
res = roles.ask_many(jobs, workers=8)
out = {}
for (k, m, rep), a in zip(keys, res):
    byid = {i: (kind, s) for i, kind, s in us[k] if i}
    for c in (a or {}).get('cuts') or []:
        if c['id'] in byid and gate._only_deletes(byid[c['id']][1], c['short'].strip(), byid[c['id']][0]):
            out.setdefault(k, {}).setdefault(c['id'], []).append((m, rep, c['short']))
json.dump({k: {str(i): v for i, v in d.items()} for k, d in out.items()}, open('k6c.json', 'w'), ensure_ascii=False)
for k in files:
    byid = {i: s for i, kind, s in us[k] if i}
    print('==', k, '単位', len(byid))
    for i, v in sorted(out.get(k, {}).items()):
        ms = sorted(set(m for m, _, _ in v))
        print(f"  [{i}] 票 {len(v)}/4 {'+'.join(ms)} | {byid[i][:75]}\n        → {max((s for _, _, s in v), key=len)[:75] or '（削除）'}")
print('cost', round(roles.spent(), 1))
