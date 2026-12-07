[Feature]: Expose ask_user_questions through the packaged MCP server
## Summary
Expose ask_user_questions through @gsd-build/mcp-server so workflow MCP clients like Claude Code CLI can use structured user questions instead of failing compatibility checks.

## Problem to solve
The packaged MCP server already exposes the headless-safe workflow surface, but it still blocks guided flows that require ask_user_questions. That leaves the Claude Code CLI workflow transport unable to run interactive GSD units even when the client supports MCP elicitation. In local checkout flows, the spawned workflow server could also drift behind source changes because the transport preferred stale dist artifacts.

## Proposed solution
Add an MCP form-elicitation bridge for ask_user_questions in the packaged server, preserve the existing GSD answer JSON shape expected by prompts and write gates, add the tool to the workflow MCP compatibility surface, and make local workflow launches prefer live source modules and source CLI entrypoints when the TS resolve hook is available.

## Alternatives considered
Keeping ask_user_questions unavailable preserves a headless-only package surface, but that continues to block guided workflow units for elicitation-capable clients. Falling back to plain text prompts would bypass the structured answer contract GSD already depends on. Using form elicitation for secure_env_collect was also considered, but that would be the wrong security model for secrets.

## Use cases
- Running guided GSD milestone or slice discussions from Claude Code CLI over workflow MCP
- Allowing write-gated flows that depend on structured confirmation questions to proceed through the packaged server
- Keeping local checkout testing aligned with source changes instead of stale dist output during MCP workflow development

## Impact
Affected: users running GSD workflow MCP through Claude Code CLI or other elicitation-capable clients
Severity: medium
Frequency: whenever a guided workflow unit requires structured user input
Consequence: guided units fail capability checks or cannot collect the structured responses GSD expects

## Evidence or prior art
The in-process GSD extension already exposes ask_user_questions and existing prompts/write-gate logic expect its current JSON answer shape. The MCP SDK supports form elicitation, which is the appropriate transport for non-secret structured choices.

## Additional information
This change should keep secure_env_collect out of scope. That path should use MCP URL elicitation or another secure bridge rather than form elicitation.
