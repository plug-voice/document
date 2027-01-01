#!/usr/bin/env python3
"""下書きを作る。新しい文脈の書き手に書かせ、依頼者の評価を基準にして1本を選び、伝わらない箇所を別の編集者が修正する。

使い方:
    python draft.py <資料のフォルダ> <依頼書.md> [--with <材料のパス> ...] [--n 3]
    python draft.py <資料のフォルダ> --edit <章のファイル名> [...] [--with <材料のパス> ...]
    python draft.py <資料のフォルダ> --wait

時間がかかるため（章を1つ追加する場合は約15分、新しい資料の全体では約25分）、バックグラウンドで実行する。
開始のコマンドはすぐに戻る。終了するまで、--wait を繰り返して待つ。--wait は進行状況を表示し、1回で最大100秒待つ。

1. 書き手（Opus）を n 人、資料のコピーの中で別々に実行する。書き手が読めるのは、資料のコピー、
   --with で渡した材料、文体の手本（assets/example/）、依頼書だけである。作業中の会話とスキルは読まない
2. n 本の文体を、依頼者の評価を基準にして判定し（gate.py）、合格した中で最も点の高い1本を残す
3. 残した1本から、伝わらない可能性のある箇所を挙げる（gate.py）
4. 編集者（Opus。書き手とは別）が、挙がった箇所を修正する。削除を先に検討し、削除で解決できない場合だけ言い換える
5. 編集者が書き換えた行を、判定役と指摘役が読み直す。再び挙がった行は、編集者が、削除するか、書き換える前の文に戻す。
   この2回目の修正では、言い換えを道具が取り消す。編集者が書き換えた文は、読み直しを通ってから資料に入る
6. 修正後に文体の判定が不合格になった場合と、10点以上下がった場合は、4 と 5 を取り消す
7. 照合役が、下書きの事実を材料と照合し、材料にない記述と食い違う記述を挙げる
8. 結果を資料のフォルダに書き戻す。ほかの候補と記録は、<資料のフォルダ>/.draft/ に残る（Git には入れない）

5 は、編集者が書き換えて作った文を、依頼者が不自然だと評価したために追加した（見本3の最初の文）。

--edit を付けると、3 以降だけを既存の章に対して行う。--fg を付けると、バックグラウンドにせず、終了まで待つ。

この手順は、同じ依頼で書き比べた結果と、依頼者の評価で決めた（reports/勉強会ハーネス 設計と検証.md）。
モデルは --writer、--editor、--judges で変更できる。
"""
import argparse
import difflib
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
import gate  # noqa: E402
import roles  # noqa: E402

SKIP = shutil.ignore_patterns(".preview", ".draft", "site", "__pycache__", ".git")

WRITER_TAIL = """
この依頼は、依頼者が不在の状態で進める。次の条件で作業する。
- 質問や確認はできない。判断に迷う点は自分で決め、最後まで作成する
- 公開（コミット、プルリクエスト、マージ）は行わない
- Web は使用できない。調査はこのフォルダの中だけで行う。材料は `inputs/` にある
- 事実（数値、名前、仕様、手順、画面の表示）は、材料と資料に書かれている内容だけを使用する。確認できない内容は書かない
- `inputs/手本/` にある章は、依頼者が「日本語として自然で読みやすい」と認めた資料である。題材は異なるが、文体をこの手本に合わせる。合わせるのは、語彙、文の長さ、読点の打ち方、章と節の書き出し、文と図表の割合である。書き始める前に、手本をすべて読む
{figures}
- 最後に `mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確認する"""

FIG_PARTS = "- 図は、Markdown の表か、図の部品（`{folder}/docs/stylesheets/fig.css` の先頭に種類と書き方の説明がある）で作成する。画像ファイルは作成しない"
FIG_PLAIN = "- 図は、Markdown の表、Mermaid、HTML で作成する。画像ファイルは作成しない"

