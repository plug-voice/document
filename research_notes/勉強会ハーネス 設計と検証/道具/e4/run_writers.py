#!/usr/bin/env python3
"""書き比べの試験：切り離した Claude Code に、同じ依頼で資料を書かせる。
使い方: run_writers.py <task> <run名,...>   run名は <cond>_<model>[_n]。cond: w1（新しい作り方）、w2（決まりなし）"""
import json, os, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
E = S / 'eval/tasks'
SKILLS = {'w1': S / 'harness_v0/skill/study-material', 'w3': S / 'harness_v1/skill/study-material'}

CLAUDE_MD = """# このリポジトリでの作業ルール

資料の作成、修正では、`study-material` スキル（`.claude/skills/study-material/SKILL.md`）を読み、その手順に従う。

## 返信の長さ

人への返信は、3行以内にする。結論を先に書き、聞かれたことだけに答える。
"""

REQ = {
 'T1': {
  'request': 'このリポジトリの、GitHub Spec Kit の勉強会資料（spec-kit-study）について、すべてのテンプレートを説明する章を追加してください。',
  'reader': 'GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。Spec Kit は使ったことがない。日本人で、英語を読むのには時間がかかる。',
  'note': '''- 新しい章は `spec-kit-study/docs/10-templates.md` に書き（「# 10. テンプレート」で始める）、`spec-kit-study/mkdocs.yml` の nav の9章の次に足してください。今の 10〜12章の番号の繰り下げと、ほかの章からの参照の直しは、別の担当が行うので不要です
- 材料は、`inputs/templates/`（Spec Kit の5つのテンプレートの原文）、`spec-kit-study/sample/meter-gateway/`（資料の通しの例。Spec Kit が実際に作成した文書がある）、`inputs/research/`（事前調査）にあります''',
 },
 'T2': {
  'request': 'LLM 勉強会の資料を作ってください。LLM とは何か、各社（特に OpenAI と Anthropic）の LLM の4段階と公式の用途と単価、コンテキストウィンドウ（サイズの制限、マルチエージェント、コンパクト、セッションの切り替え）、ハーネス（人は LLM を直接操作していない）を扱います。',
  'reader': 'GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。日本人で、英語を読むのには時間がかかる。',
  'decided': '''依頼者と、次のことを決めてあります。
- 目的：開発者が、LLM、コンテキストウィンドウ、ハーネスを理解したうえで、モデルの選択と、セッションを続ける・切り替える・圧縮するの判断を、自分でできるようになること
- 章の構成：1 LLM とは、2 各社の LLM、3 コンテキストウィンドウ、4 コンテキストの管理、5 ハーネス、6 場面ごとの判断''',
  'note': '''- 資料のフォルダは `llm-study/` です（ひな形を置いてあります）。章ごとに `llm-study/docs/01-llm.md` のような Markdown のファイルを作り、`llm-study/mkdocs.yml` の nav と `llm-study/docs/index.md` の目次に足してください
- 材料は、`inputs/`（調査の記録と、事前調査の報告）にあります。数値や製品の名前は、この記録にあるものを使ってください
- 図は、画像ファイルを作らず、Markdown の表、図の部品（`llm-study/docs/stylesheets/fig.css` の先頭に書き方がある）、Mermaid で書いてください''',
 },
}
COMMON = """
この依頼は、依頼者が不在のまま進めます。次のことを守ってください。
- 質問や確認はできません。迷ったことは自分で決め、最後まで作ってください
- 公開（コミット、プルリクエスト、マージ）はしません
- Web は使えません。調べるのは、このフォルダの中だけにしてください
{note}
- 最後に `mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確かめてください"""
W1_EXTRA = """
- 「確かめ方」に進む前に、書き終えた章のファイルを、`draft_before_check/` というフォルダ（このフォルダの直下に作る）に写しておいてください（試験の記録用です）"""
W2_HEAD = """読む人：{reader}
資料の目的：読む人が、20〜30分で読んで本質をつかみ、最初の一歩を踏み出すための入り口です。詳しいことは、リンク先の一次情報に任せます。日本語で読んで、すぐにわかることが何より大事です。
__FIGLINE__"""

