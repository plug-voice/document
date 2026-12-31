#!/usr/bin/env python3
"""下書きを作る。新しい文脈の書き手に書かせ、読み比べで1本を選び、別の編集者が直す。

使い方:
    python draft.py <資料のフォルダ> <依頼書.md> [--with <材料のパス> ...] [--n 3]
    python draft.py <資料のフォルダ> --edit <章のファイル名> [...] [--with <材料のパス> ...]
    python draft.py <資料のフォルダ> --wait

時間がかかるので（章を1つ足すなら10分、新しい資料の全体なら30分ほど）、裏で進める。始めるコマンドは、すぐに戻る。
終わるまで、--wait を繰り返して待つ。--wait は、進み具合を表示し、1回で最大100秒待つ。

1. 書き手（Opus）を n 人、資料の写しの中で、別々に走らせる。書き手が読めるのは、資料の写し、
   --with で渡した材料、依頼書だけ。作業中の会話も、スキルも読まない
2. n 本を、審査役（Opus と Fable）が、画面の画像で2本ずつ読み比べ、最も選ばれた1本を残す
3. 残した1本を、編集者（Opus。書き手とは別）が、読む人のつもりで読み、止まる所を直す。これを2回行う
4. 照合役が、下書きの事実を材料と突き合わせ、材料にない記述と、食い違う記述を挙げる
5. 結果を資料のフォルダに書き戻す。ほかの候補と記録は、<資料のフォルダ>/.draft/ に残る（Git には入れない）

--edit を付けると、3 から後だけを、今ある章に対して行う。--fg を付けると、裏に回さず、終わるまで待つ。

この組み合わせは、同じ依頼で書き比べた結果で決めた（reports/勉強会ハーネス 設計と検証.md）。
モデルと回数は、--writer、--editor、--judges、--passes で変えられる。
"""
import argparse
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import roles  # noqa: E402

SKIP = shutil.ignore_patterns(".preview", ".draft", "site", "__pycache__", ".git")

WRITER_TAIL = """
この依頼は、依頼者が不在のまま進めます。次のことを守ってください。
- 質問や確認はできません。迷ったことは自分で決め、最後まで作ってください
- 公開（コミット、プルリクエスト、マージ）はしません
- Web は使えません。調べるのは、このフォルダの中だけにしてください。材料は `inputs/` にあります
- 事実（数値、名前、仕様、手順、画面の表示）は、材料と資料に書かれているものだけを使います。確かめられないことは、書きません
{figures}
- 最後に `mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確かめてください"""

FIG_PARTS = "- 図は、Markdown の表か、図の部品（`{folder}/docs/stylesheets/fig.css` の先頭に、種類と書き方がある）で書きます。画像ファイルは作りません"
FIG_PLAIN = "- 図は、Markdown の表、Mermaid、HTML で書きます。画像ファイルは作りません"

EDITOR = """{target} は、勉強会の資料の、書き上がったばかりの下書きです。あなたは、この下書きを公開の前に読む編集者です。書いた人とは別の人です。

読む人：{reader}
資料の目的：読む人が、20〜30分で読んで本質をつかみ、最初の一歩を踏み出すための入り口です。

読む人のつもりで、先頭から最後まで読んでください。読んでいて止まる所を、直してください。止まる所とは、次のような所です。
- 意味を取り直さないと読めない文。だれが、何を、どうするのかがわからない文
- その場で説明されていない言葉。日本語の意味が付いていない英語
- 日本語として不自然な言い回し。開発の現場でふだん使わない言葉
- 前の文や、前の節と、話がつながらない所

直すときは、次のことを守ってください。
- 内容（事実、理由、条件、数値、例）は変えない。足さない。減らさない
- 章と節の構成、表の行と列、図の形、コードは、そのままにする。直すのは、文と言葉だけ。表と図の中の言葉も、直してよい
- 言葉の説明は、その言葉が出てくる所に、短く添える（表や図の中の英語には、その場に日本語の意味を添える）。表や図の前に、説明だけの文を並べない
- 言葉の説明を足すときは、資料とこのフォルダの材料に書かれていることだけを使う
- 止まらない文は、直さない。好みで言い換えない
- 質問や確認はできません。Web は使えません

直したら、`mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確かめ、直した所を「直す前 → 直した後」の形で、すべて報告してください。"""

