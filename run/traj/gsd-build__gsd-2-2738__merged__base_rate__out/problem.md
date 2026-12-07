chore: rename preferences.md to PREFERENCES.md for consistency with other .gsd/ state files
## Summary

All top-level `.gsd/` state files use uppercase naming (`DECISIONS.md`, `REQUIREMENTS.md`, `PROJECT.md`, `KNOWLEDGE.md`, `OVERRIDES.md`, `QUEUE.md`, `STATE.md`) except `preferences.md`. This inconsistency was noted during review of #2684.

## Scope

- 36 files reference `preferences.md` across source, tests, and docs
- Needs a migration path: loader should check `PREFERENCES.md` first, fall back to `preferences.md`
- User-facing docs and configuration guides need updating

## Priority

Low — cosmetic consistency. No functional impact.

## Context

Raised by reviewer on #2693 during code review of the preferences.md worktree sync fix.
