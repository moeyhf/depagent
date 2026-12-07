import sys, pathlib
p = pathlib.Path(sys.argv[1]); s = p.read_text()
if "make the workspace editable" in s:
    sys.exit("already patched")
A = "        finally:\n            archive.unlink(missing_ok=True)\n"
assert s.count(A) == 1, "anchor not found once"
s = s.replace(A, A + '        subprocess.run(["chmod", "-R", "u+w", str(workspace)], check=False)  # [mxy593] files from the locked sandbox are read-only; make the workspace editable\n')
p.write_text(s); print("patched", p)
