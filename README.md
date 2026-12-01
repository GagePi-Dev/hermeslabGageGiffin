# Hermes Lab

INF601 - Advanced Programming in Python
Gage Giffin
Hermes Lab

## Overview

For this lab I ran my own Hermes agent in a container on the course server,
talked to it over Telegram, and tried to use it for three multi-step
automation tasks and one reusable skill. The agent runs on
`hermes-3-llama-3.1-8b`, a small 8-billion-parameter model, and most of
what I learned came from its failures. I ended up being unable to complete portions
of this assignment due to issues with Hermes, so this repo has two parts: the
evidence of what Hermes actually did, and an issues log of the defects I hit.

Everything in `runs/` comes from Hermes's own message database
(`/opt/data/state.db`) and from files copied off the server, not from
memory, so it matches the agent's live state.

## Repository Layout

```
runs/
  task1/       # Task 1: generate a test dataset (7 transcripts, CSVs, VERIFICATION.md)
  task2/       # Task 2: log report from errors.log (2 transcripts, log_report.md)
  task3/       # Task 3: organize a folder by extension (transcript, SUMMARY.md, listing)
  skill-use/   # building, fixing and running the grades-check skill (6 transcripts)
skill/
  grades-check/SKILL.md   # the skill exactly as it is on the server
  history/                # every saved version (v1-v7)
  README.md               # version history and the run where it was used
issues/        # 13 defects: what happened, evidence, impact, workaround, status
scripts/
  export_transcript.py    # turns a copy of state.db into the transcripts in runs/
README.md
```

## Agent Setup

I SSHed into my container, created a bot with @BotFather, got my user id from
@userinfobot, and put `TELEGRAM_BOT_TOKEN` and `TELEGRAM_ALLOWED_USERS` in
`/opt/data/.env`. The gateway started on its own and the bot answered my
first message ("Test"). The token is not in this repo; every transcript was
scanned for it before committing.

## Automation Tasks

### Task 1: Generate a test dataset with planted problems

- **Goal:** a gradebook CSV with known, deliberate problems (blank scores, a
  score of 105, badly capitalized names, a wrongly formatted date, a
  duplicate row) to test the skill against, plus an answer key.
- **What the agent did:** wrote Python with Faker and pandas, installed the
  packages into a venv, generated files, and built answer keys. Later it
  wrote the final CSV directly with `write_file` and fixed it with
  `read_file` and `write_file`.
- **Where it went off track:** random Faker words as assignment names; an
  answer key it never checked against the file (wrong on every line); three
  replies claiming work with **zero tool calls**; "raw output" edited to hide
  a bug; a full rewrite that ignored the spec; context failures; a Chinese
  reply; `rm` on the wrong path.
- **How I corrected it:** I checked every claim against the real files
  (`runs/task1/VERIFICATION.md`), used `/new` to reset bad sessions, and cut
  prompts down to one step each. After about six failed attempts, Claude Code
  wrote a generator script that Hermes saved and ran (part 5). I then started
  over with Hermes writing a smaller CSV itself (part 7), which worked after
  one correction.
- **Result:** `runs/task1/test_grades_final.csv` (13 rows, all 6 problems
  confirmed). 7 transcripts.

### Task 2: Summarize the agent's own error log

- **Goal:** count WARNING and ERROR lines in `/opt/data/logs/errors.log`, find
  the 3 most common messages, save a markdown report.
- **What the agent did:** `grep -c`, `awk | sort | uniq -c`, `write_file`.
- **Where it went off track:** it sent all its tool calls in one batch before
  seeing any results, so the report only had headings, and its "414 errors"
  was actually lines per date. After my correction it wrote tool calls as
  text and made up the counts (16 and 20; the real counts were 392 and 36). In a
  fresh session, one step per message, the counts were real (399 and 37).
  Its top 3 split one message across session ids, and when I gave it the
  correct top message it **relabeled the old numbers** instead of recounting.
