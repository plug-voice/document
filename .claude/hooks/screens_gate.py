#!/usr/bin/env python3
"""資料のプレビュー（.preview/preview.html）を依頼者に送る前に動く。

同じフォルダにある画面の画像を、すべて読んでいなければ、止める。
読まずに見せると、読みにくい所が、依頼者の所で初めて見つかるからである。
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))


def main():
    try:
        import common
        data = json.load(sys.stdin)
        for f in ((data.get("tool_input") or {}).get("files") or []):
            if Path(str(f)).name != "preview.html":
                continue
            left = common.unread(str(f))
            if left:
                reason = (
                    f"画面の画像のうち、{len(left)} 枚をまだ読んでいない（{left[0].name} など）。"
                    f"{left[0].parent} の画像を、最初の1枚から最後の1枚まで、すべて開いて読んでから、プレビューを送る。"
                    "読んだ後に画像を作り直したときは、作り直した画像を読む。"
                )
                print(json.dumps({"hookSpecificOutput": {
                    "hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}}, ensure_ascii=False))
                return
    except Exception:  # フックの失敗で、作業を止めない
        return


if __name__ == "__main__":
    main()
