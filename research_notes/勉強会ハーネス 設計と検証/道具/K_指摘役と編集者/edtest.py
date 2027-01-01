"""指摘役が挙げた箇所を、編集者に直させる（文を増やさない）。直す前と後を残す。"""
import json, sys, shutil, re
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import roles, draft

S = Path('/tmp/claude-0/s/479490131189/scratchpad')
EDITOR = """{target} は、勉強会資料の下書きである。あなたは、公開前にこの下書きを修正する編集者で、書いた人とは別の人である。

読む人：{reader}
資料の目的：読む人が20〜30分で読み終え、要点を理解するための入門資料である。

`inputs/手本/` にある3つの章は、依頼者が「日本語として自然で読みやすい」と認めた資料である。先に手本を読む。

`inputs/指摘.md` は、別の読み手が下書きを読んで挙げた、読む人に伝わらない可能性のある箇所である。1件ずつ本文で確認し、指摘が当たっている箇所を修正する。当たっていない指摘は、修正しない。

修正の方法は、次の3つから選ぶ。
- 言い換える：指す対象が1つに決まる具体的な名前に置き換える。読む人が実物を見て思い浮かべる名前（コメント、角括弧の欄、ファイル名など）を使う
- 削除する：なくても読む人が困らない文、表の行、補足は削除する
- 例を差し替える：前提の知識がないと理解できない例は、材料にある、より単純な例に差し替える

修正の条件：
- 文を増やさない。修正後の章の文章量は、修正前以下にする
- 事実（数値、名前、仕様、手順）は変更しない。材料と資料に書かれていない内容は追加しない
- 章と節の構成、図の形、コードは変更しない
- 文体は手本に合わせる
- 指摘されていない箇所は変更しない
- 質問や確認はできない。Web は使用できない

修正後、`mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確認する。最後に、修正した箇所を「修正前 → 修正後」の形ですべて報告し、修正しなかった指摘には理由を1行で添える。"""

def flags_md(rows):
    seen, out = [], ['# 読む人に伝わらない可能性のある箇所', '']
    for r in rows:
        for it in r['items'] or []:
            q = it['quote'].strip()
            if any(q[:25] == s[:25] for s in seen):
                continue
            seen.append(q)
            out += [f'- 「{q}」', f'    - {it["why"]}']
    return '\n'.join(out) + '\n', len(seen)

def main(name, work_dir, folder, files, crit_jsonl, item, reader):
    w = S / 'crit/work' / name
    if w.exists(): shutil.rmtree(w)
    shutil.copytree(work_dir, w, ignore=shutil.ignore_patterns('.git'))
    rows = [json.loads(l) for l in open(crit_jsonl, encoding='utf-8')]
    md, n = flags_md([r for r in rows if r['item'] == item])
    (w / 'inputs/指摘.md').write_text(md, encoding='utf-8')
    if not (w / 'inputs/手本').exists():
        shutil.copytree(S / 'g1/tehon', w / 'inputs/手本')
    draft.sh('git init -q .', w); draft.commit(w, 'before')
    target = '、'.join(f'`{folder}/docs/{f}`' for f in files)
    res = roles.work(EDITOR.format(target=target, reader=reader, folder=folder), w, 'opus', timeout=3000)
    print(name, '指摘', n, '件', res['ok'], res['minutes'], '分', round(res['cost'], 1), 'build', draft.build(w, folder))
    (S / 'crit' / f'{name}.report.md').write_text(res['report'], encoding='utf-8')
    (S / 'crit' / f'{name}.diff').write_text(draft.sh(f'git -c core.quotepath=false diff -- {folder}', w).stdout, encoding='utf-8')
    for f in files:
        a = roles.clean((Path(work_dir) / folder / 'docs' / f).read_text(encoding='utf-8')); b = roles.clean((w / folder / 'docs' / f).read_text(encoding='utf-8'))
        cnt = lambda t: len(re.sub(r'\s', '', re.sub(r'```.*?```', '', t, flags=re.S)))
        print('  ', f, cnt(a), '→', cnt(b))

if __name__ == '__main__':
    R1 = 'GitHub Copilot を VS Code と Copilot CLI で使用している、組み込み機器のソフトウェア開発部門の開発者。開発経験は長いが、Spec Kit は使用したことがない。英語の資料を読むには時間がかかる。'
    main('t1_3_ed', S / 'g2/work/t1_3', 'spec-kit-study', ['13-templates.md'], S / 'crit/full.jsonl', 't1_3', R1)
