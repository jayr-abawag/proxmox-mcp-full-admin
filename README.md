# proxmox-mcp-full-admin

Knowledge base and implementation blueprint for a full-admin Model Context Protocol (MCP) server for Proxmox VE.

This repository intentionally starts as a **knowledge/specification repository**, not as the server implementation. Its job is to consolidate the Proxmox VE API surface, risk model, permission model, and MCP tool contracts before writing admin-grade tooling.

## Goal

Build the foundation for a Proxmox MCP with the same operational standard as `truenas-mcp-full-admin`:

- unified read/write/admin MCP, not separate read-only and admin products;
- safe-by-default modes: `read_only`, `dry_run_only`, `guarded_admin`, `unrestricted_admin`;
- every mutating tool supports `dry_run`, `confirm`, `reason`, and `change_id`;
- dangerous operations are blocked unless explicitly confirmed;
- Proxmox asynchronous tasks (`UPID`) are first-class and pollable;
- secrets and API tokens are never logged or returned;
- smoke tests default to non-mutating calls against a real Proxmox node.

## Repository map

| Path | Purpose |
|---|---|
| `docs/README.md` | Documentation index |
| `docs/proxmox-api-overview.md` | API concepts: auth, routes, JSON envelope, tasks, `pvesh` |
| `docs/safety-model.md` | Safety modes, operation classes, confirmation contract |
| `docs/tool-taxonomy.md` | MCP tool groups and proposed tool names |
| `docs/task-engine.md` | UPID task lifecycle and wait/polling design |
| `docs/permissions-model.md` | Proxmox privileges, API token strategy, least privilege plan |
| `docs/implementation-blueprint.md` | Suggested server architecture and module layout |
| `docs/testing-strategy.md` | Unit, contract, and non-mutating smoke strategy |
| `docs/research/10-10-knowledge-plan.md` | Plan to reach implementation-grade Proxmox API coverage |
| `docs/generated/endpoint-inventory.md` | Generated inventory from the official Proxmox API viewer schema |
| `data/proxmox-api-endpoints.json` | Normalized endpoint inventory generated from official docs |
| `scripts/fetch_proxmox_api_schema.py` | Refresh official API viewer schema and generated inventory |
| `scripts/validate_knowledge_repo.py` | CI validation for repository consistency |

## Official source material

The generated files are derived from public Proxmox VE documentation:

- Proxmox VE API wiki: <https://pve.proxmox.com/wiki/Proxmox_VE_API>
- Proxmox VE API viewer: <https://pve.proxmox.com/pve-docs/api-viewer/>
- API viewer schema JavaScript: <https://pve.proxmox.com/pve-docs/api-viewer/apidoc.js>

Refresh generated knowledge:

```bash
python3 scripts/fetch_proxmox_api_schema.py
python3 scripts/validate_knowledge_repo.py
```

## Current scope

This repo should answer these questions before implementation starts:

1. Which Proxmox endpoints should become MCP tools?
2. Which endpoints are read-only, control-plane, create/update, destructive, secret-bearing, or system-critical?
3. Which tools can offer meaningful `dry_run` and which can only produce a preflight plan?
4. Which tools return `UPID` and need task polling?
5. What permissions should the Proxmox API token have for each tool group?
6. What must the non-mutating smoke suite prove before enabling admin mode?

## Non-goals for this initial repo

- No live Proxmox mutations.
- No server implementation until the API/tool/safety matrix is reviewed.
- No credentials, tokens, hostnames, or local infrastructure secrets committed.

## Proposed implementation language

Go is the likely target, to keep parity with the TrueNAS full-admin MCP repository. The blueprint still keeps API contracts language-neutral so a Python prototype remains possible if useful.
