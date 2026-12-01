# 08: Long replies cut off in Telegram instead of split

**Layer:** Interface (Telegram gateway)

## What happened
Hermes's longer replies arrived cut off in Telegram, so I couldn't read
the result. It kept happening until I told the agent to keep messages short.

## Evidence
`runs/task1/01-first-attempts.md`:
- #187 "your response was truncated so i cant read it can you try again"
- #188 "Response truncated due to output length limit again"
- #189 "you need to shorten the telegram messages or send in mutliple messages"

## Why it shouldn't happen
Telegram has a known per-message length limit, and a gateway should split long
replies into several messages rather than cutting them off.

## Workaround
"Keep replies short" in prompts. Read full replies from `state.db` when needed.

## Status
Worked around.
