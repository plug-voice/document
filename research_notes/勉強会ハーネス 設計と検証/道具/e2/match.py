#!/usr/bin/env python3
"""読み手の指摘が、依頼者の指摘と合うかを、別の判定役（Opus）に判定させる。"""
import json, os, sys, glob, hashlib, shutil, collections
sys.path.insert(0, '/tmp/claude-0/s/479490131189/scratchpad/evalrun/tools')
os.environ.setdefault('ISO_TMP', '/tmp/claude-0/s/479490131189/scratchpad/isotmp')
import iso
D = '/tmp/claude-0/s/479490131189/scratchpad/evalrun/e2'
E = '/tmp/claude-0/s/479490131189/scratchpad/eval/chapters'
KEY = json.load(open('/tmp/claude-0/s/479490131189/scratchpad/evalrun/.k9f3/e2_key.json', encoding='utf-8'))
CONFS = sys.argv[1].split(',')
TAG = os.environ.get('MTAG', '')

def flat(conf, o):
    L = []
    if conf.startswith('RA'):
        for x in o.get('issues', []):
            L.append(f"- [{x.get('kind')}・{x.get('severity')}] {x.get('file')} › {x.get('where')}｜「{x.get('quote','')[:160]}」｜{x.get('what')}")
    elif conf.startswith('RB'):
        for s in o.get('sections', []):
            w = f"{s.get('file')} › {s.get('heading')}"
            if s.get('point', '').strip() in ('ない', '「ない」', ''):
                L.append(f"- [言いたいこと] {w}｜この節の言いたいことを表す1文がない")
            for t in s.get('unknown_terms', []):
                L.append(f"- [言葉] {w}｜「{t}」｜ここまでに日本語の説明がない")
            if s.get('link') == 'わからない':
                L.append(f"- [つながり] {w}｜{s.get('link_why','')}")
            for f in s.get('figures', []):
                if 'わからない' in f.get('says', '') or f.get('unclear_words'):
                    L.append(f"- [図] {w}｜{f.get('img')}｜{f.get('says')}｜わからない言葉：{'、'.join(f.get('unclear_words', []))}")
            for q in s.get('stuck', []):
                L.append(f"- [文] {w}｜「{q.get('quote','')[:160]}」｜{q.get('why')}")
    elif conf.startswith('RS'):
        for x in o.get('issues', []):
            L.append(f"- [{x.get('kind')}] {x.get('where')}｜{x.get('what')}")
    elif conf.startswith('RC'):
        for a in o.get('answers', []):
            if a.get('status') != 'ある':
                L.append(f"- [問いの答えが{a.get('status')}] 問い：{a.get('q')}")
        for q in o.get('open_questions', []):
            L.append(f"- [読んで生まれた疑問] {q.get('where')}｜{q.get('q')}")
    return L

PROMPT = """勉強会の資料のある章について、資料の持ち主（依頼者）が、過去に「ここが悪い」と指摘しました。その内容が、material/case.md の「依頼者の言葉」と「fixed までに変わったこと」に書かれています。

material/findings/ には、別の読み手たちが、その章の「指摘の前の版」か「直した後の版」のどちらかを読んで挙げた、つまずいた箇所の一覧が、複数入っています。どちらの版を読んだものかは、伏せてあります。

material/findings/ の全部のファイルについて、依頼者が指摘した問題を、その読み手が挙げているかを判定してください。
- yes：依頼者が指摘した問題と、同じ場所の、同じ種類の問題を挙げている。依頼者の指摘が章全体に向いたもの（例：「日本語が不自然」「ストーリー性がない」）のときは、その種類の問題を、具体的な箇所とともに2つ以上挙げている
- partial：近い問題を挙げているが、場所か種類のどちらかが違う。または、全体への指摘に対して、1つだけ挙げている
- no：挙げていない

依頼者の言葉が複数あるときは、どれか1つにでも当てはまれば、その判定にします。hit_which に、当てはまった言葉の番号を書きます。判定は、一覧に書かれていることだけで行ってください。「この読み手なら気づいたはずだ」という推測はしません。evidence には、当てはまる項目を一覧からそのまま引用します（なければ空）。"""
S = lambda p, r: {"type": "object", "properties": p, "required": r}
SCHEMA = S({"results": {"type": "array", "items": S({"file": {"type": "string"}, "verdict": {"type": "string", "enum": ["yes", "partial", "no"]}, "hit_which": {"type": "array", "items": {"type": "integer"}}, "evidence": {"type": "string"}}, ["file", "verdict", "evidence"])}}, ["results"])

