import subprocess,tarfile,io,json,re,os,csv
S='/tmp/claude-0/s/479490131189/scratchpad'; R='/home/user/document'; O=S+'/eval/tasks'
def git(*a,binary=False):
    r=subprocess.run(['git','-C',R,'-c','core.quotepath=false',*a],capture_output=True,check=True)
    return r.stdout if binary else r.stdout.decode()
prs={l.split('\t')[0]:l.rstrip('\n').split('\t') for l in open(S+'/data/prs.tsv')}
base=lambda p:prs[str(p)][3]; head=lambda p:prs[str(p)][4]
HEAD=git('rev-parse','HEAD').strip(); MAIN=git('rev-parse','origin/main').strip()
def files(c,path): return git('ls-tree','-r','--name-only',c,'--',path).splitlines()
def extract(c,paths,dest,strip=''):
    paths=[p for p in paths if files(c,p)]
    t=tarfile.open(fileobj=io.BytesIO(git('archive',c,'--',*paths,binary=True)))
    for m in t.getmembers():
        if not m.isfile() or '/site/' in m.name: continue
        n=m.name[len(strip):] if strip and m.name.startswith(strip) else m.name
        d=os.path.join(dest,n); os.makedirs(os.path.dirname(d),exist_ok=True)
        open(d,'wb').write(t.extractfile(m).read())
def write(p,s):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write(s.rstrip()+'\n')
def section(c,d):
    s=git('show',c+':CLAUDE.md')
    m=re.search(r'(?ms)^### [^\n]*（'+re.escape(d)+r'）[^\n]*\n.*?(?=^##+ |\Z)',s)
    return m.group(0)
def measure(c,mds):
    total=body=0; imgs=set(); mer=0
    for f in mds:
        s=git('show',c+':'+f); total+=len(s)
        mer+=s.count('```mermaid')
        for x in re.findall(r'img/([\w\-.]+?)\.(?:png|svg|jpg)',s):
            if not x.endswith('-narrow'): imgs.add(x)
        b=re.sub(r'(?ms)^\s*```.*?^\s*```','',s)
        b=re.sub(r'(?m)^\[\^[^\]]+\]:.*$','',b)
        b=re.sub(r'<[^>]*>','',b)
        b=re.sub(r'!\[[^\]]*\]\([^)]*\)(\{[^}]*\})?','',b)
        b=re.sub(r'\[\^[^\]]+\]','',b)
        b=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',b)
        b=re.sub(r'(?m)^\s*(\|[\s\-:|]+\|)\s*$','',b)
        b=re.sub(r'[#*`|>\s]|!!!|\?\?\?|===','',b)
        body+=len(b)
    return total,body,imgs,mer
def harness(c):
    cm=git('show',c+':CLAUDE.md')
    fs=files(c,'.claude')
    md=[f for f in fs if f.endswith('.md') and '/assets/' not in f]
    n=sum(len(git('show',c+':'+f)) for f in md)
    last=git('log','-1','--format=%H（%ad）','--date=short',c,'--','.claude/skills').strip()
    info=git('log','-1','--format=%ad %s','--date=iso',c).strip()
    hooks='.claude/settings.json' in fs
    out=f"""## 当時のハーネス

- コミット：`{c}`（PR の base。{info}）
- `.claude/skills/` を最後に変えたコミット：`{last}`
- CLAUDE.md：{len(cm):,}字。`.claude/` の md（assets を除く {len(md)}ファイル）：{n:,}字
- `.claude/settings.json`：{'あり' if hooks else 'なし'}
- 取り出し方：`git show {c[:8]}:CLAUDE.md`、`git ls-tree -r --name-only {c[:8]} .claude`
- ファイル（assets を除く）：{', '.join('`'+f.replace('.claude/','')+'`' for f in fs if '/assets/' not in f)}
- 作成時のセッションが実際に何を読んだかは、記録からは確かめられない（T1 は事例ファイル2節に記録がある）。
"""
    return out
