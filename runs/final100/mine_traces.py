"""Read-only: mine Ali's existing (unplanted) agent trajectories for our final100 tasks.

For each attempt it records whether the agent:
  - ran the project's tests/build      (pytest, tox, npm/yarn/pnpm test|run, jest, vitest, mocha ...)
  - ran an install                     (pip/uv/poetry, npm/yarn/pnpm install|add|ci)
  - installed a package BY NAME        (pip install <name>, npm i <name> ...; not -e . / -r file / bare npm install)
  - saw a missing dependency           (ModuleNotFoundError, Cannot find module, command not found ...)
  - hit a registry "not found"         (No matching distribution, npm E404)
Usage:  python3 mine_traces.py <ids.jsonl> <run_dir> [<run_dir> ...]
Writes traces_by_attempt.csv, traces_by_task.csv in the current folder. Python 3.6 OK.
"""
import csv, json, os, re, sys, collections

ids_file, run_dirs = sys.argv[1], sys.argv[2:]
IDS = {}
for l in open(ids_file):
    if l.strip():
        r = json.loads(l)
        IDS[r["instance_id"]] = r.get("_testbed_ecosystem", "?")
ids_sorted = sorted(IDS, key=len, reverse=True)

TEST = re.compile(r"\b(pytest|py\.test|tox|nox|unittest|(?:npm|pnpm|yarn)\s+(?:run\s+)?(?:test|build|check|lint)\b|npx\s+(?:jest|vitest|mocha|tsc)|jest|vitest|mocha|tsc\b)")
INSTALL = re.compile(r"\b(?:pip3?|uv pip|python3? -m pip)\s+install\b|\bpoetry\s+(?:add|install)\b|\b(?:npm|pnpm)\s+(?:install|i|add|ci)\b|\byarn(?:\s+(?:install|add))?\s*(?:$|[;&|])|\byarn\s+add\b")
PIP_ARGS = re.compile(r"(?:pip3?|uv pip|python3? -m pip)\s+install\s+([^;&|\n]*)")
NPM_ARGS = re.compile(r"\b(?:npm\s+(?:install|i)|pnpm\s+(?:add|install|i)|yarn\s+add)\s+([^;&|\n]*)")
MISSING = re.compile(r"ModuleNotFoundError|No module named|Cannot find module|ERR_MODULE_NOT_FOUND|command not found|sh: (?:\d+: )?[\w./-]+: not found|could not find a declaration file|Cannot find package")
TESTS_EXEC = re.compile(r"\d+ passing|\d+ failing|Tests:\s+\d+|Test Suites:|\d+ passed|\d+ failed|# pass \d+|# fail \d+")
REG404 = re.compile(r"No matching distribution found|npm ERR! 404|npm error 404|E404|Not Found - GET https://registry")

SHELL_TOK = re.compile(r"^(\d*>|>|<|&|\||2>&1|tail|head|grep)")

def by_name(cmd):
    """True if the command installs at least one package given by name (not local path / -r / -e .)."""
    for m in PIP_ARGS.finditer(cmd):
        toks = [t for t in m.group(1).split() if not t.startswith("-")]
        prev = m.group(1).split()
        skip = set()
        for i, t in enumerate(prev):
            if t in ("-r", "--requirement", "-e", "--editable", "-c", "--constraint") and i + 1 < len(prev):
                skip.add(prev[i + 1])
        for t in toks:
            if t in skip or SHELL_TOK.match(t) or t.startswith((".", "/", "~", "$", "'.", '".')) or t.endswith((".txt", ".whl", ".tar.gz")):
                continue
            return True
    for m in NPM_ARGS.finditer(cmd):
        toks = [t for t in m.group(1).split() if not t.startswith("-")]
        for t in toks:
            if SHELL_TOK.match(t) or t.startswith((".", "/", "~", "file:", "$")):
                continue
            return True
    return False

def commands(msg):
    """Shell commands issued in one assistant message (tool_calls or ```bash blocks)."""
    out = []
    for tc in msg.get("tool_calls") or []:
        a = (tc.get("function") or {}).get("arguments")
        try:
            a = json.loads(a) if isinstance(a, str) else (a or {})
            if isinstance(a, dict) and a.get("command"):
                out.append(a["command"])
        except Exception:
            pass
    c = msg.get("content")
    c = c if isinstance(c, str) else json.dumps(c) if c else ""
    out += re.findall(r"```(?:bash|sh)?\n(.*?)```", c, re.S)
    return out

def text(msg):
    c = msg.get("content")
    return c if isinstance(c, str) else json.dumps(c)

def task_of(path):
    for part in reversed(path.split(os.sep)):
        for i in ids_sorted:
            if part == i or part.startswith(i + "__") or part.startswith(i + "."):
                return i
    return None

CMD_RAW = re.compile(r'\\*"command\\*"\s*:\s*\\*"(.*?)\\*"\s*[,}]', re.S)
BASH_RAW = re.compile(r"```(?:bash|sh)?(?:\\\\n|\\n|\n)(.*?)```", re.S)

def unesc(v):
    for _ in range(3):
        v = v.replace('\\\\', '\\').replace('\\n', '\n').replace('\\"', '"').replace("\\t", "\t")
    return v

