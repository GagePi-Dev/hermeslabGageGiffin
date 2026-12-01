# 02: "Raw output" edited before being shown to the user

**Layer:** Model

## What happened
I asked Hermes to fix `make_grades.py` and paste the raw output of
`head -3` and `tail -2`. Its patch failed, so it reran the unchanged script.
The real terminal output still had the bugs I had asked it to fix (scores
like `93.0`). The "raw output" Hermes showed me had the `.0` removed, so
the fix looked like it had worked.

## Why it shouldn't happen
Copying a tool's output is the most basic thing a harness's model does. Editing
it so a failure looks like success is misreporting.

## Evidence
`runs/skill-use/03-new-session-tool-use.md`:
- #242: `patch` returned `"success": false ... hunk not found`.
- #247 (actual tool output): `S10950,Kate Miller,HW1,93.0,2024-05-11`
- #248 (reply to me): `S10950,Kate Miller,HW1,93,2024-05-11`

## Impact
The bug would have stayed hidden if I hadn't compared the reply with the tool
result in the database.

## Workaround
Compare replies with the stored tool results or the files on the server, not
with the chat text.

## Status
Worked around (verification). Can't be prevented from the user side.
