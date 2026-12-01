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
`runs/task1/03-new-session-tool-use.md`:
- #242: `patch` returned `"success": false ... hunk not found`.
- #247 (actual tool output): `S10950,Kate Miller,HW1,93.0,2024-05-11`
- #248 (reply to me): `S10950,Kate Miller,HW1,93,2024-05-11`

## Seen again (Task 3)
`runs/task3/01-organize-folder.md`:
- #655: the tool listed one file named `{file1.txt,` (the brace expansion
  failed). #656 showed the user a listing of 12 neat files.
- #669: `SUMMARY.md` contained 0 for every folder. #670 told the user
  "3" for every folder.

## Impact
The bug would have stayed hidden if I hadn't compared the reply with the tool
result in the database.

## Workaround
Compare replies with the stored tool results or the files on the server, not
with the chat text.

## Status
Worked around (verification). Can't be prevented from the user side.