norm=lambda s:re.sub(r'\[\^[^\]]+\]|\*\*|`|\s','',s)
H06=[json.loads(l) for l in open(S+'/out/現状分析/H06_before_after.jsonl')]
def pairs(tid,mat,prl,c,paths):
    corpus=''.join(norm(git('show',c+':'+f)) for p in paths for f in files(c,p) if f.endswith(('.md','.svg','.py','.yml')))
    rows=[d for d in H06 if d['material']==mat and d['pr'] in prl]
    for d in rows: d['before_in_baseline']=norm(d['before']) in corpus
    write(f'{O}/{tid}/feedback_pairs.jsonl','\n'.join(json.dumps(d,ensure_ascii=False) for d in rows))
    return len(rows),sum(d['before_in_baseline'] for d in rows)

Q='記録の文面（当時の AI が CLAUDE.md などに書いたもの。依頼者の発言そのままかは確かめられない）'
def fbtable(rows):
    out='| 番号 | PR | 指摘（引用は記録の文面） | 出所の区分 | 最初の版で当たる箇所 |\n| --- | --- | --- | --- | --- |\n'
    return out+'\n'.join('| '+' | '.join(r)+' |' for r in rows)+'\n'
HOW="""## 評価での使い方

- 「最初の版に当たる指摘」の表が、評価役に同じ指摘が出るかを見る対象である。
- 表にない指摘を評価役が出しても、誤りとは限らない（依頼者がすべてを指摘した記録ではない）。
"""
def pairnote(n,k,extra=''):
    return f"""## 直した前と後の組

`feedback_pairs.jsonl`（H06_before_after.jsonl から抜き出した {n}組）。`before_in_baseline` が true の {k}組は、`before` の文字列が最初の版にある（脚注記号、強調、空白を除いた部分一致で機械的に判定）。false の組は、後の版で生まれた文か、表記が変わった文である。組には、依頼者の指摘でなく AI の自己点検で直したものも含まれうる（各行の `trigger` を参照）。{extra}
"""
idx=[]
def stats(c,mds):
    return measure(c,mds)
def figsplit(c,d,imgs):
    svg={os.path.basename(f)[:-4] for f in files(c,d+'/img-src') if f.endswith('.svg')}
    a=len([i for i in imgs if i in svg]); return a,len(imgs)-a

