#!/usr/bin/env python3
"""読み比べを、まとめて走らせる。
使い方: batch.py <結果のフォルダ> <組の一覧のファイル>
  組の一覧：1行に「名前 A のフォルダ A の章 B のフォルダ B の章」（空白区切り）"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
CMP = '/home/user/document/skill-study/evals/compare.py'
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
pairs = [l.split() for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.strip() and not l.startswith('#')]


def one(p):
    name, a, ca, b, cb = p
    if (out / name / 'result.json').exists():
        return name
    r = subprocess.run(['python3', CMP, a, b, ca, '--b-chapters', cb, '--out', str(out / name)], capture_output=True, text=True)
    (out / f'{name}.txt').write_text(r.stdout + r.stderr, encoding='utf-8')
    return name


with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv) > 3 else 6) as ex:
    for n in ex.map(one, pairs):
        f = out / n / 'result.json'
        if f.exists():
            d = json.loads(f.read_text(encoding='utf-8'))
            print(n, d['wins'], flush=True)
        else:
            print(n, 'FAILED', flush=True)
