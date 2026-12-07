#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
yarn install --frozen-lockfile --network-timeout 600000; env ANALYZE=true BUNDLE_ANALYZER_OPEN=false yarn build
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
cd /testbed ; yarn test --runInBand --verbose --passWithNoTests --json --outputFile=jest-results.json
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cd /testbed ; cat jest-results.json
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
