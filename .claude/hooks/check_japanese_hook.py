#!/usr/bin/env python3
# PostToolUse のフック。資料の docs/*.md を編集するたびに check_japanese.py を実行し、
# 「直す」の候補があるか、文体の数値が手本の上限を超えていれば、その場で AI に返す。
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
style = re.search(r"== 文体.*?\n文体で直す項目: [1-9]\d* 件", out, re.S)
messages = []
if found:
    messages.append(f"{rel} に、不自然な日本語の候補がある。型の一覧（.claude/skills/study-material/references/japanese-patterns.md）の同じ記号の例を見て、すべて直す。\n{found.group(0)}")
if style:
    messages.append(f"{rel} の文体が、手本の上限を超えている。文を足して合わせない。読点が3つ以上の文を、主語と動詞の短い文に書き直す（型の一覧の「文体の数値」と A7）。\n{style.group(0)}")
if messages:
    print("\n\n".join(messages), file=sys.stderr)
    sys.exit(2)