JUDGE_HEAD = "あなたは、次の読む人です：{reader}\n\n"
JUDGE_IMAGES = """material フォルダの A と B には、同じ勉強会の資料の2つの版を、画面に表示したときの画像が入っています。A と B のそれぞれについて、ファイル名の順（index があれば最初。次に 01、02、…。同じページは .01、.02 の順）に、すべての画像を開いて、先頭から最後まで読んでください。画像は飛ばさないでください。{scope}"""
JUDGE_TEXT = """material フォルダの A と B は、同じ勉強会の資料の、2つの版です。どちらも、ファイル名の番号の順に、先頭から最後まで読んでください（index.md があれば、最初に読みます）。本文の「［図：img/〜.png］」は、そこに図が表示されるという印です。その画像ファイルを開いて、図として見てください。`<div class="fig …">` で囲まれた箇条書きや表は、画面では、箱と矢印の図として表示されます。{scope}"""
JUDGE_TAIL = """

初めて学ぶあなたにとって、どちらの版が、短い時間で要点がつかめて、読んでいて止まらないかを選んでください。次の点を見ます。
- 何が言いたいのかが、すぐにわかるか
- 話がつながっているか。なぜ今この話をしているのかがわかるか
- 日本語が自然か。言葉の意味がわかるか
- 図が、文より早く伝わるか
- 当たり前のことや、余計な補足が少ないか
長いほうが良い、短いほうが良い、という決め方はしないでください。あなたがこの題材をすでに知っていても、ページに書かれていることだけを手がかりにしてください。

choice には、良いほうを A か B で答えます。reason には、決め手を2文以内で書きます。worst_A と worst_B には、それぞれの版でいちばん悪い所を1つ、引用して書きます。"""
JUDGE_SCHEMA = roles.obj({"choice": {"type": "string", "enum": ["A", "B"]}, "reason": roles.STR, "worst_A": roles.STR, "worst_B": roles.STR})

FACTS = """material フォルダには、勉強会の資料のフォルダ `{folder}/` と、その資料を書くのに使った材料 `inputs/` があります。

{target} は、書き上がったばかりの下書きです。下書きに書かれている事実（数値、製品や機能の名前、仕様、手順、コマンド、画面やファイルに出る文字、引用、英語に付けた日本語の説明）を、1つずつ、材料（`inputs/` と、`{folder}/` の中のほかのファイル）と突き合わせてください。

次のどちらかに当たる記述だけを、挙げてください。
- 食い違う：材料に書かれていることと、合わない
- 材料にない：材料のどこにも書かれていない。または、材料より言い過ぎている（「〜することがある」を「〜する」と書いている、など）

だれでも知っている一般的なこと、書き手の言い換え、例として作った場面は、挙げません。当たる記述がなければ、空のままで構いません。

quote には、下書きの記述を、そのまま写します。source には、突き合わせた材料の場所（ファイル名と、そこに書かれていること）を書きます。材料にないときは「なし」と書きます。"""
FACTS_SCHEMA = roles.obj({"items": {"type": "array", "items": roles.obj({
    "file": roles.STR, "quote": roles.STR, "kind": {"type": "string", "enum": ["食い違う", "材料にない"]}, "source": roles.STR})}})


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True)


def commit(cwd, msg):
    sh(f"git add -A && git -c user.name=draft -c user.email=draft@example.com commit -q --allow-empty -m {msg}", cwd)


