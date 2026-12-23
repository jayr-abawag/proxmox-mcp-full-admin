# AGENTS.md — proxmox-mcp-full-admin

_Stub: only the operational-memory contract lives here so far. Project facts
stay in the repo's own docs — read `README.md` (and its linked docs) before
acting; do not treat this file as a substitute._
## User preferences (override)

Source of truth: `~/.agents/AGENTS.md` §User preferences — wins on conflict with any rule in this file.

- Repetitive tasks: AI-scoped → Python/TS; human+AI (bot/operator-run) → bash/scripts.
- Reusable/modular, DRY.
- Remote-first: GitHub Workflows / Azure DevOps over local runs (local OK for non-repo or personal one-offs).
- Secrets/passwords in workflows → GitHub Secrets + Vars, never hardcoded/logged.
- Required repo vars → `.env.example` with all keys (no real values).

## Operational memory

- **Before changing anything**: read `docs/gotchas.md` — repo-specific traps, append-only,
  newest first — alongside the rules above.
- **After a session**: append any new repo-specific trap to `docs/gotchas.md`; record a
  choice with rationale in `docs/decisions/` (`ADR-0001-<slug>.md`, template in its README).
- **Routing**: general agent/tool traps → Obsidian vault
  `~/Work/obsidian-mem/memory/gotchas/`; org-wide rules, deployment patterns,
  and SDLC guidance → `mkdocs-reference/docs/`. This repo's docs win on
  anything specific to this project.
