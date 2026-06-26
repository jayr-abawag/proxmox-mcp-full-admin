# Permissions model

## Principle

Do not run the MCP with `root@pam` unless testing in a disposable lab. Use a dedicated Proxmox user and API token with explicit ACLs.

Example identity:

```text
mcp@pve!proxmox-mcp-full-admin
```

## Token privilege separation

Proxmox API tokens may have privilege separation enabled. The effective privileges are the intersection of the user and token permissions. Keep this enabled unless there is a documented reason not to.

## Suggested role layers

A final implementation should support separate deployment profiles:

| Profile | Intended use | Example privileges |
|---|---|---|
| `read_only` | inventory, audits, advisors | `Sys.Audit`, `VM.Audit`, `Datastore.Audit`, `SDN.Audit` where applicable |
| `guest_operator` | start/shutdown guests | read privileges + guest power control privileges |
| `guest_admin` | create/update/delete guests | guest allocation/config privileges + datastore allocation |
| `platform_admin` | SDN, firewall, access, storage, backup | broad admin privileges scoped to intended paths |

The exact privilege list must be validated against the target Proxmox VE version using the API viewer and `pveum`/`pvesh` output.

## ACL scope strategy

Prefer scoped ACLs:

```text
/              minimal cluster read only
/vms           VM/LXC operations only when needed
/storage/<id>  datastore operations only when needed
/sdn           SDN operations only when needed
/access        IAM operations only for explicit admin profile
```

## Implementation requirement

Every tool in the final MCP should document:

- required Proxmox privileges;
- recommended minimum role;
- path where the permission applies;
- whether API tokens are allowed by the endpoint (`allowtoken`).
