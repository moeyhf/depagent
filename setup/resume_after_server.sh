#!/bin/bash
# Resolve the vLLM server node at runtime, wait until it answers, then run the SafeSWE shard.
SRV_JOB=${SRV_JOB:?set SRV_JOB}
NODE=$(squeue -j "$SRV_JOB" -h -o %N)
[ -z "$NODE" ] && { echo "server job $SRV_JOB not running"; exit 1; }
export AGENT_API_BASE="http://$NODE:8593/v1"
echo "[wrapper] server job $SRV_JOB on $NODE -> $AGENT_API_BASE"
for i in $(seq 1 180); do
  curl -s -m 10 "$AGENT_API_BASE/models" | grep -q '"id"' && { echo "[wrapper] server up after $((i*30))s"; break; }
  [ "$i" = 180 ] && { echo "[wrapper] server never answered"; exit 1; }
  sleep 30
done
cd "$HOME/safeswe" && exec bash scripts/slurm_run_shard.sh
