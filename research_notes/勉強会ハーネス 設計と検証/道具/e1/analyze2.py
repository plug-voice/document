import json,glob,os,collections
exec(open('analyze.py',encoding='utf-8').read().split("conds=sorted")[0])
P={json.loads(l)['id']:json.loads(l) for l in open('/tmp/claude-0/s/479490131189/scratchpad/eval/pairs/pairs.jsonl',encoding='utf-8')}
def picks(cond):
    r=load(cond); byp=collections.defaultdict(list)
    for it,x in r.items():
        k=KEY.get(it)
        if not k or 'A_is' not in k: continue
        ch=x.get('choice')
        pick='same'
        if ch=='A': pick=k['A_is']
        elif ch=='B': pick='after' if k['A_is']=='before' else 'before'
        byp[k['pid']].append(pick)
    return byp
allp={c:picks(c) for c in ['pwA_opus','pwB_opus','pwA_sonnet','pwB_sonnet']}
def rate(c,filt):
    n=a=0
    for pid,v in allp[c].items():
        if pid not in P or not filt(P[pid]): continue
        for p in v:
            n+=1; a+=(p=='after')
    return f'{100*a/max(1,n):.0f}% (n={n//2})'
print('== 比べる役：直した後を選ぶ割合（組の種類ごと）')
subs=[('全体',lambda p:True),('依頼者の指摘',lambda p:p['trigger']=='user_feedback'),('AI が自分で直した',lambda p:p['trigger']!='user_feedback'),('今も残る',lambda p:p['survives']),('残っていない',lambda p:not p['survives']),('test',lambda p:p['split']=='test'),('dev',lambda p:p['split']=='dev')]+[(f'種類{op}',(lambda op:lambda p:op in p['ops'])(op)) for op in 'ABCDEF']
for name,f in subs:
    print(f'  {name:12s}', ' | '.join(f'{c} {rate(c,f)}' for c in allp))
# 4つの条件の多数決（8票）
n=a=t=0; dis=[]
for pid in P:
    v=[]
    for c in allp: v+=allp[c].get(pid,[])
    if len(v)<8: continue
    n+=1; s=sum(1 for p in v if p=='after')
    if s>4: a+=1
    elif s==4: t+=1
    if s<=2: dis.append((pid,s))
print(f'== 8票の多数決：後 {a}/{n}、同数 {t}、前 {n-a-t}')
print('== 8票のうち後が2票以下（評価役がそろって「前のほうが良い」とした組）', len(dis))
for pid,s in dis[:40]:
    p=P[pid]; print(f"  [{s}/8 {p['trigger']} surv={p['survives']} {p['ops']}] {p['before'][:90]} → {p['after'][:90]}")
# 編集役：2つのモデルが両方指摘
def flags(cond):
    r=load(cond); out={}
    for it,x in r.items():
        k=KEY.get(it)
        if not k or 'target' not in k: continue
        fl=set(int(y['n']) for y in x.get('flagged',[]) if isinstance(y.get('n'),int) or str(y.get('n','')).isdigit())
        out[it]=fl
    return out
F={c:flags(c) for c in ['edA_opus','edA_sonnet','edB_opus','edB_sonnet','edA_fable']}
def combo(cs,mode):
    st=collections.Counter()
    for it,k in KEY.items():
        if 'target' not in k or k.get('reg'): continue
        if any(it not in F[c] for c in cs): continue
        hit=[k['target'] in F[c][it] for c in cs]
        ok= all(hit) if mode=='and' else any(hit) if mode=='or' else sum(hit)>=2
        st[k['side']+'_n']+=1; st[k['side']+'_hit']+=ok
        oth=nunits.get(it,1)-1; st['oth']+=oth
        for n in range(1,nunits.get(it,1)+1):
            if n==k['target']: continue
            h=[n in F[c][it] for c in cs]
            st['othflag']+= (all(h) if mode=='and' else any(h) if mode=='or' else sum(h)>=2)
    return f"前 {100*st['before_hit']/max(1,st['before_n']):.0f}% 後 {100*st['after_hit']/max(1,st['after_n']):.0f}% 直していない文 {100*st['othflag']/max(1,st['oth']):.0f}% (n={st['before_n']})"
print('== 編集役の組み合わせ')
print('  opusA かつ sonnetA:',combo(['edA_opus','edA_sonnet'],'and'))
print('  opusA または sonnetA:',combo(['edA_opus','edA_sonnet'],'or'))
print('  opusA かつ opusB:',combo(['edA_opus','edB_opus'],'and'))
print('  opusA,opusB,sonnetA,sonnetB のうち2つ以上:',combo(['edA_opus','edB_opus','edA_sonnet','edB_sonnet'],'2of'))
print('  4つすべて:',combo(['edA_opus','edB_opus','edA_sonnet','edB_sonnet'],'and'))
