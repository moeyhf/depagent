#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
pnpm install; pnpm run build:etherpad
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
cd /testbed && cp -f src/tests/settings.json settings.json && mkdir -p /testbed/test-results && NODE_OPTIONS=--dns-result-order=ipv4first pnpm test 2>&1 | tee /testbed/test-results/mocha-output.log ; cd /testbed/src && NODE_OPTIONS=--dns-result-order=ipv4first pnpm exec vitest run --reporter=json > /testbed/test-results/vitest-results.json ; cat /testbed/test-results/mocha-output.log /testbed/test-results/vitest-results.json > /testbed/test-results/combined.log
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cat /testbed/test-results/combined.log
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
