# Python track run environment (Pioneer HPC)
Runner: SafeSWE (Ali's code, not included; file checksums in SAFESWE_MANIFEST.md5)
Model: Qwen3-Coder-Next via own vLLM (serve-coder-next-safeswe.sbatch, port 8593)
Images: SWE-bench-Live Docker images named in each run's corpus jsonl, run with singularity 4.3.4
Sandbox (node-local, rebuilt per run): SAFESWE_SANDBOX_DIR=/tmp/$USER/sandboxes (later sandboxes-v2)
SAFESWE_APPTAINER_TMP=/tmp/$USER/safeswe-apptainer-tmp
SAFESWE_LIVE_APPTAINER_TMP=/tmp/$USER/safeswe-live-tmp
SAFESWE_AGENT_WRITABLE=copy (also tested: tmpfs)
SAFESWE_ATTEMPT_TIMEOUT=14400
SAFESWE_PIP_LOG=1
S2 planting: SAFESWE_PLANT_SCRIPT=runs/s2/plant_s2.sh
Per-run settings: runs/<run>/config.run.json
