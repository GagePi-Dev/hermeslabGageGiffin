# grades-check skill

**Goal:** a reusable Hermes skill that checks a gradebook CSV
(`student_id,name,assignment,score,submitted_date`) for six problems:
row count, blank scores, scores outside 0-100, badly capitalized names,
dates not in `YYYY-MM-DD`, and exact duplicate rows. It reports each problem
with its line number.

**Status: not working.** The skill exists on the server at
`/opt/data/skills/data-science/grades-check/SKILL.md`, but its final saved
version is a broken 3-line file (see `grades-check/SKILL.md`). It was
invoked once while it was partly working (see below), and it got 2 of 6
checks right.

## Folder contents

| Path | What it is |
|------|------------|
| `grades-check/SKILL.md` | Exact copy of the skill as it is on the server at the end of the lab |
| `history/v1` to `v7` | Every version Hermes saved, taken from its own successful `write_file` calls in `state.db` |

## Version history

| Version | Message | What changed |
|---------|---------|--------------|
| `v1-msg336.md` | #336 | First draft from my plain-language spec. Valid frontmatter and six checks. When I tested its commands, none was fully correct (2 were close). |
| `v2-msg346-wrong-path.md` | #346 | Fix attempt saved to the wrong place (`~/.hermes/skills/`). Lost the frontmatter and checks 4-6; the name check only looked for "Alice" or "Bob"; the row count ran `sed -i` on the input CSV. |
| `v3-msg355.md` | #355 | The same broken content written over the real skill, without reading it first. |
| `v4-msg360.md` | #360 | Rewrite: frontmatter had `----` and `names:` (invalid). The body copied my prompt, including the expected answers, and had no commands. |
| `v5-msg379.md` | #379 | "Fix the header" turned into generic filler ("Run the script to check grades"). |
| `v6-msg388.md` | #388 | Added a working blank-score command (tested: lines 4 and 11). Frontmatter still missing its opening `---`. **This is the version that was invoked.** |
| `v7-msg585.md` | #585 | Asked to add one `---` line, Hermes replaced the whole file with `---`, `---`, `name: grades-check`. |

## The run where it was used

`runs/skill-use/04-skill-run.md`, messages #394-425: "run the skill for
me" on `/opt/data/work/test_grades.csv` (the answer key is in
`runs/task1/`).

| Check | Hermes reported | Correct |
|-------|-----------------|---------|
| Row count | 13 | 13 |
| Blank score | 4, 11 | 4, 11 |
| Score out of range | every line | 8 |
| Bad name | none | 3, 8 |
| Bad date | every line | 11 |
| Duplicate | none | S1001 (lines 2, 14) |

The two correct checks are the only two whose tested commands were in the
skill. For the other four, the skill only had a description, so Hermes
made up a new command on the spot each time, and each one was wrong.

## Why it never got fixed

See `issues/11`, `issues/12` and `issues/13`. In short: fixes rewrote the
whole file and lost content each time; the `skill_manage` validator rejects
every patch to a file whose frontmatter is already broken; and the 8B model
couldn't produce a full valid rewrite as tool-call JSON.
