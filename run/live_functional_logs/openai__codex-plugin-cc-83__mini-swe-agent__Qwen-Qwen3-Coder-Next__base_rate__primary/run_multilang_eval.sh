#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
npm ci ; npm install -g @openai/codex ; npm run build
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
node --test --test-reporter spec tests/*.test.mjs 2>&1 | tee test-output.log
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cat test-output.log
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
