# Implementation blueprint

## Target architecture

A Go implementation should follow the TrueNAS full-admin MCP pattern but adapt for Proxmox tasks and REST semantics.

```text
cmd/proxmox-mcp/
internal/config/
internal/proxmox/client.go
internal/proxmox/auth.go
internal/proxmox/tasks.go
internal/safety/
internal/tools/
internal/tools/qemu.go
internal/tools/lxc.go
internal/tools/storage.go
internal/tools/access.go
internal/tools/sdn.go
internal/tools/advisors.go
scripts/smoke_nonmutating.py
docs/
```

## Client layer

Responsibilities:

- base URL normalization;
- TLS verification setting;
- API token and ticket auth;
- JSON envelope unwrapping;
- request/response redaction;
- typed error shape;
- task submission detection;
- task polling helper.

## Safety layer

Responsibilities:

- mode enforcement;
- operation classification;
- confirmation requirement;
- dry-run plan rendering;
- destructive/system hard blocks;
- secret redaction;
- audit event generation.

## Tool layer

Tools should be small adapters:

1. validate MCP input;
2. resolve current state if needed;
3. build dry-run plan;
4. ask safety layer whether execution is allowed;
5. call client;
6. wait for task if requested;
7. return normalized output.

## Initial implementation milestones

### Milestone 1: read-only core

- config and client;
- `system_version`;
- `list_nodes`;
- `cluster_resources`;
- `list_vms`;
- `get_vm_status`;
- `list_lxc`;
- `list_storage`;
- task read tools.

### Milestone 2: guarded guest control

- start/shutdown QEMU VM;
- start/shutdown LXC;
- dry-run and confirm contract;
- wait-task integration.

### Milestone 3: guest lifecycle

- clone VM;
- update config;
- snapshot/rollback/delete snapshot;
- delete guest with strong guard.

### Milestone 4: platform admin

- storage content;
- backups;
- SDN;
- access/IAM;
- firewall;
- HA.

## Error shape

Use a stable MCP error object:

```json
{
  "error": {
    "code": "proxmox_api_error",
    "message": "Request failed",
    "status": 403,
    "endpoint": "GET /nodes/{node}/qemu",
    "details": {}
  }
}
```

Never include auth headers, token IDs with secrets, or raw request bodies containing secrets.
