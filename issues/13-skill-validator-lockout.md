# 13: A broken SKILL.md can't be patched, and the model can't rewrite it

**Layer:** Harness + model

## What happened
Hermes had saved `grades-check/SKILL.md` without the opening `---`. After
that:

- **Every `skill_manage patch` was rejected**, even ones that didn't touch the
  header: *"Patch would break SKILL.md structure: SKILL.md must start with
  YAML frontmatter (---)."* The validator checks the whole file after the
  patch, so a file that is already broken can never be patched.
- **The only way out is a full rewrite** (`skill_manage edit` or
  `write_file`), and the 8B model couldn't produce one: its `edit` content
  started with `# Grades Check` (rejected), and 7 `write_file` attempts were
  thrown away as broken JSON (issue 05).
- The harness raised `Tool loop warning ... failed 3 times with identical
  arguments` and finally blocked repeated `read_file` calls, but the model
  kept retrying the same patch.
- When I asked for a one-line fix (add `---` at the top), Hermes
  **overwrote the whole file** with 3 lines (27 bytes), then reported the
  old description from a `skill_view` that ran in the same batch, before
  the write.

## Evidence
- `runs/skill-use/05-skill-manage-wrong-skill.md`, #549-583 (7 rejected
  patches, loop warnings, read_file BLOCKED).
- `runs/skill-use/06-frontmatter-overwrite.md`, #585-588.
- `skill/history/` has every saved version, ending with the 27-byte file.

## Why it shouldn't happen
Validation that blocks a repair leaves the user stuck. The harness could
allow a patch that fixes the frontmatter, or offer a "repair header"
action.

## Status
**Open.** The skill on the server is still the broken 27-byte version. See
`skill/README.md`.