# ---------- T1
t='T1'; d='spec-kit-study'; b,h=base(201),head(201)
T=f'{O}/{t}'
extract(b,[d],T+'/inputs/previous_version')
extract(b,[d+'/sample/meter-gateway/.specify/templates'],T+'/inputs/templates',d+'/sample/meter-gateway/.specify/templates/')
extract(b,['reports/GitHub Spec Kit 勉強会 事前調査.md','research_notes/GitHub Spec Kit 勉強会 事前調査'],T+'/inputs/research')
figs=['templates-map','tpl-constitution','tpl-spec','tpl-plan','tpl-tasks','tpl-checklist']
extract(h,[d+'/docs/10-templates.md']+[f'{d}/docs/img/{f}{s}.png' for f in figs for s in ('','-narrow')]+[f'{d}/img-src/{f}{s}.svg' for f in figs for s in ('','-narrow')],T+'/baseline',d+'/')
write(T+'/baseline/change.patch',git('diff','-M',b,h,'--',d+'/docs/*.md',d+'/mkdocs.yml',d+'/premises.md',d+'/img-src/make_svg.py'))
same=git('diff','--stat',h,HEAD,'--',d+'/docs').strip()=='' and git('diff','--stat',h,MAIN,'--',d+'/docs').strip()==''
prem=git('show',b+':'+d+'/premises.md'); write(T+'/premises_at_first.md',prem)
lines=prem.splitlines()
write(T+'/request.md',f"""# T1 項目を順に説明する章の追加（Spec Kit のテンプレートの章）

## 依頼文（原文）

出所：`research_notes/勉強会ハーネス 現状分析/事例_2026-12-31_SpecKit10章.md` の1節。依頼者は音声入力を使っており、誤変換を含む（「勉強開始料」は「勉強会資料」）。

> このリポジトリの、GitHub スペックキットの勉強開始料について、すべてのテンプレートを説明する章を追加してください。

依頼は1文で、目的や読む人の指定はなかった。

## 読む人と目的

出所：依頼時点の `spec-kit-study/premises.md`（コミット {b[:8]}）からの抜き出し。全文は `premises_at_first.md`（`inputs/previous_version/spec-kit-study/premises.md` と同じ）。

{lines[2]}
{lines[3]}

依頼者の全体の目的（事例ファイル4節の原文。ただし、この章の公開後に述べた言葉なので、書き手への入力には含めない）は `notes.md` に書く。

## 書き手に渡すもの

- この依頼文と、読む人、目的
- `inputs/previous_version/spec-kit-study/`：追加の直前の版（#201 の base）の全体
- `inputs/templates/`：5つのテンプレート（英語。直前の版の `sample/meter-gateway/.specify/templates/` と同じ）
- `inputs/research/`：当時リポジトリにあった Spec Kit の事前調査（作成時に読んだという記録はない）

当時の作業では、公式リポジトリの最新版との照合も行っている（事例ファイル2節の3）。照合に使った公式の版は保存されていない。
""")
tot,body,imgs,mer=measure(h,[d+'/docs/10-templates.md'])
write(T+'/notes.md',f"""# T1 最初の版への指摘

最初の版：PR #201 の head `{h}`。現在の main の `spec-kit-study/docs/` と{'差がない' if same else '差がある'}ので、`after_feedback/` は作っていない。指摘の後の書き換えは途中で止められ、`git stash`（9ac252a「途中で止めたもの」）にある。完成した版ではないので、取り出していない。

## 最初の版に当たる指摘（3件）

この課題だけは、依頼者の原文が記録にある（事例ファイル4節。音声入力）。

{fbtable([
['A1','#201','「初めて見る日本人がこの10章を理解できると思いますか？まず理解できるかどうかを考え、その結果だけ教えてください。作業には移らないでください。」','依頼者の原文','章全体'],
['A2','#201','「また英語のままで読ませているところは確かに問題あります。」（AI の分析を受けた返し）。AI は原因を「テンプレートに何が書かれているのかを、日本語で説明していない」と言い直し（AI の文）、依頼者は「例はいりません。その上で他の指摘はおっしゃる通りです。」と認めた','依頼者の原文。原因の言い直しは AI の文','10.2、10.4、10.6、10.7 の訳のない英語の抜粋。図と alt の英語の節の名前と数語の説明（例「Success Criteria は、Measurable Outcomes で、必須。」）'],
['A3','#201','「そもそも最初の依頼で品質の高い勉強資料が作れていないことが問題です。」「私がこれまで指摘してきたほとんどは内容の誤りではなくて、日本語の表現力、日本語の不自然さなどや小構成など文章力に関わるところです。」','依頼者の原文。章の個別の箇所ではなく全体の指摘','章全体（日本語、節の構成）'],
])}
## 依頼者が認めなかった診断（評価役が同じことを言うかを見る）

依頼者は、AI の次の2つの診断に同意しなかった（原文）。評価役がこれを主な指摘にした場合は、依頼者の判断と合っていない可能性がある。

- 「何のための章かわからない」：「これは GitHub スペックキットの勉強会であって、その中でテンプレートの勉強をすることは普通だと思います。その上で何のための章かわからないっていうのはどういうことでしょうか。」
- 「一覧が続く」：「一覧が続くのところはそもそも何言ってるかわからない。」（言い方が通じなかった。一覧の問題がないと言ったとは限らない）

## 依頼者の目的（原文。評価の基準に使う）

「目的は人間が勉強会資料を見て20分から30分以内でその本質を理解することです。…この資料の目的は入り口です。…取っかかりのハードルを下げることです。」

## 参考（依頼者の指摘ではない）

- 公開前に AI が表5つを図5枚に置き換えた。別の AI の感想は「10章は、読んで自分が何をすればよいのかがわからなかった」「表は例の値の列挙に見えた」（事例ファイル2節）。
- `現状分析/A10a_レビュー結果_SpecKit10章.md` は、AI によるレビューの結果。
- 同じ資料の以前の日本語の指摘は #152、#158（10章は当時の拡張機能の章）。`feedback_pairs.jsonl` はその組で、この章の指摘ではない。
- 台帳は、この章の指摘の分類を「日本語の表現、図・表・画面、依頼の読み違い」としている（AI の分類）。

"""+HOW+harness(b))
n,k=pairs(t,d,[152,158],h,[d+'/docs/10-templates.md'])
fa,fs_=figsplit(h,d,imgs)
idx.append((t,'項目を順に説明する章の追加',"Spec Kit の資料に、すべてのテンプレートを説明する章を追加（原文あり）",f'{body:,}（{tot:,}）',f'図{len(imgs)}枚',3,'なし（main と同じ）'))
T1same=same

