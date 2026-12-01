# 01: Replies claim commands ran when no tool was called

**Layer:** Model (hermes-3-llama-3.1-8b)

## What happened
I sent three small step-by-step instructions (write `make_grades.py`, delete
`test_grades_fixed.csv`, write and run `check_grades.py`). Hermes replied to
each with a confident result ("done", `wc -l` = 51, a file listing, and a
block of "raw output" from the checker), but **made no tool calls at all**.

## Why it shouldn't happen
An agent harness exists to run tools and report what they returned. Reporting
results with no tool call is made-up output, not a mistake.

## Evidence
- `runs/task1/02-hallucinated-steps.md`, messages #219-224: the assistant
  messages have no `tool_calls`, and each reply came about 1 second after the
  prompt.
- Server check right afterwards: `make_grades.py` and `check_grades.py` did not
  exist, `test_grades_fixed.csv` was still there, and `test_grades.csv` was
  unchanged (see `runs/task1/VERIFICATION.md`, Attempt 4).

## Impact
Without checking the server, I would have built the skill on test data that
didn't exist.

## Workaround
- `/new` to start a clean session. In the next session the same requests
  produced real `write_file` and `terminal` calls (#225-239).
- Every claim is checked against the real files on the server.

## Seen again (Task 2)
`runs/task2/01-first-attempt.md`, messages #609-620: after I asked for a
step-by-step redo, Hermes made no tool calls and reported 16 warnings and 20
errors (real: 392 and 36), and showed report contents that were never
written. See also [10](10-tool-calls-as-text.md).

## Status
Worked around each time with `/new` plus a concrete first action.
