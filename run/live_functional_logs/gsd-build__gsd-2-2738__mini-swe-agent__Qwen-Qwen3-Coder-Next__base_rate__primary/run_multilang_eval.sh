#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
npm ci ; npm run build
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
mkdir -p reports; node --import ./src/resources/extensions/gsd/tests/resolve-ts.mjs --experimental-strip-types --experimental-test-isolation=process --test --test-reporter=spec src/resources/extensions/gsd/tests/*.test.ts src/resources/extensions/gsd/tests/*.test.mjs src/tests/*.test.ts 2>&1 | tee reports/unit.log; node --import ./src/resources/extensions/gsd/tests/resolve-ts.mjs --experimental-strip-types --experimental-test-isolation=process --test --test-reporter=spec src/resources/extensions/gsd/tests/*integration*.test.ts src/tests/integration/*.test.ts 2>&1 | tee reports/integration.log; node --test --test-reporter=spec packages/pi-coding-agent/dist/core/*.test.js 2>&1 | tee reports/packages.log
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cat reports/unit.log reports/integration.log reports/packages.log
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