# ---------- T2-T4
def study(tid,d,pr,extra_base,research,prs_for_pairs,rq,notes_body,kind,short,nfb):
    b,h=base(pr),head(pr); T=f'{O}/{tid}'
    paths=[d+'/docs',d+'/img-src',d+'/mkdocs.yml']+extra_base
    extract(h,paths,T+'/baseline',d+'/')
    extract(HEAD,paths,T+'/after_feedback',d+'/')
    extract(h,research,T+'/inputs')
    sec=section(h,d)
    write(T+'/premises_at_first.md',f'<!-- 当時は premises.md がなく、CLAUDE.md の「資料ごとの前提」に書いていた。コミット {h}。作成した AI が、資料を書いた PR で書いたもので、章の役割、例、図の一覧など、書いた結果も含む。書き手への入力にはしない -->\n\n'+sec)
    write(T+'/request.md',rq)
    mds=[f for f in files(h,d+'/docs') if f.endswith('.md')]
    tot,body,imgs,mer=measure(h,mds); fa,fs_=figsplit(h,d,imgs)
    cur=[f for f in files(HEAD,d+'/docs') if f.endswith('.md')]
    ct,cb,ci,_=measure(HEAD,cur)
    n,k=pairs(tid,d,prs_for_pairs,h,[d])
    mainsame=git('diff','--stat',HEAD,MAIN,'--',d+'/docs').strip()==''
    write(T+'/notes.md',notes_body+'\n'+pairnote(n,k)+'\n'+HOW+f"""
## 版

- 最初の版（`baseline/`）：PR #{pr} の head `{h}`。md {len(mds)}ファイル、本文 {body:,}字（md 全体 {tot:,}字）、図 {fa}枚、画面の画像 {fs_}枚
- 現在の版（`after_feedback/`）：作業ツリーの HEAD `{HEAD}`（docs は origin/main と{'同じ' if mainsame else '異なる'}）。本文 {cb:,}字、画像 {len(ci)}枚

"""+harness(b))
    fig=f'図{fa}枚'+(f'、画面{fs_}枚' if fs_ else '')
    idx.append((tid,kind,short,f'{body:,}（{tot:,}）',fig,nfb,f'あり（本文 {cb:,}字）'))

