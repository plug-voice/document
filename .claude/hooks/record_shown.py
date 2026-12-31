#!/usr/bin/env python3
"""ファイルを送る道具で、資料のプレビュー（.preview/ の中のファイル）を依頼者に送ったときに動く。

見せたことを、そのときの変更の中身と一緒に記録する。`publish_ok.py --shown` を忘れても、記録が残る。
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    import common
    data = json.load(sys.stdin)
    files = [str(f) for f in ((data.get("tool_input") or {}).get("files") or [])]
    sent = [f for f in files if "/.preview/" in f or f.startswith(".preview/")]
    cur = common.digest()
    if sent and cur:
        common.save("shown.json", {"digest": cur, "t": common.now(), "what": "、".join(Path(f).name for f in sent)})
except Exception:  # 記録できなくても、作業は止めない
    pass
