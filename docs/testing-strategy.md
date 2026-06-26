# Testing strategy

## Test layers

1. **Unit tests**: safety classification, dry-run plans, redaction, UPID parsing.
2. **Contract tests**: generated endpoint inventory shape and tool schema stability.
3. **Mock API tests**: client request construction and Proxmox error handling.
4. **Non-mutating smoke tests**: live Proxmox read-only calls and blocked destructive calls.
5. **Guarded lab tests**: optional real mutations in a disposable test pool/VMID range.

## Non-mutating smoke requirements

A future `scripts/smoke_nonmutating.py` should validate:

```text
list_tools PASS
system_version PASS
cluster_resources PASS
list_nodes PASS
list_vms PASS
list_lxc PASS
list_storage PASS
list_tasks PASS
destructive_without_confirm_blocked PASS
update_dry_run_no_mutation PASS
wait_task_invalid_or_completed_safe PASS
```

The smoke must not:

- create VMs/LXCs;
- start/stop existing guests;
- apply SDN;
- modify ACLs;
- delete content;
- upload files.

## Optional guarded lab test profile

Real mutation tests should require explicit environment variables, for example:

```bash
export PROXMOX_MCP_LAB_MUTATIONS=1
export PROXMOX_MCP_TEST_VMID_RANGE=9900-9999
export PROXMOX_MCP_TEST_STORAGE=local-lvm
```

Without these variables, mutation tests must skip.

## CI for this knowledge repo

Current CI validates only static knowledge artifacts:

```bash
python3 scripts/validate_knowledge_repo.py
```
