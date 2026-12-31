#!/usr/bin/env python3
import json, os, re, sys
sys.path.insert(0, '/tmp/claude-0/s/479490131189/scratchpad/evalrun/tools')
os.environ.setdefault('ISO_TMP', '/tmp/claude-0/s/479490131189/scratchpad/isotmp')
os.makedirs(os.environ['ISO_TMP'], exist_ok=True)
import iso
D = '/tmp/claude-0/s/479490131189/scratchpad/evalrun/e2'
KEY = json.load(open('/tmp/claude-0/s/479490131189/scratchpad/evalrun/.k9f3/e2_key.json', encoding='utf-8'))

PERSONA = """あなたは、日本の組み込みソフトウェアの開発者です。開発の経験は長いですが、AI を使った開発は、これから学ぶところです。この資料の題材は、名前を聞いたことがある程度です。英語の技術文書を読むのには、時間がかかります。
勉強会の前に、この資料を読んで、要点をつかもうとしています。"""

HOW = """material フォルダに、勉強会の資料の一部（章ごとの Markdown ファイル）と、図の画像（img/）があります。ファイル名の番号の順に、先頭から最後まで読んでください（index.md があれば、最初に読みます）。
本文の「［図：img/〜.png］」は、そこに図が表示されるという印です。その画像ファイルを開いて、図として見てください。
渡したのは資料の一部なので、前の章が入っていないことがあります。「（2章）」のように前の章を指している言葉は、そこで説明されているものとして扱ってください。
あなたは、この題材をすでに知っているかもしれません。それでも、ページに書かれていないことを、自分の知識で補って読まないでください。初めて学ぶ人には、ページに日本語で書かれていることだけが手がかりです。"""

TAIL = """最後に、次の2つも答えてください。
- essence：渡された章が言いたいことを、同僚に話すつもりで、2文以内で
- first_step：読んだ後、自分が最初にすること。書かれていなければ「書かれていない」"""

RA = f"""{PERSONA}

{HOW}

読みながら、つまずいた箇所を、読んだ順に記録してください。つまずくとは、次のどれかです。
- 言葉：言葉の意味がわからない。そこまでに日本語の説明がない（英語のままの語や文、略語を含む）
- 文：1回読んだだけでは、文の意味がとれない。日本語として不自然で、読む流れが止まる
- つながり：なぜ今この話をしているのかがわからない。前の話とつながらない
- 図：図を見ても、何を言いたい図なのかがわからない。図の中の言葉の意味がわからない
- 言いたいこと：節を読み終えても、結局何が言いたかったのかがわからない。または、わかりきったことしか書かれていない
- 行動：読んだ後に、自分が何をすればよいのかがわからない
つまずかなかった箇所は、書かないでください。数を増やす必要はありません。読む手が本当に止まった箇所だけにしてください。「もっと良くできる」というだけの箇所は、書きません。
quote には、つまずいた文をそのまま引用します（図のときは、画像のファイル名）。what には、何がわからなかったか、何を知りたくなったかを、1〜2文で書きます。severity は、読むのをやめたくなるほどなら「大」、止まるが先へ進めるなら「小」です。

{TAIL}"""

RB = f"""{PERSONA}

{HOW}

節ごとに、次の5つを確かめてください。節とは、「##」の見出しから、次の「##」の見出しの前までです。章の題名（「#」）のすぐ下の文章も、1つの節として扱います。
1. point：この節が言いたいことを表している1文を、節の中からそのまま引用する。そういう1文がなければ「ない」
2. unknown_terms：この節に出てくる言葉のうち、ここまでに日本語の説明がなく、初めて学ぶ人には意味がわからないもの。英語のままの語や文、図・表・コードの中の語を含む。なければ空にする
3. link：前の節から、なぜこの話に進むのかが、読んでわかるか。「わかる」か「わからない」で答え、わからないときは link_why に理由を1文で書く
4. figures：この節の図ごとに、図だけを見てわかる「図の言いたいこと」を1文で書く。書けなければ「わからない」。図の中に、意味のわからない言葉があれば unclear_words に書く
5. stuck：1回読んだだけでは意味がとれなかった文、日本語として不自然で読む流れが止まった文を、そのまま引用し、理由を1文で書く。なければ空にする
無理に問題を探す必要はありません。問題のない項目は、空や「わかる」のままにしてください。

{TAIL}"""

RC1 = """あなたは、日本の組み込みソフトウェアの開発者です。開発の経験は長いですが、AI を使った開発は、これから学ぶところです。
勉強会の資料の、章の題名だけを見せます。本文は、まだ読んでいません。

__TITLES__

初めて学ぶあなたが、それぞれの章を読んで答えを知りたい問いを、章ごとに3つ書いてください。「〜とは何か」「なぜ〜が要るのか」「自分は何をすればよいのか」のような、素朴な問いにしてください。"""

