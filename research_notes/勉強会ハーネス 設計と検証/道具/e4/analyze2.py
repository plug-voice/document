import json, collections, sys
from pathlib import Path
J = Path('T1/_judge'); meta = json.load(open(J / 'pw_meta.json'))
W3 = ['w3_opus_a','w3_opus_b','w3_sonnet_a','w3_sonnet_b','w3_fable_a','w3_fable_b']
W2 = ['w2_opus','w2_opus_b','w2_opus_c','w2_sonnet','w2_sonnet_b','w2_sonnet_c','w2_fable','w2_fable_b','w2_fable_c']
info = json.load(open(J / 'info.json'))
for m in ('opus', 'sonnet'):
    win = collections.Counter(); tot = collections.Counter(); cell = collections.defaultdict(lambda: [0, 0])
    posA = 0; n = 0
    for mid, k in meta.items():
        a, b = k['A'], k['B']
        if not ((a in W3 and b in W2) or (a in W2 and b in W3)): continue
        p = J / f'pwout/{m}/{mid}.json'
        if not p.exists(): continue
        ch = json.load(open(p))['out']['choice']
        w, l = (a, b) if ch == 'A' else (b, a)
        win[w] += 1; tot[w] += 1; tot[l] += 1; n += 1; posA += ch == 'A'
        x3 = a if a in W3 else b; x2 = b if a in W3 else a
        mod3 = x3.split('_')[1]; mod2 = x2.split('_')[1]
        cell[(mod3, mod2)][0 if w == x3 else 1] += 1
    w3w = sum(win[x] for x in W3); print(f'\n審査役 {m}: 絞った決まり（W3）の勝ち {w3w}/{n} = {w3w/n:.0%}   先に置いた版（A）が選ばれた割合 {posA/n:.0%}')
    print('  W3 の書き手ごと（決まりなしの9本に対する勝ち）')
    for x in W3: print(f'    {x:12s} {win[x]}/{tot[x]}  画面{info[x]["chars_screen"]}字')
    print('  W2 の書き手ごと（絞った決まりの6本に対する勝ち）')
    for x in W2: print(f'    {x:12s} {win[x]}/{tot[x]}  画面{info[x]["chars_screen"]}字')
    print('  書き手のモデルどうし（W3 のモデル vs W2 のモデル：W3 の勝ち - W2 の勝ち）')
    for k in sorted(cell): print('   ', k, cell[k][0], '-', cell[k][1])
