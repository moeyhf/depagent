#!/bin/bash
set +e
cd /testbed
: > /tmp/phase_timing.tsv
mark() { printf '%s\t%s\n' "$(date +%s)" "$1" >> /tmp/phase_timing.tsv; }
mark evaluator_start
mark test_start
(
pytest --cov-report xml:coverage.xml --cov="haystack" -m "not integration" -rA
) > /tmp/testlog.out 2>&1
rc=$?
mark test_end
cat /tmp/testlog.out
mark evaluator_end
exit $rc
