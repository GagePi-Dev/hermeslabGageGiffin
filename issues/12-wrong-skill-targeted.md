# 12: Edited an unrelated built-in skill (blocked by guardrails)

**Layer:** Model (the harness prevented damage)

## What happened
In a new session I asked it to "check the skill we are working on". With no
memory of which skill that was, Hermes chose the built-in `github-auth` skill
and tried to change it:

1. `patch` on `/home/user/.hermes/skills/github-auth/SKILL.md`, which was
   denied: *"Write denied ... is a protected system/credential file."*
2. `skill_manage create` for a new `github-auth-checks-update` skill,
   rejected because the frontmatter was missing.
3. `skill_manage patch` on `github-auth`, which failed (no match).

In the next session it also invented two new checks ("missing student IDs",
"incorrect data types") and kept trying to add them.

## Evidence
`runs/skill-use/05-skill-manage-wrong-skill.md`, #457-464 and #548-583.
I checked the server afterwards: no built-in skill was modified and no new
skill was created.

## Why it shouldn't happen
An agent should ask which skill is meant, not pick an unrelated one and
start writing to it.

## Workaround
Name the skill and its full path in every prompt ("Work only on the skill
grades-check, at /opt/data/skills/data-science/grades-check/SKILL.md").

## Status
Worked around. The guardrails worked as designed.
