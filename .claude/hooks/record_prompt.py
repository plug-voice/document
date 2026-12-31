#!/usr/bin/env python3
"""依頼者の発言が届くたびに動く。発言を記録し（公開の承認を確かめるのに使う）、決まりを短く知らせる。"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    import common
    data = json.load(sys.stdin)
    text = data.get("prompt", "")
    # このフックは、人の発言のほかに、裏の作業の完了の通知や、ほかのセッションからの連絡でも動く。
    # それらを、依頼者の発言として扱わない
    auto = text.lstrip().startswith(common.AUTO_HEADS) or any(m in text for m in common.AUTO_MARKS)
    with open(common.state_dir() / "prompts.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"t": common.now(), "auto": auto, "text": text[:4000]}, ensure_ascii=False) + "\n")
except Exception:  # 記録できなくても、依頼は止めない
    pass

print("[このリポジトリの決まり] 返信は3行以内で、1行は短い1文にし、結論から書く。"
      "分析や計画を頼まれたら、案を出して止まり、作業は頼まれてから始める。"
      "資料の作成、修正、レビュー、更新は、勉強会スキル（study-material、study-material-review、study-material-update）を読み込んでから行う。")
