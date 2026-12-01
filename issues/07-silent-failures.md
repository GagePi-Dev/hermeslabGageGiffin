# 07: Failed turns end with a short notice and no error detail

**Layer:** Harness / gateway

## What happened
When a turn failed (broken tool calls, exhausted retries, compression
failure), Telegram showed only a very short message that looked like a
truncated reply. The actual cause appeared only in server logs.

## Evidence
- `agent.log`: **13** `response ready` lines with replies of 62 characters or
  fewer (mostly exactly 45 or 62 characters), each after 1-4 API calls and up
  to 241 seconds.
- These notices are not saved in the conversation history (`state.db`), so
  they're invisible in the transcript as well.

## Why it shouldn't happen
A user driving an agent needs to know when a step failed and why, to correct
course. A short message with no cause hides the failure.

## Workaround
Read `/opt/data/logs/agent.log` and `errors.log` over SSH after any short or
"truncated" reply. I added "If a tool call fails, tell me the error instead
of retrying" to prompts.

## Status
Worked around (manual log checks).
