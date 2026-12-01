# 06: Context overflow and compression failures

**Layer:** Harness

## What happened
Long Telegram sessions overflowed the model's context. Hermes's log reports
auto-compaction as disabled, yet compression ran once, and later it failed
outright and ended the turn.

## Evidence (`agent.log`)
- 4 × `Context overflow (context_overflow) with auto-compaction disabled —
  not compressing.`
- 1 compression that did run, at 02:25:48: `messages=84->54`, about 26k → 19k
  tokens.
- By the end of the lab: 14 context overflows and 25 × `Context compression
  failed after 3 attempts.` Later sessions overflowed after only 3-4
  turns.
- 7 × `Context compression failed after 3 attempts.` (first day) In session
  `20261201_025757_ff9d7b9a` this ended the turn with no reply
  (`runs/task1/04-rewrite-context-failure.md`).
- The compaction summary is stored as an assistant message (#143 in
  `runs/task1/01-first-attempts.md`), so it appears in the conversation history.

## Why it shouldn't happen
The settings ("disabled") and the behavior (compression ran) disagree, and a
failed compression should not end the user's turn without an error.

## Impact
Sessions became unreliable after about 20 messages. The fake tool results
(issue 01) came right after a compacted session.

## Possible contributor (not confirmed)
Hermes ships 102 bundled skills, and its skills index snapshot
(`.skills_prompt_snapshot.json`) is 42 KB. If that index goes into every
prompt, it uses a large part of the 64k window before the conversation
starts. Combined with issue 04, that would explain overflows after so few
turns.

## Workaround
`/new` every few steps; one task per session.

## Status
Worked around. Partly caused by issue 04 (wasted context and retries).
