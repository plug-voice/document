#!/usr/bin/env python3
"""役（読み手、編集役、判定役など）を、作業中の会話とリポジトリから切り離した別プロセスで動かす。

- リポジトリの外の一時フォルダで Claude Code を起動する。CLAUDE.md、スキル、フック、これまでの会話は読み込まれない
- 役が読めるのは、一時フォルダに置いた material/ だけ。使える道具は、ファイルを読む道具だけ
- 答えは、JSON スキーマに合う形で受け取る
"""
import json, os, shutil, subprocess, tempfile, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE = Path(os.environ.get("ISO_TMP", tempfile.gettempdir()))

def run_role(prompt, schema, material=None, model="sonnet", effort=None, timeout=1500, tools="Read,Glob", tries=3):
    env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    last = {"ok": False, "err": "not run"}
    for t in range(tries):
        d = tempfile.mkdtemp(prefix="iso_", dir=BASE)
        try:
            if material:
                shutil.copytree(material, Path(d) / "material")
            subprocess.run(["git", "init", "-q", "."], cwd=d, check=True)
            cmd = ["claude", "-p", prompt, "--model", model, "--tools", tools,
                   "--setting-sources", "project", "--json-schema", json.dumps(schema, ensure_ascii=False),
                   "--output-format", "json", "--no-session-persistence", "--strict-mcp-config",
                   "--disable-slash-commands"]
            if effort:
                cmd += ["--effort", effort]
            r = subprocess.run(cmd, cwd=d, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
            o = json.loads(r.stdout)
            if not o.get("is_error") and o.get("structured_output") is not None:
                return {"ok": True, "out": o["structured_output"], "cost": o.get("total_cost_usd"),
                        "ms": o.get("duration_ms"), "turns": o.get("num_turns"),
                        "model": list((o.get("modelUsage") or {}).keys())}
            last = {"ok": False, "err": str(o.get("result"))[:400], "sub": o.get("subtype")}
        except Exception as e:  # noqa
            last = {"ok": False, "err": repr(e)[:400]}
        finally:
            shutil.rmtree(d, ignore_errors=True)
        time.sleep(15 * (t + 1))
    return last

def run_jobs(jobs, workers=8, log=None):
    """jobs: [{'id', 'out', 'prompt', 'schema', 'material', 'model', 'effort'}]。out があれば飛ばす。"""
    todo = [j for j in jobs if not Path(j["out"]).exists()]
    done = 0
    def one(j):
        r = run_role(j["prompt"], j["schema"], j.get("material"), j.get("model", "sonnet"), j.get("effort"), tools=j.get("tools", "Read,Glob"))
        if r.get("ok"):
            Path(j["out"]).parent.mkdir(parents=True, exist_ok=True)
            Path(j["out"]).write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
        return j["id"], r
    with ThreadPoolExecutor(workers) as ex:
        fs = [ex.submit(one, j) for j in todo]
        for f in as_completed(fs):
            i, r = f.result(); done += 1
            line = f"{done}/{len(todo)} {i} {'ok' if r.get('ok') else 'NG ' + str(r.get('err'))[:120]} {r.get('ms')} {r.get('cost')}"
            if log:
                with open(log, "a", encoding="utf-8") as w: w.write(line + "\n")
            else:
                print(line, flush=True)
    return len(todo)
