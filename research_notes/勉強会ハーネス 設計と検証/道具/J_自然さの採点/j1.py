"""J1：章を1つずつ、ほかと比べずに、日本語の自然さで採点させる。審査役は、どの版かを知らない。"""
import json, sys, shutil, itertools
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import roles

S = Path('/tmp/claude-0/s/479490131189/scratchpad')
R = Path('/home/user/document')
ITEMS = {
    'tehon_1': R / 'markdown-study/docs/01-ai-trends.md',
    'tehon_3': R / 'markdown-study/docs/03-merits-demerits.md',
    'aidd_1': sorted((R / 'ai-driven-dev-study/docs').glob('01-*.md'))[0],
    'skill_1': sorted((R / 'skill-study/docs').glob('01-*.md'))[0],
    'llm_pub_1': sorted((R / 'llm-study/docs').glob('01-*.md'))[0],
    'llm_pub_3': sorted((R / 'llm-study/docs').glob('03-*.md'))[0],
    'speckit_pub_10': R / 'spec-kit-study/docs/10-templates.md',
    'speckit_pub_4': sorted((R / 'spec-kit-study/docs').glob('04-*.md'))[0],
    'mihon1_13': S / 'sample_t1/spec-kit-study/docs/13-templates.md',
    'mihon2_1': S / 'sample_t2/llm-study/docs/01-llm.md',
    'mihon2_2': S / 'sample_t2/llm-study/docs/02-models.md',
    'mihon2_3': S / 'sample_t2/llm-study/docs/03-context-window.md',
    't2b_opus_1': sorted((S / 'e2e/t2b_opus/repo/llm-study/docs').glob('01*.md'))[0],
    'llm_base_1': sorted((S / 'e4/T2/_judge/cand/baseline/docs').glob('01*.md'))[0],
}
PROMPTS = {
 'plain': """material/text.md は、日本の会社の開発部門で配る、技術勉強会の資料の1章です。読んでください。

この文章の日本語を、100点満点で採点してください。見るのは、日本語の文章としての自然さと読みやすさだけです。内容が正しいか、説明が詳しいかは、点に入れません。
日本人の開発者が、違和感なく、すらすら読める文章なら高い点です。読んでいて引っかかる、不自然だ、読む気が失せる文章なら低い点です。

- score：0〜100 の整数
- impression：全体の印象を2〜3文で
- worst：不自然だと感じた文を、本文から一字一句そのまま、最大8個。それぞれに、なぜ不自然かを1文で""",
}
SCHEMA = roles.obj({'score': {'type': 'integer'}, 'impression': roles.STR,
                    'worst': {'type': 'array', 'items': roles.obj({'quote': roles.STR, 'why': roles.STR})}})

def main(pname, models, reps, out):
    mats = {}
    for k, p in ITEMS.items():
        d = S / 'jp/items' / k
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
        (d / 'text.md').write_text(roles.clean(Path(p).read_text(encoding='utf-8')), encoding='utf-8')
        mats[k] = d
    jobs, keys = [], []
    for k, m, r in itertools.product(ITEMS, models, range(reps)):
        jobs.append((PROMPTS[pname], SCHEMA, str(mats[k]), m)); keys.append((k, m, r))
    res = roles.ask_many(jobs, workers=8)
    rows = [dict(item=k, model=m, rep=r, **(a or {'score': None})) for (k, m, r), a in zip(keys, res)]
    Path(out).write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in rows), encoding='utf-8')
    for k in ITEMS:
        line = f'{k:<16}'
        for m in models:
            sc = [x['score'] for x in rows if x['item'] == k and x['model'] == m and x['score'] is not None]
            line += f'  {m}: {sc}'
        print(line)
    print('cost', round(roles.spent(), 1))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2].split(','), int(sys.argv[3]), sys.argv[4])
