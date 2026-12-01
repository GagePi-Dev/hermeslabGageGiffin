# 10: Tool calls written into the chat as text instead of executed

**Layer:** Model + harness

## What happened
Instead of making a tool call, Hermes wrote it into its reply as text,
for example:

```
terminal(command="grep -c 'WARNING' /opt/data/logs/errors.log")
```

It then reported results for commands that never ran. Once a session had a
few of these, every later reply did the same thing, no matter how I asked.

## Evidence
- `runs/task1/06-cleanup-wrong-path-chinese.md`, #296: a JSON tool call
  printed as text.
- `runs/task2/01-first-attempt.md`, #610-620: four replies in a row with
  no real tool calls, made-up counts (16 and 20), and a made-up report.
- In the same task, a **new session** whose first message was one concrete
  instruction ("Use the terminal tool to count ... Reply with only the
  number") made a real call on the first try (`runs/task2/02-step-by-step.md`,
  #621-623).

## Why it shouldn't happen
The harness offers native tool calling. Text that looks like a tool call is
neither executed nor flagged, so the user can't tell the difference in
Telegram.

## Workaround
`/new`, then start with a single concrete action that names the tool.
Telling the same session "you didn't call the tool" never worked.

## Status
Worked around.