RC2 = f"""{PERSONA}

{HOW}

読む前に、あなたは、章の題名だけを見て、次の問いを立てました。

__QUESTIONS__

本文と図を先頭から読み、次の2つをしてください。
1. answers：問いごとに、答えになっている文を、本文からそのまま引用する。status は、答えが書かれていれば「ある」、一部だけなら「一部」、書かれていない、または自分の知識で補わないと答えにならないなら「ない」
2. open_questions：読んでいる途中で新しく生まれた疑問のうち、最後まで読んでも答えが書かれていなかったものを、困る順に5つまで書く。where には、どこを読んで生まれた疑問かを書く。なければ空にする

{TAIL}"""

S = lambda props, req: {"type": "object", "properties": props, "required": req}
STR = {"type": "string"}
SA = S({"issues": {"type": "array", "items": S({"file": STR, "where": STR, "quote": STR, "kind": {"type": "string", "enum": ["言葉", "文", "つながり", "図", "言いたいこと", "行動"]}, "what": STR, "severity": {"type": "string", "enum": ["大", "小"]}}, ["file", "where", "quote", "kind", "what", "severity"])}, "essence": STR, "first_step": STR}, ["issues", "essence", "first_step"])
SB = S({"sections": {"type": "array", "items": S({"file": STR, "heading": STR, "point": STR, "unknown_terms": {"type": "array", "items": STR}, "link": {"type": "string", "enum": ["わかる", "わからない"]}, "link_why": STR,
        "figures": {"type": "array", "items": S({"img": STR, "says": STR, "unclear_words": {"type": "array", "items": STR}}, ["img", "says", "unclear_words"])},
        "stuck": {"type": "array", "items": S({"quote": STR, "why": STR}, ["quote", "why"])}}, ["file", "heading", "point", "unknown_terms", "link", "figures", "stuck"])}, "essence": STR, "first_step": STR}, ["sections", "essence", "first_step"])
SC1 = S({"chapters": {"type": "array", "items": S({"title": STR, "questions": {"type": "array", "items": STR}}, ["title", "questions"])}}, ["chapters"])
SC2 = S({"answers": {"type": "array", "items": S({"q": STR, "quote": STR, "status": {"type": "string", "enum": ["ある", "一部", "ない"]}}, ["q", "quote", "status"])},
         "open_questions": {"type": "array", "items": S({"q": STR, "where": STR}, ["q", "where"])}, "essence": STR, "first_step": STR}, ["answers", "open_questions", "essence", "first_step"])

def titles(pk):
    out = []
    for f in KEY[pk]['mds']:
        if f == 'index.md': continue
        first = open(f'{D}/pk/{pk}/{f}', encoding='utf-8').read().strip().split('\n')[0]
        out.append(re.sub(r'^#+\s*', '', first))
    return out

stage = sys.argv[1]
models = sys.argv[2].split(',')
pks = [k for k, v in KEY.items() if 'misread' not in v['incident']]
jobs = []
for m in models:
    for pk in pks:
        mat = f'{D}/pk/{pk}'
        if stage == 'AB':
            jobs.append({'id': f'RA_{m}_{pk}', 'out': f'{D}/out/RA_{m}/{pk}.json', 'prompt': RA, 'schema': SA, 'material': mat, 'model': m})
            jobs.append({'id': f'RB_{m}_{pk}', 'out': f'{D}/out/RB_{m}/{pk}.json', 'prompt': RB, 'schema': SB, 'material': mat, 'model': m})
        elif stage == 'C1':
            # 問いは、同じ出来事の2つの版で共通にする（題名が違っても、rejected の題名から立てる）
            inc = KEY[pk]['incident']
            base = [k for k, v in KEY.items() if v['incident'] == inc and v['version'] in ('rejected', 'approved')][0]
            if pk != base: continue
            t = '\n'.join('- ' + x for x in titles(pk))
            jobs.append({'id': f'RC1_{m}_{inc}', 'out': f'{D}/out/RC1_{m}/{inc}.json', 'prompt': RC1.replace('__TITLES__', t), 'schema': SC1, 'model': m, 'tools': ''})
        elif stage == 'C2':
            inc = KEY[pk]['incident']
            q = json.load(open(f'{D}/out/RC1_sonnet/{inc}.json', encoding='utf-8'))['out']
            qs = '\n'.join(f"- 「{c['title']}」について：{x}" for c in q['chapters'] for x in c['questions'])
            jobs.append({'id': f'RC_{m}_{pk}', 'out': f'{D}/out/RC_{m}/{pk}.json', 'prompt': RC2.replace('__QUESTIONS__', qs), 'schema': SC2, 'material': mat, 'model': m})
print(len(jobs), 'jobs', flush=True)
n = iso.run_jobs(jobs, workers=int(sys.argv[3]) if len(sys.argv) > 3 else 8, log=f'{D}/log_{stage}_{"_".join(models)}.txt')
print('ran', n)
