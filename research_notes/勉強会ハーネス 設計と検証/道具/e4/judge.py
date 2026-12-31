#!/usr/bin/env python3
"""書き比べの採点。
  judge.py <task> prep <候補...>   候補ごとに、資料のフォルダ、画面の画像、機械で数えられる値を作る
  judge.py <task> roles           編集役、読み手役、骨格の読み手役に読ませる
  judge.py <task> pw [models]     総当たりで読み比べさせる
  judge.py <task> report          集計
候補は、baseline か、e4/<task>/ の下の run 名。"""
import collections, hashlib, itertools, json, os, re, shutil, subprocess, sys
from pathlib import Path
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
SK = S / 'harness_v0/skill/study-material/scripts'
sys.path.insert(0, str(SK)); sys.path.insert(0, str(S / 'evalrun/tools'))
os.environ.setdefault('ISO_TMP', str(S / 'isotmp'))
import iso, roles, find_english, editor, reader  # noqa
sys.path.insert(0, str(S / 'evalrun/e2'))

task, cmd = sys.argv[1], sys.argv[2]
W = S / 'e4' / task
J = W / '_judge'
TARGET = {'T1': ['10-templates.md']}.get(task)
FOLDER = {'T1': 'spec-kit-study', 'T2': 'llm-study', 'T4': 'ai-driven-dev-study'}[task]

def blind(name):
    return 'c' + hashlib.sha1(f'{task}{name}v1'.encode()).hexdigest()[:6]

def material(name):
    """候補の資料フォルダ（mkdocs.yml と docs）を J/cand/<name>/ に作って返す。"""
    dst = J / 'cand' / name
    if dst.exists(): shutil.rmtree(dst)
    if name == 'baseline' and task == 'T1':
        shutil.copytree(S / 'eval/tasks/T1/inputs/previous_version/spec-kit-study', dst, ignore=shutil.ignore_patterns('sample', 'img-src'))
        b = S / 'eval/tasks/T1/baseline/docs'
        shutil.copy(b / '10-templates.md', dst / 'docs/10-templates.md')
        for p in (b / 'img').glob('*'):
            shutil.copy(p, dst / 'docs/img' / p.name)
        y = (dst / 'mkdocs.yml').read_text(encoding='utf-8')
        y = y.replace('  - 10. 拡張機能: 10-extensions.md', '  - 10. テンプレート: 10-templates.md\n  - 10x. 拡張機能: 10-extensions.md')
        (dst / 'mkdocs.yml').write_text(y, encoding='utf-8')
    elif name in ('baseline', 'after_feedback'):
        shutil.copytree(S / 'eval/tasks' / task / name, dst, ignore=shutil.ignore_patterns('sample', 'img-src', '.preview', 'site'))
    else:
        shutil.copytree(W / name / FOLDER, dst, ignore=shutil.ignore_patterns('sample', 'img-src', '.preview', 'site', 'design.md', 'premises.md'))
    # 図の部品と表の表示は、どの候補も同じ最新のものにそろえる
    (dst / 'docs/stylesheets').mkdir(exist_ok=True); (dst / 'docs/javascripts').mkdir(exist_ok=True)
    kit = 'harness_v0/figkit' if name.startswith('w5') else 'harness_v0/figkit_stable'
    shutil.copy(S / kit / 'fig.css', dst / 'docs/stylesheets/fig.css')
    shutil.copy(S / kit / 'fig.js', dst / 'docs/javascripts/fig.js')
    y = (dst / 'mkdocs.yml').read_text(encoding='utf-8')
    if 'stylesheets/fig.css' not in y:
        y = y.replace('  - stylesheets/extra.css\n', '  - stylesheets/extra.css\n  - stylesheets/fig.css\n')
    if 'javascripts/fig.js' not in y:
        y = y.replace('  - javascripts/extra.js\n', '  - javascripts/extra.js\n  - javascripts/fig.js\n') if 'javascripts/extra.js' in y else y + 'extra_javascript:\n  - javascripts/fig.js\n'
    if 'def_list' not in y:
        y = y.replace('markdown_extensions:\n', 'markdown_extensions:\n  - def_list\n')
    (dst / 'mkdocs.yml').write_text(y, encoding='utf-8')
    return dst

def body_chars(md):
    t = re.sub(r'```.*?```', '', md, flags=re.S)
    t = re.sub(r'<[^>]+>', '', t); t = re.sub(r'\[\^[^\]]+\]:.*', '', t)
    return len(re.sub(r'\s', '', t))

