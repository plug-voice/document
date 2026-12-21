#!/usr/bin/env python3
# PostToolUse のフック。資料の docs/*.md を編集するたびに check_japanese.py を実行し、
# 「直す」の候補があれば、その場で AI に返す。
import json
import os
import re
import subprocess
import sys

# 文体の決まりの対象外の資料
SKIP = ("svn-to-github-migration/", "copilot-plugin-marketplace/")

data = json.load(sys.stdin)
path = (data.get("tool_input") or {}).get("file_path") or ""
root = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
rel = os.path.relpath(path, root) if path else ""
if not re.fullmatch(r"[^/]+/docs/[^/]+\.md", rel) or rel.startswith(SKIP):
    sys.exit(0)
script = os.path.join(root, ".claude/skills/study-material/scripts/check_japanese.py")
out = subprocess.run([sys.executable, script, path], capture_output=True, text=True).stdout
found = re.search(r"== 直す（\d+ 件）==\n.*?(?=\n\n|\Z)", out, re.S)
if found:
    print(f"{rel} に、不自然な日本語の候補がある。型の一覧（.claude/skills/study-material/references/japanese-patterns.md）の同じ記号の例を見て、すべて直す。\n{found.group(0)}", file=sys.stderr)
    sys.exit(2)
