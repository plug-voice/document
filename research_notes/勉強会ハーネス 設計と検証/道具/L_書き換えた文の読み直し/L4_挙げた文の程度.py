"""K8：文体の判定役に、挙げた文ごとの程度（依頼者が指摘する／軽い）を答えさせる。依頼者が認めた章と、見本で比べる。"""
import json, re, sys, glob
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import gate, roles
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
gate.NATURAL = gate.NATURAL.replace('- worst：text.md の中で、依頼者が不自然だと感じそうな文を、一字一句そのまま、最大6個と、その理由',
    '- worst：text.md の中で、依頼者が不自然だと感じそうな文を、一字一句そのまま、最大6個と、その理由。level には、依頼者が読んで指摘する程度の文なら「指摘する」、good.md の文にもある程度の軽い違和感なら「軽い」と答える')
assert 'level' in gate.NATURAL
gate.NATURAL_SCHEMA = roles.obj({
    "difference": {"type": "array", "items": roles.STR}, "score": {"type": "integer"},
    "closer": {"type": "string", "enum": ["good", "bad"]}, "reason": roles.STR,
    "worst": {"type": "array", "items": roles.obj({"quote": roles.STR, "why": roles.STR, "level": {"type": "string", "enum": ["指摘する", "軽い"]}})}})
M = '/home/user/document/markdown-study/docs/'
files = {f'tehon{i}': glob.glob(M + f'0{i}-*.md')[0] for i in range(1, 8)}
files['mihon3'] = str(S / 'e2e/t1v3b_opus/repo/spec-kit-study/docs/13-templates.md')
files['mihon1'] = str(S / 'sample_t1/spec-kit-study/docs/13-templates.md')
files['k7opus'] = str(S / 'k7/opus/spec-kit-study/docs/13-templates.md')
files['k7fable'] = str(S / 'k7/fable/spec-kit-study/docs/13-templates.md')
for p in sorted(glob.glob(str(S / 'e2e/t2v3_opus/repo/llm-study/docs/0*.md'))):
    files['mihon4_' + Path(p).name[:2]] = p
res = gate.natural(files)
Path('k8.json').write_text(json.dumps(res, ensure_ascii=False), encoding='utf-8')
for k, rows in res.items():
    ok, mean = gate.passed(rows)
    ser = [[w for w in r['worst'] if w['level'] == '指摘する'] for r in rows]
    keys = [set(re.sub(r'[\s*`「」]', '', w['quote'])[:30] for w in s) for s in ser]
    both = set.intersection(*keys) if len(keys) > 1 else set()
    print(f"{k:12} {'合格' if ok else '不合格'} {mean}　指摘する：" + "／".join(str(len(s)) for s in ser) + f"　2人とも：{len(both)}")
    for s in ser:
        for w in s:
            mark = '★' if re.sub(r'[\s*`「」]', '', w['quote'])[:30] in both else '　'
            print(f"      {mark}{w['quote'][:70]} | {w['why'][:70]}")
print('cost', round(roles.spent(), 1))
