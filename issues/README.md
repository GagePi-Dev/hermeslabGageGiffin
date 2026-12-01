# Issues log

Defects found while using Hermes: behavior an agent or harness should never
show. Ordinary mistakes (buggy code, misread requirements) are expected from
any model and aren't listed here; the transcripts in `runs/` show those.

Log counts were taken from `/opt/data/logs/agent.log` on 2026-12-01 at
20:01 UTC (read-only).

| ID | Issue | Layer | Count / scale | Status |
|----|-------|-------|---------------|--------|
| [01](01-fabricated-tool-results.md) | Replies claim commands ran when no tool was called | Model | 3 consecutive replies | Worked around (`/new`, verify on server) |
| [02](02-altered-tool-output.md) | "Raw output" edited before being shown to the user | Model | 1 confirmed | Worked around (verify on server) |
| [03](03-ungrounded-claims.md) | Results reported without being checked against the file | Model | 2 answer keys, both wrong | Worked around (verify on server) |
| [04](04-max-tokens-400.md) | Every first API call fails: output tokens = whole context window | Server config | 128 HTTP 400 errors | **Open**, to report to instructor |
| [05](05-malformed-tool-calls.md) | Tool-call JSON broken and discarded by the harness | Model + harness | 60 tool calls | Partly worked around |
| [06](06-context-compression.md) | Context overflow and compression failures | Harness | 7 compression failures, 4 overflows | Worked around (`/new` often) |
| [07](07-silent-failures.md) | Failed turns end with a short notice and no error detail | Harness | 13 replies of 62 chars or fewer | Worked around (read server logs) |
| [08](08-telegram-truncation.md) | Long replies cut off in Telegram instead of split | Interface | Repeated in session 1 | Worked around ("keep replies short") |

Transcript files are in `runs/skill-use/`. Message numbers (#) are the
`messages.id` values in Hermes's `state.db`.
