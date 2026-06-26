# Safety model

The Proxmox MCP must be full-admin capable, but safe by default.

## Runtime modes

| Mode | Behavior |
|---|---|
| `read_only` | Only read tools are registered or executable. |
| `dry_run_only` | Read tools execute; mutating tools return a plan/preflight and never call the Proxmox mutation endpoint. |
| `guarded_admin` | Mutations are available but require `confirm: true` for non-read actions and stronger guards for dangerous actions. |
| `unrestricted_admin` | Intended only for controlled local labs; still logs audit metadata and redacts secrets. |

Default should be `read_only` or `dry_run_only`; `guarded_admin` should require explicit configuration.

## Common write contract

Every create, update, control, destructive, system, or secret operation should accept:

```json
{
  "dry_run": true,
  "confirm": false,
  "reason": "why this change is needed",
  "change_id": "ticket-or-human-reference"
}
```

Rules:

- `dry_run: true` never performs a mutation.
- `confirm: true` is required for real mutations in `guarded_admin`.
- `reason` is required for real destructive/system/secret operations.
- `change_id` is optional but should be included in audit logs when provided.

## Operation classes

| Class | Examples | Guard |
|---|---|---|
| `read` | list VMs, get node status, read task logs | allowed in all modes |
| `create` | create VM/LXC, create pool, create backup job | dry-run/preflight; confirm for real execution |
| `update` | change CPU, memory, network, ACLs | confirm for real execution |
| `control` | start, shutdown, reboot guest | confirm when impact is non-trivial |
| `destructive` | delete VM/LXC, delete disk/content, rollback snapshot | confirm + reason mandatory |
| `system` | node reboot/shutdown, apply SDN, firewall enable/disable | confirm + reason mandatory; optional extra phrase |
| `secret` | create token, upload cert/key | confirm + redaction; never echo secret values |

## Dry-run semantics

Proxmox itself does not provide universal dry-run. The MCP should implement dry-run as:

1. validate required input;
2. resolve target objects;
3. classify risk;
4. show exact endpoint and method that would be called;
5. show sanitized request body;
6. report likely task behavior if known;
7. avoid calling the mutation endpoint.

For updates, dry-run should include a diff between current config and desired config when the current config is readable.

## Hard blocks

Even in `guarded_admin`, block by default unless an explicit high-risk override is configured:

- deleting storage content that is not tied to a known VM/LXC target;
- deleting or disabling the only known admin/API token;
- changing management network/firewall rules without a reachable management fallback;
- node shutdown/reboot when multiple running guests exist and no explicit target impact summary was accepted.
