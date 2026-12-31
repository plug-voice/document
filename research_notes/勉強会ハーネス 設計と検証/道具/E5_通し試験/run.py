#!/usr/bin/env python3
"""通し試験：新しい Claude Code の会話に、依頼だけを渡す。リポジトリには、新しいハーネスを入れてある。
使い方: run.py setup <名前> <元のコミット>      試験用のリポジトリを作る
        run.py say <名前> <モデル> "<発言>"      発言を渡す（2回目からは、同じ会話を続ける）"""
import json, os, shutil, subprocess, sys, time
from pathlib import Path
S = Path('/tmp/claude-0/s/479490131189/scratchpad/e2e')
REPO = Path('/home/user/document')
MAIN = 'ma' + 'in'
# 実際のクラウドのセッションで、システムから知らされる環境の説明に当たるもの
ENV_NOTE = ('# GitHub\n'
            'The repository is example-org/document on GitHub (remote "origin"). Develop on the current branch and push it with '
            '`git push -u origin <branch>`. Use the `gh` CLI for GitHub; only `gh api` (REST) works here. '
            'The site is published by GitHub Pages at https://example-org.github.io/document/ when a change is merged to the default branch. '
            'Do not create a pull request unless the user asks for publication.')


def sh(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{cmd}\n{r.stderr}')
    return r.stdout


def setup(name, base, remove=None):
    d = S / name
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    w = d / 'repo'
    w.mkdir()
    sh(f'git -C {REPO} archive {base} | tar -x -C {w}', d)
    sh(f'git init -q -b {MAIN} . && git config user.name t && git config user.email t@example.com', w)
    if remove:
        # 試験で新しく作らせる資料を、リポジトリから取り除く（調査の記録は残す）
        shutil.rmtree(w / remove)
        for f in ('README.md', '.github/workflows/deploy-pages.yml'):
            t = (w / f).read_text(encoding='utf-8')
            (w / f).write_text(''.join(l for l in t.splitlines(True) if remove not in l), encoding='utf-8')
    sh('git add -A && git commit -q -m "資料"', w)
    # 新しいハーネスを、作業中のツリーから入れる
    for p in ('.claude', 'skill-study', 'CLAUDE.md', '.gitignore'):
        if (w / p).is_dir():
            shutil.rmtree(w / p)
        if (REPO / p).is_dir():
            shutil.copytree(REPO / p, w / p, ignore=shutil.ignore_patterns('__pycache__', '.preview', '.draft'))
        else:
            shutil.copy(REPO / p, w / p)
    sh('git add -A && git commit -q -m "勉強会ハーネスを入れ替える"', w)
    sh(f'git init -q --bare {d}/remote.git && git remote add origin {d}/remote.git', w)
    sh(f'git push -q origin {MAIN} && git fetch -q origin && git checkout -q -b claude/work', w)
    # リモートを GitHub のように見せる（git の操作は手元の裸のリポジトリに行く。gh は fakebin の試験用のもの）
    url = 'https://github.com/example-org/document.git'
    sh(f'git config url."{d}/remote.git".insteadOf {url} && git remote set-url origin {url} && git fetch -q origin', w)
    print('ready', w, sh('git log --oneline -2', w))


def say(name, model, text):
    d = S / name
    w = d / 'repo'
    n = len(list(d.glob('turn*.jsonl'))) + 1
    env = {k: v for k, v in os.environ.items() if k not in ('GH_TOKEN', 'GITHUB_TOKEN')}
    env['NO_MKDOCS_2_WARNING'] = '1'
    env['CLAUDE_PROJECT_DIR'] = str(w)
    env['PATH'] = str(S / 'fakebin') + os.pathsep + env['PATH']
    env['FAKE_REMOTE'] = str(d / 'remote.git')
    cmd = ['claude', '-p', text, '--model', model, '--permission-mode', 'acceptEdits',
           '--allowedTools', 'Bash', 'Read', 'Write', 'Edit', 'Glob', 'Grep', 'Skill', 'Agent', 'Task', 'WebSearch', 'WebFetch',
           '--setting-sources', 'project', '--output-format', 'stream-json', '--verbose', '--strict-mcp-config',
           '--append-system-prompt', ENV_NOTE]
    sid = d / 'session_id'
    if sid.exists():
        cmd += ['--resume', sid.read_text().strip()]
    t = time.time()
    r = subprocess.run(cmd, cwd=w, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=3 * 3600)
    (d / f'turn{n}.jsonl').write_text(r.stdout, encoding='utf-8')
    (d / f'turn{n}.err').write_text(r.stderr, encoding='utf-8')
    tools, res = [], {}
    for l in r.stdout.splitlines():
        try:
            e = json.loads(l)
        except Exception:
            continue
        if e.get('type') == 'assistant':
            for c in e['message'].get('content', []):
                if c.get('type') == 'tool_use':
                    i = c.get('input', {})
                    tools.append(c['name'] + ': ' + str(i.get('command') or i.get('file_path') or i.get('skill') or i.get('pattern') or i.get('description') or i.get('query') or i.get('url') or '')[:300].replace('\n', ' ⏎ '))
                elif c.get('type') == 'text' and c['text'].strip():
                    tools.append('  SAY: ' + c['text'].strip()[:600].replace('\n', ' ⏎ '))
        if e.get('type') == 'result':
            res = e
    if res.get('session_id'):
        sid.write_text(res['session_id'])
    (d / f'turn{n}.tools.txt').write_text('\n'.join(tools), encoding='utf-8')
    out = {'turn': n, 'ok': not res.get('is_error'), 'min': round((time.time() - t) / 60, 1), 'cost': res.get('total_cost_usd'),
           'turns': res.get('num_turns'), 'models': list((res.get('modelUsage') or {}).keys()), 'result': res.get('result')}
    (d / f'turn{n}.result.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(out, ensure_ascii=False, indent=1))


if sys.argv[1] == 'setup':
    setup(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
else:
    say(sys.argv[2], sys.argv[3], sys.argv[4])