if cmd == 'prep':
    names = sys.argv[3:]
    J.mkdir(exist_ok=True)
    info = json.load(open(J / 'info.json')) if (J / 'info.json').exists() else {}
    for n in names:
        m = material(n)
        site = J / 'site' / n; shots = J / 'shots' / n
        shutil.rmtree(site, ignore_errors=True); shutil.rmtree(shots, ignore_errors=True)
        r = subprocess.run(['mkdocs', 'build', '-q', '-f', str(m / 'mkdocs.yml'), '-d', str(site)], capture_output=True, text=True, env={**os.environ, 'NO_MKDOCS_2_WARNING': '1'})
        pages = [t.replace('.md', '.html') for t in TARGET] if TARGET else []
        r2 = subprocess.run(['node', str(SK / 'shots.js'), str(site), str(shots)] + pages, capture_output=True, text=True)
        rep = json.load(open(shots / 'report.json')) if (shots / 'report.json').exists() else []
        files = TARGET or sorted(p.name for p in (m / 'docs').glob('*.md') if p.name != 'index.md')
        eng = [x for x in find_english.scan(m) if any(str(x[0]).endswith(f) for f in files)]
        md = '\n'.join((m / 'docs' / f).read_text(encoding='utf-8') for f in files)
        info[n] = {
            'blind': blind(n), 'build': r.returncode, 'files': files,
            'chars_body': body_chars(md), 'chars_screen': sum(p['chars'] for p in rep if p['page'].replace('.html', '.md') in files),
            'tiles': sum(len(p.get('tiles', [])) for p in rep if p['page'].replace('.html', '.md') in files),
            'english': collections.Counter(x[2].split('（')[0] for x in eng),
            'english_n': len(eng),
            'figs': dict(collections.Counter(re.findall(r'class="fig (fig-[a-z]+)', md))),
            'mermaid': md.count('```mermaid'), 'img': len(re.findall(r'<img|!\[', md)),
            'tables': len(re.findall(r'^\|\s*-{3}', md, flags=re.M)), 'code': md.count('```') // 2,
            'h2': len(re.findall(r'^## ', md, flags=re.M)), 'h3': len(re.findall(r'^### ', md, flags=re.M)),
            'overflow': sum(len(p['overflow']) for p in rep), 'code_scroll': sum(p['code_scroll'] for p in rep), 'small_text': sum(len(p['small_text']) for p in rep),
        }
        # 役に渡す束（図の alt を除いた Markdown と画像）
        pk = J / 'pk' / blind(n)
        shutil.rmtree(pk, ignore_errors=True)
        roles.package(m / 'docs', pk)
        print(n, json.dumps(info[n], ensure_ascii=False))
    json.dump(info, open(J / 'info.json', 'w'), ensure_ascii=False, indent=1)

elif cmd == 'roles':
    info = json.load(open(J / 'info.json'))
    import skeleton_lib
    jobs = []
    for n, v in info.items():
        pk = J / 'pk' / v['blind']
        for f in v['files']:
            jobs.append({'id': f'ed_{n}_{f}', 'out': str(J / 'out/editor' / f"{v['blind']}__{f}.json"), 'prompt': editor.PROMPT.format(name=f), 'schema': editor.SCHEMA, 'material': str(pk), 'model': 'opus'})
        scope = ("今回読むのは「" + "」「".join(v['files']) + "」です。先頭から最後まで読んでください。ほかの章は、前に読んだ章として、必要なときだけ参照します。") if TARGET else "index.md から、ファイル名の番号の順に、先頭から最後まで読んでください。"
        for m in ('sonnet', 'opus'):
            jobs.append({'id': f'rd_{m}_{n}', 'out': str(J / f'out/reader_{m}' / f"{v['blind']}.json"), 'prompt': reader.PROMPT.format(scope=scope), 'schema': reader.SCHEMA, 'material': str(pk), 'model': m})
        sk = '\n\n'.join(skeleton_lib.skeleton((pk / f).read_text(encoding='utf-8')) for f in v['files'])
        jobs.append({'id': f'sk_{n}', 'out': str(J / 'out/skeleton' / f"{v['blind']}.json"), 'prompt': skeleton_lib.PROMPT.replace('__SKELETON__', sk), 'schema': skeleton_lib.S, 'model': 'opus', 'tools': ''})
    print(len(jobs), 'jobs'); iso.run_jobs(jobs, workers=8, log=str(J / 'log_roles.txt'))