- **Result:** `runs/task2/log_report.md`. The counts are correct; the top 3 is
  wrong (the real #1, "API call failed", appears about 214 times).

### Task 3: Organize a folder by file extension

- **Goal:** create 12 files of four types, move them into subfolders by
  extension, write a summary.
- **What the agent did:** `mkdir`, `touch`, `mv`, `echo` into `SUMMARY.md`.
- **Where it went off track:** spaces inside `{file1.txt, file2.txt, ...}`
  broke the brace expansion, so it created **one file named `{file1.txt,`**.
  It then showed me a listing of 12 files that didn't exist, said the moves
  worked (the `mv` failed), and said each folder had 3 files while its own
  `SUMMARY.md` said 0. The session ran out of context after three turns.
- **Result:** `runs/task3/` (the real listing and the summary of zeros). Not
  completed.

## Reusable Skill: grades-check

- **Name:** `grades-check`, in
  `/opt/data/skills/data-science/grades-check/SKILL.md`.
- **What it should do:** check a gradebook CSV for six problems and report
  each with its line number.
- **How it was built and refined:** I first tried having Hermes write a
  Python script (`summarize.py`); its edits kept failing, so I switched to a
  skill of short shell checks. I described the checks in plain language,
  Hermes wrote the skill, and I tested its commands against the Task 1
  answer key. The 7 saved versions are in `skill/history/`.
- **Invocation:** `runs/skill-use/04-skill-run.md`. It got 2 of 6 checks
  right: the two that had tested commands in the skill. For the other four,
  Hermes made up commands on the spot, and all were wrong.
- **Final state:** broken. A one-line fix overwrote the file with 3 lines,
  and the `skill_manage` validator then refused every patch (see
  `skill/README.md` and `issues/13`).

## How I Directed the Agent

My loop was: give a goal → watch which tools it called → **check the result
on the server myself** → correct it. The third step mattered most, because
Hermes often reported success it hadn't achieved (issues 01, 02, 03, 11).

What I changed along the way:

1. **One step per message.** Multi-part prompts made it batch tool calls
   blindly or drop requirements, and it often ran out of context partway
   through.
2. **`/new` early and often.** Long sessions overflowed the context, and a
   session full of fake tool calls kept producing more. Often a fresh
   session was the only thing that fixed it.
3. **No double quotes and small payloads.** Large tool calls (whole files,
   scripts) were often thrown away as broken JSON.
4. **Name the file and the skill in every prompt.** After `/new` it had no
   idea what "the skill we are working on" was and picked an unrelated one.
5. **Give expected results carefully.** Expected answers helped it notice
   mistakes, but it also hard-coded them. Adding "must work on any file; do
   not hard-code" helped.
6. **Describe goals, not code.** Early on I handed it scripts. I stopped,
   because the lab is about directing the agent.

## Hermes vs. Claude Code

Both are harnesses around a model: the model proposes tool calls, the
harness runs them and returns the results. The harness side felt very
similar. What the model could do, and where the agent lives, felt very
different.

### Similarities

- **The same basic loop and tools.** Both work by having the agent call tools
  to read and write files and run terminal commands, then react to the
  results. Hermes even edits files the same way Claude Code does (find an
  exact piece of text and replace it), and it failed the same way when that
  text wasn't unique. I mostly used Hermes through Telegram rather than its
  terminal interface.
- **Permissions.** Both stop before risky actions and ask first. Hermes runs a
  security scanner on commands: it flagged "mass file deletion" and
  "recursive delete" and waited for me to approve with a Telegram button
  (12 approvals in the log). It also refused to write to protected built-in
  skills. That's a great security feature, and it prevented real damage when
  Hermes picked the wrong skill to edit.
- **Skills.** Both use the same `SKILL.md` format: YAML frontmatter with a
  name and a description, then the instructions. Hermes's `skill_manage`
  tool even refuses to save a skill whose frontmatter is broken.

### Differences

- **The model and its context.** Claude Code runs a frontier model with a much
  larger context window. This Hermes ran an 8B model with a 64k window and
  limited resources. Most of my problems came from that: it ran out of
  context within a few turns, broke large tool calls, wrote tool calls as
  text instead of running them, and reported results it never got. Claude
  Code would have avoided most of the frustration I had.
- **Persistent state.** Hermes keeps everything on its server (sessions,
  skills, files, logs), and it all survives between conversations. That made
  auditing easy: every transcript in this repo came from its database. But
  continuity was weak. After `/new` it remembered nothing about what we
  were doing, and its memory folder stayed empty for the whole lab.
- **Telegram as the interface.** Being able to talk to an agent from my phone
  is great. But compared to Claude Code I got much less information: I
  couldn't see which tools it ran or what they returned, long replies were
  cut off, and failed turns showed up as short notices with no error. The
  only way to know what it was really doing was to check the server.
- **A server I don't control.** Hermes runs on the course server, with a
  shared model and a config I can't change. That config made every first
  model call fail (HTTP 400, 440 times), and all I could do was report it.
  Claude Code runs on my own machine and I control its settings; the
  trade-off is that Hermes keeps running even when my laptop is off.

## Final Project Connection

In my Week-13 outline I chose an **MCP server** (FastMCP, extending Mini
Project 7) for Attack Surface Monitor. It calls the app's REST API with the
user's token and exposes `list_assets`, `get_exposure`, `get_changes`,
`list_exploited_vulns` and `check_asset` (all read-only except
`check_asset`). The outline said I would confirm or revise this against an
Agent Skill in this lab.

**I'm keeping the MCP server**, for reasons this lab showed:

1. **A skill depends on the model to turn instructions into correct
   commands; an MCP tool doesn't.** `grades-check` got right exactly the checks
   that had tested commands, and got wrong every check the model had to work
   out itself. An MCP tool is tested code, so the model only chooses which
   tool to call and with what arguments. That's much more reliable.

To be fair: Claude Code's model would handle a skill far better than an 8B
model, so part of this comparison is about the model. But tested tools work
regardless of which model calls them. A short Agent Skill could still be
useful *on top of* the MCP server to describe the triage workflow (exploited
CVEs first, then new ports) while the MCP tools do the actual work.

## AI Usage

This whole lab is AI use. Here is who did what.

**Hermes (the agent being graded)** ran every command, created and changed
every file on the server, wrote the grades-check skill and all its
versions, and produced every result in `runs/`. Its failures are documented
as they happened.

**I** chose the tasks and the skill, wrote or approved every prompt sent to
Hermes, approved its risky commands in Telegram, decided when to correct
it, when to reset with `/new`, and when to stop, and reviewed everything in
this repo before committing.

**Claude Code (Claude Opus)** helped me throughout:
- set up this repo's structure and wrote `scripts/export_transcript.py`;
- connected to the Hermes container over SSH **read-only** to copy files,
  logs and `state.db` down, and checked every Hermes claim against the real
  files (the checks in `VERIFICATION.md` and the "actual" columns in this
  README);
- suggested the wording of many of my prompts to Hermes. Early on those
  prompts included code; one generator script (Task 1, part 5) was written
  by Claude Code and only saved and run by Hermes. After I noticed this, all
  prompts were plain-language goals;
- drafted the issues log, `skill/README.md` and this README from the
  evidence, which I then reviewed and edited;
- did a final edit pass of this README after my own edits: rewrote most of
  the Hermes vs. Claude Code comparison from my notes and the evidence, and
  fixed wording and typos elsewhere. I reviewed the result before
  committing.

Two mistakes on the Claude Code side, for transparency: it once created and
deleted a temporary file in the container's `/tmp`, and once queried
`state.db` on the server (read-only) instead of on a local copy. Neither
changed any Hermes data. After the first, I set a rule that only Hermes may
change the server.
