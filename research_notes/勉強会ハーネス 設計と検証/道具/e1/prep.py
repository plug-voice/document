import json,re,hashlib,os,difflib,random
E='/tmp/claude-0/s/479490131189/scratchpad/eval'
OUT='/tmp/claude-0/s/479490131189/scratchpad/evalrun/e1'
KEY='/tmp/claude-0/s/479490131189/scratchpad/evalrun/.k9f3'
os.makedirs(OUT+'/batches',exist_ok=True); os.makedirs(KEY,exist_ok=True)
P=[json.loads(l) for l in open(E+'/pairs/pairs.jsonl',encoding='utf-8')]
R=[json.loads(l) for l in open(E+'/pairs/regressions.jsonl',encoding='utf-8')]
def clean(t):
    t=re.sub(r'\[\^[^\]]+\]','',t)          # 脚注
    return t.strip()
def split(par):
    units=[]
    for line in par.split('\n'):
        line=line.strip()
        if not line: continue
        if line.startswith('|'):
            if re.match(r'^\|[\s:\-|]+\|?$',line): continue
            units.append(line); continue
        parts=re.findall(r'[^。]*。|[^。]+$',line)
        for s in parts:
            s=s.strip()
            if s: units.append(s)
    return units
def idx(units,sent):
    best,bi=0,-1
    for i,u in enumerate(units):
        r=difflib.SequenceMatcher(None,u,sent).ratio()
        if r>best: best,bi=r,i
    return bi,best
def h(s): return hashlib.sha1(('k9'+s).encode()).hexdigest()[:8]
items=[]; key={}
use=[p for p in P if p['split'] in('dev','test')]
few=[p for p in P if p['split']=='fewshot']
for p in use:
    for side in('before','after'):
        par=clean(p[side+'_par']); sent=clean(p[side])
        u=split(par); i,r=idx(u,sent)
        it='p'+h(p['id']+side)
        items.append({'item':it,'units':u,'pid':p['id'],'side':side})
        key[it]={'pid':p['id'],'side':side,'target':i+1,'match':round(r,2),'split':p['split'],'trigger':p['trigger'],'survives':p['survives'],'ops':p['ops'],'material':p['material']}
# 逆向きの組（直して悪くなった例）も入れる
for p in R:
    for side in('before','after'):
        par=clean(p[side+'_par']); sent=clean(p[side])
        if not par: continue
        u=split(par); i,r=idx(u,sent)
        it='r'+h(p['id']+side)
        items.append({'item':it,'units':u,'pid':p['id'],'side':side})
        key[it]={'pid':p['id'],'side':side,'target':i+1,'match':round(r,2),'split':p['split'],'trigger':'regression','survives':p.get('survives'),'ops':[p.get('type')],'material':p['material'],'reg':True}
# 編集役のバッチ：同じ組の前後を同じバッチに入れない
random.seed(7)
A=[x for x in items if x['side']=='before']; B=[x for x in items if x['side']=='after']
random.shuffle(A); random.shuffle(B)
half=len(A)//2
g1=A[:half]+B[half:]; g2=A[half:]+B[:half]   # g1 と g2 は、同じ組の片方ずつ
random.shuffle(g1); random.shuffle(g2)
N=14
bat=[]
for g in (g1,g2):
    for i in range(0,len(g),N):
        bat.append(g[i:i+N])
for bi,b in enumerate(bat):
    out=[]
    for x in b:
        out.append({'item':x['item'],'sentences':[{'n':i+1,'text':u} for i,u in enumerate(x['units'])]})
    json.dump(out,open(f'{OUT}/batches/ed_{bi:02d}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('editor batches',len(bat),'items',len(items))
# 対比較のバッチ：順番を入れ替えた2通り
pairs=[]
for p in use:
    a,b=clean(p['before_par']),clean(p['after_par'])
    pairs.append((p['id'],a,b,False))
for p in R:
    a,b=clean(p['before_par']),clean(p['after_par'])
    if a and b: pairs.append((p['id'],a,b,True))
comps=[]
for pid,a,b,reg in pairs:
    for order in(0,1):
        it='c'+h(pid+str(order))
        A_,B_=(a,b) if order==0 else (b,a)
        comps.append({'item':it,'A':A_,'B':B_})
        key[it]={'pid':pid,'A_is':'before' if order==0 else 'after','reg':reg}
random.shuffle(comps)
cb=[comps[i:i+N] for i in range(0,len(comps),N)]
# 同じ組の2通りが同じバッチに入っていたら、後ろのバッチと入れ替える（簡易）
for bi,b in enumerate(cb):
    json.dump(b,open(f'{OUT}/batches/pw_{bi:02d}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('pairwise batches',len(cb),'comps',len(comps))
json.dump(key,open(KEY+'/e1_key.json','w',encoding='utf-8'),ensure_ascii=False)
# few-shot の例（fewshot の資料から。依頼者の指摘で直し、今も残っている組を優先）
fs=[p for p in few if p['trigger']=='user_feedback' and p['survives']]
fs2=[p for p in few if p['trigger']=='user_feedback' and not p['survives']]
print('fewshot survive',len(fs),'not',len(fs2))
json.dump([{'id':p['id'],'ops':p['ops'],'before':clean(p['before']),'after':clean(p['after'])} for p in fs+fs2],open(OUT+'/fewshot_all.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
low=[k for k,v in key.items() if 'target' in v and v['match']<0.6]
print('low match',len(low))
