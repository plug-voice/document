#!/usr/bin/env python3
"""書き比べの試験の作業フォルダを作る。 使い方: prep.py <task> <run名>..."""
import re, shutil, sys
from pathlib import Path
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
E = S / 'eval/tasks'
FIG = S / 'harness_v0/figkit_stable/fig.css'
FIGJS = S / 'harness_v0/figkit_stable/fig.js'
TEMPLATE = S / 'harness_v1/skill/study-material/assets/template'
EXAMPLE_CSS = Path('/home/user/document/.claude/skills/study-material/assets/example/markdown-study/docs/stylesheets/extra.css')

def patch_yml(p):
    t = p.read_text(encoding='utf-8')
    if 'stylesheets/fig.css' not in t:
        t = t.replace('  - stylesheets/extra.css\n', '  - stylesheets/extra.css\n  - stylesheets/fig.css\n')
    if 'def_list' not in t:
        t = t.replace('markdown_extensions:\n', 'markdown_extensions:\n  - def_list\n')
    if 'javascripts/fig.js' not in t:
        t = t.replace('  - javascripts/extra.js\n', '  - javascripts/extra.js\n  - javascripts/fig.js\n') if 'javascripts/extra.js' in t else t + 'extra_javascript:\n  - javascripts/fig.js\n'
    if 'admonition' not in t:
        t = t.replace('markdown_extensions:\n', 'markdown_extensions:\n  - admonition\n')
    p.write_text(t, encoding='utf-8')

task = sys.argv[1]
for run in sys.argv[2:]:
    w = S / 'e4' / task / run
    if w.exists(): shutil.rmtree(w)
    w.mkdir(parents=True)
    if task == 'T1':
        m = w / 'spec-kit-study'
        shutil.copytree(E / 'T1/inputs/previous_version/spec-kit-study', m)
    else:
        name = {'T2': 'llm-study', 'T4': 'ai-driven-dev-study'}[task]
        title = {'T2': 'LLM 勉強会', 'T4': 'AI 駆動開発勉強会'}[task]
        m = w / name
        shutil.copytree(TEMPLATE, m)
        for f in ['mkdocs.yml', 'docs/index.md', 'design.md']:
            p = m / f; p.write_text(p.read_text(encoding='utf-8').replace('{{title}}', title if f != 'mkdocs.yml' else f'"{title}"'), encoding='utf-8')
        if not run.startswith('w3'):
            (m / 'design.md').unlink()
    new = run.startswith('w5')  # w5 は、シーケンス図と帯の図を足した新しい部品
    shutil.copy(S / 'harness_v0/figkit/fig.css' if new else FIG, m / 'docs/stylesheets/fig.css')
    (m / 'docs/javascripts').mkdir(exist_ok=True)
    shutil.copy(S / 'harness_v0/figkit/fig.js' if new else FIGJS, m / 'docs/javascripts/fig.js')
    patch_yml(m / 'mkdocs.yml')
    print(w)