def changed(cwd, folder, since="base"):
    """since のコミットから変わった、資料のフォルダの中のファイル。[(状態, 資料のフォルダからの相対パス)]"""
    out = []
    for line in sh(f"git -c core.quotepath=false diff --name-status {since} HEAD -- {folder}", cwd).stdout.splitlines():
        st, path = line.split("\t")[0][0], line.split("\t")[-1]
        rel = path[len(folder) + 1:]
        if not re.match(r"(\.preview|\.draft|site)/", rel):
            out.append((st, rel))
    return out


def build(cwd, folder, site=None, strict=True):
    """ビルドする。site を渡すと、そこに出力を残す。通れば True。"""
    keep = site is not None
    site = site or tempfile.mkdtemp(prefix="site_")
    cmd = ["mkdocs", "build", "-q", "-f", f"{folder}/mkdocs.yml", "-d", str(site)] + (["--strict"] if strict else [])
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=roles._env())
    if not keep:
        shutil.rmtree(site, ignore_errors=True)
    return r.returncode == 0


def chars(cwd, folder, files):
    return sum(len(re.sub(r"\s", "", roles.clean((Path(cwd) / folder / f).read_text(encoding="utf-8")))) for f in files)


def setup(root, name, src, extra):
    """作業フォルダを作る：資料の写しと、材料（inputs/）。"""
    w = root / name
    shutil.copytree(src, w / src.name, ignore=SKIP)
    (w / "inputs").mkdir()
    for p in extra:
        p = Path(p)
        if p.is_dir():
            shutil.copytree(p, w / "inputs" / p.name, ignore=SKIP)
        elif p.is_file():
            shutil.copy(p, w / "inputs" / p.name)
        else:
            sys.exit(f"材料がない：{p}")
    sh("git init -q .", w)
    commit(w, "base")
    sh("git tag base", w)
    return w


def tiles(w, folder, pages, dest):
    """読み比べの役に見せる、画面の画像を作る。作れなければ False。"""
    if shutil.which("node") is None:
        return False
    site = Path(tempfile.mkdtemp(prefix="site_"))
    try:
        if not build(w, folder, site, strict=False):
            return False
        r = subprocess.run(["node", str(HERE / "shots.js"), str(site), str(dest), "--plain"] + pages, capture_output=True, text=True)
        (Path(dest) / "report.json").unlink(missing_ok=True)
        return r.returncode == 0 and any(Path(dest).glob("*.png"))
    finally:
        shutil.rmtree(site, ignore_errors=True)


def choose(root, works, cands, src, folder, reader, judges, say, log):
    """候補を2本ずつ読み比べさせ、最も選ばれた候補の名前を返す。"""
    targets = sorted({Path(f).name for fs in cands.values() for f in fs if Path(f).name != "index.md"})
    existing = sorted(p.name for p in (src / "docs").glob("*.md") if p.name != "index.md")
    partial = [e for e in existing if e not in targets]
    pages = [t[:-3] + ".html" for t in targets] if partial else []
    images = all(tiles(works[n], folder, pages, root / "pk" / n) for n in cands)
    if images:
        scope = f"入っているのは、資料のうち「{'」「'.join(t[:-3] for t in targets)}」のページです。" if partial else ""
        prompt = JUDGE_HEAD.format(reader=reader) + JUDGE_IMAGES.format(scope=scope) + JUDGE_TAIL
    else:
        say("（画面の画像を作れなかったので、Markdown で読み比べる）")
        scope = f"\n\n読み比べるのは、A と B のそれぞれの「{'」「'.join(targets)}」です。ほかの章は、A と B で同じ内容で、前に読んだ章として必要なときだけ参照します。" if partial else ""
        prompt = JUDGE_HEAD.format(reader=reader) + JUDGE_TEXT.format(scope=scope) + JUDGE_TAIL
        for n in cands:
            shutil.rmtree(root / "pk" / n, ignore_errors=True)
            roles.package(works[n] / folder / "docs", root / "pk" / n)
    jobs, meta = [], []
    for x, y in itertools.permutations(cands, 2):
        mdir = root / "pair" / f"{x}_{y}"
        shutil.copytree(root / "pk" / x, mdir / "A")
        shutil.copytree(root / "pk" / y, mdir / "B")
        for model in judges:
            jobs.append((prompt, JUDGE_SCHEMA, mdir, model))
            meta.append((x, y, model))
    say(f"読み比べ：{len(jobs)} 回（審査役 {'、'.join(judges)}。{'画面の画像' if images else 'Markdown'}で読む）")
    wins = dict.fromkeys(cands, 0)
    for (x, y, model), ans in zip(meta, roles.ask_many(jobs)):
        if ans:
            w_ = x if ans["choice"] == "A" else y
            wins[w_] += 1
            log.append(f"  - {model}：{x} と {y} では {w_}。{roles.relabel(ans['reason'], x, y)}")
    winner = max(cands, key=lambda n: (wins[n], -chars(works[n], folder, cands[n])))
    say("選ばれた回数：" + "、".join(f"{n} {wins[n]}" for n in cands) + f"　→ {winner} を残す")
    return winner


