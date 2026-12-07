#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
cd /testbed/server && npm ci; cd /testbed/front && npm ci && npm run build; rm -rf /testbed/server/static && cp -R /testbed/front/build /testbed/server/static
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
cd /testbed/server && ./node_modules/mocha/bin/mocha --reporter json --recursive ./test/bootstrap.test.js "./test/**/*.test.js" --exit > /testbed/mocha-results.json ; python - <<'PY'
import json
path="/testbed/mocha-results.json"
clean="/testbed/mocha-results-clean.json"
content=open(path,"r",encoding="utf-8").read()
idx=content.find('{\n  "stats"')
if idx==-1:
    idx=content.find('{\r\n  "stats"')
data,_=json.JSONDecoder().raw_decode(content[idx:])
with open(clean,"w",encoding="utf-8") as f:
    json.dump(data,f)
PY
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cat /testbed/mocha-results-clean.json
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
