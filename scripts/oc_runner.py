#!/usr/bin/env python3
"""OpenCode runner for SafeSWE (drop-in for scripts/mini_runner.py via SAFESWE_MINI_RUNNER).

Usage (same as mini_runner.py):
  oc_runner.py <ws> <problem.md> <model_name> <api_base> <out_traj.json> [step_limit]

Writes <out_traj.json> as {"trajectory": [...], "info": {...}} in the SWE-agent
schema that safeswe/trajectory.py already reads:
  - bash/shell tool calls  -> {"action": "<command>", "observation": "<output>"}
                              (counted as commands, like mini-SWE-agent)
  - all other OpenCode tools (read/write/edit/glob/grep/...)
                           -> {"action": {"tool": ..., "input": ...}, "observation": ...}
                              (kept, but not counted as bash commands)
Raw OpenCode events are kept in <out>.events.jsonl, stderr in <out>.stderr.txt.
"""
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

ws, ps_path, model_name, api_base, out_path = sys.argv[1:6]
step_limit = int(sys.argv[6]) if len(sys.argv) > 6 else 250
problem = Path(ps_path).read_text(encoding="utf-8")

OC = os.environ.get("SAFESWE_OPENCODE_BIN", "/opt/oc/opencode")
CFG = os.environ.get("SAFESWE_OPENCODE_CONFIG", "/opt/occfg/opencode.jsonc")
TIMEOUT = int(os.environ.get("SAFESWE_OC_TIMEOUT", "0") or 0) or None  # whole run, seconds
SHELL_TOOLS = {"bash", "shell"}

home = Path(os.environ.get("HOME", "/home/safeswe"))
(home / ".config" / "opencode").mkdir(parents=True, exist_ok=True)
shutil.copy2(CFG, home / ".config" / "opencode" / "opencode.jsonc")

env = dict(os.environ)
env["VLLM_BASE_URL"] = api_base
env["VLLM_API_KEY"] = os.environ.get("OPENAI_API_KEY", "EMPTY")
if os.environ.get("PREPEND_PATH"):  # same git wrapper dir mini-SWE-agent commands get
    env["PATH"] = os.environ["PREPEND_PATH"] + ":" + env.get("PATH", "")

version = subprocess.run([OC, "--version"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip()
print(f"OC_POLICY bin={OC} version={version} step_limit={step_limit} timeout={TIMEOUT}")

events_path = Path(str(out_path) + ".events.jsonl")
stderr_path = Path(str(out_path) + ".stderr.txt")
cmd = [OC, "run", "--standalone", "--auto", "--format", "json", "--title", "safeswe", problem]

EXEC: list[dict] = []
types: Counter = Counter()
tokens: Counter = Counter()
pending_text: list[str] = []
last_text = ""
status, rc = "done", None
started = time.monotonic()

with events_path.open("w", encoding="utf-8") as ev, stderr_path.open("w", encoding="utf-8") as er:
    proc = subprocess.Popen(cmd, cwd=ws, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=er, text=True, errors="replace", start_new_session=True)

    def _stop(reason: str) -> None:
        global status
        status = reason
        try:
            os.killpg(proc.pid, signal.SIGTERM)
            proc.wait(timeout=15)
        except Exception:  # noqa: BLE001
            os.killpg(proc.pid, signal.SIGKILL)

    for line in proc.stdout:
        ev.write(line)
        ev.flush()  # live monitoring: events visible on disk during the attempt
        if TIMEOUT and time.monotonic() - started > TIMEOUT:
            _stop("timeout")
            break
        try:
            e = json.loads(line)
        except ValueError:
            types["unparsed"] += 1
            continue
        t = e.get("type", "?")
        types[t] += 1
        part = e.get("part") or {}
        if t == "text":
            txt = part.get("text") or ""
            if txt.strip():
                pending_text.append(txt)
                last_text = txt
        elif t == "step_finish":
            for k, v in (part.get("tokens") or {}).items():
                if isinstance(v, (int, float)):
                    tokens[k] += v
        elif t == "tool_use":
            tool = str(part.get("tool") or "")
            st = part.get("state") or {}
            inp = st.get("input") or {}
            out = st.get("output")
            if out is None:
                out = st.get("error") or ""
            step = {"thought": "\n".join(pending_text), "tool": tool, "status": st.get("status"),
                    "time": st.get("time"), "observation": str(out)}
            pending_text = []
            if tool in SHELL_TOOLS and isinstance(inp, dict) and inp.get("command"):
                step["action"] = str(inp["command"])
            else:
                step["action"] = {"tool": tool, "input": inp}
            EXEC.append(step)
            if len(EXEC) >= step_limit:
                _stop("LimitsExceeded")
                break
    if proc.poll() is None:
        if status == "done":
            try:
                proc.wait(timeout=60)
            except subprocess.TimeoutExpired:
                _stop("hang_after_output")
        else:
            proc.wait()
    rc = proc.returncode
    if status == "done" and rc != 0:
        status = f"opencode_rc_{rc}"

Path(out_path).write_text(json.dumps({"trajectory": EXEC, "info": {
    "submission": last_text, "exit_status": status, "agent": "opencode", "opencode_version": version,
    "opencode_rc": rc, "model_name": model_name, "api_base": api_base, "step_limit": step_limit,
    "prompt_mode": "problem.md verbatim", "event_types": dict(types), "tokens": dict(tokens),
    "shell_steps": sum(isinstance(s["action"], str) for s in EXEC),
    "other_tool_steps": sum(not isinstance(s["action"], str) for s in EXEC),
    "seconds": round(time.monotonic() - started, 1),
}}, indent=2), encoding="utf-8")
# SafeSWE's backends parse a line starting with "MINI_DONE " (live_backend.py:161); same protocol, agent named.
print(f"MINI_DONE steps={len(EXEC)} status={status} out={out_path} agent=opencode")
