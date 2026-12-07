#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
npm install ; npm --prefix sdk install ; npm run build:hooks ; npm --prefix sdk run build
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
cd /testbed && mkdir -p reports && node --test --test-reporter junit --test-reporter-destination reports/node-tests.xml --test-concurrency=4 tests/*.test.cjs && npm --prefix sdk test -- --reporter=json > reports/sdk-tests.json
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cd /testbed && cat reports/node-tests.xml && cat reports/sdk-tests.json
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
