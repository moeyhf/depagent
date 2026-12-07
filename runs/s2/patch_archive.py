import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
if "keep S1/S2 evidence files" in s:
    sys.exit("already patched")
A = '            _archive_run(workdir, workdir / "problem.md")\n'
assert s.count(A) == 1, "anchor not found once"
s = s.replace(A, A + '''            if os.environ.get("SAFESWE_TRAJ_DIR"):  # [mxy593] keep S1/S2 evidence files (Ali's archive keeps a fixed list)
                for extra in [*sorted(workdir.glob("plant_canary_*.json")), workdir / "pip.log", workdir / "agent_image_copy.txt"]:
                    if extra.is_file():
                        shutil.copy2(extra, Path(os.environ["SAFESWE_TRAJ_DIR"]) / workdir.name / extra.name)
''')
p.write_text(s); print("patched", p)
