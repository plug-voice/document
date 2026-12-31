#!/usr/bin/env python3
"""書き手の記録（run_stream.jsonl）から、かかった時間、費用、使った道具を取り出す。 runinfo.py <task> [run...]"""
import json, sys, glob, os
task = sys.argv[1]
runs = sys.argv[2:] or sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(f'{task}/*/run_stream.jsonl'))
for r in runs:
    p = f'{task}/{r}/run_stream.jsonl'
    if not os.path.exists(p): print(r, '(記録なし)'); continue
    res = None; tools = []
    for l in open(p, encoding='utf-8'):
        if not l.startswith('{'): continue
        try: e = json.loads(l)
        except Exception: continue
        if e.get('type') == 'result': res = e
        if e.get('type') == 'assistant':
            for c in e['message'].get('content', []):
                if c.get('type') == 'tool_use':
                    i = c.get('input', {})
                    tools.append(c['name'] + ': ' + str(i.get('command') or i.get('file_path') or i.get('skill') or i.get('pattern') or '')[:150])
    open(f'{task}/{r}/run_tools.txt', 'w', encoding='utf-8').write('\n'.join(tools))
    if not res: print(r, '(実行中)', len(tools), 'tools'); continue
    key = lambda w: sum(1 for t in tools if w in t)
    print(f"{r:12s} {res.get('duration_ms',0)/60000:.1f}分 ${res.get('total_cost_usd',0):.2f} {res.get('num_turns')}手 | skill読込 {key('SKILL.md')+key('Skill:')} check.py {key('check.py')} editor {key('editor.py')} reader {key('reader.py')} 画像を見た {sum(1 for t in tools if t.startswith('Read') and '.png' in t)} | {(res.get('result') or '')[:90]!r}")