elif cmd in ('pw', 'pwx'):
    info = json.load(open(J / 'info.json'))
    models = (sys.argv[3] if len(sys.argv) > 3 else 'opus,sonnet').split(',')
    only = sys.argv[4].split(',') if len(sys.argv) > 4 and cmd == 'pw' else list(info)
    from pairwise_lib import PROMPT as PW, S as PWS
    scope = f"\n\n読み比べるのは、A と B のそれぞれの「{'」「'.join(TARGET)}」です。ほかの章は、A と B で同じ内容で、前に読んだ章として必要なときだけ参照します。`<div class=\"fig …\">` で囲まれた箇条書きや表は、画面では、箱と矢印の図として表示されます。" if TARGET else "\n\n`<div class=\"fig …\">` で囲まれた箇条書きや表は、画面では、箱と矢印の図として表示されます。"
    jobs = []; meta = {}
    if cmd == 'pwx':
        ga, gb = sys.argv[4].split(','), sys.argv[5].split(',')
        pairs = [(a, b) for a in ga for b in gb if a != b]
    else:
        pairs = list(itertools.combinations([n for n in info if n in only], 2))
    for a, b in pairs:
        for order in (0, 1):
            x, y = (a, b) if order == 0 else (b, a)
            mid = 'p' + hashlib.sha1(f'{task}{x}{y}'.encode()).hexdigest()[:7]
            mdir = J / 'pwin' / mid
            if not mdir.exists():
                shutil.copytree(J / 'pk' / info[x]['blind'], mdir / 'A'); shutil.copytree(J / 'pk' / info[y]['blind'], mdir / 'B')
            meta[mid] = {'A': x, 'B': y}
            for m in models:
                jobs.append({'id': f'{m}_{mid}', 'out': str(J / f'pwout/{m}/{mid}.json'), 'prompt': PW + scope, 'schema': PWS, 'material': str(mdir), 'model': m})
    old = json.load(open(J / 'pw_meta.json')) if (J / 'pw_meta.json').exists() else {}
    old.update(meta); json.dump(old, open(J / 'pw_meta.json', 'w'), ensure_ascii=False, indent=1)
    print(len(jobs), 'jobs'); iso.run_jobs(jobs, workers=8, log=str(J / 'log_pw.txt'))

elif cmd == 'pwi':
    # 画面の画像で読み比べる： judge.py <task> pwi <models> <組A> <組B>
    models = sys.argv[3].split(','); ga, gb = sys.argv[4].split(','), sys.argv[5].split(',')
    PWI = """あなたは、日本の組み込みソフトウェアの開発者です。開発の経験は長いですが、AI を使った開発は、これから学ぶところです。この資料の題材は、名前を聞いたことがある程度です。英語の技術文書を読むのには、時間がかかります。

material フォルダの A と B には、同じ勉強会の資料の2つの版を、画面に表示したときの画像が入っています。A と B のそれぞれについて、ファイル名の順（index が最初、次に 01、02、…。同じページは .01、.02 の順）に、すべての画像を開いて、先頭から最後まで読んでください。画像は飛ばさないでください。__SCOPE__

初めて学ぶあなたにとって、どちらの版が、短い時間で要点がつかめて、読んでいて止まらないかを選んでください。次の点を見ます。
- 何が言いたいのかが、すぐにわかるか
- 話がつながっているか。なぜ今この話をしているのかがわかるか
- 日本語が自然か。言葉の意味がわかるか
- 図が、文より早く伝わるか
- 当たり前のことや、余計な補足が少ないか
長いほうが良い、短いほうが良い、という決め方はしないでください。あなたがこの題材をすでに知っていても、ページに書かれていることだけを手がかりにしてください。

choice には、良いほうを A か B で答えます。reason には、決め手を2文以内で書きます。worst_A と worst_B には、それぞれの版でいちばん悪い所を1つ、引用して書きます。"""
    from pairwise_lib import S as PWS
    scope = f"読み比べるのは、「{'」「'.join(t[:-3] for t in TARGET)}」のページです。" if TARGET else ''
    pages = [t.replace('.md', '.html') for t in TARGET] if TARGET else []
    for n in set(ga + gb):
        if not (J / 'pki' / n).exists():
            subprocess.run(['node', str(S / 'e4/imgpk.js'), str(J / 'site' / n), str(J / 'pki' / n)] + pages, check=True)
    jobs = []; meta = json.load(open(J / 'pwi_meta.json')) if (J / 'pwi_meta.json').exists() else {}
    for a in ga:
        for b in gb:
            if a == b: continue
            for x, y in ((a, b), (b, a)):
                mid = 'i' + hashlib.sha1(f'{task}{x}{y}'.encode()).hexdigest()[:7]
                mdir = J / 'pwiin' / mid
                if not mdir.exists():
                    shutil.copytree(J / 'pki' / x, mdir / 'A'); shutil.copytree(J / 'pki' / y, mdir / 'B')
                meta[mid] = {'A': x, 'B': y}
                for m in models:
                    jobs.append({'id': f'{m}_{mid}', 'out': str(J / f'pwiout/{m}/{mid}.json'), 'prompt': PWI.replace('__SCOPE__', scope), 'schema': PWS, 'material': str(mdir), 'model': m})
    json.dump(meta, open(J / 'pwi_meta.json', 'w'), ensure_ascii=False, indent=1)
    print(len(jobs), 'jobs'); iso.run_jobs(jobs, workers=8, log=str(J / 'log_pwi.txt'))

