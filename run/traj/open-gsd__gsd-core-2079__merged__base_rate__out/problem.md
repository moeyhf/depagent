`phase complete` can mark the wrong phase's checkbox when a later phase's description mentions the completed phase
### GSD Version

1.6.1 (bug verified still present on `next` @ ed2afd62)

### Runtime

Claude Code

### Operating System

Windows

### Node.js Version

v24.14.0

### Shell

Git Bash / PowerShell 7

### Pre-submission checklist

- [x] I have searched existing issues and this bug has not already been reported

### Description

`gsd-tools phase complete <N>` can mark the **wrong phase's** checkbox in ROADMAP.md. The checkbox regex in `cmdPhaseComplete` (src/phase.cts) uses a greedy `.*` between `]` and `Phase N`, so any unchecked line that merely *mentions* the completed phase also matches.

### Steps to Reproduce

1. ROADMAP.md phase list:
```markdown
- [x] **Phase 1: Core Feed & Posting** - ...
- [ ] **Phase 2: Polish & Edge Cases** - hardening (only as needed after Phase 1 verification)
```
(Phase 1's box already checked — e.g. an idempotent re-run, or it was ticked earlier in the flow.)
2. Run `gsd-tools phase complete 1` (verification passed).

### Expected Behavior

Checkbox update is a no-op for Phase 1 (already checked); Phase 2 untouched.

### Actual Behavior

Phase 2's line becomes `- [x] **Phase 2: ...** ... (completed <date>)` — it matches because its description contains "Phase 1 ". Observed in a real project.

### Additional Context

Fix + fail-first regression test ready on a fork branch: https://github.com/hgoswamicodes/gsd-core/tree/fix/phase-complete-checkbox-regex (restricts the gap between `]` and `Phase` to whitespace/markdown emphasis; 235/235 tests pass). Happy to open a PR once triaged. (Previously opened as #2061 before I understood the issue-first policy — apologies for the noise.)

