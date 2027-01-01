"""G1：書き手に手本を渡すか、依頼書の文体を変えるかで、書かれる文体が変わるかを試す。"""
import sys, shutil, json, re
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import roles, draft

G = Path('/tmp/claude-0/s/479490131189/scratchpad/g1')
OLD = (G.parent / 'e2e/t2c_fable_b/repo/llm-study/.draft/brief.md').read_text(encoding='utf-8')
NEW = (G / 'briefs/new.md').read_text(encoding='utf-8')
T_NEW = (G / 'briefs/tehon_new.txt').read_text(encoding='utf-8')
T_OLD = (G / 'briefs/tehon_old.txt').read_text(encoding='utf-8')
TAIL_NEW = """
この依頼は、依頼者が不在の状態で進める。次の条件で作業する。
- 質問や確認はできない。判断に迷う点は自分で決め、最後まで作成する
- 公開（コミット、プルリクエスト、マージ）は行わない
- Web は使用できない。調査はこのフォルダの中だけで行う。材料は `inputs/` にある
- 事実（数値、名前、仕様、手順、画面の表示）は、材料と資料に書かれている内容だけを使用する。確認できない内容は書かない
- 図は、Markdown の表か、図の部品（`{folder}/docs/stylesheets/fig.css` の先頭に種類と書き方の説明がある）で作成する。画像ファイルは作成しない
- 最後に `mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確認する"""
VARIANTS = {
    'v1': (NEW.replace('{TEHON}', T_NEW), TAIL_NEW, True),    # 新しい文体の依頼書 + 手本
    'v2': (OLD.replace('\n書き方：', T_OLD + '\n書き方：', 1), None, True),  # 元の依頼書 + 手本
    'v3': (NEW.replace('{TEHON}', '').replace('文章量は手本と同程度にする。1章', '1章'), TAIL_NEW, False),      # 新しい文体の依頼書、手本なし
}

def run(job):
    v, i = job
    brief, tail, tehon = VARIANTS[v]
    name = f'{v}_{i}'
    w = G / 'work' / name
    if w.exists(): shutil.rmtree(w)
    shutil.copytree(G / 'base', w)
    shutil.copytree(G / 'inputs', w / 'inputs')
    if tehon:
        shutil.copytree(G / 'tehon', w / 'inputs/手本')
    draft.sh('git init -q .', w); draft.commit(w, 'base')
    figures = draft.FIG_PARTS.format(folder='llm-study')
    prompt = brief.rstrip() + '\n' + (tail.format(folder='llm-study') if tail else draft.WRITER_TAIL.format(folder='llm-study', figures=figures))
    (w.parent / f'{name}.prompt.txt').write_text(prompt, encoding='utf-8')
    res = roles.work(prompt, w, 'opus')
    out = G / 'cand' / name
    if out.exists(): shutil.rmtree(out)
    shutil.copytree(w / 'llm-study/docs', out)
    return name, res['ok'], res['minutes'], round(res['cost'], 1)

if __name__ == '__main__':
    jobs = [(v, i) for v in sys.argv[1].split(',') for i in range(1, int(sys.argv[2]) + 1)]
    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(run, jobs):
            print(*r, flush=True)
