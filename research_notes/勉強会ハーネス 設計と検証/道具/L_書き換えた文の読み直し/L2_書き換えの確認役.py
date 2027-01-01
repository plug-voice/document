"""K4：書き換えの確認役。元の文と書き換えた文を、どちらが元かを知らせずに渡し、依頼者がどちらを選ぶかを答えさせる。
依頼者の過去の修正（文の組）で、確認役が依頼者と同じほうを選ぶ割合を測る。"""
import json, random, sys, shutil
from pathlib import Path
sys.dont_write_bytecode = True
SK = Path('/home/user/document/skill-study/skills/study-material')
sys.path.insert(0, str(SK / 'scripts'))
import roles
S = Path('/tmp/claude-0/s/479490131189/scratchpad/k4')
D = Path('/home/user/document/research_notes/勉強会ハーネス 設計と検証/文の組')

PROMPT = """あなたは、ある依頼者の代わりに、技術勉強会の資料の文を選ぶ。依頼者は日本人で、資料を初めて読む開発者の立場で読む。

material フォルダに、次のファイルがある。

- good.md：依頼者が、日本語として自然だと認めた資料の1章
- corrections.md：依頼者が過去に修正させた文の例（修正前と修正後）と、修正して悪くなった文の例
- items.md：これから選ぶ文の組。組ごとに、文が置かれる段落と、A と B の2つの書き方がある

先に good.md と corrections.md を読み、依頼者がどのような文を選び、どのような文を退けるのかを把握する。次に items.md の組を1つずつ読み、依頼者が選ぶほうを答える。

判断の基準は、初めて読む人が、その文を1回読んで意味を取れるかどうかである。指す対象が決まらない語、実物と合わない言い方、なくても困らない語句がある書き方は、退ける。長さや丁寧さでは選ばない。

- answers：組ごとの答え。id は組の番号、choice は "A" か "B"、both_bad は、選んだほうにも依頼者が指摘する問題が残る場合に true、why は理由を1文で"""
SCHEMA = roles.obj({"answers": {"type": "array", "items": roles.obj({
    "id": {"type": "integer"}, "choice": {"type": "string", "enum": ["A", "B"]}, "both_bad": {"type": "boolean"}, "why": roles.STR})}})


def load(name):
    return [json.loads(l) for l in (D / name).read_text(encoding='utf-8').splitlines() if l.strip()]


def corrections():
    random.seed(7)
    good = [r for r in load('pairs.jsonl') if r['split'] == 'fewshot' and r['trigger'] == 'user_feedback' and r.get('survives')]
    bad = [r for r in load('regressions.jsonl') if r['split'] == 'fewshot']
    out = ['# 依頼者が修正させた文の例', '']
    for r in good[:16]:
        out += [f"- 修正前：{r['before']}", f"  修正後：{r['after']}", '']
    out += ['# 修正して悪くなった文の例（依頼者は、修正前のほうを選ぶ）', '']
    for r in bad:
        out += [f"- 修正前：{r['before']}", f"  修正後：{r['after']}", f"  悪くなった点：{r.get('what_got_worse', '')}", '']
    return '\n'.join(out)


def items_md(batch, flip):
    out = []
    for i, it in enumerate(batch, 1):
        a, b = (it['y'], it['x']) if flip[i - 1] else (it['x'], it['y'])
        out += [f"## 組 {i}", '', '段落（A の書き方で示す）：', '', it['par'].replace(it['x'], a) if it['x'] in it['par'] else it['par'], '', f"A：{a}", '', f"B：{b}", '']
    return '\n'.join(out)


def judge(items, models=('opus', 'fable'), size=8, tag='run'):
    """items: [{key, x, y, par}]。x を A に置く向きと、y を A に置く向きの両方で聞く。返り値：{key: [(model, 向き, 'x'|'y', both_bad, why)]}"""
    jobs, meta = [], []
    for s in range(0, len(items), size):
        batch = items[s:s + size]
        for o in (0, 1):
            flip = [bool(o)] * len(batch)
            d = S / 'mat' / tag / f'{s}_{o}'
            if d.exists(): shutil.rmtree(d)
            d.mkdir(parents=True)
            (d / 'good.md').write_text((SK / 'assets/judge/good.md').read_text(encoding='utf-8'), encoding='utf-8')
            (d / 'corrections.md').write_text(corrections(), encoding='utf-8')
            (d / 'items.md').write_text(items_md(batch, flip), encoding='utf-8')
            for m in models:
                jobs.append((PROMPT, SCHEMA, str(d), m)); meta.append((batch, o, m))
    res = roles.ask_many(jobs, workers=8)
    out = {it['key']: [] for it in items}
    for (batch, o, m), a in zip(meta, res):
        for x in (a or {}).get('answers') or []:
            if 1 <= x['id'] <= len(batch):
                pick = ('y' if x['choice'] == 'A' else 'x') if o else ('x' if x['choice'] == 'A' else 'y')
                out[batch[x['id'] - 1]['key']].append((m, o, pick, x['both_bad'], x['why']))
    return out


if __name__ == '__main__':
    pairs = [r for r in load('pairs.jsonl') if r['split'] == 'test']
    regs = [r for r in load('regressions.jsonl') if r['split'] != 'fewshot']
    items = [dict(key='p:' + r['id'], x=r['before'], y=r['after'], par=r['before_par'], want='y', trig=r['trigger']) for r in pairs]
    items += [dict(key='r:' + r['id'], x=r['before'], y=r['after'], par=r['before_par'], want='x', trig='regression') for r in regs]
    res = judge(items, tag='pairs')
    Path('pairs.json').write_text(json.dumps({'items': items, 'res': res}, ensure_ascii=False), encoding='utf-8')
    for name, sel in (('依頼者の修正（後が良い）', [i for i in items if i['want'] == 'y']), ('うち依頼者の指摘による修正', [i for i in items if i['trig'] == 'user_feedback']), ('悪くなった修正（前が良い）', [i for i in items if i['want'] == 'x'])):
        votes = [v for i in sel for v in res[i['key']]]
        una_y = [i for i in sel if len(res[i['key']]) == 4 and all(v[2] == 'y' for v in res[i['key']])]
        una_x = [i for i in sel if len(res[i['key']]) == 4 and all(v[2] == 'x' for v in res[i['key']])]
        print(f"{name}：{len(sel)} 組。後を選んだ票 {sum(v[2] == 'y' for v in votes)}/{len(votes)}。4票とも後 {len(una_y)}、4票とも前 {len(una_x)}、割れた {len(sel) - len(una_y) - len(una_x)}")
    print('cost', round(roles.spent(), 1))
