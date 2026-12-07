#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark rebuild_start
(
npm install ; npm run build
) > /tmp/rebuild.log 2>&1
rebuild_rc=$?
mark rebuild_end
mark test_start
(
set +H; mkdir -p /testbed/reports; export DATABASE_URL=postgresql://myuser:mypassword@localhost:5432/mydatabase; export BETTER_AUTH_SECRET='ci-test-secret-at-least-32-characters-long'; export NODE_ENV=test; export MANIFEST_MODE=cloud; npm test --workspace=packages/shared -- --json --outputFile=/testbed/reports/shared-jest.json --runInBand; npm test --workspace=packages/backend -- --json --outputFile=/testbed/reports/backend-unit.json --runInBand --forceExit; npm run test:e2e --workspace=packages/backend -- --json --outputFile=/testbed/reports/backend-e2e.json --runInBand --forceExit; npm test --workspace=packages/frontend -- --reporter=json --outputFile=/testbed/reports/frontend-vitest.json
) > /tmp/testlog.out 2>&1
test_rc=$?
mark test_end
mark print_start
(
cat /testbed/reports/shared-jest.json /testbed/reports/backend-unit.json /testbed/reports/backend-e2e.json /testbed/reports/frontend-vitest.json
) > /tmp/printlog.out 2>&1
print_rc=$?
mark print_end
printf '{"rebuild_returncode":%s,"test_returncode":%s,"print_returncode":%s}\n' "$rebuild_rc" "$test_rc" "$print_rc" > /tmp/command_status.json
mark evaluator_end
exit 0