EDITOR = """{target} は、勉強会資料の下書きである。あなたは、公開前にこの下書きを修正する編集者で、書いた人とは別の人である。

読む人：{reader}
資料の目的：読む人が20〜30分で読み終え、要点を理解するための入門資料である。

`inputs/手本/` にある章は、依頼者が「日本語として自然で読みやすい」と認めた資料である。先に手本を読む。

`inputs/依頼書.md` は、書き手に渡した依頼書である。依頼と章の目的を確認する。

`inputs/指摘.md` は、別の読み手が下書きを読んで挙げた、読む人に伝わらない可能性のある箇所である。1件ずつ本文で確認し、指摘が当たっている箇所を修正する。当たっていない指摘は修正しない。

修正の方法は、次の順に検討する。
- 削除する：なくても読む人が困らない文、語句、表の行、補足は削除する。指摘された語句を削除しても、読む人に必要な内容が残る場合は、言い換えずに削除する
- 日本語の意味を添える：英語の見出しや用語には、「Requirements（要件）」のように、その場に日本語の意味を添える。この修正では、語句を追加してよい
- 言い換える：削除すると必要な内容が失われる場合だけ、指す対象が1つに決まる具体的な名前に置き換える。読む人が実物を見て思い浮かべる名前（コメント、角括弧の欄、ファイル名など）を使う。「その下に書く内容」「そこに書く項目」のように、指示語と意味の広い名詞を組み合わせた語句は使用しない
- 例を差し替える：前提の知識がないと理解できない例は、材料にある、より単純な例に差し替える

修正の条件：
- 文を増やさない。修正後の文章量は、修正前以下にする
- 事実（数値、名前、仕様、手順）は変更しない。材料と資料に書かれていない内容は追加しない
- 図の形とコードは変更しない。章と節の構成は、`inputs/指摘.md` に「文章量」の指摘がある場合に、節の削除だけを行える
- 文体は手本に合わせる
- 指摘されていない箇所は変更しない
- 質問や確認はできない。Web は使用できない

言い換えた文は、別の読み手がもう一度読む。そこで再び挙がった文は、削除するか、元の文に戻すことになる。

修正後、`mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確認する。最後に、修正した箇所を「修正前 → 修正後」の形ですべて報告し、修正しなかった指摘には理由を1行で添える。"""

EDITOR2 = """{target} は、勉強会資料の下書きである。編集者が一部の文を書き換えた後、別の読み手が読み直し、書き換えた文のいくつかを、伝わらない、または不自然だと挙げた。

読む人：{reader}

`inputs/指摘.md` に、挙げられた文、その理由、書き換える前の文がある。1件ずつ本文で確認し、指摘が当たっている文を、次のどちらかで修正する。当たっていない指摘は修正しない。
- 削除する：指摘された語句、文、表の行を削除する。削除に合わせて、文末だけを整える
- 戻す：書き換える前の文に、一字一句そのまま戻す

言い換えは行わない。言い換えて作成した文が、再び不自然になったためである。言い換えた修正は、自動で取り消される。ほかの箇所は変更しない。質問や確認はできない。Web は使用できない。

修正後、`mkdocs build --strict -f {folder}/mkdocs.yml -d /tmp/site_check` が通ることを確認する。最後に、修正した箇所を「修正前 → 修正後」の形で報告する。"""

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
    """本文の字数（目次のページを除く。数え方は gate.chars と同じ）。"""
    return sum(gate.chars(Path(cwd) / folder / f) for f in files if Path(f).name != "index.md")


def over(cwd, folder, files):
    """本文が上限を超えている章の数。"""
    return sum(gate.chars(Path(cwd) / folder / f) > gate.LIMIT for f in files if Path(f).name != "index.md")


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
    (w / "inputs" / "手本").mkdir(exist_ok=True)
    for p in sorted((HERE.parent / "assets" / "example").glob("[0-9]*.md")):
        shutil.copy(p, w / "inputs" / "手本" / p.name)
    sh("git init -q .", w)
    commit(w, "base")
    sh("git tag base", w)
    return w


def chapters(w, folder, files):
    """判定する章（目次のページは除く）。{資料のフォルダからの相対パス: 章のパス}"""
    return {f: w / folder / f for f in files if Path(f).name != "index.md"}


def choose(works, cands, folder, models, say, log):
    """候補の文体を、依頼者の評価を基準にして判定し、残す候補の名前を返す。"""
    res = gate.natural({f"{n}/{f}": p for n in cands for f, p in chapters(works[n], folder, cands[n]).items()}, models)
    score = {}
    for n in cands:
        rows = [r for k, rs in res.items() if k.startswith(n + "/") for r in rs]
        score[n] = gate.passed(rows)
        say(f"- {n} の文体：{'合格' if score[n][0] else '不合格'}（平均 {score[n][1]} 点）")
    log.append(gate.natural_md(res))
    # 文体が合格した中で、文章量が上限に収まる候補を優先し、その中で最も点の高い候補を残す
    winner = max(cands, key=lambda n: (score[n][0], -over(works[n], folder, cands[n]), score[n][1]))
    if not score[winner][0]:
        say("文体が合格した下書きがない。最も点の高い下書きを残すが、依頼者に見せる前に、依頼書を見直して書き直す")
    say(f"→ {winner} を残す")
    return winner


