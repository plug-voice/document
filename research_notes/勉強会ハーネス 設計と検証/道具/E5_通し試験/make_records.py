#!/usr/bin/env python3
"""通し試験（E5）の記録を、リポジトリの research_notes に書き出す。何度実行してもよい。

書き出すもの：
- 結果/E5_通し試験_画面で読み比べ_審査役の答え.jsonl      章を足す依頼（T1）の読み比べの、1回ごとの答え
- 結果/E5_通し試験_新しい資料_審査役の答え.jsonl          新しい資料の依頼（T2）の読み比べの、1回ごとの答え
- 結果/E5_通し試験_読み比べの集計.txt                    組ごとの、選ばれた回数
- 結果/E5_通し試験_進行役の動き/<試験の名前>.md           進行役が呼んだ道具と、依頼者への返信
- 下書き/T1/…、下書き/T2/…                              できた章と、進行役が書いた依頼書
"""
import collections
import json
import re
import shutil
from pathlib import Path

S = Path('/tmp/claude-0/s/479490131189/scratchpad/e2e')
R = Path('/home/user/document/research_notes/勉強会ハーネス 設計と検証')
RES, DR = R / '結果', R / '下書き'
PROJ = Path.home() / '.claude/projects'
SCRATCH = '/tmp/claude-0/s/479490131189/scratchpad/'

NAMES = {'x_final': 'e2e_x_final', 'y_final': 'e2e_y_final', 'fix_opus': 'e2e_fix_opus', 'fix_fable': 'e2e_fix_fable',
         'b_fable': 'e2e_b_fable_final', 'b_opus': 'e2e_b_opus_final', 'c_fable': 'e2e_c_fable_final', 'c_opus': 'e2e_c_opus_final',
         't2_fable': 'e2e_t2_fable', 't2b_fable': 'e2e_t2b_fable', 't2b_opus': 'e2e_t2b_opus',
         't2b_fable_nocaveat': 'e2e_t2b_fable_注記を戻した版', 't2c_fable_a': 'e2e_t2c_fable_a', 't2c_fable_b': 'e2e_t2c_fable_b'}


def name(path):
    m = re.search(r'edtest/(old|new)/(\w+)/spec-kit-study', str(path))
    if m:
        return f'ed_{m.group(1)}_{m.group(2)}'
    last = Path(str(path).rstrip('/')).name
    return NAMES.get(last, last)


def rows_of(cmpdir):
    out = []
    for f in sorted((S / cmpdir).glob('*/result.json')):
        d = json.loads(f.read_text(encoding='utf-8'))
        for r in d['rows']:
            out.append({'A': name(d['a']), 'B': name(d['b']), 'judge': r['judge'], 'first': r['first'], 'won': r['won'],
                        'reason': r['reason'], 'worst_A': r['worst_A'], 'worst_B': r['worst_B']})
    return out


def dump(path, rows):
    path.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in rows), encoding='utf-8')


def tally(rows):
    c = collections.OrderedDict()
    for r in rows:
        k = (r['A'], r['B'])
        c.setdefault(k, [0, 0])
        c[k][0 if r['won'] == 'A' else 1] += 1
    return [f'  {a} {x} - {y} {b}' for (a, b), (x, y) in c.items()]


def answers():
    base = S / 'e5_base80.jsonl'
    t1 = RES / 'E5_通し試験_画面で読み比べ_審査役の答え.jsonl'
    if not base.exists():
        base.write_text(''.join(t1.read_text(encoding='utf-8').splitlines(True)[:80]), encoding='utf-8')
    rows = [json.loads(l) for l in base.read_text(encoding='utf-8').splitlines()]
    groups = [('直す前のハーネスでの結果（e2e_x、e2e_fable）と、読む人の行を変えた結果（e2e_y）', rows[:])]
    for title, d in (('指摘を受けて書き直した結果（e2e_fix）', 'cmp_fix'),
                     ('読む人の行を直したハーネスで、最初の依頼から通した結果（e2e_b）', 'cmp_b'),
                     ('編集者への指示を直す前（ed_old）と後（ed_new）', 'cmp_ed'),
                     ('編集者への指示も直したハーネスで、最初の依頼から通した結果（e2e_c）', 'cmp_c')):
        more = rows_of(d)
        if more:
            groups.append((title, more))
            rows += more
    dump(t1, rows)
    t2groups = []
    for title, d, pre in (('直す前の手引きでの結果（e2e_t2_fable）', 'cmp_t2', 'e2e_t2_'),
                          ('例の選び方を直した手引きでの結果（e2e_t2b）', 'cmp_t2b', 'e2e_t2b_'),
                          ('但し書きを足さないことも入れた、最後のハーネスでの結果（e2e_t2c）', 'cmp_t2b', 'e2e_t2c_')):
        more = [r for r in rows_of(d) if r['A'].startswith(pre)]
        if more:
            t2groups.append((title, more))
    dump(RES / 'E5_通し試験_新しい資料_審査役の答え.jsonl', [r for _, g in t2groups for r in g])
    lines = ['通し試験（E5）の読み比べ：組ごとの、選ばれた回数（左の版 - 右の版）',
             '審査役は opus と fable。順を入れ替えて2回ずつ読むので、1組は4回。画面の画像で読む。', '',
             '■ 章を足す依頼（T1：Spec Kit の資料に、テンプレートの章を足す）']
    for title, g in groups:
        lines += ['', title] + tally(g)
    lines += ['', '■ 新しい資料の依頼（T2：LLM 勉強会の資料を作る。資料の全体を読み比べる）']
    for title, g in t2groups:
        lines += ['', title] + tally(g)
    (RES / 'E5_通し試験_読み比べの集計.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return len(rows), sum(len(g) for _, g in t2groups)


def copy_md(src, dst):
    if Path(src).is_file():
        Path(dst).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)
        return True
    return False