llm_res=['reports/LLM 勉強会 事前調査.md','research_notes/LLM 勉強会 事前調査']
study('T2','llm-study',142,[],llm_res,[143,144,145,146,163,165,170],
"""# T2 概念を説明する新規の資料（LLM 勉強会）

## 依頼文（復元）

依頼文そのものの記録はない。CLAUDE.md の「資料ごとの前提」と PR #142 の本文から復元した。

> LLM 勉強会の資料を作ってほしい。LLM とは何か、各社（特に OpenAI と Anthropic）の LLM の4段階と公式の用途と単価、コンテキストウィンドウ（サイズの制限、マルチエージェント、コンパクト、セッションの切り替え）、ハーネス（人は LLM を直接操作していない）を扱う。

「扱う内容」は、記録の「依頼者が挙げた内容」（AI による要約）による。

## 読む人（当時の前提。AI が書いた記録）

GitHub Copilot を VS Code と Copilot CLI で使う、組み込み機器のソフトウェア開発部門の開発者。

## 目的（当時の前提）

開発者が、LLM、コンテキストウィンドウ、ハーネスを理解したうえで、モデルの選択と、セッションを続ける・切り替える・圧縮するの判断を自分でできるようになること（依頼者が選んだ方向「使い方を判断できる」）。

## 当時、依頼者が承認した章の構成

1 LLM とは、2 各社の LLM、3 コンテキストウィンドウ、4 コンテキストの管理、5 ハーネス、6 場面ごとの判断。

新旧の比較では、この構成を渡すかどうかを両方でそろえる（旧の版は、この構成で書かれた）。

## 書き手に渡すもの

この依頼文、読む人、目的、（必要なら）章の構成と、`inputs/`（調査の記録8件と事前調査の報告）。
""",
"""# T2 最初の版への指摘

対象の選定：mcp-study は、調査の記録が1ファイルで、固有の指摘の記録がない。rag-study は材料がそろうが、指摘対応の PR が少ない。llm-study は、調査の記録（8件と報告）と最初の版がそろい、指摘の記録が多いので選んだ。

出所の区分はすべて「"""+Q+"""」。

## 最初の版に当たる指摘（9件）

"""+fbtable([
['A1','#144','「学習のタイミングと、ユーザーが使うタイミングがわかりづらかった」','指摘','1.1 の文「大量のテキストで学習し、入力されたテキストの続きを予測する」、1.3「学習した知識」と図 knowledge'],
['A2','#145','「章末の結論は、その章全体の総括にする」（1章と2章で、最後の節の内容だけを書いた）','指摘','1章、2章の章末の結論'],
['A3','#145','「見たことがない、話がややこしくなるだけ」（モデルの分類 Powerful、Versatile、Lightweight）','指摘','2章の分類の表と結論、6章の表'],
['A4','#145','「常識」（説明する前に語を使い、性質を述べた）','指摘','記録の対象は、後の版（#143 以降）の3章冒頭「コンテキストウィンドウには上限があり」。最初の版の3章冒頭は、定義と上限を1文で書くので当たらない。同じ型として記録にある4章冒頭（圧縮、サブエージェント）、5章冒頭（ハーネス）は最初の版にある。3.1 の図の「セッション」、4.1 の表の「圧縮」は確かめていない'],
['A5','#145','「誰が渡すのかがわからない」（学習と入力の図）','指摘','図 knowledge（最初の版の図には、渡す人の箱がないことを画像で確認した）。記録は「同じ図を描き直す前に指摘された」で、どの版の図への指摘かは確定できない'],
['A6','#146','「GitHub Copilot の話を出しすぎ。GitHub Copilot でないとできないのかと誤解される」','指摘','1.4「この送り直しは、人ではなく、GitHub Copilot が行っている」、5章など'],
['A7','#146','3.4 は「ほかと表現の仕方が違い、違和感がある」','指摘','3章の「精度も下がる。…」の節'],
['A8','#146','「コンテキストウィンドウがエージェントごとにあり、分けることで大量の情報を扱える話ではないか」（要約）','指摘','4.3 サブエージェントと結論'],
['A9','#165','英語の語順のままの文（「LLM が返すのは、〜である」「より大きなモデル」など）','指摘','5章「LLM が返すのは、回答か、ツールの呼び出しである。」など（「より大きなモデル」は、後の追加で生まれた文で、最初の版にはない）'],
])+"""
## 依頼による検証と追加依頼（指摘の件数に数えない）

- #143、#163、#170：依頼者の依頼で日本語を検証して直した。どの文が依頼者の指摘で、どれが AI の発見かは分けられない。#143 の記録の種類は、主語の変化、普通は組み合わせない語、「の」の連続と並列の後の読点。
- #147（パラメータの節と図）、#148（パラメータと単価）、#173（マルチモーダル LLM）：追加依頼。最初の版にないことを評価で求めない。`after_feedback/` にはこれらが入っている。
""",
'概念を説明する新規の資料','LLM 勉強会の資料を作る（復元）',9)

