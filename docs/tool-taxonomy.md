# MCP tool taxonomy

This is the target tool vocabulary. Implementation should start with read-only and task tooling, then add guarded control and lifecycle operations.

## System and cluster

```text
system_version
cluster_status
cluster_resources
cluster_options
list_nodes
get_node_status
get_node_services
get_node_network
get_node_disks
get_node_tasks
```

## Tasks

```text
list_tasks
get_task_status
get_task_log
wait_task
cancel_task
```

Task tools are foundational because many admin operations return `UPID`.

## QEMU VMs

```text
list_vms
get_vm_status
get_vm_config
create_vm
clone_vm
update_vm_config
resize_vm_disk
start_vm
shutdown_vm
stop_vm
reset_vm
reboot_vm
suspend_vm
resume_vm
delete_vm
migrate_vm
create_vm_snapshot
rollback_vm_snapshot
delete_vm_snapshot
convert_vm_to_template
```

## LXC containers

```text
list_lxc
get_lxc_status
get_lxc_config
create_lxc
clone_lxc
update_lxc_config
start_lxc
shutdown_lxc
stop_lxc
reboot_lxc
delete_lxc
create_lxc_snapshot
rollback_lxc_snapshot
delete_lxc_snapshot
```

## Storage and content

```text
list_storage
get_storage_status
list_storage_content
upload_storage_content
download_url_to_storage
delete_storage_content
list_backups
restore_backup
```

Storage deletion and restore are high-risk and require strong guardrails.

## Backup jobs

```text
list_backup_jobs
get_backup_job
create_backup_job
update_backup_job
delete_backup_job
run_backup_now
```

## SDN

```text
list_sdn_zones
create_sdn_zone
update_sdn_zone
delete_sdn_zone
list_sdn_vnets
create_sdn_vnet
update_sdn_vnet
delete_sdn_vnet
list_sdn_subnets
create_sdn_subnet
update_sdn_subnet
delete_sdn_subnet
apply_sdn
```

`apply_sdn` is system-critical and should require explicit confirmation and impact summary.

## Access and IAM

```text
list_users
get_user
create_user
update_user
delete_user
list_groups
create_group
update_group
delete_group
list_roles
create_role
update_role
delete_role
list_acl
update_acl
create_api_token
delete_api_token
```

Secret-bearing operations must never echo token values after creation unless the API returns them once and the user explicitly requested that output in a secure context.

## Firewall

```text
list_firewall_rules
create_firewall_rule
update_firewall_rule
delete_firewall_rule
enable_firewall
disable_firewall
```

Firewall mutations must include a management-access preflight.

## Pools and HA

```text
list_pools
create_pool
update_pool
delete_pool
add_pool_members
remove_pool_members
list_ha_resources
create_ha_resource
update_ha_resource
delete_ha_resource
list_ha_groups
create_ha_group
update_ha_group
delete_ha_group
```

## Advisor tools

Advisor tools are read-only and should be implemented early because they make the MCP useful before writes are enabled:

```text
audit_cluster_health
audit_backup_coverage
audit_vm_config
audit_lxc_config
audit_storage_risk
audit_public_exposure
audit_api_tokens
audit_sdn_config
recommend_vm_sizing
recommend_backup_strategy
recommend_storage_layout
explain_pending_plan
```
