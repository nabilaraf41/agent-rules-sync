# agent-rules-sync

[![tests](https://github.com/nabilaraf41/agent-rules-sync/actions/workflows/test.yml/badge.svg)](https://github.com/nabilaraf41/agent-rules-sync/actions/workflows/test.yml) ![python](https://img.shields.io/badge/python-3.8%2B-blue) ![deps](https://img.shields.io/badge/dependencies-0-brightgreen) ![license](https://img.shields.io/badge/license-MIT-green)

Write your AI coding rules once. Copy them to every agent's rules file.

Claude Code reads `CLAUDE.md`, Codex reads `AGENTS.md`, Gemini CLI reads `GEMINI.md`, Cursor reads `.cursor/rules/*.mdc`
and Copilot reads `.github/copilot-instructions.md`. Keep five copies in step by hand and they drift.
Keep one `RULES.md` and run one command instead.

![demo](docs/demo.png)

## Install

```
curl -O https://raw.githubusercontent.com/nabilaraf41/agent-rules-sync/main/agent_rules_sync.py
```

## Use

```
python agent_rules_sync.py            # write all five files from RULES.md
python agent_rules_sync.py --check    # change nothing, exit 1 if any file is out of date (for CI)
python agent_rules_sync.py --only claude codex
```

It never overwrites a rules file you wrote by hand. Move those rules into `RULES.md` first, then run with `--force`.

No dependencies. Python 3.8+.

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

- Every agent gets the same text. Agent-specific rules are not supported yet.
- Cursor gets one always-on rule file, not per-folder rules.

## License

MIT
