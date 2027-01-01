# 使い方: python scripts/list_claims.py <フォルダ名>
# 出典（脚注）ごとに、URL と、その出典を参照している本文の行を出力する
# 出典のない章は、最後にまとめて出力する
import re
import sys
from pathlib import Path

if len(sys.argv) != 2:
    sys.exit("使い方: python scripts/list_claims.py <フォルダ名>")

without_sources = []
for path in sorted(Path(sys.argv[1], "docs").glob("*.md")):
    lines = path.read_text(encoding="utf-8").splitlines()
    sources = {}
    for line in lines:
        match = re.match(r"\[\^([^\]]+)\]:\s*(.*)", line)
        if match:
            sources[match.group(1)] = match.group(2)
    if not sources:
        if path.name != "index.md":
            without_sources.append(path.name)
        continue
    for key, source in sources.items():
        print(f"{path.name} [^{key}] {source}")
        for number, line in enumerate(lines, start=1):
            if f"[^{key}]" in line and not line.startswith(f"[^{key}]:"):
                print(f"  {number}: {line.strip()}")
        print()

if without_sources:
    print("出典のない章: " + ", ".join(without_sources))
