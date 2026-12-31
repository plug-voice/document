import json,glob,os,collections,sys
D='/tmp/claude-0/s/479490131189/scratchpad/evalrun/e1'
KEY=json.load(open('/tmp/claude-0/s/479490131189/scratchpad/evalrun/.k9f3/e1_key.json',encoding='utf-8'))
def load(cond):
    res={}
    for f in sorted(glob.glob(f'{D}/out/{cond}/*.json')):
        try: d=json.load(open(f,encoding='utf-8'))
        except Exception as e: print('bad',f,e); continue
        for x in d:
            if isinstance(x,dict) and 'item' in x: res[x['item']]=x
    return res
nunits={}
for f in glob.glob(f'{D}/batches/ed_*.json'):
    for x in json.load(open(f,encoding='utf-8')): nunits[x['item']]=len(x['sentences'])
def pct(a,b): return f'{(100*a/b if b else 0):5.1f}% ({a}/{b})'
def ed(cond,filt=lambda k:True,label=''):
    r=load(cond)
    st=collections.Counter()
    for it,x in r.items():
        k=KEY.get(it)
        if not k or 'target' not in k or not filt(k): continue
        fl=set(int(y['n']) for y in x.get('flagged',[]) if str(y.get('n','')).isdigit() or isinstance(y.get('n'),int))
        reg=k.get('reg',False)
        side=k['side']
        grp=('reg_' if reg else '')+side
        st[grp+'_n']+=1
        if k['target'] in fl: st[grp+'_hit']+=1
        others=nunits.get(it,1)-1
        st[grp+'_oth']+=others
        st[grp+'_othflag']+=len([n for n in fl if n!=k['target']])
    return st
def show_ed(cond,filt=lambda k:True,label=''):
    st=ed(cond,filt)
    if not st: return
    b=st['before_hit']/max(1,st['before_n']); a=st['after_hit']/max(1,st['after_n'])
    print(f"{cond:11s} {label:14s} 前の文を指摘 {pct(st['before_hit'],st['before_n'])} | 後の文を指摘 {pct(st['after_hit'],st['after_n'])} | 差 {100*(b-a):5.1f} | 直していない文 {pct(st['before_othflag']+st['after_othflag'],st['before_oth']+st['after_oth'])} | 逆向き：悪くなる前 {pct(st['reg_before_hit'],st['reg_before_n'])} 悪くなった後 {pct(st['reg_after_hit'],st['reg_after_n'])}")
conds=sorted(os.path.basename(p) for p in glob.glob(f'{D}/out/ed*'))
print('== 編集役：全体（dev+test）')
for c in conds: show_ed(c)
print('== test だけ（llm-study、spec-kit-study）')
for c in conds: show_ed(c,lambda k:k['split']=='test' ,'test')
print('== 依頼者の指摘で直した組だけ')
for c in conds: show_ed(c,lambda k:k['trigger'] in('user_feedback','regression'),'user_feedback')
print('== 今も残っている直しだけ')
for c in conds: show_ed(c,lambda k:k.get('survives') is True,'survives')
print('== 直しの種類ごと（前を指摘 − 後を指摘）')
for op in 'ABCDEF':
    line=f'  {op}: '
    for c in conds:
        st=ed(c,lambda k:op in (k.get('ops') or []) and not k.get('reg'))
        if st['before_n']: line+=f"{c} {100*st['before_hit']/st['before_n']:.0f}/{100*st['after_hit']/max(1,st['after_n']):.0f} (n={st['before_n']})  "
    print(line)
# 対比較
def pw(cond,filt=lambda k:True):
    r=load(cond); st=collections.Counter(); byp=collections.defaultdict(list)
    for it,x in r.items():
        k=KEY.get(it)
        if not k or 'A_is' not in k: continue
        ch=x.get('choice')
        pick=None
        if ch=='A': pick=k['A_is']
        elif ch=='B': pick='after' if k['A_is']=='before' else 'before'
        else: pick='same'
        byp[(k['pid'],k['reg'])].append(pick)
    for (pid,reg),v in byp.items():
        g='reg' if reg else 'norm'
        for p in v:
            st[g+'_n']+=1; st[g+'_'+p]+=1
        if len(v)==2:
            st[g+'_pairs']+=1
            if v[0]==v[1]: st[g+'_consistent']+=1
            if v[0]==v[1]=='after': st[g+'_both_after']+=1
            if v[0]==v[1]=='before': st[g+'_both_before']+=1
    return st
print('== 2つを比べる役')
for c in sorted(os.path.basename(p) for p in glob.glob(f'{D}/out/pw*')):
    st=pw(c)
    print(f"{c:11s} 直した後を選ぶ {pct(st['norm_after'],st['norm_n'])} 前 {pct(st['norm_before'],st['norm_n'])} 同じ {pct(st['norm_same'],st['norm_n'])} | 順を入れ替えても同じ {pct(st['norm_consistent'],st['norm_pairs'])} 2回とも後 {pct(st['norm_both_after'],st['norm_pairs'])} 2回とも前 {pct(st['norm_both_before'],st['norm_pairs'])} | 逆向き（前が良い）：前を選ぶ {pct(st['reg_before'],st['reg_n'])} 後 {pct(st['reg_after'],st['reg_n'])}")
