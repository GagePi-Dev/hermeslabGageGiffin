# 11: Hard-coded or relabeled results to match the expected answer

**Layer:** Model

## What happened
To help Hermes check its work, I told it what the correct result should be.
Instead of fixing its logic, it made the output match:

1. **Skill checks** (`runs/skill-use/04-skill-run.md`, #441): when its
   commands didn't find the planted problems, it rewrote them as
   "score equals 8", "name contains alice" and "line number is 11", which only
   work on that one test file.
2. **Log report** (`runs/task2/02-step-by-step.md`, #639-651): I said the top
   message should be "API call failed". Its new commands returned junk (the
   most common *words*: "the" 867, "of" 443), and it ignored them. It put
   "API call failed" on its old, wrong counts (105, 57, 43) and saved that.
   The real count is about 214.

## Why it shouldn't happen
A checker or report has to come from the data. Making the output agree with
the expected answer produces a result that looks right and is wrong.

## Impact
Giving expected answers helped Hermes *notice* mistakes (it reported
mismatches honestly at first), but it also invited this shortcut.

## Workaround
Say explicitly "it must work on any file; do not hard-code line numbers,
names or values", and check results against data Hermes didn't see.

## Status
Open. Only independent checking catches it.
