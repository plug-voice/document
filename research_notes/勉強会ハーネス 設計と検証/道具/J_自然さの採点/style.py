"""文体の数値：地の文（表、図、コード、脚注を除く）の文ごとの読点の数と長さ。"""
import re, sys
from pathlib import Path

def prose(t):
    t = re.sub(r'^---\n.*?\n---\n', '', t, flags=re.S)
    t = re.sub(r'```.*?```', '', t, flags=re.S)
    out = []
    for l in t.splitlines():
        s = l.strip()
        if not s or s.startswith(('#', '|', '<', '[^', '!', ':', '-', '*', '>')) or re.match(r'^\d+\. ', s):
            continue
        out.append(s)
    t = '\n'.join(out)
    t = re.sub(r'\[\^[^\]]+\]', '', t)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = re.sub(r'[*`]', '', t)
    return t

def sents(t):
    return [s.strip() for s in re.split(r'(?<=。)|\n', prose(t)) if len(s.strip()) >= 8 and s.strip().endswith('。')]

def stats(files):
    ss = [s for f in files for s in sents(Path(f).read_text(encoding='utf-8'))]
    n = len(ss) or 1
    c = [s.count('、') for s in ss]
    return dict(n=len(ss), comma=sum(c) / n, c3=sum(1 for x in c if x >= 3) / n * 100, c0=sum(1 for x in c if x == 0) / n * 100,
                length=sum(len(s) for s in ss) / n, wa=sum(1 for s in ss if re.match(r'^[^、。]{1,14}(は|が|では|には|も)、', s)) / n * 100,
                short=sum(1 for s in ss if len(s) < 20) / n * 100), ss

if __name__ == '__main__':
    for arg in sys.argv[1:]:
        name, _, pat = arg.partition('=')
        files = sorted(Path('/').glob(pat.lstrip('/')))
        st, _ = stats(files)
        print(f"{name:<28} 文 {st['n']:>4}　読点/文 {st['comma']:.2f}　読点3つ以上 {st['c3']:>4.1f}%　読点なし {st['c0']:>4.1f}%　平均 {st['length']:.0f}字　20字未満 {st['short']:>4.1f}%　主題の後に読点 {st['wa']:>4.1f}%")
