# agent-rules-sync

[![tests](https://github.com/nabilaraf41/agent-rules-sync/actions/workflows/test.yml/badge.svg)](https://github.com/nabilaraf41/agent-rules-sync/actions/workflows/test.yml) ![python](https://img.shields.io/badge/python-3.8%2B-blue) ![deps](https://img.shields.io/badge/dependencies-0-brightgreen) ![license](https://img.shields.io/badge/license-MIT-green)

Write your AI coding rules once. Copy them to every agent's rules file.

Claude Code reads `CLAUDE.md`, Codex reads `AGENTS.md`, Gemini CLI reads `GEMINI.md`, Cursor reads `.cursor/rules/*.mdc`,
Copilot reads `.github/copilot-instructions.md` and Windsurf reads `.windsurf/rules/*.md`. Keep six copies in step by hand and they drift.
Keep one `RULES.md` and run one command instead.

![demo](docs/demo.png)

## Install

```
pip install git+https://github.com/nabilaraf41/agent-rules-sync
agent-rules-sync --version
```

Or just grab the one file:

```
curl -O https://raw.githubusercontent.com/nabilaraf41/agent-rules-sync/main/agent_rules_sync.py
```

As a Claude Code plugin (adds a `/sync-rules` command):

```
/plugin marketplace add nabilaraf41/agent-rules-sync
/plugin install agent-rules-sync@agent-rules-sync
```

## Use

```
python agent_rules_sync.py            # write all six files from RULES.md
python agent_rules_sync.py --check    # change nothing, exit 1 if any file is out of date (for CI)
python agent_rules_sync.py --only claude codex
```

It never overwrites a rules file you wrote by hand. Move those rules into `RULES.md` first, then run with `--force`.

No dependencies. Python 3.8+.

## Rules for one agent only

Start a heading with `only:` and that section goes to the agents you name. The others never see it.

```markdown
# Rules
Use tabs.

## only: cursor, copilot
Keep suggestions under 10 lines.

## Tests
Run them before you say it's done.
```

The section ends at the next heading of the same level or higher, so `## Tests` goes to everyone again.
The `only:` line itself is left out. A misspelled agent name stops the run before anything is written.

## Keep them in step on every push

```yaml
# .github/workflows/rules.yml
on: [push, pull_request]
jobs:
  rules:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: curl -O https://raw.githubusercontent.com/nabilaraf41/agent-rules-sync/main/agent_rules_sync.py
      - run: python agent_rules_sync.py --check
```

## Limits

- Only use Claude Code and Codex? You may not need this: a `CLAUDE.md` with the single line `@AGENTS.md` makes Claude read the same file.
- Cursor gets one always-on rule file, not per-folder rules.

## License

MIT
