import json, sys, difflib
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import k4
R = Path('/tmp/claude-0/s/479490131189/scratchpad/e2e/t1v3b_opus/repo/spec-kit-study')
run = sorted((R / '.draft').glob('run-*'))[-1]
a = (run / 'candidates/c1/docs/13-templates.md').read_text(encoding='utf-8').splitlines()
b = (R / 'docs/13-templates.md').read_text(encoding='utf-8').splitlines()
items = []
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if tag == 'equal':
        continue
    x, y = '\n'.join(a[i1:i2]) or '（この行はない）', '\n'.join(b[j1:j2]) or '（この行はない）'
    head = next((l for l in reversed(a[:i1]) if l.startswith('#')), '')
    par = head + '\n\n' + '\n'.join(a[max(0, i1 - 2):i2 + 2])
    items.append(dict(key=f'h{i1}', x=x, y=y, par=par))
print(len(items), '件の書き換え')
res = k4.judge(items, tag='case', size=6)
Path('case.json').write_text(json.dumps({'items': items, 'res': res}, ensure_ascii=False), encoding='utf-8')
for it in items:
    v = res[it['key']]
    print('==', it['key'], '元', sum(x[2] == 'x' for x in v), '書き換え', sum(x[2] == 'y' for x in v), 'どちらも問題', sum(x[3] for x in v))
    print('  -', it['x'][:150].replace('\n', ' / ')); print('  +', it['y'][:150].replace('\n', ' / '))
    for x in v[:2]:
        print('    ', x[0], x[2], x[4][:110])
print('cost', round(k4.roles.spent(), 1))
