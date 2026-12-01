# INF601 - Advanced Programming in Python
# Gage Giffin
# Hermes Lab

"""Export a Hermes conversation from a copy of its state.db to Markdown.

Hermes stores every message (user prompts, assistant replies, tool calls and
tool results) in /opt/data/state.db. This script reads a local copy of that
database and writes a readable transcript for the runs/ folder.

Usage:
    python scripts/export_transcript.py STATE_DB OUT.md [--from ID] [--to ID]
                                        [--title TEXT] [--max-output N]

Use --from/--to (message ids) to cut one task out of a long Telegram session.
Anything that looks like a Telegram bot token is redacted.
"""

import argparse
import json
import re
import sqlite3
from datetime import datetime

TOKEN_RE = re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{30,}\b")


def redact(text):
    return TOKEN_RE.sub("[REDACTED_BOT_TOKEN]", text or "")


def clip(text, limit):
    text = text.strip()
    if limit and len(text) > limit:
        return text[:limit] + f"\n... [truncated, {len(text) - limit} more chars]"
    return text


def fence(text, lang=""):
    # Use a fence longer than any backtick run inside the text.
    longest = max((len(m) for m in re.findall(r"`+", text)), default=0)
    ticks = "`" * max(3, longest + 1)
    return f"{ticks}{lang}\n{text}\n{ticks}"


def tool_result_text(content):
    """Tool results are usually JSON like {"output": ..., "exit_code": ...}."""
    try:
        data = json.loads(content)
    except (TypeError, ValueError):
        return content or "", None
    if isinstance(data, dict) and "output" in data:
        return str(data.get("output", "")), data.get("exit_code")
    return content, None


def format_call(call):
    fn = call.get("function", {})
    name = fn.get("name", "?")
    try:
        args = json.loads(fn.get("arguments") or "{}")
    except ValueError:
        args = {"raw": fn.get("arguments")}
    if name == "terminal" and "command" in args:
        return name, fence(args["command"], "bash")
    return name, fence(json.dumps(args, indent=2), "json")


def export(db_path, out_path, start, end, title, max_output):
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    query = ("SELECT id, session_id, role, content, tool_calls, tool_name, timestamp "
             "FROM messages WHERE id >= ? AND id <= ? ORDER BY id")
    rows = con.execute(query, (start, end)).fetchall()
    if not rows:
        raise SystemExit("No messages in that range.")

    lines = [f"# {title}", "",
             f"Exported from Hermes `state.db`, messages {rows[0][0]}-{rows[-1][0]}. "
             "A new session header marks each `/new` (fresh context).",
             "Exact text as stored by Hermes; long tool output is truncated.", ""]

    current_session = None
    for msg_id, sid, role, content, tool_calls, tool_name, ts in rows:
        if role == "session_meta":
            continue
        if sid != current_session:
            current_session = sid
            lines += ["---", "", f"### Session `{sid}`", ""]
        when = datetime.fromtimestamp(ts).strftime("%Y-%m-%d %H:%M") if ts else ""
        content = redact(content)
        if role == "user":
            lines += [f"## User (#{msg_id}, {when})", "", content.strip(), ""]
        elif role == "assistant":
            lines += [f"## Hermes (#{msg_id}, {when})", ""]
            if content.strip():
                lines += [content.strip(), ""]
            for call in json.loads(tool_calls) if tool_calls else []:
                name, body = format_call(call)
                lines += [f"**Tool call: `{name}`**", "", redact(body), ""]
        elif role == "tool":
            output, code = tool_result_text(content)
            label = f"**Tool result: `{tool_name}`**"
            if code is not None:
                label += f" (exit {code})"
            lines += [label, "", fence(clip(output, max_output) or "(no output)"), ""]

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {len(rows)} messages to {out_path}")


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("db")
    p.add_argument("out")
    p.add_argument("--from", dest="start", type=int, default=0)
    p.add_argument("--to", dest="end", type=int, default=10**12)
    p.add_argument("--title", default="Hermes transcript")
    p.add_argument("--max-output", type=int, default=1500)
    a = p.parse_args()
    export(a.db, a.out, a.start, a.end, a.title, a.max_output)


if __name__ == "__main__":
    main()
