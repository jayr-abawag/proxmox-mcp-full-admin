# Security policy

This repository is designed for full-admin infrastructure tooling. Treat all implementation work as security-sensitive.

## Secrets

Do not commit:

- Proxmox API tokens;
- `root@pam` credentials;
- ticket cookies or CSRF tokens;
- private keys or certificates;
- real internal hostnames if they reveal private infrastructure;
- generated logs that may contain Authorization headers or request bodies.

Use environment variables for local testing:

```bash
export PROXMOX_URL="https://pve.example.test:8006"
export PROXMOX_API_TOKEN_ID="terraform@pve!mcp"
export PROXMOX_API_TOKEN_SECRET="..."
```

A future MCP server should accept either a single combined token or separate token-id/token-secret values, but should redact both forms from logs.

## Dangerous operation policy

Any operation that can disrupt workloads, networking, storage, or access must require explicit confirmation in `guarded_admin` mode. Examples:

- VM/LXC delete, stop, reset, rollback, migration;
- storage content delete;
- SDN apply/delete;
- ACL, user, token, role changes;
- node reboot/shutdown;
- firewall changes that can block management access.

## Reporting issues

Open a GitHub issue with sanitized details. Never paste live tokens, cookies, or private key material.
