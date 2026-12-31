#!/usr/bin/env python3
"""編集の役の効果を確かめる試験：書き上がった章を、別の AI（新しい文脈）に編集させる。
使い方: edit_pass.py <task> <model> <候補,...>   結果は e4/<task>/<候補>_ed<model の頭文字>/ にできる"""
import json, os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
task, model, names = sys.argv[1], sys.argv[2], sys.argv[3].split(',')
FOLDER = {'T1': 'spec-kit-study', 'T2': 'llm-study'}[task]
TARGET = {'T1': '`spec-kit-study/docs/10-templates.md`（10章）', 'T2': '`llm-study/docs/` の全部の章'}[task]
READER = 'GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。題材は名前を聞いたことがある程度。日本人で、英語を読むのには時間がかかる。'
PROMPT = """{target} は、勉強会の資料の、書き上がったばかりの下書きです。あなたは、この下書きを公開の前に読む編集者です。書いた人とは別の人です。

読む人：{reader}
資料の目的：読む人が、20〜30分で読んで本質をつかみ、最初の一歩を踏み出すための入り口です。

読む人のつもりで、先頭から最後まで読んでください。読んでいて止まる所を、直してください。止まる所とは、次のような所です。
- 意味を取り直さないと読めない文。だれが、何を、どうするのかがわからない文
- その場で説明されていない言葉。日本語の意味が付いていない英語
- 日本語として不自然な言い回し。開発の現場でふだん使わない言葉
- 前の文や、前の節と、話がつながらない所

直すときは、次のことを守ってください。
- 内容（事実、理由、条件、数値、例）は変えない。足さない。減らさない
- 章と節の構成、表、図、コードは、そのままにする。直すのは、文と言葉だけ
- 止まらない文は、直さない。好みで言い換えない
- 質問や確認はできません。Web は使えません

直したら、`mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確かめ、直した所を「直す前 → 直した後」の形で報告してください。"""

def one(name):
    src = S / 'e4' / task / name
    if name == 'baseline' or not src.exists():
        src = S / 'e4' / task / '_judge/cand' / name; plain = True
    else:
        plain = False
    dst = S / 'e4' / task / f'{name}_ed{model[0]}'
    if dst.exists(): shutil.rmtree(dst)
    dst.mkdir(parents=True)
    if plain:
        shutil.copytree(src, dst / FOLDER)
    else:
        shutil.copytree(src / FOLDER, dst / FOLDER, ignore=shutil.ignore_patterns('.preview', 'site'))
    subprocess.run('git init -q . && git add -A && git -c user.name=x -c user.email=x@example.com commit -q -m base', shell=True, cwd=dst)
    env = {k: v for k, v in os.environ.items() if k not in ('GH_TOKEN', 'GITHUB_TOKEN')}; env['NO_MKDOCS_2_WARNING'] = '1'
    cmd = ['claude', '-p', PROMPT.format(target=TARGET, reader=READER, folder=FOLDER), '--model', model, '--permission-mode', 'acceptEdits',
           '--allowedTools', 'Bash', 'Read', 'Write', 'Edit', 'Glob', 'Grep', '--disallowedTools', 'WebSearch', 'WebFetch',
           '--setting-sources', 'project', '--output-format', 'stream-json', '--verbose', '--strict-mcp-config', '--no-session-persistence']
    t = time.time()
    r = subprocess.run(cmd, cwd=dst, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=3000)
    (dst / 'run_stream.jsonl').write_text(r.stdout, encoding='utf-8')
    res = None
    for l in r.stdout.splitlines():
        if l.startswith('{') and '"type":"result"' in l:
            try: res = json.loads(l)
            except Exception: pass
    diff = subprocess.run(['git', 'diff', '--numstat'], cwd=dst, capture_output=True, text=True).stdout.strip().replace('\n', ' ; ')
    (dst / 'edit_report.md').write_text((res or {}).get('result') or '', encoding='utf-8')
    print(json.dumps({'run': dst.name, 'min': round((time.time() - t) / 60, 1), 'cost': (res or {}).get('total_cost_usd'), 'diff': diff}, ensure_ascii=False), flush=True)

with ThreadPoolExecutor(6) as ex:
    list(ex.map(one, names))
