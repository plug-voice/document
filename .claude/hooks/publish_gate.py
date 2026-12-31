#!/usr/bin/env python3
"""公開する操作（main へのマージと push）の前に動く。依頼者の確認の記録がなければ、止める。

止めるのは、資料と、資料の作り方（.claude、CLAUDE.md、.github）の変更だけである。
誤字などの小さな訂正と、調査の記録や報告だけの変更は、止めない。
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

PUBLISH = [
    r"\bgh\s+pr\s+merge\b",
    r"\b(gh\s+api|curl)\b[^|;&]*/pulls/\d+/(merge|ccr/auto_merge)\b",
    r"\b(gh\s+api|curl)\b[^|;&]*\brepos/[^/\s]+/[^/\s]+/merges\b",
    r"\bgit\b[^|;&]*\bpush\b[^|;&]*(\s|:)(main|master)(\s|$)",
]
PLAIN_PUSH = r"\bgit\b[^|;&]*\bpush\b"
MCP = re.compile(r"(merge_pull_request|enable_pr_auto_merge)$")
MCP_WRITE = re.compile(r"(push_files|create_or_update_file|delete_file)$")


def is_publish(data):
    name = data.get("tool_name", "")
    inp = data.get("tool_input", {}) or {}
    if name == "Bash":
        cmd = inp.get("command", "")
        if any(re.search(p, cmd) for p in PUBLISH):
            return True
        if re.search(PLAIN_PUSH, cmd):  # 今いるブランチが main なら、push は公開である
            import common
            return common.git("rev-parse", "--abbrev-ref", "HEAD").strip() in ("main", "master")
        return False
    if MCP.search(name):
        return True
    if MCP_WRITE.search(name):
        return inp.get("branch") in ("main", "master", None)
    return False


def main():
    try:
        data = json.load(sys.stdin)
        if not is_publish(data):
            return
        import common
        cur = common.digest()
        if not cur:
            return
        ok = common.load("publish_ok.json") or {}
        if ok.get("digest") == cur:
            return
        is_small, why = common.small()
        if is_small:
            return
        reason = (
            "公開の前に、依頼者の確認が要る（" + why + "）。"
            "依頼者に実物を見せて、公開してよいかを聞き、返事をもらう。"
            "見せたら `python .claude/hooks/publish_ok.py --shown \"<見せたもの>\"` を、"
            "返事をもらったら `python .claude/hooks/publish_ok.py --approved \"<依頼者の返事>\"` を実行してから、もう一度公開する。"
            "依頼者が見ずに公開するよう指示していたときは、`--instructed \"<その指示>\"` を使う。"
        )
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": reason}}, ensure_ascii=False))
    except Exception:  # フックの失敗で、作業を止めない
        return


if __name__ == "__main__":
    main()
