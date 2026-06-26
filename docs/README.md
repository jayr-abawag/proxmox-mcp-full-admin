# Documentation index

This directory captures the knowledge required before implementing `proxmox-mcp-full-admin`.

## Core docs

1. [Proxmox API overview](proxmox-api-overview.md)
2. [Safety model](safety-model.md)
3. [Tool taxonomy](tool-taxonomy.md)
4. [Task engine](task-engine.md)
5. [Permissions model](permissions-model.md)
6. [Implementation blueprint](implementation-blueprint.md)
7. [Testing strategy](testing-strategy.md)
8. [10/10 knowledge plan](research/10-10-knowledge-plan.md)

## Generated references

- [Endpoint inventory](generated/endpoint-inventory.md)
- [`data/proxmox-api-endpoints.json`](../data/proxmox-api-endpoints.json)

Generated references are created from the official Proxmox API viewer schema with:

```bash
python3 scripts/fetch_proxmox_api_schema.py
```