def drafts():
    n = 0
    t1 = DR / 'T1'
    for nm, chap, brief in (
            ('e2e_fix_opus', S / 'cand/fix_opus/docs/13-templates.md', S / 't1_opus/repo/spec-kit-study/.draft/brief.md'),
            ('e2e_fix_fable', S / 'cand/fix_fable/docs/13-templates.md', S / 't1_fable/repo/spec-kit-study/.draft/brief.md'),
            ('e2e_b_fable_final', S / 'cand/b_fable/docs/13-templates.md', S / 't1b_fable/repo/spec-kit-study/.draft/brief.md'),
            ('e2e_b_opus_final', S / 'cand/b_opus/docs/13-templates.md', S / 't1b_opus/repo/spec-kit-study/.draft/brief.md'),
            ('e2e_c_fable_final', S / 'cand/c_fable/docs/13-templates.md', S / 't1c_fable/repo/spec-kit-study/.draft/brief.md'),
            ('e2e_c_opus_final', S / 'cand/c_opus/docs/13-templates.md', S / 't1c_opus/repo/spec-kit-study/.draft/brief.md')):
        if copy_md(chap, t1 / nm / '13-templates.md'):
            copy_md(brief, t1 / nm / 'brief.md')
            n += 1
    for v in ('old', 'new'):
        for c in ('y_c1', 'bf_c1', 'bo_c3'):
            n += copy_md(S / f'edtest/{v}/{c}/spec-kit-study/docs/13-templates.md', t1 / f'ed_{v}_{c}' / '13-templates.md')
    for nm, repo in (('e2e_fable', 't2_fable'), ('e2e_b_fable', 't2b_fable'), ('e2e_b_opus', 't2b_opus'),
                     ('e2e_c_fable_a', 't2c_fable_a'), ('e2e_c_fable_b', 't2c_fable_b')):
        src = S / repo / 'repo/llm-study'
        if not (src / 'docs').is_dir() or not list((src / 'docs').glob('0*.md')):
            continue
        dst = DR / 'T2' / nm
        if dst.exists():
            shutil.rmtree(dst)
        for f in sorted((src / 'docs').glob('*.md')):
            copy_md(f, dst / f.name)
        if (src / 'premises.md').is_file():
            t = (src / 'premises.md').read_text(encoding='utf-8')
            # 例を動かした道具の版とモデルの名前は、記録に残さない
            t = re.sub(r'Claude Code [0-9.]+ と Claude [A-Za-z]+ [0-9.]+ で', 'Claude Code で', t)
            (dst / 'premises.md').write_text(t, encoding='utf-8')
        copy_md(src / '.draft/brief.md', dst / 'brief.md')
        n += 1
    return n


def said(run):
    """依頼者役として渡した言葉を、試験の会話の記録から取り出す。"""
    d = PROJ / ('-' + str(S / run / 'repo').strip('/').replace('/', '-').replace('_', '-'))
    out = []
    for f in sorted(d.glob('*.jsonl'), key=lambda p: p.stat().st_mtime):
        for l in f.read_text(encoding='utf-8', errors='replace').splitlines():
            try:
                e = json.loads(l)
            except Exception:
                continue
            c = (e.get('message') or {}).get('content')
            if e.get('type') == 'user' and isinstance(c, str) and not c.lstrip().startswith('<') and c not in out:
                out.append(c)
    return out


def clean(t):
    t = t.replace(SCRATCH, '<作業用>/')
    return re.sub(r'claude-(fable|opus|sonnet|haiku)-[0-9][0-9a-z.-]*', r'claude-\1-…', t)


def moves():
    out = RES / 'E5_通し試験_進行役の動き'
    out.mkdir(exist_ok=True)
    n = 0
    for d in sorted(S.glob('t*')):
        turns = sorted(d.glob('turn*.result.json'), key=lambda p: int(re.search(r'\d+', p.name).group()))
        if not d.is_dir() or not turns:
            continue
        words = said(d.name)
        lines = [f'# {d.name}：進行役の動き', '',
                 '新しい会話に、依頼者役の言葉だけを渡したときの、進行役（メインの会話）の動きである。'
                 '「費用」は進行役の会話の分で、`draft.py` が動かした書き手、審査役、編集者の分は含まない。', '']
        for i, f in enumerate(turns):
            r = json.loads(f.read_text(encoding='utf-8'))
            model = ''.join(re.findall(r'claude-([a-z]+)', ' '.join(r.get('models') or []))[:1])
            lines += [f'## {r["turn"]}回目', '',
                      f'- 依頼者役の言葉：{words[i] if i < len(words) else "（記録なし）"}',
                      f'- かかった時間：{r["min"]} 分、費用：約 {r["cost"] or 0:.1f} ドル、進行役：{model}', '',
                      '進行役が呼んだ道具（`SAY` は、途中で依頼者に見せた言葉）：', '', '```text',
                      clean((d / f'turn{r["turn"]}.tools.txt').read_text(encoding='utf-8')), '```', '',
                      '最後の返信：', '', '```text', clean(r.get('result') or ''), '```', '']
        (out / f'{d.name}.md').write_text('\n'.join(lines), encoding='utf-8')
        n += 1
    return n


if __name__ == '__main__':
    print('答え（T1、T2）：', answers())
    print('下書き：', drafts())
    print('進行役の動き：', moves())
