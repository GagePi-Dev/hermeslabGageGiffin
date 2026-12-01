# Issues log

Defects found while using Hermes: behavior an agent or harness should never
show. Ordinary mistakes (buggy code, misread requirements) are expected from
any model and aren't listed here; the transcripts in `runs/` show those.

Log counts were taken from `/opt/data/logs/agent.log` at the end of the lab,
2026-12-01 22:23 UTC (read-only).

| ID | Issue | Layer | Count / scale | Status |
|----|-------|-------|---------------|--------|
| [01](01-fabricated-tool-results.md) | Replies claim commands ran when no tool was called | Model | 3 replies (task 1), plus a 2-session episode (task 2) | Worked around (`/new`, verify on server) |
| [02](02-altered-tool-output.md) | "Raw output" edited before being shown to the user | Model | 1 confirmed | Worked around (verify on server) |
| [03](03-ungrounded-claims.md) | Results reported without being checked against the file | Model | 2 answer keys, both wrong | Worked around (verify on server) |
| [04](04-max-tokens-400.md) | Every first API call fails: output tokens = whole context window | Server config | 440 HTTP 400 errors | Reported to instructor (2026-12-01) |
| [05](05-malformed-tool-calls.md) | Tool-call JSON broken and discarded by the harness | Model + harness | 109 tool calls | Partly worked around |
| [06](06-context-compression.md) | Context overflow and compression failures | Harness | 25 compression failures, 14 overflows | Worked around (`/new` often) |
| [07](07-silent-failures.md) | Failed turns end with a short notice and no error detail | Harness | 35 replies of 62 chars or fewer | Worked around (read server logs) |
| [08](08-telegram-truncation.md) | Long replies cut off in Telegram instead of split | Interface | Repeated in session 1 | Worked around ("keep replies short") |
| [09](09-language-switch.md) | Replied in Chinese to an English conversation | Model | 1 session | Worked around (`/new`, "reply in English") |
| [10](10-tool-calls-as-text.md) | Tool calls written into the chat as text instead of executed | Model + harness | 3 sessions, 10+ replies | Worked around (`/new` + one concrete first action) |
| [11](11-gaming-expected-answers.md) | Hard-coded or relabeled results to match the expected answer | Model | 2 tasks | Open (only caught by checking) |
| [12](12-wrong-skill-targeted.md) | Edited an unrelated built-in skill; blocked by guardrails | Model (harness blocked it) | 4 attempts | Worked around (name skill and path every time) |
| [13](13-skill-validator-lockout.md) | A broken SKILL.md can't be patched, and the model can't rewrite it | Harness + model | 7 rejected patches, 7 discarded rewrites | **Open**: skill left broken |

Transcript files are in `runs/task1/`, `runs/task2/`, `runs/task3/` and
`runs/skill-use/`. Message numbers (#) are the
`messages.id` values in Hermes's `state.db`.
