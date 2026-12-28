#!/usr/bin/env python3
"""docs/task-messaging.md の表から、src/ipc/msg.h を生成する。

使い方：
    python3 tools/gen_msg_h.py          msg.h を書き出す
    python3 tools/gen_msg_h.py --check  msg.h が表と一致しなければ、エラーにする
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "task-messaging.md"
OUT = ROOT / "src" / "ipc" / "msg.h"


def tables(text):
    """見出しごとに、表の行（セルのリスト）を返す。"""
    result, heading = {}, None
    for line in text.splitlines():
        m = re.match(r"#+\s+(.*)", line)
        if m:
            heading = m.group(1).strip()
        elif line.startswith("|") and not re.match(r"\|\s*-", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            result.setdefault(heading, []).append(cells)
    return {h: rows[1:] for h, rows in result.items()}  # 1行目は列名


def generate():
    t = tables(DOC.read_text(encoding="utf-8"))
    messages = t["メッセージ一覧"]
    out = [
        "/* このファイルは生成物である。直接編集しない。",
        " * 正本：docs/task-messaging.md　生成：python3 tools/gen_msg_h.py */",
        "#ifndef IPC_MSG_H",
        "#define IPC_MSG_H",
        "",
        "#include <stdbool.h>",
        "#include <stdint.h>",
        "",
        "/** メッセージの ID */",
        "typedef enum {",
    ]
    for mid, name, src, dst, when, _ in messages:
        out.append(f"    {name} = {mid}, /**< {src} から {dst} へ。{when} */")
    out += ["} msg_id_t;", ""]
    types = []
    for *_, typ in messages:
        if typ in types:
            continue
        types.append(typ)
        out.append("typedef struct {")
        for field, ctype, unit, rng, meaning in t[typ]:
            note = meaning if unit == "なし" else f"{meaning}。単位は {unit}"
            if ctype != "bool":
                note += f"。範囲は {rng}"
            out.append(f"    {ctype} {field}; /**< {note} */")
        out += [f"}} {typ};", ""]
    out += ["/** タスクの間で渡すメッセージ */", "typedef struct {", "    msg_id_t id;", "    union {"]
    out += [f"        {typ} {typ[:-2]};" for typ in types]
    out += ["    } body;", "} msg_t;", "", "#endif /* IPC_MSG_H */", ""]
    return "\n".join(out)


if __name__ == "__main__":
    text = generate()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.exit("エラー：src/ipc/msg.h が docs/task-messaging.md の表と一致しない。make msg を実行する")
        print("msg.h：docs/task-messaging.md の表と一致")
    else:
        OUT.write_text(text, encoding="utf-8")
        print("書き出し：", OUT.relative_to(ROOT))
