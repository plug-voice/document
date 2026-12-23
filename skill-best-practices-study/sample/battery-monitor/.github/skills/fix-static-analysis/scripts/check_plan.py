"""plan.json を、cppcheck の指摘と照らし合わせて検証する。

使い方: python scripts/check_plan.py plan.json [ファイル ...]
        ファイルを指定すると、そのファイルの指摘だけと照らし合わせる
終了コード: 0 = 問題なし、1 = 問題あり、2 = 検証できない
"""
import json
import re
import sys

from analyze import findings

if len(sys.argv) < 2:
    print(__doc__, file=sys.stderr)
    sys.exit(2)
try:
    with open(sys.argv[1], encoding="utf-8") as f:
        plan = {(p["file"], p["line"], p["id"]): p for p in json.load(f)}
except (OSError, ValueError, KeyError) as e:
    print(f"エラー: {sys.argv[1]} を読めない: {e!r}", file=sys.stderr)
    sys.exit(2)

actual = set()
for line in findings(sys.argv[2:]):
    file, number, id_ = re.match(r"(.+?):(\d+) \[\w+\] (\w+):", line).groups()
    actual.add((file, int(number), id_))

errors = []
for file, line, id_ in sorted(actual - plan.keys()):
    errors.append(f"計画にない指摘: {file}:{line} {id_}")
for file, line, id_ in sorted(plan.keys() - actual):
    errors.append(f"存在しない指摘: {file}:{line} {id_}")
for (file, line, id_), p in plan.items():
    if p.get("action") not in ("fix", "deviate"):
        errors.append(f"action は fix か deviate にする: {file}:{line} {id_}")
    elif p["action"] == "deviate" and not p.get("reason"):
        errors.append(f"逸脱の理由（reason）がない: {file}:{line} {id_}")

print("\n".join(errors) if errors else "計画に問題なし")
sys.exit(1 if errors else 0)
