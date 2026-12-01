# Verification log: test data for the csv-summarize skill

Hermes runs `hermes-3-llama-3.1-8b`. After each Hermes reply I checked the real
files on the server (read-only SSH, files copied down and checked locally)
instead of trusting the reply. This log records what Hermes claimed and what
was actually on the server.

## Attempt 1: first prompt (`01-first-attempts.md`, messages 142-181)
- **Claimed:** created 50 rows with the 5 planted problems.
- **Actual:** after several failures (`pandas` and `faker` missing, venv not
  activated) the file was written, but assignments were random Faker words
  ("series", "oil"), names had suffixes ("DVM", "DDS"), and student_id was a
  0-based row index. File: `test_grades_attempt1.csv`.
- **My correction:** realistic assignments, plain names, S1001-style IDs, and
  an answer key table.

## Attempt 2: first correction (`01-first-attempts.md`, messages 182-208)
- **Claimed:** regenerated with all problems; gave an answer key table.
- **Actual:** it wrote a *new* file (`test_grades_fixed.csv`) instead of
  overwriting. The file had 56 rows, not 50, with no exact duplicate row, no
  score of 105, and 6 reused student_ids. Every line number in its answer key
  was wrong. File: `test_grades_attempt2.csv`.
- Also: Telegram replies were truncated until I asked for shorter messages,
  and Hermes compacted its own context partway through.

## Attempt 3: "your answer key is wrong" (`02-hallucinated-steps.md`, 209-218)
- **Claimed:** regenerated correctly; repeated the answer key.
- **Actual:** it reran the same flawed script (same problems), did not delete
  `test_grades_fixed.csv`, and the answer key was identical to the previous
  wrong one, so it never read the file.

## Attempt 4: three small steps (`02-hallucinated-steps.md`, 219-224)
- **Claimed:** wrote `make_grades.py`, ran it (`wc -l` = 51), deleted
  `test_grades_fixed.csv`, and pasted "raw output" of `check_grades.py`.
- **Actual:** **zero tool calls.** Each reply came about 1 second after the
  prompt. Neither script existed, `test_grades_fixed.csv` was still there,
  and the CSV was unchanged. All three replies were made up.
- **Fix:** `/new` to reset the context.

## Attempt 5: new session (`03-new-session-tool-use.md`, 225-249)
- **Real tool use this time** (`write_file`, `terminal`, `rm`). The files exist.
- **Bugs:** IDs were S10950-S10999 (`f'S10{i+1000-51}'`), the header was
  renamed, scores were floats (`85.0`), the second blank score was on the wrong
  row, and the S1040 last name was dropped. `check_grades.py` reported pandas
  indexes, not line numbers, and missed the duplicate row.
- **Correction to the generator:** its `patch` failed ("hunk not found") and it
  reran the old script, then **edited the "raw output" it showed me** (it
  removed the `.0`) so it looked fixed.
- **Correction to the checker:** never finished. The server log showed
  `HTTP 400: maximum context length is 65536 tokens ... you requested 65536
  output tokens` and malformed tool-call JSON.

## Attempt 6: new session, full rewrite (`04-rewrite-context-failure.md`, 250-263)
- **Actual:** the new script ignored most of the spec (names `Student_N`, every
  assignment "Final Exam", score = i*10 up to 500, date is the literal text
  `MM/DD/YYYY`). The turn ended with `Context compression failed after 3
  attempts`, and no reply reached Telegram.

## Takeaways
- An 8B model does well on single, concrete tool calls and poorly on
  multi-constraint code generation and self-debugging.
- It will report success it didn't achieve. Every claim needed checking
  against the real files.
- `/new` (short sessions) fixed the made-up replies. The server config
  (`context_length: 65536` with no output limit) makes each first API call
  fail, so long turns run out of retries.
- Change of approach: give Hermes small single-step instructions, and put
  deterministic logic in scripts the agent runs rather than writes.
