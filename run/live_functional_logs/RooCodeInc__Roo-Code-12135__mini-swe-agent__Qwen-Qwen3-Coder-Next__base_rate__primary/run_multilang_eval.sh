#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
pnpm install ; pnpm --filter '!@roo-code/web-evals' --filter '!@roo-code/web-roo-code' build
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
pnpm test -- --reporter=json --outputFile=reports/vitest-results.json
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
find . -path "*/reports/vitest-results.json" -print -exec cat {} \;
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
