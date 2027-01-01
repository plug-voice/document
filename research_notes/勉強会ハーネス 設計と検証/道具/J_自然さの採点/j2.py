"""J2：依頼者の評価（言葉そのまま）と、依頼者が良いとした章、30点とした章を基準に渡して、別の章を採点させる。"""
import json, sys, shutil, itertools
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import roles
import j1

S = Path('/tmp/claude-0/s/479490131189/scratchpad')
R = Path('/home/user/document')
ITEMS = dict(j1.ITEMS)
for k in ('mihon2_1',):
    ITEMS.pop(k)
ITEMS['mihon2_4'] = S / 'sample_t2/llm-study/docs/04-harness.md'
ITEMS['t2c_a_1'] = S / 'e2e/t2c_fable_a/repo/llm-study/docs/01_llm.md'
ITEMS['tehon_5'] = R / 'markdown-study/docs/05-images.md'
GOOD = R / 'markdown-study/docs/02-markdown.md'
BAD = S / 'sample_t2/llm-study/docs/01-llm.md'

PROMPT = """あなたは、ある依頼者の代わりに、技術勉強会の資料の日本語を評価します。依頼者は日本人で、社内の開発者に配る資料の日本語に厳しい人です。

material フォルダに、3つのファイルがあります。

- good.md：依頼者が、日本語が自然だと認めた資料の1章
- bad.md：依頼者が、100点中30点と評価した資料の1章。依頼者の言葉：「全体的に日本語が不自然すぎて読む気すら失せる。読んでもらえない。個別具体的な指摘をすることすらできないレベルで品質が悪い。かなりやばい不自然な資料」
- text.md：これから評価する章

good.md と bad.md は、題材が違います。見るのは、日本語の文章としての自然さだけです。内容の正しさ、説明の詳しさ、題材は、点に入れません。

まず good.md と bad.md を読み比べ、依頼者が、bad.md の日本語のどこを不自然だと感じたのかを、自分の言葉で書き出してください（difference）。
次に text.md を読み、依頼者ならこの章の日本語に何点を付けるかを答えてください。good.md と同じくらい自然なら80点以上、bad.md と同じくらい不自然なら30点前後です。

- difference：依頼者が bad.md を不自然だと感じた理由（good.md と比べて、3〜6項目）
- score：0〜100 の整数
- closer：text.md の日本語は、good.md と bad.md のどちらに近いか（"good" か "bad"）
- reason：そう判断した理由を2〜3文で
- worst：text.md の中で、依頼者が不自然だと感じそうな文を、一字一句そのまま、最大6個と、その理由"""
SCHEMA = roles.obj({'difference': {'type': 'array', 'items': roles.STR}, 'score': {'type': 'integer'},
                    'closer': {'type': 'string', 'enum': ['good', 'bad']}, 'reason': roles.STR,
                    'worst': {'type': 'array', 'items': roles.obj({'quote': roles.STR, 'why': roles.STR})}})

def main(models, reps, out):
    mats = {}
    for k, p in ITEMS.items():
        d = S / 'jp/items2' / k
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
        (d / 'text.md').write_text(roles.clean(Path(p).read_text(encoding='utf-8')), encoding='utf-8')
        (d / 'good.md').write_text(roles.clean(GOOD.read_text(encoding='utf-8')), encoding='utf-8')
        (d / 'bad.md').write_text(roles.clean(BAD.read_text(encoding='utf-8')), encoding='utf-8')
        mats[k] = d
    jobs, keys = [], []
    for k, m, r in itertools.product(ITEMS, models, range(reps)):
        jobs.append((PROMPT, SCHEMA, str(mats[k]), m)); keys.append((k, m, r))
    res = roles.ask_many(jobs, workers=8)
    rows = [dict(item=k, model=m, rep=r, **(a or {'score': None})) for (k, m, r), a in zip(keys, res)]
    Path(out).write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in rows), encoding='utf-8')
    for k in ITEMS:
        line = f'{k:<16}'
        for m in models:
            sc = [(x['score'], x.get('closer')) for x in rows if x['item'] == k and x['model'] == m and x['score'] is not None]
            line += f'  {m}: ' + ' '.join(f'{s}{"○" if c == "good" else "×"}' for s, c in sc)
        print(line)
    print('cost', round(roles.spent(), 1))

if __name__ == '__main__':
    main(sys.argv[1].split(','), int(sys.argv[2]), sys.argv[3])