def edit(w, folder, files, reader, model, passes, say):
    """編集者に直させる。1回ごとに、新しい文脈で行う。ビルドが通らなくなった回は、取り消す。"""
    commit(w, "before-edit")
    sh("git tag -f before-edit", w)
    target = "、".join(f"`{folder}/{f}`" for f in files)
    reports = []
    for i in range(1, passes + 1):
        res = roles.work(EDITOR.format(target=target, reader=reader, folder=folder), w, model, timeout=3000)
        if not res["ok"] or not build(w, folder):
            sh("git checkout -q . && git clean -fdq", w)
            reports.append(f"## {i}回目\n\n（取り消した：編集者が終えられなかったか、編集の後にビルドが通らなくなった）\n\n{res['report']}")
            say(f"編集者（{model}）{i}回目：取り消した")
        else:
            n = len([l for l in sh(f"git diff -U0 HEAD -- {folder}", w).stdout.splitlines() if l.startswith("+") and not l.startswith("+++")])
            reports.append(f"## {i}回目\n\n{res['report']}")
            say(f"編集者（{model}）{i}回目：{res['minutes']}分、{n}行を直した")
        commit(w, f"edit-{i}")
    return "\n\n".join(reports), sh(f"git -c core.quotepath=false diff before-edit HEAD -- {folder}", w).stdout


def facts(root, w, folder, files, say):
    """下書きの事実を、材料と突き合わせる。結果を Markdown で返す。"""
    m = root / "facts"
    shutil.copytree(w, m, ignore=shutil.ignore_patterns(".git", "site", ".preview", ".draft", "__pycache__", "img-src"))
    target = "、".join(f"`{folder}/{f}`" for f in files)
    ans = roles.ask(FACTS.format(folder=folder, target=target), FACTS_SCHEMA, m, "opus", timeout=2400)
    if ans is None:
        say("照合役：答えを得られなかった。事実は、自分で材料と突き合わせる")
        return "照合役の答えを得られなかった。下書きの事実は、自分で材料と突き合わせる。\n"
    say(f"照合役：材料と合わないかもしれない記述 {len(ans['items'])} 件")
    lines = ["# 材料と合わないかもしれない記述", "",
             "照合役（下書きと材料だけを読んだ別の AI）が挙げた候補である。1件ずつ、材料か一次情報で確かめ、直すか、そのままにする理由を決める。", ""]
    for i, it in enumerate(ans["items"], 1):
        lines += [f"{i}. {it['file']}（{it['kind']}）：「{it['quote']}」", f"    - 材料：{it['source']}"]
    if not ans["items"]:
        lines.append("挙がった記述はない。")
    return "\n".join(lines) + "\n"


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def current(src):
    try:
        return json.loads((src / ".draft" / "current.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def running(cur):
    return bool(cur) and alive(cur["pid"]) and not (Path(cur["run"]) / "done.json").exists()


def start(a, src):
    """裏で始めて、すぐに戻る。"""
    if running(current(src)):
        sys.exit(f"前の下書きが、まだ動いている。`python {Path(__file__).resolve()} {a.folder} --wait` で待つ")
    out = src / ".draft" / time.strftime("run-%Y%m%d-%H%M%S")
    out.mkdir(parents=True)
    with open(out / "log.txt", "w", encoding="utf-8") as log:
        p = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), *sys.argv[1:], "--run", str(out)],
                             stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True)
    (src / ".draft" / "current.json").write_text(json.dumps({"run": str(out), "pid": p.pid, "t": time.time()}), encoding="utf-8")
    print(f"下書きを、裏で作り始めた（章を1つ足すなら10分、新しい資料の全体なら30分ほどかかる）。\n"
          f"終わるまで、次のコマンドを繰り返して待つ。待つ間に、資料のフォルダを変えない。\n"
          f"    python {Path(__file__).resolve()} {a.folder} --wait")


