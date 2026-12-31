#!/usr/bin/env python3
"""骨格（章の題、見出し、各節の最初の1文）だけを読ませて、話の筋の問題を挙げさせる。"""
import json, os, re, sys
sys.path.insert(0, '/tmp/claude-0/s/479490131189/scratchpad/evalrun/tools')
os.environ.setdefault('ISO_TMP', '/tmp/claude-0/s/479490131189/scratchpad/isotmp')
import iso
D = '/tmp/claude-0/s/479490131189/scratchpad/evalrun/e2'
KEY = json.load(open('/tmp/claude-0/s/479490131189/scratchpad/evalrun/.k9f3/e2_key.json', encoding='utf-8'))

def first_sentence(block):
    block = re.sub(r'\*\*|`', '', block.strip())
    block = re.sub(r'^[-*]\s+|^\d+\.\s+', '', block)
    m = re.match(r'.*?。', block, flags=re.S)
    return (m.group(0) if m else block.split('\n')[0]).replace('\n', '')[:200]

def skeleton(text):
    out = []; lines = text.split('\n'); i = 0; in_code = False; want = False
    while i < len(lines):
        l = lines[i]
        if l.strip().startswith('```') or l.strip().startswith('~~~'):
            in_code = not in_code; i += 1; continue
        if in_code: i += 1; continue
        h = re.match(r'^(#{1,3})\s+(.*)', l)
        if h:
            out.append(f"{'  ' * (len(h.group(1)) - 1)}{h.group(1)} {h.group(2)}"); want = True; i += 1; continue
        s = l.strip()
        adm = re.match(r'^!!!\s+\w+\s*"?([^"]*)"?', s)
        if adm and re.search('結論|まとめ|ポイント', adm.group(1)):
            body = []
            j = i + 1
            while j < len(lines) and (lines[j].startswith('    ') or not lines[j].strip()):
                if lines[j].strip(): body.append(lines[j].strip())
                j += 1
            out.append(f"      〔{adm.group(1)}〕{' '.join(body)[:200]}"); i = j; continue
        if want and s and not s.startswith(('［図', '|', '<', '!!!', '===', '>', '---')):
            out.append('      ' + first_sentence(s)); want = False
        i += 1
    return '\n'.join(out)

PROMPT = """あなたは、日本の組み込みソフトウェアの開発者です。開発の経験は長いですが、AI を使った開発は、これから学ぶところです。

勉強会の資料の、骨格だけを見せます。骨格とは、章の題、節の見出し、各節の最初の1文（と、章末の結論）です。本文と図は、まだ読んでいません。

__SKELETON__

骨格だけを上から順に読んで、次の2つに答えてください。

1. story：この資料は、何を、どんな順で話そうとしているか。2〜3文で書く。骨格から読み取れなければ「読み取れない」
2. issues：次のどれかに当たる所だけを挙げる
   - 最初の文：節の最初の文が、見出しに答えていない。見出しを見て知りたくなることと、最初の文が言うことがずれている。補足や前置きから始まっている
   - 飛び：前の節から、なぜこの節に進むのかがわからない
   - 役割：何のための節なのかがわからない。当たり前のことしか言っていない
   - 見出し：見出しだけを見ても、何の話かがわからない。中身の種類を言うだけで、言いたいことが見えない

当たらない所は、挙げないでください。無理に探す必要はありません。where には見出しを、what には、何がどう当たるのかを1〜2文で書きます。"""
S = {"type": "object", "properties": {"story": {"type": "string"}, "issues": {"type": "array", "items": {"type": "object", "properties": {"where": {"type": "string"}, "kind": {"type": "string", "enum": ["最初の文", "飛び", "役割", "見出し"]}, "what": {"type": "string"}}, "required": ["where", "kind", "what"]}}}, "required": ["story", "issues"]}
models = sys.argv[1].split(',')
jobs = []
os.makedirs(f'{D}/skel', exist_ok=True)
for pk, v in KEY.items():
    if 'misread' in v['incident'] or v['version'] == 'approved': continue
    sk = ''
    for f in v['mds']:
        if f == 'index.md': continue
        sk += skeleton(open(f'{D}/pk/{pk}/{f}', encoding='utf-8').read()) + '\n\n'
    open(f'{D}/skel/{pk}.txt', 'w', encoding='utf-8').write(sk)
    for m in models:
        jobs.append({'id': f'RS_{m}_{pk}', 'out': f'{D}/out/RS_{m}/{pk}.json', 'prompt': PROMPT.replace('__SKELETON__', sk), 'schema': S, 'model': m, 'tools': ''})
print(len(jobs), 'jobs')
if len(sys.argv) > 2 and sys.argv[2] == 'run':
    iso.run_jobs(jobs, workers=8, log=f'{D}/log_skel.txt')
