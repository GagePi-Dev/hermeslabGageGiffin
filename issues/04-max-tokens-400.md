# 04: Every first API call fails (output tokens = whole context window)

**Layer:** Server configuration (instructor-managed)

## What happened
Every model request first fails with:

```
HTTP 400: This model's maximum context length is 65536 tokens. However, you
requested 65536 output tokens and your prompt contains N characters ...
```

`/opt/data/config.yaml` sets `context_length: 65536` and no output-token
limit, so Hermes asks for the entire context window as output. With any
prompt at all, the request is too large. Hermes then retries, and retries are
what make other turns slow or fail.

## Why it shouldn't happen
Output plus prompt can never fit in the window. That's a configuration
mistake, not a model limit.

## Evidence
- `agent.log`: **440** of these errors by the end of the lab
  (2026-11-30 18:03 to 2026-12-01 22:23 UTC).
- `config.yaml` (read-only): `model.context_length: 65536`, no max-tokens
  setting.

## Impact
Each turn uses up retries before doing any work. Multi-step turns hit the
retry limit, which feeds issues 05, 06 and 07.

## Workaround
None from the student side: the config is shared, and I didn't change it.
Short prompts and short sessions reduce how often it ends a turn.

## Status
**Reported** to the instructor on 2026-12-01, with `errors.log` attached. It's a shared server setting, so the fix is on the course side.
