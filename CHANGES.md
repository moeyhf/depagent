# Changes

- v0-minisweagent (2026-12-10): baseline before the OpenCode switch; mini-SWE-agent setup used for the npm base run (2026-12-03) and Python runs.
- v1-opencode-config (2026-12-10): OpenCode v2.5.1 config (vLLM custom provider, allow-all, web tools denied); binary ~/opt/opencode/2.5.1/glibc
- v0.1-fix-versions (2026-12-11): VERSIONS.txt model line corrected to BF16 (server log 4362125)
- v1-opencode-bind (2026-12-11): SafeSWE _agent_flags binds SAFESWE_EXTRA_BIND (agent container only); patch in ~/backups/safeswe-v1-extra-bind.patch
