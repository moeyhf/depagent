Custom provider forwards internal namespaced model ID upstream for Fireworks Fire Pass
## Summary
Using Fireworks Fire Pass through a Manifest custom provider appears to send Manifest's internal custom-provider namespaced model ID upstream instead of the raw upstream model name.

Direct calls to Fireworks succeed, but Manifest fails with `NOT_FOUND`.

This seems related to the same general area as #1591, but with a different failure mode: an internal custom-provider routing key appears to leak into the provider request payload.

## Repro
Custom provider config/input:
- Base URL: `https://api.fireworks.ai/inference/v1`
- Model: `accounts/fireworks/routers/kimi-k2p5-turbo`

Direct Fireworks request works with those exact values.

However, Manifest logs show the model as:

```text
custom:<provider-id>/accounts/fireworks/routers/kimi-k2p5-turbo
```

And the provider response is:

```json
{"error":{"message":"Model not found, inaccessible, and/or not deployed","param":"model","code":"NOT_FOUND","type":"error"}}
```

## Expected behavior
Manifest should send the upstream model unchanged:

```text
accounts/fireworks/routers/kimi-k2p5-turbo
```

## Actual behavior
Manifest appears to forward the internal custom-provider namespaced value instead:

```text
custom:<provider-id>/accounts/fireworks/routers/kimi-k2p5-turbo
```

## Why this looks like a Manifest bug
- Direct Fireworks curl works with:
  - `https://api.fireworks.ai/inference/v1`
  - `accounts/fireworks/routers/kimi-k2p5-turbo`
- So the Fireworks base URL and model ID are valid.
- The failure appears to happen in Manifest's custom provider / model resolution flow.

## Code path suspected
From local inspection of the current code:
- `src/agents/openai-transport-stream.ts` uses `model: model.id` directly in the OpenAI-compatible request payload
- `src/agents/model-ref-shared.ts` normalizes some built-in providers, but there does not appear to be a custom-provider path that separates:
  - internal routing/model key
  - upstream provider model name

## Important compatibility note
Please avoid fixing this by globally stripping prefixes from all custom-provider model IDs.

That would likely break valid custom providers whose upstream model IDs legitimately contain `/` segments (for example other OpenAI-compatible routers/proxies).

A safer fix would be one of:
1. keep a separate internal routing key vs upstream model name, or
2. strip the prefix only at the exact point where Manifest knows it synthesized the internal `custom:<provider-id>/...` key

## Relation to #1591
This looks related to #1591 in that both involve custom providers and slash-containing model identifiers, but this report is specifically about Manifest leaking an internal namespaced custom-provider model ID into the upstream request payload.