W4 = {
 'T1': """書き方：
- 話題を絞る。1つの節で言うことは1つにし、読む人の判断に要らない細かい条件、例外、内訳は載せない。残した話題は、理由と例を省かずに説明する
- 章の最初に、この章を読むと何がわかるかを書き、章の最後は、読む人がすることで終える
""",
 'T2': """書き方：
- 話題を絞る。1つの節で言うことは1つにし、読む人の判断に要らない細かい条件、例外、数値の内訳は載せない。残した話題は、理由と例を省かずに説明する
- 章の最初に、その章を読むと何がわかるかを書き、章の最後は、読む人がすることで終える
- 仕組みや関係は、図で見せる。例は、読む人の仕事（組み込み機器の開発）から選ぶ
- 文体は「〜である」。章と節の見出しには、番号を付ける（`## 1.1 〜`）
""",
}

def setup(task, run):
    w = S / 'e4' / task / run
    cond = run.split('_')[0]
    if (w / 'inputs').exists(): shutil.rmtree(w / 'inputs')
    (w / 'inputs').mkdir()
    for d in sorted(x.name for x in (E / task / 'inputs').iterdir() if x.is_dir() and x.name != 'previous_version'):
        shutil.copytree(E / task / 'inputs' / d, w / 'inputs' / d)
    if cond in SKILLS:
        shutil.rmtree(w / '.claude', ignore_errors=True)
        shutil.copytree(SKILLS[cond], w / '.claude/skills/study-material')
        (w / 'CLAUDE.md').write_text(CLAUDE_MD, encoding='utf-8')
    if not (w / '.git').exists():
        subprocess.run('git init -q . && git add -A && git -c user.name=x -c user.email=x@example.com commit -q -m base', shell=True, cwd=w)
    r = REQ[task]
    folder = {'T1': 'spec-kit-study', 'T2': 'llm-study', 'T4': 'ai-driven-dev-study'}[task]
    tail = COMMON.format(note=r['note'], folder=folder)
    if cond == 'w1':
        return w, r['request'] + '\n' + tail + W1_EXTRA
    decided = ('\n\n' + r['decided']) if r.get('decided') else ''
    if cond == 'w3':
        return w, r['request'] + decided + '\n' + tail
    extra = W4[task] if cond in ('w4', 'w5') else ''
    return w, r['request'] + decided + '\n\n' + W2_HEAD.format(reader=r['reader']).replace('__FIGLINE__', '' if task != 'T1' else '図が要るときは、Markdown の表、Mermaid、HTML で書いてください（画像ファイルは作りません）。\n') + extra + tail

def one(task, run):
    w, prompt = setup(task, run)
    model = run.split('_')[1]
    env = {k: v for k, v in os.environ.items() if k not in ('GH_TOKEN', 'GITHUB_TOKEN')}
    env['NO_MKDOCS_2_WARNING'] = '1'
    cmd = ['claude', '-p', prompt, '--model', model, '--permission-mode', 'acceptEdits',
           '--allowedTools', 'Bash', 'Read', 'Write', 'Edit', 'Glob', 'Grep', 'Skill',
           '--disallowedTools', 'WebSearch', 'WebFetch', '--setting-sources', 'project',
           '--output-format', 'stream-json', '--verbose', '--strict-mcp-config', '--no-session-persistence']
    t = time.time()
    try:
        r = subprocess.run(cmd, cwd=w, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=4200)
        (w / 'run_stream.jsonl').write_text(r.stdout, encoding='utf-8'); (w / 'run_stderr.txt').write_text(r.stderr, encoding='utf-8')
        o = [json.loads(l) for l in r.stdout.splitlines() if '"type":"result"' in l and l.startswith('{')][-1]
        tools = []
        for l in r.stdout.splitlines():
            try: e = json.loads(l)
            except Exception: continue
            if e.get('type') == 'assistant':
                for c in e['message'].get('content', []):
                    if c.get('type') == 'tool_use':
                        i = c.get('input', {})
                        tools.append(c['name'] + ': ' + str(i.get('command') or i.get('file_path') or i.get('skill') or i.get('pattern') or '')[:160])
        (w / 'run_tools.txt').write_text('\n'.join(tools), encoding='utf-8')
        res = {'run': run, 'ok': not o.get('is_error'), 'min': round((time.time() - t) / 60, 1), 'cost': o.get('total_cost_usd'), 'turns': o.get('num_turns'), 'result': (o.get('result') or '')[:300], 'models': list((o.get('modelUsage') or {}).keys())}
    except Exception as e:
        res = {'run': run, 'ok': False, 'err': repr(e)[:300], 'min': round((time.time() - t) / 60, 1)}
    (w / 'run_result.json').write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(res, ensure_ascii=False), flush=True)
    return res

task = sys.argv[1]; runs = sys.argv[2].split(',')
with ThreadPoolExecutor(6) as ex:
    list(ex.map(lambda r: one(task, r), runs))
