# agent-rules-sync

Write your AI coding rules once. Copy them to every agent's rules file.

Claude Code reads `CLAUDE.md`, Codex reads `AGENTS.md`, Gemini CLI reads `GEMINI.md`, Cursor reads `.cursor/rules/*.mdc`
and Copilot reads `.github/copilot-instructions.md`. Keep five copies in step by hand and they drift.
Keep one `RULES.md` and run one command instead.

## Use

```
python agent_rules_sync.py            # write all five files from RULES.md
python agent_rules_sync.py --check    # change nothing, exit 1 if any file is out of date (for CI)
python agent_rules_sync.py --only claude codex
```

It never overwrites a rules file you wrote by hand. Move those rules into `RULES.md` first, then run with `--force`.

No dependencies. Python 3.8+.

## Limits

- Every agent gets the same text. Agent-specific rules are not supported yet.
- Cursor gets one always-on rule file, not per-folder rules.

## License

MIT
