# GOTCHAS — proxmox-mcp-full-admin

Traps that are true **only here**: paths, VMIDs, pinned versions, build quirks,
flaky commands, environment assumptions. Append-only; newest entry first.

## What belongs in this file

| Finding | Where it goes |
| --- | --- |
| Breaks only for this repo (ID collision, pinned version, odd path, flaky step) | Here |
| General agent/tool trap (shell quoting, SSH stdin, `op` CLI, MCP config, harness quirk) | Obsidian vault — `~/Work/obsidian-mem/memory/gotchas/` |
| Org-wide rule, deployment pattern, SDLC / best practice, use case | `mkdocs-reference/docs/` |
| A choice with rationale and alternatives | `docs/decisions` |

This repo's docs override the vault and mkdocs on anything specific to this
project. When the same trap exists in two places, the repo file wins here.

## Entry format

```markdown
### Short title — YYYY-MM-DD
- **Symptom**: what was observed
- **Cause**: what was actually happening
- **Fix**: the change that worked
- **Do not**: the tempting wrong fix
- **Evidence**: `path:line`, command output, or commit sha
```

## Entries

_None recorded yet. Add entries above this line, newest first._

## See also

- `README-MCP-SETUP.md` — install and run steps.
- `docs/README.md` — knowledge-base layout.
- `scripts/validate_knowledge_repo.py` — the CI gate this repo must keep green.
