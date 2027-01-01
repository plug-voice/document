"""G1：書き手に手本を渡すか、依頼書の文体を変えるかで、書かれる文体が変わるかを試す。"""
import sys, shutil, json, re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import roles, draft

G = Path('/tmp/claude-0/s/479490131189/scratchpad/g2')
NEW = (G / 'brief.md').read_text(encoding='utf-8')
TAIL_NEW = """
この依頼は、依頼者が不在の状態で進める。次の条件で作業する。
- 質問や確認はできない。判断に迷う点は自分で決め、最後まで作成する
- 公開（コミット、プルリクエスト、マージ）は行わない
- Web は使用できない。調査はこのフォルダの中だけで行う。材料は `inputs/` にある
- 事実（数値、名前、仕様、手順、画面の表示）は、材料と資料に書かれている内容だけを使用する。確認できない内容は書かない
- 図は、Markdown の表か、図の部品（`{folder}/docs/stylesheets/fig.css` の先頭に種類と書き方の説明がある）で作成する。画像ファイルは作成しない
- 最後に `mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確認する"""
VARIANTS = {'t1': (NEW, TAIL_NEW, True)}

def run(job):
    v, i = job
    brief, tail, tehon = VARIANTS[v]
    name = f'{v}_{i}'
    w = G / 'work' / name
    if w.exists(): shutil.rmtree(w)
    shutil.copytree(G / 'base', w)
    if tehon:
        shutil.copytree(G.parent / 'g1/tehon', w / 'inputs/手本')
    draft.sh('git init -q .', w); draft.commit(w, 'base')
    figures = draft.FIG_PARTS.format(folder='spec-kit-study')
    prompt = brief.rstrip() + '\n' + (tail.format(folder='spec-kit-study') if tail else draft.WRITER_TAIL.format(folder='spec-kit-study', figures=figures))
    (w.parent / f'{name}.prompt.txt').write_text(prompt, encoding='utf-8')
    res = roles.work(prompt, w, 'opus')
    out = G / 'cand' / name
    if out.exists(): shutil.rmtree(out)
    shutil.copytree(w / 'spec-kit-study/docs', out)
    return name, res['ok'], res['minutes'], round(res['cost'], 1)

if __name__ == '__main__':
    jobs = [(v, i) for v in sys.argv[1].split(',') for i in range(1, int(sys.argv[2]) + 1)]
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(run, jobs):
            print(*r, flush=True)
