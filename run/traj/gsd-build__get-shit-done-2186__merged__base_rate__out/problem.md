init plan-phase / execute-phase return archived phase when current milestone reuses the same phase number
## GSD Version
1.34.2 (reproduced on `main` at 1.35.0-dev)

## Runtime
Claude Code

## OS / Node / Shell
macOS, Node v22.22.1, zsh

## Installation Method
Local (`~/.claude/get-shit-done/`)

## Summary

`node gsd-tools.cjs init plan-phase <N>` returns the wrong phase when the current milestone reuses a phase number that also exists in an archived milestone's `.planning/milestones/v*-phases/` directory.

`phase_dir`, `phase_slug`, `phase_name`, `has_context`, `has_research`, `context_path`, `research_path` all point at the archived phase from the prior milestone, while `phase_req_ids` correctly comes from the current ROADMAP. The mismatch silently steers downstream agents (gsd-planner, gsd-phase-researcher) at shipped work from a previous milestone.

## Reproduction

Directory layout (a project on v2.0 where v1.0 shipped and was archived):

```
.planning/
  ROADMAP.md                         # current v2.0 roadmap, has "Phase 2: New Feature"
  phases/                            # (empty — Phase 2 not started yet)
  milestones/
    v1.0-phases/
      02-old-feature/
        2-CONTEXT.md                 # old v1.0 artifacts
        2-RESEARCH.md
```

Running:

```
node gsd-tools.cjs init plan-phase 2
```

returns:

```json
{
  "phase_found": true,
  "phase_dir": ".planning/milestones/v1.0-phases/02-old-feature",
  "phase_name": "old-feature",
  "phase_slug": "old-feature",
  "has_context": true,
  "has_research": true,
  "context_path": ".planning/milestones/v1.0-phases/02-old-feature/2-CONTEXT.md",
  "research_path": ".planning/milestones/v1.0-phases/02-old-feature/2-RESEARCH.md",
  "phase_req_ids": "NEW-01, NEW-02"
}
```

`phase_req_ids` is correctly scoped to the current milestone (via `getRoadmapPhaseInternal`'s `extractCurrentMilestone`), but everything coming from `findPhaseInternal` points at the archived phase. The result is internally inconsistent.

## Expected

Since `ROADMAP.md` has Phase 2 in the current milestone and `.planning/phases/` has no Phase 2 directory yet, init should return the ROADMAP fallback (no directory, clean slate) — same behavior `cmdInitPhaseOp` already implements for discuss-phase.

```json
{
  "phase_found": true,
  "phase_dir": null,
  "phase_name": "New Feature",
  "phase_slug": "new-feature",
  "has_context": false,
  "has_research": false,
  "phase_req_ids": "NEW-01, NEW-02"
}
```

## Root Cause

`findPhaseInternal` (in `get-shit-done/bin/lib/core.cjs`) falls through to archived milestone directories when nothing is found in `.planning/phases/`. The archived match's `archived: version` flag is set but never checked by `cmdInitPlanPhase` / `cmdInitExecutePhase` / `cmdInitVerifyWork`, so an archived phase silently masquerades as the current one.

`cmdInitPhaseOp` already guards against this (lines 621–642 in `get-shit-done/bin/lib/init.cjs` on current main). The three other init entry points do not.

## Impact

Hit in real use while running `/gsd-plan-phase 2` on a project where v1.0 was archived and v2.0's Phase 2 started — the orchestrator was routed at `.planning/milestones/v1.0-phases/02-session-context-pool/` artifacts (a shipped browser-service phase) instead of the current milestone's UI theming phase. Had to manually override `phase_dir`.

## Fix

PR: #TBD (linked once opened from fork).
