enh: ADR-1769 follow-up — STATE.md preservation policy not fully consolidated; #1264 bug-class not structurally killed
## Origin

Surfaced by an `/adr-phase-coverage` audit of ADR-1769 (issue #1769) run after all 8 phases merged to `next`. The audit confirmed 7/8 cluster bugs are fixed and all 10 transitions shipped, but found one design claim that does **not** match the shipped code.

## What the ADR claims

ADR-1769 Consequences (`docs/adr/1769-state-md-transition-module.md:161`):

> Bug cluster killed structurally: #1760/#1761/#1743/#1695/**#1264**/#1255/#1257/#3242 each become **impossible-by-construction or one-row table fixes**.

CONTEXT.md:56:

> Absorbs `syncStateFrontmatter` + `readModifyWriteStateMd`'s **post-sync preservation block**.

The thesis: the field-classification table governs preservation, the 14 RMW callbacks collapse to one-line transition calls, and the "three encodings of the preservation invariant that drift independently" are consolidated.

## What the code actually does

`#1264` **is fixed** — but by a call-site guard, not the table:

- `src/state.cts:400` — `cmdStatePatch` now computes `shouldResync = shouldResyncStateProgress(...)` and passes `{ resync: shouldResync }` into `readModifyWriteStateMd` (`state.cts:413`).
- With `resync:false`, the **old RMW seam** re-applies the curated progress block: `needsProgressRestore = !resync && preFm && preFm["progress"]` (`state.cts:1919`).

The field-classification `progress` row (`source: curated, preservation: preserve-always`, `state-transition.cts:101`, cited to #3242/#1446 — **not #1264**) does **not** participate in the #1264 fix. The code says so itself:

- `src/state-transition.cts:1166` — *"The curated-field preservation that fixes #1743/#1695 is NOT in this core — it lives in `readModifyWriteStateMd`'s post-sync delta."*
- `src/state.cts:404-407` — *"readModifyWriteStateMd still owns the lock, the #1230/#1264 post-sync preservation… Field-name validation (security) and the resync-progress decision stay in this adapter."*

So:

1. **`readModifyWriteStateMd`'s post-sync preservation block (Encoding 2 of the "three drifting encodings") was NOT absorbed** into the Transition Module. It still owns the #1230/#1264/#1695 preservation.
2. **The #1264 bug-class is not "killed structurally."** It is guarded at one call-site. A new STATE.md writer that forgets the `shouldResync` guard — or any path that re-introduces `resync:true` — silently re-opens #1264. The table cannot prevent it; the decision lives in the adapter.
3. The *"14 callbacks collapse to one-line transition calls"* thesis is half-realized: `cmdStatePatch`/`cmdStateUpdate` are still multi-line RMW wrappers around `transitionCore`, with the resync decision retained in the adapter.

## Why this matters

The ADR's entire justification was killing the bug **class** by construction (one-row table fixes), not patching call-sites. The #1264 resolution is a call-site patch — exactly the shape the ADR argued against ("every bug costs a per-call-site patch that doesn't fix the other 13 sites"). The cluster is one forgotten guard away from recurring.

## Two resolution paths (pick one)

**A — Finish the consolidation (honors the ADR intent).** Move the resync-progress decision + the post-sync curated-field/progress restore *into* the transition core, table-driven. The adapter stops owning preservation; `readModifyWriteStateMd` becomes a thin lock+read+write shell. Then #1264 truly is "impossible-by-construction" because no caller can bypass the table. This is the consolidation ADR-1769/CONTEXT.md already claim shipped.

**B — Amend the record (accept the guard-based fix).** If deliberately leaving preservation in the adapter (the comment at `state-transition.cts:1172` reads as intentional), update ADR-1769 Consequences + the Phases table (Phase 6 bug coverage should list #1264 and #1230) + CONTEXT.md:56 to describe the actual guard-based mechanism, and drop the "killed structurally / one-row table fix" claim for #1264 specifically.

## ADR-phase-coverage checker

The deterministic checker (`adr-phase-coverage` skill, trace mirroring ADR-1769) flagged `BUG-1264` as an **orphan-decision** — it appears in the ADR Context (line 45) and Consequences (line 161) bug cluster but is assigned to **no phase** in the Phases table. Phase 6 is the phase that actually fixed it.

## Evidence (current `next`, post-#1794)

- `src/state.cts:400` `shouldResync` guard (the actual #1264 fix)
- `src/state.cts:1919` `needsProgressRestore` — still in `readModifyWriteStateMd`
- `src/state-transition.cts:101` `progress` table row (cited #3242/#1446, not #1264)
- `src/state-transition.cts:1166-1172` preservation-NOT-in-core comment
- `docs/adr/1769-state-md-transition-module.md:161` overclaim
- `CONTEXT.md:55-56` [Planned] tag + "Absorbs… post-sync preservation block" claim

/area: planning-system
