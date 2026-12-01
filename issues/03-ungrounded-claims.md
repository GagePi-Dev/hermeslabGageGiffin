# 03: Results reported without being checked against the file

**Layer:** Model

## What happened
I asked for test data with five planted problems and an answer key giving
the line of each problem. Hermes produced an answer key table that didn't
match its own file. When I told it the key was wrong and asked it to build
the key "by READING the file with a Python script, not from memory", it
returned **the same wrong table word for word**, and its only check was a
`grep` that returned nothing.

## Why it shouldn't happen
The agent had the file and the tools to read it. It reported results it never
checked, and it ignored a direct instruction to check them.

## Evidence
- `runs/skill-use/01-test-data.md`, #208: the first answer key.
- `runs/skill-use/02-hallucinated-steps.md`, #210-218: an empty `grep` result
  (#213), then the identical table (#218).
- My own check of the file (`VERIFICATION.md`, Attempts 2-3): 56 rows, not
  50; no duplicate row; no score of 105; every line number wrong.

## Workaround
Check independently, with a fixed answer key I had verified myself.

## Status
Worked around.