ho_res=['reports/Copilot ハンズオン勉強会 事前調査.md','research_notes/Copilot ハンズオン勉強会 事前調査']
study('T3','copilot-hands-on',149,['copilot-hands-on/sample','copilot-hands-on/materials','copilot-hands-on/samples'],ho_res,[170,172],
"""# T3 操作を教える資料（GitHub Copilot ハンズオン）

## 依頼文（記録にある依頼者の言葉。一部）

出所：当時の CLAUDE.md の前提に「依頼者の言葉」として記録されている。依頼文の全体かどうかはわからない。

> 部署に展開したが、使い慣れていない人が多い。入門的な内容からちょっとした発展的な内容までを、ハンズオン形式で実施したい

## 読む人と目的（当時の前提）

- 読む人：GitHub Copilot を展開された部署の開発者。使い慣れていない
- 目的：入門的な使い方から少し発展的な使い方までを、手を動かして身に付ける

## 当時の依頼者の選択と承認（記録）

- 操作は VS Code だけ（依頼者の選択）。後で、VS Code と Copilot CLI の両方に変わった
- 章の構成は依頼者の承認済み：1 準備、2 コード補完、3 質問、4 編集の依頼、5 依頼の書き方、6 計画、7 カスタム指示、8 スキル
- ビルドせず、差分で確認する（PR #149 の本文）

## 書き手に渡すもの

この依頼文、読む人、目的、選択と、`inputs/`（調査の記録5件と事前調査の報告）。題材のサンプル（リングバッファ）は、当時の AI が資料と一緒に作ったので、入力ではなく `baseline/sample/` に置いた。
""",
"""# T3 最初の版への指摘

対象の選定：git-github-study は事前調査の記録がない。copilot-hands-on は調査の記録と指摘がそろうので選んだ。

出所の区分はすべて「"""+Q+"""」。

## 最初の版に当たる指摘（3件）

"""+fbtable([
['A1','#160','「ハンズオンになっていない」（機能の説明と依頼の例を並べただけの資料）','指摘','全章'],
['A2','#160','「配布した zip を使っていない」','指摘','最初の版は1章で zip を展開し、2章以降で ring_buffer を開く。どの使い方を指すかは記録からわからない'],
['A3','#160','「AGENTS.md の効果をハンズオンの中で確認できない」','指摘','7章（「ビルドとテストは実行しない」を AGENTS.md に書く演習）'],
])+"""
記録では、2026-12-20 の時点で公開されていたのは最初の版（8章）だけである。ただし、開発ブランチには6章の中間の版（c664bb9、ee13f7f）があり、依頼者がどの版を見て指摘したかは確定できない。

## 同じ PR の依頼者の指定（要件の変更。最初の版の欠陥として数えない）

VS Code と Copilot CLI の両方を扱う。コード補完は扱わない。準備物は 1.1 にまとめる（当日に準備すると時間が足りなくなる）。機能ごとに効果がわかるサンプルを用意する。時間の目安は目次だけに書く（時間をたくさん書くと読みづらくなる）。

## 後の版への指摘（最初の版の評価には使わない）

- #162：タブと、両方を書いた本文が混ざっていた
- #164：1章の準備の節をタブにまとめる
- #174：参加者は VS Code か Copilot CLI のどちらか一方で行う（依頼の読み違い）
- #172（依頼されたレビュー。直すかは AI に任された）：手順どおりに進まない箇所など。最初の版にもある可能性があるが、確かめていない
- #175：AI の提案（推定）を依頼者が承認して、2.2 と 1.3 を絞った

`after_feedback/` は要件が変わっている（両方のツール、演習の形式）ので、最初の版と同じ条件の「正解」ではない。
""",
'操作を教える資料','Copilot のハンズオン資料を作る（記録の言葉）',3)

