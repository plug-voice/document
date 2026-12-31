#!/usr/bin/env python3
"""章の単位で、不合格の版と直した版を読み比べさせ、直した版を選ぶ割合を測る。"""
import json, os, sys, shutil, hashlib, collections
sys.path.insert(0, '/tmp/claude-0/s/479490131189/scratchpad/evalrun/tools')
os.environ.setdefault('ISO_TMP', '/tmp/claude-0/s/479490131189/scratchpad/isotmp')
import iso
D = '/tmp/claude-0/s/479490131189/scratchpad/evalrun/e2'
KEY = json.load(open('/tmp/claude-0/s/479490131189/scratchpad/evalrun/.k9f3/e2_key.json', encoding='utf-8'))
PROMPT = """あなたは、日本の組み込みソフトウェアの開発者です。開発の経験は長いですが、AI を使った開発は、これから学ぶところです。この資料の題材は、名前を聞いたことがある程度です。英語の技術文書を読むのには、時間がかかります。

material フォルダの A と B は、同じ勉強会の資料の、同じ部分の、2つの版です。どちらも、ファイル名の番号の順に、先頭から最後まで読んでください（index.md があれば、最初に読みます）。本文の「［図：img/〜.png］」は、そこに図が表示されるという印です。その画像ファイルを開いて、図として見てください。

初めて学ぶあなたにとって、どちらの版が、短い時間で要点がつかめて、読んでいて止まらないかを選んでください。次の点を見ます。
- 何が言いたいのかが、すぐにわかるか
- 話がつながっているか。なぜ今この話をしているのかがわかるか
- 日本語が自然か。言葉の意味がわかるか
- 図が、文より早く伝わるか
- 当たり前のことや、余計な補足が少ないか
長いほうが良い、短いほうが良い、という決め方はしないでください。あなたがこの題材をすでに知っていても、ページに書かれていることだけを手がかりにしてください。

choice には、良いほうを A か B で答えます。reason には、決め手を2文以内で書きます。worst_A と worst_B には、それぞれの版でいちばん悪い所を1つ、引用して書きます。"""
S = {"type": "object", "properties": {"choice": {"type": "string", "enum": ["A", "B"]}, "reason": {"type": "string"}, "worst_A": {"type": "string"}, "worst_B": {"type": "string"}}, "required": ["choice", "reason", "worst_A", "worst_B"]}
models = sys.argv[1].split(',')
inc = collections.defaultdict(dict)
for pk, v in KEY.items():
    if v['version'] in ('rejected', 'fixed'): inc[v['incident']][v['version']] = pk
jobs = []; meta = {}
os.makedirs(f'{D}/pwin', exist_ok=True)
for i, d in sorted(inc.items()):
    if len(d) < 2: continue
    for order in (0, 1):
        a, b = (d['rejected'], d['fixed']) if order == 0 else (d['fixed'], d['rejected'])
        mid = 'm' + hashlib.sha1(f'{i}{order}'.encode()).hexdigest()[:6]
        mdir = f'{D}/pwin/{mid}'
        if not os.path.exists(mdir):
            shutil.copytree(f'{D}/pk/{a}', mdir + '/A'); shutil.copytree(f'{D}/pk/{b}', mdir + '/B')
        meta[mid] = {'incident': i, 'A_is': 'rejected' if order == 0 else 'fixed'}
        for m in models:
            jobs.append({'id': f'{m}_{mid}', 'out': f'{D}/pwout/{m}/{mid}.json', 'prompt': PROMPT, 'schema': S, 'material': mdir, 'model': m})
if len(sys.argv) > 2 and sys.argv[2] == 'run':
    print(len(jobs), 'jobs'); iso.run_jobs(jobs, workers=8, log=f'{D}/log_pw.txt')
for m in models:
    st = collections.Counter(); per = collections.defaultdict(list)
    for mid, k in meta.items():
        p = f'{D}/pwout/{m}/{mid}.json'
        if not os.path.exists(p): continue
        ch = json.load(open(p, encoding='utf-8'))['out']['choice']
        pick = k['A_is'] if ch == 'A' else ('fixed' if k['A_is'] == 'rejected' else 'rejected')
        st[pick] += 1; per[k['incident']].append(pick)
    both = sum(1 for v in per.values() if v == ['fixed', 'fixed']); bothr = sum(1 for v in per.values() if v == ['rejected', 'rejected']); split = sum(1 for v in per.values() if len(v) == 2 and v[0] != v[1])
    print(f"{m}: 直した版を選ぶ {st['fixed']}/{st['fixed']+st['rejected']} | 出来事ごと：2回とも直した版 {both}、2回とも不合格の版 {bothr}、順番で割れた {split}")
    print('   不合格の版を選んだ出来事:', ', '.join(f"{i}({v.count('rejected')})" for i, v in sorted(per.items()) if 'rejected' in v))