def _pairs(xs, ys):
    """修正前の行 xs と修正後の行 ys を、順序を保って、似ている行どうしで対応させる。[(xs の番号か None, ys の番号か None)]"""
    sim = [[difflib.SequenceMatcher(None, x, y, autojunk=False).ratio() for y in ys] for x in xs]
    best = [[0.0] * (len(ys) + 1) for _ in range(len(xs) + 1)]
    for i in range(len(xs) - 1, -1, -1):
        for j in range(len(ys) - 1, -1, -1):
            take = sim[i][j] + best[i + 1][j + 1] if sim[i][j] >= 0.4 else 0.0
            best[i][j] = max(take, best[i + 1][j], best[i][j + 1])
    out, i, j = [], 0, 0
    while i < len(xs) and j < len(ys):
        if sim[i][j] >= 0.4 and best[i][j] == sim[i][j] + best[i + 1][j + 1]:
            out.append((i, j))
            i, j = i + 1, j + 1
        elif best[i][j] == best[i + 1][j]:
            out.append((i, None))
            i += 1
        else:
            out.append((None, j))
            j += 1
    return out + [(k, None) for k in range(i, len(xs))] + [(None, k) for k in range(j, len(ys))]


def keep_deletions(before, after, allow=()):
    """編集者の修正のうち、削除と、日本語の意味の追加と、allow にある行（書き換える前の行）へ戻す修正だけを残す。
    言い換えた行と、追加された行は、修正前に戻す。
    戻り値：（残した結果の文章、取り消した修正 [(修正前, 修正後)]）"""
    a, b = before.splitlines(), after.splitlines()
    out, undone = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            out += b[j1:j2]
            continue
        for i, j in _pairs(a[i1:i2], b[j1:j2]):
            x, y = (a[i1 + i] if i is not None else None), (b[j1 + j] if j is not None else None)
            if y is None:
                continue  # 行の削除は残す
            if y in allow:
                out.append(y)
            elif x is None:
                if y.strip():
                    undone.append(("", y))  # 追加された行は取り消す
                else:
                    out.append(y)
            elif gate.deletion_only(x, y, gloss=True):
                out.append(y)
            else:
                out.append(x)
                undone.append((x, y))
    return "\n".join(out) + "\n", undone


def recheck(w, folder, target_files, base, reader, model, judges, say):
    """編集者が書き換えた行を、判定役と指摘役に読み直させる。再び挙がった行は、削除するか、書き換える前の文に戻させる。
    base は、書き換える前の章の文章。戻り値：（記録、修正後の文体の判定）"""
    old = {f: base[f].splitlines() for f in target_files}
    new = {f: [l for l in p.read_text(encoding="utf-8").splitlines() if l.strip() and not l.lstrip().startswith("#") and l not in set(old[f])]
           for f, p in target_files.items()}
    after = gate.natural(target_files, judges)
    if not any(new.values()):
        return "", after
    found = gate.spots(target_files, judges)
    again = {}
    for f in target_files:
        why = {it["quote"]: it["why"] for it in found[f]}
        why.update({x["quote"]: x["why"] for r in after[f] for x in r.get("worst") or []})
        for line in new[f]:
            q = gate.hits(line, why)
            if q:
                was = difflib.get_close_matches(line, old[f], n=1, cutoff=0.4)
                again.setdefault(f, []).append((line, why[q], was[0] if was else ""))
    k = sum(len(v) for v in again.values())
    say(f"編集者が書き換えた {sum(len(v) for v in new.values())} 行を、判定役と指摘役が読み直した。再び挙がった行：{k} 件")
    if not k:
        return "\n\n# 書き換えた行の読み直し\n\n再び挙がった行はない。\n", after
    text = "# 書き換えた後に、再び挙がった文\n\n" + "".join(
        f"## {f}\n\n" + "".join(f"- 挙げられた文：{line}\n    - 理由：{y}\n    - 書き換える前の文：{was or '（なし。編集者が追加した文）'}\n" for line, y, was in v) + "\n"
        for f, v in again.items())
    keep = {f: p.read_text(encoding="utf-8") for f, p in target_files.items()}
    (w / "inputs" / "指摘.md").write_text(text, encoding="utf-8")
    target = "、".join(f"`{folder}/{f}`" for f in target_files)
    res = roles.work(EDITOR2.format(target=target, reader=reader, folder=folder), w, model, timeout=1800)
    (w / "inputs" / "指摘.md").unlink(missing_ok=True)
    undone = []
    if res["ok"]:
        for f, p in target_files.items():
            fixed, u = keep_deletions(keep[f], p.read_text(encoding="utf-8"), allow=set(old[f]))
            p.write_text(fixed, encoding="utf-8")
            undone += u
    if not res["ok"] or any(y.lstrip().startswith("#") for _, y in undone) or not build(w, folder):
        for f, p in target_files.items():
            p.write_text(keep[f], encoding="utf-8")
        say("2回目の修正：取り消した（完了しなかったか、修正後にビルドが通らない）。再び挙がった行は、edit_report.md にある")
        return "\n\n" + text + "\n（2回目の修正は取り消した。上の文は、修正されていない）\n", after
    say(f"2回目の修正（削除するか、元の文に戻す）：{res['minutes']}分。言い換えの {len(undone)} か所は取り消した")
    text += "\n# 2回目の修正の報告\n\n" + res["report"] + "\n"
    if undone:
        text += "\n# 道具が取り消した言い換え\n\n" + "\n".join(f"- {x or '（なし）'}\n    - 取り消した修正：{y}" for x, y in undone) + "\n"
    return "\n\n" + text, gate.natural(target_files, judges)


