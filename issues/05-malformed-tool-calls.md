# 05: Tool-call JSON broken and discarded by the harness

**Layer:** Model + harness

## What happened
When a tool call carried code (for example `write_file` with a script), the
model produced JSON the harness couldn't parse. Hermes logged it and replaced
the arguments with an empty object, so the tool did nothing. It retried with
the same result until it gave up.

```
WARNING agent.message_sanitization: Unrepairable tool_call arguments for
write_file — replaced with empty object
```

## Why it shouldn't happen
Tool calls are the agent's only way to act. Calls that are silently dropped
leave the user thinking work was attempted when nothing reached the tool.

## Evidence
- `agent.log`: **109** discarded calls by the end of the lab (59 `terminal`,
  35 `write_file`, 11 `skill_manage`, 3 `patch`, 1 `read_file`).
- Generator attempt (2026-12-01 03:05-03:06): 5 broken `write_file` calls in
  a row, then a 45-character reply, with no file written.
- Step 2 of `summarize.py` (03:12): the same pattern, and the file was
  unchanged.

## Workaround
- No double quotes in code (fewer characters to escape). After this change the
  same generator script saved on the first try.
- Keep each tool call small: add a few lines at a time rather than rewriting a
  whole file.

## Status
Partly worked around. It still happens on larger edits.
