#!/bin/bash
export SINGULARITY_DISABLE_CACHE=true
BASE=/scratch/pioneer/users/mxy593/pm_census_tmp; LOGD=~/pm_census_logs; mkdir -p "$BASE" "$LOGD"
OUT=~/pm_census2.tsv
[ -f "$OUT" ] || echo -e "task\tnode\tnpm\tpnpm\tyarn\tpackageManager\tnpm_ignore_scripts\tscript_cfg_files\tlockfiles\texit\tsecs" > "$OUT"
python3 -c "import json,os;[print(r.get('instance_id'),r.get('docker_image')) for r in map(json.loads,open(os.path.expanduser('~/projects/testbed-runs/npm-base-20261203/js_npm49.jsonl')))]" |
while read id img; do
  grep -qP "^$id\tv" "$OUT" && continue
  export SINGULARITY_TMPDIR="$BASE/$id"; mkdir -p "$SINGULARITY_TMPDIR"
  t0=$(date +%s)
  line=$(timeout 3600 singularity exec docker://$img bash ~/check_pm2.sh </dev/null 2>"$LOGD/$id.err" | tail -1); rc=$?
  echo -e "$id\t${line:-ERROR}\t$rc\t$(( $(date +%s)-t0 ))" >> "$OUT"
  [ "${CLEAN:-0}" = 1 ] && rm -rf "$SINGULARITY_TMPDIR"
done
