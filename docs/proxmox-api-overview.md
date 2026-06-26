# Proxmox VE API overview

## API shape

Proxmox VE exposes a REST-like API under:

```text
/api2/json/<path>
```

The `json` serializer returns responses with a top-level `data` field. Client code should consistently unwrap this envelope and preserve task IDs and warnings.

Common roots:

```text
/version
/nodes
/cluster
/access
/pools
/storage-derived paths under /nodes/{node}/storage
/qemu paths under /nodes/{node}/qemu
/lxc paths under /nodes/{node}/lxc
```

## Authentication models

### API token

Preferred for MCP automation:

```http
Authorization: <Proxmox API token header: token-id plus secret>
```

Properties:

- works without CSRF token;
- should be bound to a dedicated user and ACL role;
- supports token privilege separation;
- is compatible with automation and CI.

### Ticket + CSRF

Interactive/session model:

1. `POST /api2/json/access/ticket`
2. receive `ticket` and `CSRFPreventionToken`;
3. send cookie `PVEAuthCookie=<ticket>`;
4. send `CSRFPreventionToken` for mutating requests.

For MCP, ticket auth is useful as a fallback, but API tokens should be the default.

## API viewer schema

The official API viewer publishes a JavaScript schema at:

```text
https://pve.proxmox.com/pve-docs/api-viewer/apidoc.js
```

This schema includes method, path, descriptions, parameter schemas, return schemas, permissions, and `allowtoken` metadata. The script in this repo extracts it into a normalized endpoint list.

## `pvesh` equivalence

`pvesh` is a CLI wrapper around the same API and is useful for validation on a Proxmox node:

```bash
pvesh get /version
pvesh get /nodes
pvesh get /nodes/{node}/qemu
pvesh create /nodes/{node}/qemu/{vmid}/status/start
```

A mature MCP should document the equivalent `pvesh` path for every high-risk tool.

## Tasks and UPIDs

Many mutating operations return a Proxmox task ID (`UPID`). A correct client must not treat task submission as completion. It must poll:

```text
GET /nodes/{node}/tasks/{upid}/status
GET /nodes/{node}/tasks/{upid}/log
```

The MCP should expose both low-level task tools and integrated `wait` behavior on mutating tools.
