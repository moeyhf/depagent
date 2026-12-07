# final100: base tasks for planted runs, Python + npm ecosystems (2026-12-01)

**Scope (my decision):** Python (PyPI, pip) and JS/TS (npm, yarn, pnpm), because these two ecosystems have documented real-world incidents.

- `js_npm.jsonl` / `.csv`: **all 52** JS/TS tasks from `swebench_live_multilang_all8_2026.jsonl` that build or test with npm (36), yarn (9) or pnpm (7). bun tasks are excluded (3). 32 are JS and 20 TS, from 34 repos. Made by `select_js.py`.
- `select_python.py`: run **on Pioneer** against a SWE-bench-Live Python task file. It picks 48 tasks (gold patch ≤3 files and ≤8000 characters, 1–20 FAIL_TO_PASS tests, ≤2 per repo, seed 42), optionally excludes the smoke10 ids, and writes `python48.jsonl`, `final100.jsonl` and `final100.csv`.
- Added fields: `_testbed_ecosystem` (pypi | npm) and `_testbed_pkg_manager`.
