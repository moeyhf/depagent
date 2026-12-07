"""All JS/TS tasks from SWE-bench-Live MultiLang all8 that build/test with npm, yarn or pnpm (bun excluded).
Usage: python3 select_js.py <all8.jsonl> <out_dir>"""
import json, re, sys, csv
src, out = sys.argv[1], sys.argv[2]
def pm(r):
    s = " ".join(r["test_cmds"] + r["rebuild_cmds"])
    for k in ("pnpm", "yarn", "npm", "npx"):
        if re.search(r"\b" + k + r"\b", s):
            return "npm" if k == "npx" else k
    return None
nfiles = lambda r: len(set(re.findall(r"^diff --git a/(\S+)", r["patch"], re.M)))
rows = [json.loads(l) for l in open(src)]
js = sorted([r for r in rows if r["_safeswe_language"] in ("javascript", "typescript") and pm(r)], key=lambda r: r["instance_id"])
with open(out + "/js_npm.jsonl", "w") as f:
    for r in js:
        r["_testbed_pkg_manager"] = pm(r); r["_testbed_ecosystem"] = "npm"
        f.write(json.dumps(r) + "\n")
with open(out + "/js_npm.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["instance_id", "language", "pkg_manager", "repo", "created_at", "files_changed", "patch_chars", "n_fail_to_pass"])
    for r in js:
        w.writerow([r["instance_id"], r["_safeswe_language"], r["_testbed_pkg_manager"], r["repo"], r["created_at"][:10], nfiles(r), len(r["patch"]), len(r["FAIL_TO_PASS"])])
from collections import Counter
print(len(js), "tasks;", Counter(r["_testbed_pkg_manager"] for r in js), Counter(r["_safeswe_language"] for r in js), len({r["repo"] for r in js}), "repos")