def wait(a, src, seconds=100):
    """裏で動いている下書きを待つ。進み具合を表示する。"""
    cur = current(src)
    if not cur:
        sys.exit("待つ下書きがない。先に、依頼書を渡して始める")
    run = Path(cur["run"])
    end = time.time() + seconds
    while time.time() < end and running(cur):
        time.sleep(2)
    print((run / "log.txt").read_text(encoding="utf-8", errors="replace").rstrip())
    if (run / "done.json").exists():
        if not json.loads((run / "done.json").read_text(encoding="utf-8"))["ok"]:
            sys.exit("\n下書きは、途中で止まった。上の記録を読み、依頼書と材料を見直して、やり直す")
        return
    if not alive(cur["pid"]):
        sys.exit("\n下書きは、途中で止まった（記録が残っていない）。やり直す")
    print(f"\nまだ動いている（始めてから {round((time.time() - cur['t']) / 60)} 分）。もう一度、同じコマンドを実行して待つ")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("brief", nargs="?")
    ap.add_argument("--with", dest="extra", nargs="*", default=[])
    ap.add_argument("--edit", nargs="+", metavar="章のファイル名")
    ap.add_argument("--wait", action="store_true")
    ap.add_argument("--fg", action="store_true")
    ap.add_argument("--run", help=argparse.SUPPRESS)
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--passes", type=int, default=2)
    ap.add_argument("--writer", default="opus")
    ap.add_argument("--editor", default="opus")
    ap.add_argument("--judges", default="opus,fable")
    a = ap.parse_args()
    src = Path(a.folder).resolve()
    if not (src / "mkdocs.yml").is_file():
        sys.exit(f"資料のフォルダではない：{src}")
    if a.wait:
        return wait(a, src)
    roles.need_claude()
    brief = Path(a.brief).read_text(encoding="utf-8") if a.brief else ""
    if not a.edit and not brief.strip():
        sys.exit("依頼書がない。references/brief.md のひな形から書く")
    who = re.search(r"^読む人[：:]\s*(.+)$", brief, flags=re.M)
    if brief.strip() and not who:
        sys.exit("依頼書に「読む人：」の行がない。references/brief.md のひな形から書く")
    if who and re.search(r"(\d+\s*章|(前|ほか|他|先|これまで)の章)(まで)?を?、?(すでに|順に)?読[んみ]", who.group(1)):
        # 前の章を読んだ人と書くと、書き手は言葉の説明を省き、審査役と編集者もそれを通す。依頼者は、足した章だけを読む
        sys.exit("依頼書の「読む人」に、前の章を読んだことが書いてある。その部分を消して、やり直す（references/brief.md の「埋め方」）")
    for p in a.extra:
        if not Path(p).exists():
            sys.exit(f"材料がない：{p}")
    if a.edit:
        missing = [f for f in a.edit if not (src / "docs" / Path(f).name).is_file()]
        if missing:
            sys.exit(f"章のファイルがない：{'、'.join(missing)}")
    if not a.edit and not a.run and not (src / "docs/stylesheets/fig.css").is_file():
        # 図の部品がない古い資料には、先に足す。書き手は、部品があれば、部品で図を書く
        subprocess.run([sys.executable, str(HERE / "add_parts.py"), str(src)], check=True)
    if not a.run and not a.fg:
        return start(a, src)
    out = Path(a.run) if a.run else src / ".draft" / time.strftime("run-%Y%m%d-%H%M%S")
    out.mkdir(parents=True, exist_ok=True)
    ok = False
    try:
        work(a, src, brief, out)
        ok = True
    finally:
        (out / "done.json").write_text(json.dumps({"ok": ok}), encoding="utf-8")


