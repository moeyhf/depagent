#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
npm install; npm run build:node
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
cd /testbed && printf "reporters:\n  - tap\n" > .borp.yml && mkdir -p reports && cd test/web-platform-tests/wpt && python3 wpt make-hosts-file | tee -a /etc/hosts && cd /testbed && WPT_REPORT=reports/wpt-results.json CI=1 NODE_OPTIONS="--dns-result-order=ipv4first --experimental-sqlite" npm run test:javascript:no-jest 2>&1 | tee test-output.log && NODE_OPTIONS=--dns-result-order=ipv4first npx jest --json --outputFile=reports/jest-results.json --verbose 2>&1 | tee -a test-output.log && npx tsd --verbose 2>&1 | tee -a test-output.log && npx tsc test/imports/undici-import.ts --typeRoots ./types --noEmit 2>&1 | tee -a test-output.log && npx tsc ./types/*.d.ts --noEmit --typeRoots ./types 2>&1 | tee -a test-output.log
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cd /testbed && echo "===JEST===" && cat reports/jest-results.json && echo "===WPT===" && cat reports/wpt-results.json && echo "===LOG===" && cat test-output.log
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