elif cmd == 'reporti':
    meta = json.load(open(J / 'pwi_meta.json'))
    for m in sorted(p.name for p in (J / 'pwiout').glob('*')):
        win = collections.Counter(); tot = collections.Counter(); h2h = collections.defaultdict(lambda: [0, 0])
        for mid, k in meta.items():
            p = J / f'pwiout/{m}/{mid}.json'
            if not p.exists(): continue
            ch = json.load(open(p))['out']['choice']
            w, l = (k['A'], k['B']) if ch == 'A' else (k['B'], k['A'])
            win[w] += 1; tot[w] += 1; tot[l] += 1
            key = tuple(sorted([k['A'], k['B']])); h2h[key][0 if w == key[0] else 1] += 1
        print(f"\n画面の画像での読み比べ（{m}）：勝ち数／対戦数")
        for n in sorted(tot, key=lambda x: -win[x] / max(1, tot[x])): print(f"  {n:16s} {win[n]}/{tot[n]}")
        for k, v in sorted(h2h.items()): print('   ', k[0], v[0], '-', v[1], k[1])

elif cmd == 'report':
    info = json.load(open(J / 'info.json'))
    rows = []
    for n, v in info.items():
        b = v['blind']; r = {'name': n}
        ed = 0
        for f in v['files']:
            p = J / 'out/editor' / f"{b}__{f}.json"
            if p.exists(): ed += len(json.load(open(p))['out']['flagged'])
        r['編集役'] = ed
        for m in ('sonnet', 'opus'):
            p = J / f'out/reader_{m}' / f"{b}.json"
            if p.exists():
                o = json.load(open(p))['out']
                c = collections.Counter(x['kind'] for x in o['issues'])
                r[f'読み手{m[0]}'] = f"{len(o['issues'])}（大{sum(1 for x in o['issues'] if x['severity']=='大')}） " + ' '.join(f'{k}{n_}' for k, n_ in c.most_common())
                r[f'一歩{m[0]}'] = 'なし' if '書かれていない' in o['first_step'] else 'あり'
        p = J / 'out/skeleton' / f"{b}.json"
        if p.exists():
            o = json.load(open(p))['out']; r['骨格'] = len(o['issues'])
        rows.append((n, v, r))
    print('候補 | 本文の字数 | 画面の字数 | h2/h3 | 図(fig/mermaid/img) 表 コード | 英語の候補 | 編集役 | 読み手S | 読み手O | 一歩S/O | 骨格')
    for n, v, r in rows:
        print(f"{n:10s} | {v['chars_body']} | {v['chars_screen']} | {v['h2']}/{v['h3']} | {sum(v['figs'].values())}/{v['mermaid']}/{v['img']} 表{v['tables']} コ{v['code']} | {v['english_n']} | {r.get('編集役','-')} | {r.get('読み手s','-')} | {r.get('読み手o','-')} | {r.get('一歩s','-')}/{r.get('一歩o','-')} | {r.get('骨格','-')}")
    # 読み比べ
    if (J / 'pw_meta.json').exists():
        meta = json.load(open(J / 'pw_meta.json'))
        for m in sorted(p.name for p in (J / 'pwout').glob('*')):
            win = collections.Counter(); tot = collections.Counter(); h2h = collections.defaultdict(lambda: [0, 0])
            for mid, k in meta.items():
                p = J / f'pwout/{m}/{mid}.json'
                if not p.exists(): continue
                ch = json.load(open(p))['out']['choice']
                w, l = (k['A'], k['B']) if ch == 'A' else (k['B'], k['A'])
                win[w] += 1; tot[w] += 1; tot[l] += 1
                key = tuple(sorted([k['A'], k['B']])); h2h[key][0 if w == key[0] else 1] += 1
            print(f"\n読み比べ（{m}）：勝ち数／対戦数")
            for n in sorted(tot, key=lambda x: -win[x] / max(1, tot[x])):
                print(f"  {n:10s} {win[n]}/{tot[n]}")
            if '--h2h' in sys.argv:
                for k, v in sorted(h2h.items()): print('   ', k[0], v[0], '-', v[1], k[1])
