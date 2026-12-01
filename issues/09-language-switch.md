# 09: Replied in Chinese to an English conversation

**Layer:** Model

## What happened
I asked (in English) to delete some old files. After my four-word English
reply "we can leave it for now", Hermes switched to Chinese for the rest of
the session, including its claim that the files were deleted.

## Evidence
`runs/task1/06-cleanup-wrong-path-chinese.md`, #299-301
("明白了，我们暂时保留环境文件或目录..." / "已成功删除文件...").

## Why it shouldn't happen
Nothing in the conversation used or asked for another language.

## Impact
I couldn't read the reply, and the claim inside it was false: the `rm` used
the wrong path (`/work/...`), so nothing was deleted.

## Workaround
`/new`, and "Reply in English only" at the start of prompts.

## Status
Worked around. Not seen again.
