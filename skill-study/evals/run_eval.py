#!/usr/bin/env python3
"""スキルの eval を1ケース実行する。

このリポジトリの CLAUDE.md が読み込まれないよう、リポジトリの外のフォルダで
Claude Code を別プロセスとして起動する。スキルあり（with_skill）では、3つのスキルを
作業フォルダの .claude/skills/ に置く。スキルなし（without_skill）では置かない。

使い方:
    python run_eval.py <スキル名> <ケース名> <with_skill|without_skill> <出力先>

出力先には、次を保存する。
    outputs/          作業フォルダ（作成または変更された資料と report.md）
    transcript.jsonl  実行の記録
    timing.json       トークン数と所要時間
"""
import datetime
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"
TOOLS = [
    "Read", "Write", "Edit", "Glob", "Grep", "Skill", "Agent", "WebFetch", "WebSearch", "TodoWrite",
    "Bash(python3:*)", "Bash(python:*)", "Bash(mkdocs:*)", "Bash(ls:*)", "Bash(mkdir:*)", "Bash(cat:*)",
    "Bash(cp:*)", "Bash(mv:*)", "Bash(find:*)", "Bash(grep:*)", "Bash(head:*)", "Bash(tail:*)",
    "Bash(wc:*)", "Bash(curl:*)",
]

if len(sys.argv) != 5 or sys.argv[3] not in ("with_skill", "without_skill"):
    sys.exit(__doc__)
skill, case, config, out = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4]).resolve()
case_dir = SKILLS / skill / "evals" / case

# prompt.md の先頭の設定と、依頼の本文を分ける
_, front, body = (case_dir / "prompt.md").read_text(encoding="utf-8").split("---\n", 2)
settings = dict(line.split(": ", 1) for line in front.strip().splitlines())
timeout = int(settings.get("timeout_seconds", 1800))

work = out / "outputs"
if work.exists():
    shutil.rmtree(work)
work.mkdir(parents=True)
subprocess.run(["git", "init", "-q", "."], cwd=work, check=True)
if (case_dir / "files").exists():
    shutil.copytree(case_dir / "files", work, dirs_exist_ok=True)
if config == "with_skill":
    for path in SKILLS.iterdir():
        if (path / "SKILL.md").exists():
            shutil.copytree(path, work / ".claude" / "skills" / path.name,
                            ignore=shutil.ignore_patterns("evals", "__pycache__"))

prompt = body.strip()
if config == "with_skill":
    prompt = f"{skill} スキルを使って、次の依頼に対応して。\n\n{prompt}"
prompt += (
    "\n\nこの依頼は自動で実行されていて、依頼者は質問に答えられない。"
    "依頼者に提示して合意や承認を得る内容は report.md に保存し、承認されたものとして最後まで進める。"
    "作業は、このフォルダの中だけで行う。最後に、行ったことの報告を report.md に追記する。"
    f"今日は {datetime.date.today().isoformat()}。"
)

# GitHub の認証は渡さない
env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
command = ["claude", "-p", prompt, "--model", "sonnet", "--permission-mode", "acceptEdits",
           "--allowedTools", *TOOLS, "--output-format", "stream-json", "--verbose"]
started = datetime.datetime.now()
with open(out / "transcript.jsonl", "w", encoding="utf-8") as transcript:
    try:
        code = subprocess.run(command, cwd=work, env=env, stdin=subprocess.DEVNULL,
                              stdout=transcript, stderr=subprocess.STDOUT, timeout=timeout).returncode
    except subprocess.TimeoutExpired:
        code = "timeout"
seconds = (datetime.datetime.now() - started).total_seconds()

# 実行の記録の最後の result から、トークン数を取り出す
tokens = 0
for line in (out / "transcript.jsonl").read_text(encoding="utf-8").splitlines():
    try:
        event = json.loads(line)
    except json.JSONDecodeError:
        continue
    if event.get("type") == "result":
        usage = event.get("usage", {})
        tokens = sum(usage.get(key, 0) for key in (
            "input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
(out / "timing.json").write_text(json.dumps({
    "total_tokens": tokens,
    "duration_ms": int(seconds * 1000),
    "total_duration_seconds": round(seconds, 1),
    "exit": code,
}, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"{skill}/{case}/{config}: exit={code} {seconds:.0f}s {tokens} tokens")
