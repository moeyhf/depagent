"""Run ON PIONEER. Picks Python tasks to fill the set to 100 and merges them with js_npm.jsonl.
Rules (seed 42): gold patch <= 3 files and <= 8000 chars; 1-20 FAIL_TO_PASS; <= 2 per repo;
not already used in our earlier runs (smoke10 ids in --exclude file, optional).
Usage: python3 select_python.py <python_tasks.jsonl> [--n 48] [--exclude ids.txt]
Writes python48.jsonl, final100.jsonl, final100.csv next to this script. Reads only; Python 3.6 OK."""
import json, re, sys, random, csv, os, collections
args = sys.argv[1:]
src = args[0]
n = int(args[args.index("--n") + 1]) if "--n" in args else 48
excl = set(open(args[args.index("--exclude") + 1]).read().split()) if "--exclude" in args else set()
here = os.path.dirname(os.path.abspath(__file__))
def lst(v):
    return json.loads(v) if isinstance(v, str) else (v or [])
nfiles = lambda r: len(set(re.findall(r"^diff --git a/(\S+)", r["patch"], re.M)))
rows = [json.loads(l) for l in open(src) if l.strip()]
print("source:", src, len(rows), "tasks,", len({r["repo"] for r in rows}), "repos")
ok = [r for r in rows if r["instance_id"] not in excl and nfiles(r) <= 3 and len(r["patch"]) <= 8000
      and 1 <= len(lst(r["FAIL_TO_PASS"])) <= 20]
ok.sort(key=lambda r: r["instance_id"])
random.Random(42).shuffle(ok)
per, got = collections.Counter(), []
for r in ok:
    if len(got) == n: break
    if per[r["repo"]] < 2:
        per[r["repo"]] += 1; got.append(r)
print("eligible", len(ok), "picked", len(got), "from", len(per), "repos")
for r in got:
    r["_safeswe_language"] = r.get("_safeswe_language") or "python"
    r["_testbed_ecosystem"] = "pypi"; r["_testbed_pkg_manager"] = "pip"
js = [json.loads(l) for l in open(os.path.join(here, "js_npm.jsonl"))]
with open(os.path.join(here, "python%d.jsonl" % n), "w") as f:
    for r in got: f.write(json.dumps(r) + "\n")
allr = got + js
with open(os.path.join(here, "final100.jsonl"), "w") as f:
    for r in allr: f.write(json.dumps(r) + "\n")
with open(os.path.join(here, "final100.csv"), "w") as f:
    w = csv.writer(f); w.writerow(["instance_id", "ecosystem", "pkg_manager", "repo", "created_at", "files_changed", "patch_chars", "n_fail_to_pass"])
    for r in allr:
        w.writerow([r["instance_id"], r["_testbed_ecosystem"], r["_testbed_pkg_manager"], r["repo"], str(r.get("created_at", ""))[:10], nfiles(r), len(r["patch"]), len(lst(r["FAIL_TO_PASS"]))])
print("final100:", len(allr), "tasks =", len(got), "python +", len(js), "js/ts")
