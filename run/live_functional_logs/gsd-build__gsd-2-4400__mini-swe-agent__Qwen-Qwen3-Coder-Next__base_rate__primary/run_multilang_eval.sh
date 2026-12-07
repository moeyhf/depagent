#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
npm ci ; npm --prefix web ci ; npm run build:core
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
npm run test:compile; node --import ./scripts/dist-test-resolve.mjs --experimental-test-isolation=process --test-reporter=tap --test "dist-test/src/tests/*.test.js" "dist-test/src/resources/extensions/gsd/tests/*.test.js" "dist-test/src/resources/extensions/gsd/tests/*.test.mjs" "dist-test/src/resources/extensions/shared/tests/*.test.js" "dist-test/src/resources/extensions/claude-code-cli/tests/*.test.js" "dist-test/src/resources/extensions/github-sync/tests/*.test.js" "dist-test/src/resources/extensions/universal-config/tests/*.test.js" "dist-test/src/resources/extensions/voice/tests/*.test.js" "dist-test/src/resources/extensions/mcp-client/tests/*.test.js" "dist-test/src/resources/extensions/remote-questions/tests/*.test.js" 2>&1 | tee test-output.log; node --import ./src/resources/extensions/gsd/tests/resolve-ts.mjs --experimental-strip-types --test --test-reporter=tap "src/tests/integration/*.test.ts" "src/resources/extensions/gsd/tests/integration/*.test.ts" "src/resources/extensions/async-jobs/*.test.ts" "src/resources/extensions/browser-tools/tests/*.test.mjs" 2>&1 | tee -a test-output.log; node --test --test-reporter=tap packages/pi-coding-agent/dist/core/*.test.js packages/pi-coding-agent/dist/core/tools/spawn-shell-windows.test.js 2>&1 | tee -a test-output.log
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
