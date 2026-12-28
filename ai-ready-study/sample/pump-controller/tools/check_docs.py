#!/usr/bin/env python3
"""機能ごとの仕様（specs/*/）の番号と、未確定の印を検査する。

検査すること：
  1. spec.md の中で、要件（FR）と受け入れ基準（AC）の番号が重複していないか
  2. plan.md、tasks.md、受け入れ基準が参照する FR の番号が、spec.md にあるか
  3. 要件ごとに、参照する実装タスクがあるか
  4. 受け入れ基準ごとに、番号を名前に含むテストが tests/ にあるか
  5. 未確定の印 [要確認：…] が残っている要件（エラーにせず、件数を報告する）
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors, pending = [], []

tests = "".join(p.read_text(encoding="utf-8") for p in (ROOT / "tests").rglob("*.cpp"))

for spec in sorted((ROOT / "specs").glob("*/spec.md")):
    name = spec.parent.name
    text = spec.read_text(encoding="utf-8")
    defined = re.findall(r"^- \*\*((?:FR|AC)-\d{3})\*\*", text, re.M)
    for i in sorted({i for i in defined if defined.count(i) > 1}):
        errors.append(f"{name}/spec.md：{i} が重複している")
    frs = [i for i in defined if i.startswith("FR")]
    acs = [i for i in defined if i.startswith("AC")]
    open_frs = re.findall(r"^- \*\*(FR-\d{3})\*\*：\[要確認：", text, re.M)
    pending += [f"{name}/spec.md：{i}" for i in open_frs]

    used = {}
    for doc in ("spec.md", "plan.md", "tasks.md"):
        body = (spec.parent / doc).read_text(encoding="utf-8")
        used[doc] = set(re.findall(r"FR-\d{3}", body))
        for i in sorted(used[doc] - set(frs)):
            errors.append(f"{name}/{doc}：{i} は spec.md にない")
    for i in frs:
        if i not in open_frs and i not in used["tasks.md"]:
            errors.append(f"{name}/tasks.md：{i} を参照する実装タスクがない")
    for i in acs:
        if i.replace("-", "") not in tests:
            errors.append(f"tests/：{i} のテストがない（名前に {i.replace('-', '')} を含むテスト）")
    print(f"{name}：要件 {len(frs)} 件、受け入れ基準 {len(acs)} 件")

for line in pending:
    print("未確定：", line)
for line in errors:
    print("エラー：", line)
sys.exit(1 if errors else 0)
