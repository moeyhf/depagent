Web roadmap derives milestone status from slice heuristics instead of authoritative GSD milestone state
## Summary

The web Roadmap view derives milestone status from slice completion heuristics instead of using the authoritative milestone status from GSD state. This causes incorrect status rendering for milestones whose lifecycle state and validation verdict differ.

## Problem

In the current web UI:

- `web/components/gsd/roadmap.tsx` calls `getMilestoneStatus()` from `web/lib/workspace-status.ts`
- `getMilestoneStatus()` infers milestone state using only:
  - whether all slices are done
  - whether the milestone is the active milestone
  - whether any slice is done

Current logic:

```ts
export function getMilestoneStatus(milestone, active) {
  if (milestone.slices.length > 0 && milestone.slices.every((slice) => slice.done)) {
    return "done"
  }
  if (active.milestoneId === milestone.id) {
    return "in-progress"
  }
  return milestone.slices.some((slice) => slice.done) ? "in-progress" : "pending"
}
```

This is not aligned with GSD's actual milestone model.

## Why this is wrong

GSD milestone state has milestone-level semantics that are separate from slice completion:

- lifecycle status: `complete` / `active` / `pending` / `parked`
- validation verdict: `pass` / `needs-attention` / `needs-remediation`

The roadmap page currently does not consume milestone-level status at all. Instead, it reconstructs a UI state from slice progress.

That means milestones can render incorrectly when:

- the milestone is complete but validation is `needs-attention`
- the milestone has summary / validation artifacts that represent a terminal state
- milestone state and slice completion are not perfectly representable by the three inferred UI buckets

## Root cause

The web workspace index does not expose milestone-level status.

`src/resources/extensions/gsd/workspace-index.ts` currently returns milestone entries shaped roughly like:

```ts
{
  id,
  title,
  roadmapPath,
  slices,
}
```

It does **not** include:

- authoritative milestone status
- validation verdict
- summary existence / terminal milestone information

So the roadmap UI has no choice except to guess.

## Expected behavior

The Roadmap view should render milestone status from authoritative milestone state, not from slice heuristics.

At minimum, it should consume milestone lifecycle status from the engine/index layer.

Ideally, the UI contract should include both:

- `status: complete | active | pending | parked`
- `validationVerdict?: pass | needs-attention | needs-remediation`

## Suggested fix

### Option A (preferred)
Extend `WorkspaceMilestoneTarget` in `src/resources/extensions/gsd/workspace-index.ts` and `web/lib/gsd-workspace-store.tsx` to include milestone-level state:

```ts
interface WorkspaceMilestoneTarget {
  id: string
  title: string
  roadmapPath?: string
  status: "complete" | "active" | "pending" | "parked"
  validationVerdict?: "pass" | "needs-attention" | "needs-remediation"
  slices: WorkspaceSliceTarget[]
}
```

Populate `status` from `deriveState(basePath).registry`, and populate `validationVerdict` from milestone validation data.

Then update `web/components/gsd/roadmap.tsx` to render from those fields directly.

### Option B (partial)
If you want a smaller first step, at least add milestone `status` to the workspace index and make `getMilestoneStatus()` prefer that value before falling back to the current heuristic.

## Relevant files

- `web/components/gsd/roadmap.tsx`
- `web/lib/workspace-status.ts`
- `src/resources/extensions/gsd/workspace-index.ts`
- `web/lib/gsd-workspace-store.tsx`
- `src/resources/extensions/gsd/state.ts` (authoritative state source)
- `src/resources/extensions/gsd/visualizer-data.ts` / `web/lib/visualizer-types.ts` (already carry milestone-level status in another path)

## Impact

This makes the Roadmap view disagree with the actual GSD state model and can mislead users about milestone progress/completion semantics.

In practice, milestones with different validation outcomes can appear indistinguishable or be rendered with the wrong status emphasis in the Roadmap page.