inc = sorted({v['incident'] for v in KEY.values() if not v['incident'].startswith('ex-') and 'misread' not in v['incident']})
os.makedirs(f'{D}/match{TAG}/in', exist_ok=True); os.makedirs(f'{D}/match{TAG}/out', exist_ok=True)
mapk = {}; counts = {}
jobs = []
for i in inc:
    mdir = f'{D}/match{TAG}/in/{i}'
    if os.path.exists(mdir): shutil.rmtree(mdir)
    os.makedirs(mdir + '/findings')
    shutil.copy(f'{E}/{i}/case.md', mdir + '/case.md')
    n = 0
    for pk, v in KEY.items():
        if v['incident'] != i: continue
        for c in CONFS:
            p = f'{D}/out/{c}/{pk}.json'
            if not os.path.exists(p): continue
            o = json.load(open(p, encoding='utf-8'))['out']
            L = flat(c, o)
            name = 'f' + hashlib.sha1((c + pk).encode()).hexdigest()[:6] + '.md'
            open(f'{mdir}/findings/{name}', 'w', encoding='utf-8').write('\n'.join(L) if L else '（指摘なし）')
            mapk[f'{i}/{name}'] = {'conf': c, 'pk': pk, 'version': v['version'], 'n': len(L)}
            n += 1
    if n:
        jobs.append({'id': i, 'out': f'{D}/match{TAG}/out/{i}.json', 'prompt': PROMPT, 'schema': SCHEMA, 'material': mdir, 'model': 'opus'})
# 良いと言われた節：指摘の数だけ数える
for pk, v in KEY.items():
    if v['version'] != 'approved': continue
    for c in CONFS:
        p = f'{D}/out/{c}/{pk}.json'
        if os.path.exists(p):
            mapk[f"{v['incident']}/{c}"] = {'conf': c, 'pk': pk, 'version': 'approved', 'n': len(flat(c, json.load(open(p, encoding='utf-8'))['out']))}
json.dump(mapk, open(f'{D}/match{TAG}/map.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if len(sys.argv) > 2 and sys.argv[2] == 'run':
    for j in jobs:
        if os.path.exists(j['out']): os.remove(j['out'])
    print(len(jobs), 'match jobs'); iso.run_jobs(jobs, workers=6, log=f'{D}/log_match.txt')
# 集計
res = collections.defaultdict(lambda: collections.Counter()); per = collections.defaultdict(dict)
for i in inc:
    p = f'{D}/match{TAG}/out/{i}.json'
    if not os.path.exists(p): continue
    for r in json.load(open(p, encoding='utf-8'))['out']['results']:
        k = mapk.get(f"{i}/{os.path.basename(r['file'])}")
        if not k: continue
        res[(k['conf'], k['version'])][r['verdict']] += 1
        res[(k['conf'], k['version'])]['n'] += 1; res[(k['conf'], k['version'])]['items'] += k['n']
        per[i][(k['conf'], k['version'])] = r['verdict']
for k, v in mapk.items():
    if v['version'] == 'approved':
        res[(v['conf'], 'approved')]['n'] += 1; res[(v['conf'], 'approved')]['items'] += v['n']
print('条件       | 不合格の版：依頼者の指摘を挙げた（yes / partial / no）、指摘の数の平均 | 直した版：同じ問題をまだ挙げた、指摘の数の平均 | 良いと言われた節：指摘の数の平均')
for c in CONFS:
    a = res[(c, 'rejected')]; b = res[(c, 'fixed')]; g = res[(c, 'approved')]
    f = lambda x: f"{x['yes']}/{x['partial']}/{x['no']} (n={x['n']}) 平均 {x['items']/max(1,x['n']):.1f}件"
    print(f"{c:10s} | {f(a)} | {f(b)} | 平均 {g['items']/max(1,g['n']):.1f}件 (n={g['n']})")
if len(sys.argv) > 2 and sys.argv[-1] == 'detail':
    for i in inc:
        print(i, ' '.join(f"{c[:2]}{c.split('_')[1][0]}:{per[i].get((c,'rejected'),'-')[0]}/{per[i].get((c,'fixed'),'-')[0]}" for c in CONFS))