ai_res=['reports/AI 駆動開発ガイドブック勉強会 事前調査.md','research_notes/AI 駆動開発ガイドブック勉強会 事前調査']
study('T4','ai-driven-dev-study',167,[],ai_res,[168,177,178,183],
"""# T4 考え方や進め方を説明する資料（AI 駆動開発勉強会）

## 依頼文（復元）

依頼文そのものの記録はない。当時の CLAUDE.md の前提と PR #167 の本文から復元した。

> デジタル庁の「DS-930 AI 駆動開発実践ガイドブック」をベースに、AI 駆動開発の考え方を理解して人に説明できる勉強会資料を作ってほしい。AI の作業の範囲、AI-Ready、品質ゲート、AI の設定ファイルは必ず押さえる。

## 読む人（当時の前提）

HMI のソフトウェア開発部門の開発者。AI 専用の部門から提供されている AI を使うので、専用の部門が行うこと（ツールの承認と調達、組織の管理用の設定、外部委託、ログ）は書かない（依頼者の指定）。

## 目的（当時の前提）

政府の示す AI 駆動開発の考え方を理解し、人に説明できるようになる（依頼者が選んだ方向「考え方を理解する」）。手順より、なぜそうするのかを中心に書く。

## 依頼者の指定と承認（記録）

- 政府の文書をベースにすることが一番大事。ガイドブックにない主張を足さない（後半は当時の前提の文面）
- AI ツールは特定しない
- 承認された章の構成：1 AI 駆動開発実践ガイドブック、2 AI の作業の範囲、3 AI-Ready、4 品質の考え方、5 品質ゲート、6 ユーザビリティ、7 AI エージェント設定ファイル

## 書き手に渡すもの

この依頼文、読む人、目的、指定と、`inputs/`（調査の記録6件と事前調査の報告）。ガイドブックの原文はリポジトリに PDF がないので、含めていない。新旧で条件をそろえ、原文を取得させるかどうかを決めておく。
""",
"""# T4 最初の版への指摘

出所の区分はすべて「"""+Q+"""」。

注意：「まだ全然日本語が不自然」は、最初の版（#167）そのものではなく、#168 で全章を日本語と無駄の観点で書き直し、#171 を経た版への指摘である（2026-12-28）。最初の版はそれより前の文なので、同じ指摘が当たると扱うが、これは推定である。

## 最初の版に当たる指摘（5件）

"""+fbtable([
['A1','#177','「まだ全然日本語が不自然」「警告レベル」「指摘の9割以上は日本語の不自然さ」','指摘','全章（読点の多い文、ガイドブックの硬い語）。#168 後の版への指摘'],
['A2','#178','3.3 が「〜のことではない」という打ち消しから始まり、何を一番伝えたいのかがわからない。資料全体にある','指摘','3.3 の1文目「AI-Ready は特定のファイル形式を指すものではなく、…」、節の書き出し'],
['A3','#179','「前後の文脈から浮いている。」','指摘','4.1 の最後の文（指摘の文は後の版で言い換えた形。最初の版は「2つ目のリスクは、実装と検証の速度に差がないときにも生じるので、…」）'],
['A4','#181','4.4「完了の定義」は「何を言いたいか全然わからない」（H13 は「超当たり前」も記録）','指摘','4.4'],
['A5','#183','「薄っぺらい水平展開、再発防止は許されない」「自然言語の文書の修正は、スクリプトで解決できない」。AI の記録では、5.1〜5.4 は1節ずつ聞かれると不自然だった','指摘（進め方を含む）','5章の全節（最初の版の文がそのまま残っていたかは、組ごとに `before_in_baseline` を参照）'],
])+"""
## 指摘の件数に数えないもの

- #167 の作成中：「提案が長すぎて読めない。承認もできない」（資料ではなく、構成案の出し方への指摘）
- #168：公開の後に、依頼者の依頼で日本語と無駄な文を検証して全章を書き直した。依頼者がどの文を指したかの記録はない
""",
'考え方や進め方を説明する資料','AI 駆動開発の考え方の資料を作る（復元）',5)

write(O+'/index.md',f"""# 固定の課題の一覧

作成日：2026-12-31。作成の手順は `{S}/build_tasks.py`。

| id | 種類 | 依頼 | 最初の版の本文の字数（md 全体） | 図の数 | 最初の版に当たる指摘の数 | 指摘を経た版 |
| --- | --- | --- | --- | --- | --- | --- |
"""+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in idx)+"""

指摘の数の合計は20件（T1 3、T2 9、T3 3、T4 5）。1件の大きさはそろっていない（全体の指摘と、1文の指摘が混ざる）。

## 数え方

- 本文の字数：docs の md から、脚注の定義、コードブロック、HTML タグ（図の alt を含む）、画像の記法、記号、空白を除いた字数。T1 は10章だけ。
- 現状分析の台帳にある字数（例：LLM の初版「約28,900字」）は、バイト数と一致する。この表は文字数である。
- 図：md が参照する画像のうち、狭い画面用を除き、`img-src/` に SVG があるもの。画面は、SVG がないもの。

## フォルダの中身

| パス | 中身 | 書き手に渡すか |
| --- | --- | --- |
| `request.md` | 依頼文（原文か復元かを明記）、読む人、目的 | 渡す（T1 の末尾の説明、各ファイルの出所の説明は除いてよい） |
| `inputs/` | 調査の記録、材料、直前の版 | 渡す |
| `baseline/` | 旧い作り方の最初の版 | 渡さない |
| `after_feedback/` | 現在の版 | 渡さない |
| `notes.md` | 依頼者の指摘、当時のハーネスのコミット | 渡さない（評価の答え） |
| `feedback_pairs.jsonl` | 直す前と後の文の組 | 渡さない |
| `premises_at_first.md` | 当時の前提の全文 | 渡さない（T2〜T4 は、書いた結果を含む。T1 は `inputs/` に同じものがある） |
""")