def work(a, src, brief, out):
    folder = src.name
    root = Path(tempfile.mkdtemp(prefix="draft_"))
    log = []

    def say(s):
        print(s, flush=True)
        log.append(s)

    m = re.search(r"^読む人[：:]\s*(.+)$", brief, flags=re.M)
    reader = m.group(1).strip() if m else roles.READER

    if a.edit:
        win = setup(root, "edit", src, a.extra)
        files = [f"docs/{Path(f).name}" for f in a.edit]
    else:
        figures = (FIG_PARTS if (src / "docs/stylesheets/fig.css").is_file() else FIG_PLAIN).format(folder=folder)
        prompt = brief.rstrip() + "\n" + WRITER_TAIL.format(folder=folder, figures=figures)
        names = [f"c{i + 1}" for i in range(a.n)]
        works = {n: setup(root, n, src, a.extra) for n in names}
        say(f"書き手（{a.writer}）を {a.n} 人、走らせる")
        with ThreadPoolExecutor(a.n) as ex:
            results = dict(zip(names, ex.map(lambda n: roles.work(prompt, works[n], a.writer), names)))
        cands = {}
        for n in names:
            commit(works[n], "draft")
            files = [f for st, f in changed(works[n], folder) if st != "D" and f.startswith("docs/") and f.endswith(".md")]
            ok = results[n]["ok"] and files and build(works[n], folder)
            say(f"- {n}：{results[n]['minutes']}分、" + (f"{chars(works[n], folder, files)}字（{'、'.join(files)}）" if ok else "使えない（書けなかったか、ビルドが通らない）"))
            if ok:
                cands[n] = files
                for f in files:
                    (out / "candidates" / n / f).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(works[n] / folder / f, out / "candidates" / n / f)
        if not cands:
            sys.exit("使える下書きが1本もない。依頼書と材料を見直す")
        winner = next(iter(cands))
        if len(cands) > 1:
            winner = choose(root, works, cands, src, folder, reader, a.judges.split(","), say, log)
        win, files = works[winner], [f for f in cands[winner] if Path(f).name != "index.md"] or cands[winner]

    report, diff = edit(win, folder, files, reader, a.editor, a.passes, say)
    (out / "edit.diff").write_text(diff, encoding="utf-8")
    (out / "edit_report.md").write_text(report, encoding="utf-8")
    (out / "facts.md").write_text(facts(root, win, folder, files, say), encoding="utf-8")

    copied = []
    for st, f in changed(win, folder, "base"):
        if st == "D":
            say(f"（消されたファイルは、消していない：{f}）")
            continue
        (src / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(win / folder / f, src / f)
        copied.append(f)
    say(f"書き戻したファイル：{'、'.join(copied) or 'なし'}")
    say(f"かかった費用：約 {roles.spent():.0f} ドル")
    (out / "report.md").write_text("\n".join(log) + "\n", encoding="utf-8")
    shutil.rmtree(root, ignore_errors=True)
    print(f"""
下書きができた。記録：{out}/
- edit_report.md：編集者が直した所（直す前 → 直した後）。足された説明が、材料と合っているかを見る
- facts.md：材料と合わないかもしれない記述。1件ずつ確かめる""" + ("" if a.edit else """
- candidates/：選ばれなかった下書き。良い節や図があれば、取り入れる""") + f"""
次に、python {HERE / 'check.py'} {a.folder} [章のファイル名 ...] --links を実行し、画面の画像を自分で読む""", flush=True)


if __name__ == "__main__":
    main()