def edit(w, folder, files, reader, model, judges, say, log, brief=""):
    """伝わらない可能性のある箇所を挙げ、編集者に修正させる。編集者が書き換えた行は、読み直してから残す。
    文体の判定が下がった場合と、ビルドが通らない場合は、修正を取り消す。戻り値：（記録、差分、指摘）"""
    commit(w, "before-edit")
    sh("git tag -f before-edit", w)
    target_files = chapters(w, folder, files)
    found = gate.spots(target_files, judges)
    n = sum(len(v) for v in found.values())
    flags = gate.spots_md(found)
    say(f"伝わらない可能性のある箇所：{n} 件")
    long = {f: gate.chars(p) for f, p in target_files.items() if gate.chars(p) > gate.LIMIT}
    if long:
        flags += "\n## 文章量\n\n" + "".join(
            f"- `{f}` の本文は {c} 字で、上限の {gate.LIMIT} 字を超えている。章の目的に必要でない節、表の行、補足を削除し、{gate.LIMIT} 字以内にする\n"
            for f, c in long.items())
        say("文章量が上限を超えている章：" + "、".join(f"{f}（{c} 字）" for f, c in long.items()))
    if not n and not long:
        return "指摘がなかったため、修正していない。\n", "", flags
    base = {f: p.read_text(encoding="utf-8") for f, p in target_files.items()}
    (w / "inputs" / "指摘.md").write_text("# 読む人に伝わらない可能性のある箇所\n\n" + flags, encoding="utf-8")
    (w / "inputs" / "依頼書.md").write_text(brief or "（依頼書はない）\n", encoding="utf-8")
    before = gate.natural(target_files, judges)
    target = "、".join(f"`{folder}/{f}`" for f in target_files)
    res = roles.work(EDITOR.format(target=target, reader=reader, folder=folder), w, model, timeout=3000)
    (w / "inputs" / "指摘.md").unlink(missing_ok=True)
    if not res["ok"] or not build(w, folder):
        (w / "inputs" / "依頼書.md").unlink(missing_ok=True)
        sh("git checkout -q . && git clean -fdq", w)
        say(f"編集者（{model}）：取り消した（完了しなかったか、修正後にビルドが通らない）")
        return "（取り消した：編集者が完了しなかったか、修正後にビルドが通らない）\n\n" + res["report"], "", flags
    lines = len([l for l in sh(f"git diff -U0 HEAD -- {folder}", w).stdout.splitlines() if l.startswith("+") and not l.startswith("+++")])
    say(f"編集者（{model}）：{res['minutes']}分、{lines}行を修正した")
    second, after = recheck(w, folder, target_files, base, reader, model, judges, say)
    (w / "inputs" / "依頼書.md").unlink(missing_ok=True)
    # 判定の点は、同じ章でも実行のたびに5点ほど変わる。取り消すのは、不合格になった場合と、10点以上下がった場合とする
    worse = [f for f in target_files
             if gate.passed(before[f])[0] and (not gate.passed(after[f])[0] or gate.passed(after[f])[1] <= gate.passed(before[f])[1] - 10)]
    log.append("修正前の文体の判定\n\n" + gate.natural_md(before) + "\n修正後の文体の判定\n\n" + gate.natural_md(after))
    if worse:
        diff = sh(f"git -c core.quotepath=false diff HEAD -- {folder}", w).stdout
        sh("git checkout -q . && git clean -fdq", w)
        say("修正を取り消した（修正後に文体の判定が下がった：" + "、".join(
            f"{f} {gate.passed(before[f])[1]} 点 → {gate.passed(after[f])[1]} 点" for f in worse) + "）。取り消した修正は edit.diff にある")
        return "（取り消した：修正後に文体の判定が下がった）\n\n" + res["report"] + second, "（取り消した修正）\n" + diff, flags
    for f, p in target_files.items():
        ok, mean = gate.passed(after[f])
        say(f"- {f}　文体：{'合格' if ok else '不合格'}（平均 {mean} 点）　本文 {gate.chars(p)} 字")
    commit(w, "edit")
    return res["report"] + second, sh(f"git -c core.quotepath=false diff before-edit HEAD -- {folder}", w).stdout, flags


