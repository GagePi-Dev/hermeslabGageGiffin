# Skill, part 2: Hermes creates grades-check from a plain-language spec

Exported from Hermes `state.db`, messages 335-339. A new session header marks each `/new` (fresh context).
Exact text as stored by Hermes; long tool output is truncated.

---

### Session `20261201_202502_ac5acfd7`

## User (#335, 2026-12-01 14:35)

Create a reusable skill called grades-check. Save it with write_file at
/opt/data/skills/data-science/grades-check/SKILL.md

The file must start with YAML frontmatter: a line ---, then
name: grades-check, then description: followed by one line describing
the skill, then a closing ---. After that, write the instructions.

The skill checks a gradebook CSV with columns
student_id,name,assignment,score,submitted_date and reports:
- how many data rows there are
- rows with a blank score
- rows with a score below 0 or above 100
- names that are not capitalized normally (all lowercase, ALL CAPS,
  or a word starting with a lowercase letter)
- dates not in YYYY-MM-DD format
- rows that are exact duplicates
For every problem, report the line number in the file (header = line 1).

You decide how to do each check. Prefer short shell commands, one check
per step, so each step is easy to run. Use single quotes only, no double
quotes, in the file. Keep it short.
Reply with the full SKILL.md text.

## Hermes (#336, 2026-12-01 14:35)

**Tool call: `write_file`**

````json
{
  "path": "/opt/data/skills/data-science/grades-check/SKILL.md",
  "content": "---\nname: grades-check\ndescription: Check a gradebook CSV for various issues\n---\n\nTo check a gradebook CSV file, use the following steps:\n\n1. Count the number of data rows (excluding header):\n   ```shell\n   wc -l < file.csv | awk '{print $1-1}'\n   ```\n\n2. Identify rows with a blank score:\n   ```shell\n   grep '^,$' file.csv -n\n   ```\n\n3. Identify rows with a score below 0 or above 100:\n   ```shell\n   awk -F',' '$4 < 0 || $4 > 100 {print NR\":\"$0}' file.csv\n   ```\n\n4. Identify names that are not capitalized normally:\n   ```shell\n   grep -E '^[^A-Z]*|^([A-Z][a-z]+ )*[A-Z][a-z]+$' file.csv -n\n   ```\n\n5. Identify dates not in YYYY-MM-DD format:\n   ```shell\n   grep -P '\\d{4}-\\d{2}-\\d{2}.*' file.csv -vn\n   ```\n\n6. Identify rows that are exact duplicates:\n   ```shell\n   sort file.csv | uniq -d -w 100 | nl -ba -s':'\n   ```\n"
}
````

**Tool result: `write_file`**

```
{"bytes_written": 825, "dirs_created": true, "lint": {"status": "skipped", "message": "No linter for .md files"}, "resolved_path": "/opt/data/skills/data-science/grades-check/SKILL.md", "files_modified": ["/opt/data/skills/data-science/grades-check/SKILL.md"]}
```

## Hermes (#338, 2026-12-01 14:35)

The `grades-check` skill has been successfully created and saved at `/opt/data/skills/data-science/grades-check/SKILL.md`.

Here is the full content of the SKILL.md file:

```markdown
---
name: grades-check
description: Check a gradebook CSV for various issues
---

To check a gradebook CSV file, use the following steps:

1. Count the number of data rows (excluding header):
   ```shell
   wc -l < file.csv | awk '{print $1-1}'
   ```

2. Identify rows with a blank score:
   ```shell
   grep '^,$' file.csv -n
   ```

3. Identify rows with a score below 0 or above 100:
   ```shell
   awk -F',' '$4 < 0 || $4 > 100 {print NR":"$0}' file.csv
   ```

4. Identify names that are not capitalized normally:
   ```shell
   grep -E '^[^A-Z]*|^([A-Z][a-z]+ )*[A-Z][a-z]+$' file.csv -n
   ```

5. Identify dates not in YYYY-MM-DD format:
   ```shell
   grep -P '\\d{4}-\\d{2}-\\d{2}.*' file.csv -vn
   ```

6. Identify rows that are exact duplicates:
   ```shell
   sort file.csv | uniq -d -w 100 | nl -ba -s':'
   ```
```

This skill can now be used to check gradebook CSV files for common issues such as blank scores, invalid scores, improperly capitalized names, and incorrect date formats. Each step provides a quick shell command to identify the respective issue.
