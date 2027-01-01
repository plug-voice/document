"""指摘役：依頼者が別の章で指摘した箇所を例として渡し、同じ種類の箇所を挙げさせる。"""
import json, sys, shutil, itertools
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import roles

S = Path('/tmp/claude-0/s/479490131189/scratchpad')
SPOTS = [
 (1, '章の最初の文「この章を読むと、Spec Kit が作成する文書のどこに何が書かれるかと、人が最初に確認する場所がわかる。」', '「人が最初に確認する場所がわかる」が何を言っているのかわからない。何の場所の話なのか。文書の置き場所の話なのか、文書の中の見出しの話なのかがわからない。これは人間に伝わらない'),
 (2, '表のセル「`checklists/` のファイル　要件の書き方を確認する項目」', '「要件の書き方を確認する項目」が何を言っているのかわからない'),
 (3, '「人がテンプレートを開いて書き込む必要はない。人がするのは、作成された文書の確認である。」', '余計な補足である。わざわざ書くことではない。余計な補足があると、本当に伝えたいことが紛れる'),
 (4, 'コードの注釈「`<!-- … -->`：AI エージェントへの指示。ここでは『適切な境界条件や異常時の例で埋める』と指示している」', 'これはコメントではないのか。`<!--` で始まる部分が何を示しているのかの説明がわかりにくい'),
 (5, 'コードの注釈「`[boundary condition]`：空欄。この行は『[境界条件] のとき、どうなるか』という意味で、AI エージェントが、空欄を機能に合わせた内容に置き換える」', '「空欄」と言われても、何の説明をされているのかが全くわからない'),
 (6, 'テンプレートごとの説明の節（5つの節で、それぞれ600〜800字）', '悪くはないが、文章量が多い。入り口としてはハードルが高い。全部読むのはしんどい。AI は速く読めるが、人が全部読むのはコストがかかる'),
 (7, '章の最後の節「最初にすること」（例の文書を読む、原則を作成する、spec.md を作成する、前提を確認する、の4つの手順）', '何が言いたいのかわからない。何のためにこの節があるのか。本当に必要か'),
 (8, '章末のまとめ「テンプレートの空欄は AI エージェントが埋めるので、人は作成された文書を確認する。まず spec.md を1つ作成し、Assumptions から読む。」', 'テンプレートを説明する章なのに、なぜこの指示をするのか。何の目的の章なのかが伝わらない。何を伝えたい資料なのかが伝わってこない'),
]
PROMPT = """material/text.md は、技術勉強会資料の1章である。material/examples.md には、依頼者が別の章を読んで指摘した箇所と、依頼者の言葉が書かれている。先に examples.md を読み、次に text.md を読む。

依頼者は日本人で、資料を初めて読む開発者の立場で読む。依頼者が text.md を読んだときに指摘しそうな箇所を挙げる。探すのは、次の種類の箇所である。

1. 何を指しているのかが1つに決まらない語や文
2. 語句を詰め込みすぎて、意味が取れない説明（表のセルや図の中の語句を含む）
3. 読む人が実物を見て思い浮かべる名前と、説明に使っている語が合っていない箇所
4. なくても読む人が困らない補足
5. 章の目的に合わない節や文
6. 文章量が多すぎる箇所

examples.md と似た言い回しを探すのではない。初めて読む人の立場で先頭から1文ずつ読み、表のセルや図の中の語句も1つずつ読む。意味を自分の言葉で言い直せない箇所、読む人の役に立たない箇所を挙げる。問題のない箇所は挙げない。指摘がなければ、空のリストを返す。

- items：指摘の一覧。quote は本文の該当箇所（一字一句そのまま。節全体を指すときは見出し）、kind は上の種類の番号、why は依頼者が言いそうな指摘を1文で"""
SCHEMA = roles.obj({'items': {'type': 'array', 'items': roles.obj({'quote': roles.STR, 'kind': {'type': 'integer'}, 'why': roles.STR})}})

def examples(ids):
    out = ['# 依頼者が別の章で指摘した箇所', '']
    for i, q, w in SPOTS:
        if i in ids:
            out += [f'## 箇所', q, '', f'依頼者の言葉：{w}', '']
    return '\n'.join(out)

def run(items, ids, models, tag):
    jobs, keys = [], []
    for k, p in items.items():
        d = S / 'crit/items' / tag / k
        if d.exists(): shutil.rmtree(d)
        d.mkdir(parents=True)
        (d / 'text.md').write_text(roles.clean(Path(p).read_text(encoding='utf-8')), encoding='utf-8')
        (d / 'examples.md').write_text(examples(ids), encoding='utf-8')
        for m in models:
            jobs.append((PROMPT, SCHEMA, str(d), m)); keys.append((k, m))
    res = roles.ask_many(jobs, workers=8)
    return [dict(item=k, model=m, items=(a or {}).get('items')) for (k, m), a in zip(keys, res)]

if __name__ == '__main__':
    tag, ids = sys.argv[1], set(int(x) for x in sys.argv[2].split(','))
    items = dict(a.split('=', 1) for a in sys.argv[3:])
    rows = run(items, ids, ('opus', 'fable'), tag)
    Path(f'{tag}.jsonl').write_text('\n'.join(json.dumps(x, ensure_ascii=False) for x in rows), encoding='utf-8')
    for r in rows:
        print('==', r['item'], r['model'], len(r['items'] or []))
        for it in r['items'] or []:
            print(f"  [{it['kind']}] {it['quote'][:70]} | {it['why'][:100]}")
    print('cost', round(roles.spent(), 1))