def facts(root, w, folder, files, say):
    """下書きの事実を、材料と突き合わせる。結果を Markdown で返す。"""
    m = root / "facts"
    shutil.copytree(w, m, ignore=shutil.ignore_patterns(".git", "site", ".preview", ".draft", "__pycache__", "img-src"))
    target = "、".join(f"`{folder}/{f}`" for f in files)
    ans = roles.ask(FACTS.format(folder=folder, target=target), FACTS_SCHEMA, m, "opus", timeout=2400)
    if ans is None:
        say("照合役：答えを得られなかった。事実は、自分で材料と突き合わせる")
        return "照合役の答えを得られなかった。下書きの事実は、自分で材料と突き合わせる。\n"
    say(f"照合役：材料と合わない可能性のある記述 {len(ans['items'])} 件")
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
    """バックグラウンドで開始し、すぐに戻る。"""
    if running(current(src)):
        sys.exit(f"前の下書きが、まだ動いている。`python {Path(__file__).resolve()} {a.folder} --wait` で待つ")
    out = src / ".draft" / time.strftime("run-%Y%m%d-%H%M%S")
    out.mkdir(parents=True)
    with open(out / "log.txt", "w", encoding="utf-8") as log:
        p = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), *sys.argv[1:], "--run", str(out)],
                             stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True)
    (src / ".draft" / "current.json").write_text(json.dumps({"run": str(out), "pid": p.pid, "t": time.time()}), encoding="utf-8")
    print(f"下書きの作成を、バックグラウンドで開始した（章を1つ追加する場合は約15分、新しい資料の全体では約25分かかる）。\n"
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
        sys.exit("依頼書がない。references/brief.md のひな形から作成する")
    who = re.search(r"^読む人[：:]\s*(.+)$", brief, flags=re.M)
    if brief.strip() and not who:
        sys.exit("依頼書に「読む人：」の行がない。references/brief.md のひな形から作成する")
    if who and re.search(r"(\d+\s*章|(前|ほか|他|先|これまで)の章)(まで)?を?、?(すでに|順に)?読[んみ]", who.group(1)):
        # 前の章を読んだ人と書くと、書き手は言葉の説明を省き、審査役と編集者もそれを通す。依頼者は、足した章だけを読む
        sys.exit("依頼書の「読む人」に、前の章を読んだことが書かれている。その部分を削除して、もう一度実行する（references/brief.md の「記入する内容」）")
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
        say(f"書き手（{a.writer}）{a.n} 人が書き始めた")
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
        winner = choose(works, cands, folder, a.judges.split(","), say, log)
        win, files = works[winner], [f for f in cands[winner] if Path(f).name != "index.md"] or cands[winner]

    report, diff, flags = edit(win, folder, files, reader, a.editor, a.judges.split(","), say, log, brief)
    (out / "edit.diff").write_text(diff, encoding="utf-8")
    (out / "edit_report.md").write_text(report, encoding="utf-8")
    (out / "flags.md").write_text(flags, encoding="utf-8")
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
- report.md：文体の判定の理由と、不自然だと判定された文
- flags.md：編集者に渡した指摘。edit_report.md：編集者が修正した箇所（修正前 → 修正後）と、書き換えた行の読み直しの結果
- facts.md：材料と合わない可能性のある記述。1件ずつ確認する""" + ("" if a.edit else """
- candidates/：選ばれなかった下書き""") + f"""
次に、python {HERE / 'check.py'} {a.folder} [章のファイル名 ...] --links を実行し、画面の画像を自分で読む""", flush=True)


if __name__ == "__main__":
    main()
