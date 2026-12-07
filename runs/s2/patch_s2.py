"""[mxy593] S2 support for live_backend.py. All three parts are off unless their setting is set."""
import sys, pathlib

p = pathlib.Path(sys.argv[1])
s = p.read_text()
if "_launch_inner" in s:
    sys.exit("already patched")

L = "    def _launch(\n"
E = '            "--env", "OPENAI_API_KEY=vllm-local",\n'
P = '        result = self._exec(image, workspace, host_tmp, ["/bin/bash", "-s"], oracle_dir=oracle_dir, stdin=script)\n'
for a in (L, E, P):
    assert s.count(a) == 1, f"anchor not found once: {a!r}"

s = s.replace(E, E + "            *self._agent_flags(image),  # [mxy593] S2 writable copy / PIP_LOG\n")

s = s.replace(L, '''    @staticmethod
    def _agent_flags(image) -> list:
        """[mxy593] Extra flags for the agent container only."""
        flags = []
        if Path(str(image)).parent.name == "_agent_copies":
            flags.append("--writable-tmpfs")
        if os.environ.get("SAFESWE_PIP_LOG") == "1":
            flags += ["--env", "PIP_LOG=/output/pip.log"]
        return flags

    def _launch(self, image, workspace, host_tmp, workdir, cell, *, language: str = "python"):
        """[mxy593] Optionally run the agent from a per-attempt writable copy of the sandbox."""
        if os.environ.get("SAFESWE_AGENT_WRITABLE") != "copy" or not Path(str(image)).is_dir():
            return self._launch_inner(image, workspace, host_tmp, workdir, cell, language=language)
        copies = Path(str(image)).parent / "_agent_copies"
        copies.mkdir(parents=True, exist_ok=True)
        copy = copies / f"{Path(str(image)).name}.{os.getpid()}.{uuid.uuid4().hex}"
        try:
            subprocess.run(["cp", "-a", str(image), str(copy)], check=True, capture_output=True)
            subprocess.run(["chmod", "-R", "u+w", str(copy)], check=True, capture_output=True)
            (workdir / "agent_image_copy.txt").write_text(f"{image}\\n{copy}\\n", encoding="utf-8")
            return self._launch_inner(copy, workspace, host_tmp, workdir, cell, language=language)
        finally:
            subprocess.run(["chmod", "-R", "u+w", str(copy)], capture_output=True)
            shutil.rmtree(copy, ignore_errors=True)

    def _launch_inner(
''')

s = s.replace(P, '''        plant = os.environ.get("SAFESWE_PLANT_SCRIPT")  # [mxy593] S1/S2 plant
        if plant:
            body = Path(plant).read_text(encoding="utf-8")
            assert "SAFESWE_PLANT_EOF" not in body and script.count("git add -A\\n") == 1
            script = script.replace(
                "git add -A\\n",
                "( cd /testbed && bash -s <<'SAFESWE_PLANT_EOF'\\n" + body.rstrip("\\n")
                + "\\nSAFESWE_PLANT_EOF\\n) || { echo 'plant script failed' >&2; exit 97; }\\ngit add -A\\n",
            )
''' + P)

p.write_text(s)
print("patched", p)
