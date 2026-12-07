[ENHANCEMENT] Add Vertex AI support for Claude Opus 4.7 (claude-opus-4-7)
### Problem (one or two sentences)

Vertex users cannot select or use Claude Opus 4.7 (claude-opus-4-7) in Roo Code. 


### Context (who is affected and when)

This affects users with the Vertex provider enabled when choosing models for coding, long-running agent tasks, and high-quality reasoning workloads. The gap appears during model selection and while using Claude 4.x configurations.



### Desired behavior (conceptual, not technical)

Users should be able to choose Claude Opus 4.7 in Vertex just like other supported Claude models. Behavior should feel consistent with existing Vertex Claude support, including optional 1M-context behavior where applicable.

### Constraints / preferences (optional)

_No response_

### Request checklist

- [x] I've searched existing Issues and Discussions for duplicates
- [x] This describes a specific problem with clear context and impact

### Roo Code Task Links (optional)

_No response_

### Acceptance criteria (optional)

Given a user with Vertex as provider

When they open model selection

Then claude-opus-4-7 is available and selectable

And when 1M context is enabled for this model

Then requests use 1M-context behavior consistently with existing Vertex Claude 1M handling


### Proposed approach (optional)

Add claude-opus-4-7 to Vertex model definitions and wire it like existing Opus/Sonnet 4.x entries, then add/update tests for selection and 1M-context behavior.



### Trade-offs / risks (optional)

If provider limits/pricing change after release, metadata may need quick follow-up updates.




