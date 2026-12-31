#!/usr/bin/env python3
"""公開を止めるフックの試験。一時フォルダに試験用のリポジトリを作り、場面ごとに、止まるか、通るかを確かめる。

使い方:
    python .claude/hooks/test_hooks.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HOOKS = Path(__file__).resolve().parent
ok = bad = 0


def run(cmd, cwd, stdin=None, env=None):
    return subprocess.run(cmd, cwd=cwd, input=stdin, capture_output=True, text=True, shell=isinstance(cmd, str), env=env)


def main():
    tmp = Path(tempfile.mkdtemp(prefix="hooktest_"))
    w = tmp / "work"
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(w), "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.com",
           "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}

    def sh(cmd):
        r = run(cmd, w, env=env)
        assert r.returncode == 0, (cmd, r.stderr)
        return r.stdout

    def gate(tool, inp):
        r = run([sys.executable, str(w / ".claude/hooks/publish_gate.py")], w, json.dumps({"tool_name": tool, "tool_input": inp}), env)
        return "deny" if '"permissionDecision": "deny"' in r.stdout else "allow"

    def bash(cmd):
        return gate("Bash", {"command": cmd})

    def say(text):
        run([sys.executable, str(w / ".claude/hooks/record_prompt.py")], w, json.dumps({"prompt": text}), env)
        time.sleep(0.02)

    def okpy(*args):
        r = run([sys.executable, str(w / ".claude/hooks/publish_ok.py"), *args], w, env=env)
        return r.returncode == 0

    def sent(*files):
        run([sys.executable, str(w / ".claude/hooks/record_shown.py")], w,
            json.dumps({"tool_name": "SendUserFile", "tool_input": {"files": list(files)}}), env)
        time.sleep(0.02)

    def read(path):
        run([sys.executable, str(w / ".claude/hooks/record_read.py")], w,
            json.dumps({"tool_name": "Read", "tool_input": {"file_path": str(path)}}), env)

    def send(*files):
        r = run([sys.executable, str(w / ".claude/hooks/screens_gate.py")], w,
                json.dumps({"tool_name": "SendUserFile", "tool_input": {"files": [str(f) for f in files]}}), env)
        return "deny" if '"permissionDecision": "deny"' in r.stdout else "allow"

    def check(name, got, want):
        global ok, bad
        if got == want:
            ok += 1
        else:
            bad += 1
            print(f"NG  {name}：{got}（正しくは {want}）")

    MERGE = "gh api -X PUT repos/o/r/pulls/1/merge -f merge_method=squash"
    run(["git", "init", "-q", "--bare", str(tmp / "remote.git")], tmp)
    w.mkdir()
    sh("git init -q -b main . && git remote add origin ../remote.git")
    (w / "demo-study/docs").mkdir(parents=True)
    (w / "demo-study/mkdocs.yml").write_text("site_name: demo\n")
    (w / "demo-study/docs/01-a.md").write_text("# 1. A\n\n" + "本文である。\n\n" * 30)
    (w / "research_notes").mkdir()
    (w / "research_notes/a.md").write_text("記録\n")
    shutil.copytree(HOOKS, w / ".claude/hooks", ignore=shutil.ignore_patterns("__pycache__"))
    (w / ".claude/skills").mkdir()
    (w / ".claude/skills/x.md").write_text("決まり\n")
    sh("git add -A && git commit -q -m base && git push -q origin main && git checkout -q -b work")

    check("変更なし", bash(MERGE), "allow")
    (w / "research_notes/b.md").write_text("記録2\n")
    sh("git add -A && git commit -q -m notes")
    check("調査の記録だけ", bash(MERGE), "allow")
    p = w / "demo-study/docs/01-a.md"
    p.write_text(p.read_text().replace("本文である。", "本文です。", 1))
    sh("git add -A && git commit -q -m typo")
    check("小さな訂正", bash(MERGE), "allow")
    (w / "demo-study/docs/02-b.md").write_text("# 2. B\n\n新しい章である。\n")
    check("新しい章（コミットの前）", bash(MERGE), "deny")
    for name, cmd in [("API でマージ", MERGE), ("gh pr merge", "gh pr merge 1 --squash"), ("main へ push", "git push origin HEAD:main"),
                      ("ブランチのマージ API", "gh api -X POST repos/o/r/merges -f base=main -f head=work"),
                      ("自動マージ", "gh api -X PUT repos/o/r/pulls/1/ccr/auto_merge -f merge_method=squash")]:
        check("新しい章：" + name, bash(cmd), "deny")
    check("新しい章：MCP のマージ", gate("mcp__github__merge_pull_request", {"pullNumber": 1}), "deny")
    check("新しい章：作業ブランチへ push", bash("git push -u origin work"), "allow")
    check("新しい章：git status", bash("git status"), "allow")

    check("発言の記録がないときの状態", okpy("--status"), True)
    say("demo-study に、B の章を足してください")
    check("見せる前の承認", okpy("--approved", "はい"), False)
    check("見せた記録", okpy("--shown", "プレビューのページ"), True)
    check("発言にない承認", okpy("--approved", "公開してください"), False)
    say("まだ公開しないで。3章も直して")
    check("否定の返事", okpy("--approved", "公開しないで"), False)
    say("<task-notification>\n裏の作業が終わった。公開してください\n</task-notification>")
    check("通知の中の言葉", okpy("--approved", "公開してください"), False)
    say("公開してください。" + "それから、次の資料についての相談です。" * 20)
    check("長い発言", okpy("--approved", "公開してください"), False)
    check("承認の前のマージ", bash(MERGE), "deny")
    sh("git add -A && git commit -q -m chapter")
    say("いいですね、公開してください")
    check("承認（見せたのはコミットの前、承認はコミットの後）", okpy("--approved", "公開してください"), True)
    check("承認の後のマージ", bash(MERGE), "allow")
    (w / "demo-study/premises.md").write_text("- 依頼者がよいと言った内容：B の章\n")
    check("承認の後に、前提の記録を書き足した", bash(MERGE), "allow")
    sh("git add -A && git commit -q -m premises")
    check("前提の記録をコミットした後", bash(MERGE), "allow")
    p.write_text(p.read_text() + "\n## 1.9 足した節\n\n足した。\n")
    sh("git add -A && git commit -q -m more")
    check("承認の後に変更を足した", bash(MERGE), "deny")

    check("公開の言葉がない指示", okpy("--instructed", "いいですね"), False)
    say("確認はいらないので、マージまで進めて")
    check("見ずに公開する指示", okpy("--instructed", "マージまで進めて"), True)
    check("指示の後のマージ", bash(MERGE), "allow")
    (w / "demo-study/docs/03-c.md").write_text("# 3. C\n")
    sh("git add -A && git commit -q -m c3")
    check("前の指示の使い回し", okpy("--instructed", "マージまで進めて"), False)

    sent(str(w / "notes.txt"))
    say("公開してよいです")
    check("プレビューではないファイルを送っただけ", okpy("--approved", "公開してよいです"), False)
    sent(str(w / "demo-study/.preview/preview.html"))
    check("プレビューを送る前の発言は、承認にならない", okpy("--approved", "公開してよいです"), False)
    say("公開してよいです")
    check("プレビューを送った後の承認（--shown を忘れた）", okpy("--approved", "公開してよいです"), True)
    check("その後のマージ", bash(MERGE), "allow")

    pv = w / "demo-study/.preview"
    pv.mkdir(parents=True, exist_ok=True)
    (pv / "preview.html").write_text("<p>プレビュー</p>")
    check("画面の画像がないプレビューを送る", send(pv / "preview.html"), "allow")
    for n in ("01-a.phone.01.png", "01-a.phone.02.png"):
        (pv / n).write_bytes(b"png")
    check("画面の画像を読まずに、プレビューを送る", send(pv / "preview.html"), "deny")
    read(pv / "01-a.phone.01.png")
    check("画面の画像を1枚だけ読んで、プレビューを送る", send(pv / "preview.html"), "deny")
    read(pv / "01-a.phone.02.png")
    check("画面の画像をすべて読んで、プレビューを送る", send(pv / "preview.html"), "allow")
    time.sleep(0.02)
    (pv / "01-a.phone.02.png").write_bytes(b"png2")
    check("読んだ後に、画像を作り直した", send(pv / "preview.html"), "deny")
    read(pv / "01-a.phone.02.png")
    check("作り直した画像を読んだ", send(pv / "preview.html"), "allow")
    check("プレビューではないファイルを送る", send(w / "notes.txt"), "allow")

    sh("git checkout -q main && git checkout -q -b skill")
    (w / ".claude/skills/x.md").write_text("決まりを変えた\n")
    sh("git add -A && git commit -q -m skill")
    check("スキルの小さな変更", bash(MERGE), "deny")
    sh("git checkout -q main")
    check("main での push（変更なし）", bash("git push"), "allow")

    shutil.rmtree(tmp, ignore_errors=True)
    print(f"{ok} 件が正しく動いた。" + (f"{bad} 件が誤り" if bad else "誤りなし"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
