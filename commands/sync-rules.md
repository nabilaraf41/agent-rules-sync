---
description: Sync RULES.md to CLAUDE.md, AGENTS.md, GEMINI.md, Cursor, Copilot and Windsurf rules
---
If there is no RULES.md in the project root, offer to create one from the current CLAUDE.md (ask first).
Then run `pip install -q git+https://github.com/nabilaraf41/agent-rules-sync` if `agent-rules-sync` is not installed,
and run `agent-rules-sync $ARGUMENTS`. Show the result. If a file is "skipped", explain it was written by hand
and ask before running again with --force.
