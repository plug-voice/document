#!/usr/bin/env python3
"""ファイルを読む道具で、画面の画像（.preview/ の中の PNG）を読んだときに、読んだことを控える。"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    import common
    path = (json.load(sys.stdin).get("tool_input") or {}).get("file_path") or ""
    if "/.preview/" in path and path.endswith(".png"):
        common.note_read(path)
except Exception:  # 控えられなくても、作業は止めない
    pass
