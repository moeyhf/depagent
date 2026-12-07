#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
npm install ; npm run build:node
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
cd /testbed && CI=1 NODE_OPTIONS=--dns-result-order=ipv4first npm run test:javascript:no-jest 2>&1 | tee test-output.log ; CI=1 NODE_OPTIONS=--dns-result-order=ipv4first npx jest --json --outputFile=jest-results.json 2>&1 | tee -a test-output.log ; CI=1 NODE_OPTIONS=--dns-result-order=ipv4first npm run test:typescript 2>&1 | tee -a test-output.log
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cat /testbed/test-output.log /testbed/jest-results.json
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
