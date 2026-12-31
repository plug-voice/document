import os,re,json,hashlib,shutil,glob
E='/tmp/claude-0/s/479490131189/scratchpad/eval'
OUT='/tmp/claude-0/s/479490131189/scratchpad/evalrun/e2'
KEY='/tmp/claude-0/s/479490131189/scratchpad/evalrun/.k9f3'
os.makedirs(KEY,exist_ok=True)
if os.path.exists(OUT+'/pk'): shutil.rmtree(OUT+'/pk')
os.makedirs(OUT+'/pk')
def h(s): return hashlib.sha1(('e2k'+s).encode()).hexdigest()[:7]
key={}
inc=sorted(d for d in os.listdir(E+'/chapters') if os.path.isdir(E+'/chapters/'+d))
def strip_md(t):
    # 読む人が画面で見るものに近づける：図は画像の場所だけを示し、alt（図の説明文）は見せない
    def pic(m):
        src=re.search(r'<img[^>]*src="([^"]+)"',m.group(0))
        return '［図：'+src.group(1).replace('../','')+'］' if src else ''
    t=re.sub(r'<picture>.*?</picture>',pic,t,flags=re.S)
    t=re.sub(r'<img[^>]*src="([^"]+)"[^>]*>',lambda m:'［図：'+m.group(1).replace('../','')+'］',t)
    t=re.sub(r'!\[[^\]]*\]\(([^)\s]+)[^)]*\)',lambda m:'［図：'+m.group(1).replace('../','')+'］',t)
    t=re.sub(r'^\s*</?div[^>]*>\s*$','',t,flags=re.M)
    t=re.sub(r'^\[\^[^\]]+\]:.*$','',t,flags=re.M)   # 脚注の定義
    t=re.sub(r'\[\^[^\]]+\]','',t)                     # 脚注の番号
    t=re.sub(r'\n{3,}','\n\n',t)
    return t
for d in inc:
    for ver in ('rejected','fixed'):
        src=f'{E}/chapters/{d}/{ver}/docs'
        if not os.path.isdir(src): continue
        pk='k'+h(d+ver)
        dst=f'{OUT}/pk/{pk}'
        os.makedirs(dst+'/img',exist_ok=True)
        mds=sorted(f for f in os.listdir(src) if f.endswith('.md'))
        used=set()
        for f in mds:
            t=open(f'{src}/{f}',encoding='utf-8').read()
            t=strip_md(t)
            for m in re.findall(r'［図：([^］]+)］',t):
                used.add(m.split('img/')[-1])
            open(f'{dst}/{f}','w',encoding='utf-8').write(t)
        n=0
        for u in sorted(used):
            if u.endswith('-narrow.png'): continue
            p=f'{src}/img/{u}'
            if os.path.exists(p):
                os.makedirs(os.path.dirname(f'{dst}/img/{u}'),exist_ok=True)
                shutil.copy(p,f'{dst}/img/{u}'); n+=1
        chars=sum(len(open(f'{dst}/{f}',encoding='utf-8').read()) for f in mds)
        key[pk]={'incident':d,'version':ver,'mds':mds,'imgs':n,'chars':chars}
# 依頼者が良いと言った記録のある節（誤って指摘する数を測る）
ex=[]
for p in glob.glob(E+'/exemplars/candidates/*/*.md'):
    t=open(p,encoding='utf-8').read()
    m=re.search(r'^evidence:\s*(\S+)',t,re.M)
    if not m or m.group(1)!='user_said_good': continue
    i=re.search(r'^id:\s*(\S+)',t,re.M).group(1)
    body=re.search(r'<!-- exemplar:begin -->\s*~{3,}markdown\n(.*?)\n~{3,}\s*<!-- exemplar:end -->',t,re.S)
    if not body: print('no body',p); continue
    pk='k'+h('ex'+i)
    dst=f'{OUT}/pk/{pk}'; os.makedirs(dst+'/img',exist_ok=True)
    b=strip_md(body.group(1))
    # 画像：候補フォルダにある <id>_<name>.png を img/<name>.png として置く（before は除く）
    n=0
    for ip in glob.glob(os.path.dirname(p)+f'/{i}_*.png'):
        name=os.path.basename(ip)[len(i)+1:]
        if name.startswith('before'): continue
        shutil.copy(ip,f'{dst}/img/{name}'); n+=1
    open(f'{dst}/01-section.md','w',encoding='utf-8').write(b)
    key[pk]={'incident':'ex-'+i,'version':'approved','mds':['01-section.md'],'imgs':n,'chars':len(b)}
json.dump(key,open(KEY+'/e2_key.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(key),'packages')
for k,v in sorted(key.items(),key=lambda x:(x[1]['incident'],x[1]['version'])):
    print(k,v['incident'],v['version'],len(v['mds']),'md',v['imgs'],'img',v['chars'])