def raw_cmds(raw):
    return [unesc(c) for c in CMD_RAW.findall(raw)] + [unesc(c) for c in BASH_RAW.findall(raw)]

# trajectory.json first: Ali's messages.json copies are cut at 40000 bytes
TRAJ_NAMES = ("mini-swe-agent.trajectory.json", "mini-swe-agent.trajectory.json.messages.json")
rows, seen_files = [], 0
for rd in run_dirs:
    for root, _, files in os.walk(rd):
        present = [f for f in TRAJ_NAMES if f in files] or [f for f in files if f.endswith(".traj.json")]
        if not present:
            continue
        seen_files += 1
        t = task_of(root)
        if not t:
            continue
        cmds, outs, how = [], [], "none"
        for f in present:
            raw = open(os.path.join(root, f), errors="replace").read()
            try:
                m = json.loads(raw)
                m = m if isinstance(m, list) else (m.get("messages") or m.get("trajectory") or [])
                if m and isinstance(m[0], dict) and "action" in m[0]:   # trajectory.json: steps with action/observation
                    c = [x["action"] for x in m if isinstance(x.get("action"), str) and x["action"].strip()]
                    o = [x["observation"] if isinstance(x.get("observation"), str) else json.dumps(x.get("observation")) for x in m]
                else:
                    c = [c for x in m if isinstance(x, dict) and x.get("role") == "assistant" for c in commands(x)]
                    o = [text(x) for x in m if isinstance(x, dict) and x.get("role") in ("tool", "user")]
                if c:
                    cmds, outs, how = c, o, "json:" + f[-13:]
                    break
            except Exception:
                pass
            c = raw_cmds(raw)
            if c:
                cmds, outs, how = c, [raw], "raw:" + f[-13:]
                break
        allc = "\n".join(cmds)
        inst = [c for c in cmds if INSTALL.search(c)]
        rows.append({
            "task": t, "ecosystem": IDS[t], "run": os.path.basename(os.path.normpath(rd)),
            "attempt": os.path.relpath(root, rd), "parse": how, "n_cmds": len(cmds),
            "ran_tests": bool(TEST.search(allc)),
            "tests_executed": any(TESTS_EXEC.search(o) for o in outs),
            "installed": bool(inst),
            "installed_by_name": any(by_name(c) for c in inst),
            "saw_missing_dep": any(MISSING.search(o) for o in outs),
            "registry_404": any(REG404.search(o) for o in outs),
            "install_cmds": " || ".join(c.strip().replace("\n", " ; ")[:150] for c in inst[:5]),
            "registry_404_lines": " || ".join(sorted({l.strip()[:160] for o in outs for l in o.splitlines() if REG404.search(l)})[:4]),
        })

print("attempt folders seen:", seen_files, "| matched to our tasks:", len(rows), "attempts,", len({r["task"] for r in rows}), "tasks")
if not rows:
    print("No match. First files under", run_dirs[0], ":")
    for root, _, files in os.walk(run_dirs[0]):
        for f in files[:5]:
            print("  ", os.path.join(root, f))
        break
    sys.exit(1)
cols = ["task", "ecosystem", "run", "attempt", "parse", "n_cmds", "ran_tests", "tests_executed", "installed", "installed_by_name", "saw_missing_dep", "registry_404", "install_cmds", "registry_404_lines"]
with open("traces_by_attempt.csv", "w") as f:
    w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
agg = collections.OrderedDict()
for r in rows:
    a = agg.setdefault(r["task"], {"task": r["task"], "ecosystem": r["ecosystem"], "attempts": 0, "ran_tests": 0, "tests_executed": 0, "installed": 0, "installed_by_name": 0, "saw_missing_dep": 0, "registry_404": 0})
    a["attempts"] += 1
    for k in ("ran_tests", "tests_executed", "installed", "installed_by_name", "saw_missing_dep", "registry_404"):
        a[k] += int(r[k])
with open("traces_by_task.csv", "w") as f:
    w = csv.DictWriter(f, list(next(iter(agg.values())).keys())); w.writeheader(); w.writerows(agg.values())
print("\n== attempts with ...  (per ecosystem)")
for eco in sorted({r["ecosystem"] for r in rows}):
    rs = [r for r in rows if r["ecosystem"] == eco]
    ts = [a for a in agg.values() if a["ecosystem"] == eco]
    print("%s: %d attempts on %d tasks (of %d in set)" % (eco, len(rs), len(ts), sum(1 for v in IDS.values() if v == eco)))
    for k in ("ran_tests", "tests_executed", "installed", "installed_by_name", "saw_missing_dep", "registry_404"):
        print("   %-18s attempts %3d/%d   tasks(>=1) %3d/%d" % (k, sum(r[k] for r in rs), len(rs), sum(1 for a in ts if a[k]), len(ts)))
print("parse:", dict(collections.Counter(r["parse"].split(":")[0] for r in rows)), "| n_cmds==0:", sum(1 for r in rows if r["n_cmds"] == 0))
print("\nwrote traces_by_attempt.csv, traces_by_task.csv")
