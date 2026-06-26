# Generated Proxmox VE endpoint inventory

Generated at: `2026-06-26T21:10:07Z`

Source: <https://pve.proxmox.com/pve-docs/api-viewer/apidoc.js>

Total method endpoints: **675**

## Method counts

| Method | Count |
|---|---:|
| `DELETE` | 79 |
| `GET` | 340 |
| `POST` | 173 |
| `PUT` | 83 |

## Risk counts

| Risk | Count |
|---|---:|
| `control` | 27 |
| `create` | 97 |
| `destructive` | 81 |
| `read` | 340 |
| `secret` | 11 |
| `system` | 60 |
| `update` | 59 |

## Endpoints by domain

### `access`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/access` | `read` | `true` | Directory index. |
| `GET` | `/access/acl` | `read` | `true` | Get Access Control List (ACLs). |
| `PUT` | `/access/acl` | `destructive` | `true` | Update Access Control List (add or remove permissions). |
| `GET` | `/access/domains` | `read` | `true` | Authentication domain index. |
| `POST` | `/access/domains` | `update` | `true` | Add an authentication server. |
| `DELETE` | `/access/domains/{realm}` | `destructive` | `true` | Delete an authentication server. |
| `GET` | `/access/domains/{realm}` | `read` | `true` | Get auth server configuration. |
| `PUT` | `/access/domains/{realm}` | `update` | `true` | Update authentication server settings. |
| `POST` | `/access/domains/{realm}/sync` | `update` | `true` | Syncs users and/or groups from the configured LDAP to user.cfg. NOTE: Synced groups will have the name 'name-$realm', so make sure those ... |
| `GET` | `/access/groups` | `read` | `true` | Group index. |
| `POST` | `/access/groups` | `update` | `true` | Create new group. |
| `DELETE` | `/access/groups/{groupid}` | `destructive` | `true` | Delete group. |
| `GET` | `/access/groups/{groupid}` | `read` | `true` | Get group configuration. |
| `PUT` | `/access/groups/{groupid}` | `update` | `true` | Update group data. |
| `GET` | `/access/openid` | `read` | `true` | Directory index. |
| `POST` | `/access/openid/auth-url` | `update` | `true` | Get the OpenId Authorization Url for the specified realm. |
| `POST` | `/access/openid/login` | `update` | `true` |  Verify OpenID authorization code and create a ticket. |
| `PUT` | `/access/password` | `secret` | `false` | Change user password. |
| `GET` | `/access/permissions` | `read` | `true` | Retrieve effective permissions of given user/token. |
| `GET` | `/access/roles` | `read` | `true` | Role index. |
| `POST` | `/access/roles` | `update` | `true` | Create new role. |
| `DELETE` | `/access/roles/{roleid}` | `destructive` | `true` | Delete role. |
| `GET` | `/access/roles/{roleid}` | `read` | `true` | Get role configuration. |
| `PUT` | `/access/roles/{roleid}` | `update` | `true` | Update an existing role. |
| `GET` | `/access/tfa` | `read` | `true` | List TFA configurations of users. |
| `GET` | `/access/tfa/{userid}` | `read` | `true` | List TFA configurations of users. |
| `POST` | `/access/tfa/{userid}` | `update` | `false` | Add a TFA entry for a user. |
| `DELETE` | `/access/tfa/{userid}/{id}` | `destructive` | `false` | Delete a TFA entry by ID. |
| `GET` | `/access/tfa/{userid}/{id}` | `read` | `true` | Fetch a requested TFA entry if present. |
| `PUT` | `/access/tfa/{userid}/{id}` | `update` | `false` | Add a TFA entry for a user. |
| `GET` | `/access/ticket` | `read` | `true` | Dummy. Useful for formatters which want to provide a login page. |
| `POST` | `/access/ticket` | `secret` | `false` | Create or verify authentication ticket. |
| `GET` | `/access/users` | `read` | `true` | User index. |
| `POST` | `/access/users` | `update` | `true` | Create new user. |
| `DELETE` | `/access/users/{userid}` | `destructive` | `true` | Delete user. |
| `GET` | `/access/users/{userid}` | `read` | `true` | Get user configuration. |
| `PUT` | `/access/users/{userid}` | `update` | `true` | Update user configuration. |
| `GET` | `/access/users/{userid}/tfa` | `read` | `true` | Get user TFA types (Personal and Realm). |
| `GET` | `/access/users/{userid}/token` | `read` | `true` | Get user API tokens. |
| `DELETE` | `/access/users/{userid}/token/{tokenid}` | `destructive` | `true` | Remove API token for a specific user. |
| `GET` | `/access/users/{userid}/token/{tokenid}` | `read` | `true` | Get specific API token information. |
| `POST` | `/access/users/{userid}/token/{tokenid}` | `secret` | `true` | Generate a new API token for a specific user. NOTE: returns API token value, which needs to be stored as it cannot be retrieved afterwards! |
| `PUT` | `/access/users/{userid}/token/{tokenid}` | `secret` | `true` | Update API token for a specific user. NOTE: when 'regenerate' is set, the returned token value needs to be stored as it cannot be retriev... |
| `PUT` | `/access/users/{userid}/unlock-tfa` | `update` | `true` | Unlock a user's TFA authentication. |
| `POST` | `/access/vncticket` | `update` | `true` | verify VNC authentication ticket. |

### `backup`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/cluster/backup` | `read` | `true` | List vzdump backup schedule. |
| `POST` | `/cluster/backup` | `create` | `true` | Create new vzdump backup job. |
| `GET` | `/cluster/backup-info` | `read` | `true` | Index for backup info related endpoints |
| `GET` | `/cluster/backup-info/not-backed-up` | `read` | `true` | Shows all guests which are not covered by any backup job. |
| `DELETE` | `/cluster/backup/{id}` | `destructive` | `true` | Delete vzdump backup job definition. |
| `GET` | `/cluster/backup/{id}` | `read` | `true` | Read vzdump backup job definition. |
| `PUT` | `/cluster/backup/{id}` | `update` | `true` | Update vzdump backup job definition. |
| `GET` | `/cluster/backup/{id}/included_volumes` | `read` | `true` | Returns included guests and the backup status of their disks. Optimized to be used in ExtJS tree views. |
| `POST` | `/nodes/{node}/vzdump` | `create` | `true` | Create backup. |
| `GET` | `/nodes/{node}/vzdump/defaults` | `read` | `true` | Get the currently configured vzdump defaults. |
| `GET` | `/nodes/{node}/vzdump/extractconfig` | `read` | `true` | Extract configuration from vzdump backup archive. |

### `cluster`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/cluster` | `read` | `true` | Cluster index. |
| `GET` | `/cluster/acme` | `read` | `true` | ACMEAccount index. |
| `GET` | `/cluster/acme/account` | `read` | `true` | ACMEAccount index. |
| `POST` | `/cluster/acme/account` | `secret` | `true` | Register a new ACME account with CA. |
| `DELETE` | `/cluster/acme/account/{name}` | `destructive` | `true` | Deactivate existing ACME account at CA. |
| `GET` | `/cluster/acme/account/{name}` | `read` | `true` | Return existing ACME account information. |
| `PUT` | `/cluster/acme/account/{name}` | `secret` | `true` | Update existing ACME account information with CA. Note: not specifying any new account information triggers a refresh. |
| `GET` | `/cluster/acme/challenge-schema` | `read` | `true` | Get schema of ACME challenge types. |
| `GET` | `/cluster/acme/directories` | `read` | `true` | Get named known ACME directory endpoints. |
| `GET` | `/cluster/acme/meta` | `read` | `true` | Retrieve ACME Directory Meta Information |
| `GET` | `/cluster/acme/plugins` | `read` | `true` | ACME plugin index. |
| `POST` | `/cluster/acme/plugins` | `secret` | `true` | Add ACME plugin configuration. |
| `DELETE` | `/cluster/acme/plugins/{id}` | `destructive` | `true` | Delete ACME plugin configuration. |
| `GET` | `/cluster/acme/plugins/{id}` | `read` | `true` | Get ACME plugin configuration. |
| `PUT` | `/cluster/acme/plugins/{id}` | `secret` | `true` | Update ACME plugin configuration. |
| `GET` | `/cluster/acme/tos` | `read` | `true` | Retrieve ACME TermsOfService URL from CA. Deprecated, please use /cluster/acme/meta. |
| `GET` | `/cluster/bulk-action` | `read` | `true` | List resource types. |
| `GET` | `/cluster/bulk-action/guest` | `read` | `true` | Bulk action index. |
| `POST` | `/cluster/bulk-action/guest/migrate` | `create` | `true` | Bulk migrate all guests on the cluster. |
| `POST` | `/cluster/bulk-action/guest/shutdown` | `control` | `true` | Bulk shutdown all guests on the cluster. |
| `POST` | `/cluster/bulk-action/guest/start` | `control` | `true` | Bulk start or resume all guests on the cluster. |
| `POST` | `/cluster/bulk-action/guest/suspend` | `control` | `true` | Bulk suspend all guests on the cluster. |
| `GET` | `/cluster/ceph` | `read` | `true` | Cluster ceph index. |
| `GET` | `/cluster/ceph/flags` | `read` | `true` | get the status of all ceph flags |
| `PUT` | `/cluster/ceph/flags` | `update` | `true` | Set/Unset multiple Ceph flags at once. Each flag is a top-level optional boolean: passing true sets the flag, false unsets it, omitting i... |
| `GET` | `/cluster/ceph/flags/{flag}` | `read` | `true` | Get the status of a specific ceph flag. |
| `PUT` | `/cluster/ceph/flags/{flag}` | `update` | `true` | Set or clear (unset) a specific Ceph flag. Runs synchronously (unlike the bulk PUT /cluster/ceph/flags endpoint, which forks a worker task). |
| `GET` | `/cluster/ceph/metadata` | `read` | `true` | Get ceph metadata. |
| `GET` | `/cluster/ceph/status` | `read` | `true` | Get ceph status. |
| `GET` | `/cluster/config` | `read` | `true` | Directory index. |
| `POST` | `/cluster/config` | `update` | `true` | Generate new cluster configuration. If no links given, default to local IP address as link0. |
| `GET` | `/cluster/config/apiversion` | `read` | `true` | Return the version of the cluster join API available on this node. |
| `GET` | `/cluster/config/join` | `read` | `true` | Get information needed to join this cluster over the connected node. |
| `POST` | `/cluster/config/join` | `update` | `true` | Joins this node into an existing cluster. If no links are given, default to IP resolved by node's hostname on single link (fallback fails... |
| `GET` | `/cluster/config/nodes` | `read` | `true` | Corosync node list. |
| `DELETE` | `/cluster/config/nodes/{node}` | `destructive` | `true` | Removes a node from the cluster configuration. |
| `POST` | `/cluster/config/nodes/{node}` | `update` | `true` | Adds a node to the cluster configuration. This call is for internal use. |
| `GET` | `/cluster/config/qdevice` | `read` | `true` | Get QDevice status |
| `GET` | `/cluster/config/totem` | `read` | `true` | Get corosync totem protocol settings. |
| `GET` | `/cluster/jobs` | `read` | `true` | Index for jobs related endpoints. |
| `GET` | `/cluster/jobs/realm-sync` | `read` | `true` | List configured realm-sync-jobs. |
| `DELETE` | `/cluster/jobs/realm-sync/{id}` | `destructive` | `true` | Delete realm-sync job definition. |
| `GET` | `/cluster/jobs/realm-sync/{id}` | `read` | `true` | Read realm-sync job definition. |
| `POST` | `/cluster/jobs/realm-sync/{id}` | `create` | `true` | Create new realm-sync job. |
| `PUT` | `/cluster/jobs/realm-sync/{id}` | `update` | `true` | Update realm-sync job definition. |
| `GET` | `/cluster/jobs/schedule-analyze` | `read` | `true` | Returns a list of future schedule runtimes. |
| `GET` | `/cluster/log` | `read` | `true` | Read cluster log |
| `GET` | `/cluster/mapping` | `read` | `true` | List resource types. |
| `GET` | `/cluster/mapping/dir` | `read` | `true` | List directory mapping |
| `POST` | `/cluster/mapping/dir` | `create` | `true` | Create a new directory mapping. |
| `DELETE` | `/cluster/mapping/dir/{id}` | `destructive` | `true` | Remove directory mapping. |
| `GET` | `/cluster/mapping/dir/{id}` | `read` | `true` | Get directory mapping. |
| `PUT` | `/cluster/mapping/dir/{id}` | `update` | `true` | Update a directory mapping. |
| `GET` | `/cluster/mapping/pci` | `read` | `true` | List PCI Hardware Mapping |
| `POST` | `/cluster/mapping/pci` | `create` | `true` | Create a new hardware mapping. |
| `DELETE` | `/cluster/mapping/pci/{id}` | `destructive` | `true` | Remove Hardware Mapping. |
| `GET` | `/cluster/mapping/pci/{id}` | `read` | `true` | Get PCI Mapping. |
| `PUT` | `/cluster/mapping/pci/{id}` | `update` | `true` | Update a hardware mapping. |
| `GET` | `/cluster/mapping/usb` | `read` | `true` | List USB Hardware Mappings |
| `POST` | `/cluster/mapping/usb` | `create` | `true` | Create a new hardware mapping. |
| `DELETE` | `/cluster/mapping/usb/{id}` | `destructive` | `true` | Remove Hardware Mapping. |
| `GET` | `/cluster/mapping/usb/{id}` | `read` | `true` | Get USB Mapping. |
| `PUT` | `/cluster/mapping/usb/{id}` | `update` | `true` | Update a hardware mapping. |
| `GET` | `/cluster/metrics` | `read` | `true` | Metrics index. |
| `GET` | `/cluster/metrics/export` | `read` | `true` | Retrieve metrics of the cluster. |
| `GET` | `/cluster/metrics/server` | `read` | `true` | List configured metric servers. |
| `DELETE` | `/cluster/metrics/server/{id}` | `destructive` | `true` | Remove Metric server. |
| `GET` | `/cluster/metrics/server/{id}` | `read` | `true` | Read metric server configuration. |
| `POST` | `/cluster/metrics/server/{id}` | `create` | `true` | Create a new external metric server config |
| `PUT` | `/cluster/metrics/server/{id}` | `update` | `true` | Update metric server configuration. |
| `GET` | `/cluster/nextid` | `read` | `true` | Get next free VMID. Pass a VMID to assert that its free (at time of check). |
| `GET` | `/cluster/notifications` | `read` | `true` | Index for notification-related API endpoints. |
| `GET` | `/cluster/notifications/endpoints` | `read` | `true` | Index for all available endpoint types. |
| `GET` | `/cluster/notifications/endpoints/gotify` | `read` | `true` | Returns a list of all gotify endpoints |
| `POST` | `/cluster/notifications/endpoints/gotify` | `create` | `true` | Create a new gotify endpoint |
| `DELETE` | `/cluster/notifications/endpoints/gotify/{name}` | `destructive` | `true` | Remove gotify endpoint |
| `GET` | `/cluster/notifications/endpoints/gotify/{name}` | `read` | `true` | Return a specific gotify endpoint |
| `PUT` | `/cluster/notifications/endpoints/gotify/{name}` | `update` | `true` | Update existing gotify endpoint |
| `GET` | `/cluster/notifications/endpoints/sendmail` | `read` | `true` | Returns a list of all sendmail endpoints |
| `POST` | `/cluster/notifications/endpoints/sendmail` | `create` | `true` | Create a new sendmail endpoint |
| `DELETE` | `/cluster/notifications/endpoints/sendmail/{name}` | `destructive` | `true` | Remove sendmail endpoint |
| `GET` | `/cluster/notifications/endpoints/sendmail/{name}` | `read` | `true` | Return a specific sendmail endpoint |
| `PUT` | `/cluster/notifications/endpoints/sendmail/{name}` | `update` | `true` | Update existing sendmail endpoint |
| `GET` | `/cluster/notifications/endpoints/smtp` | `read` | `true` | Returns a list of all smtp endpoints |
| `POST` | `/cluster/notifications/endpoints/smtp` | `create` | `true` | Create a new smtp endpoint |
| `DELETE` | `/cluster/notifications/endpoints/smtp/{name}` | `destructive` | `true` | Remove smtp endpoint |
| `GET` | `/cluster/notifications/endpoints/smtp/{name}` | `read` | `true` | Return a specific smtp endpoint |
| `PUT` | `/cluster/notifications/endpoints/smtp/{name}` | `update` | `true` | Update existing smtp endpoint |
| `GET` | `/cluster/notifications/endpoints/webhook` | `read` | `true` | Returns a list of all webhook endpoints |
| `POST` | `/cluster/notifications/endpoints/webhook` | `create` | `true` | Create a new webhook endpoint |
| `DELETE` | `/cluster/notifications/endpoints/webhook/{name}` | `destructive` | `true` | Remove webhook endpoint |
| `GET` | `/cluster/notifications/endpoints/webhook/{name}` | `read` | `true` | Return a specific webhook endpoint |
| `PUT` | `/cluster/notifications/endpoints/webhook/{name}` | `update` | `true` | Update existing webhook endpoint |
| `GET` | `/cluster/notifications/matcher-field-values` | `read` | `true` | Returns known notification metadata fields and their known values |
| `GET` | `/cluster/notifications/matcher-fields` | `read` | `true` | Returns known notification metadata fields |
| `GET` | `/cluster/notifications/matchers` | `read` | `true` | Returns a list of all matchers |
| `POST` | `/cluster/notifications/matchers` | `create` | `true` | Create a new matcher |
| `DELETE` | `/cluster/notifications/matchers/{name}` | `destructive` | `true` | Remove matcher |
| `GET` | `/cluster/notifications/matchers/{name}` | `read` | `true` | Return a specific matcher |
| `PUT` | `/cluster/notifications/matchers/{name}` | `update` | `true` | Update existing matcher |
| `GET` | `/cluster/notifications/targets` | `read` | `true` | Returns a list of all entities that can be used as notification targets. |
| `POST` | `/cluster/notifications/targets/{name}/test` | `create` | `true` | Send a test notification to a provided target. |
| `GET` | `/cluster/options` | `read` | `true` | Get datacenter options. Without 'Sys.Audit' on '/' not all options are returned. |
| `PUT` | `/cluster/options` | `update` | `true` | Set datacenter options. |
| `GET` | `/cluster/qemu` | `read` | `true` | Cluster-wide QEMU index |
| `GET` | `/cluster/qemu/cpu-flags` | `read` | `true` | List of available CPU flags. Currently only implemented for x86_64, returns an empty list for aarch64. |
| `GET` | `/cluster/qemu/custom-cpu-models` | `read` | `true` | List all custom CPU model definitions visible to the user. |
| `POST` | `/cluster/qemu/custom-cpu-models` | `create` | `true` | Add a custom CPU model definition. |
| `DELETE` | `/cluster/qemu/custom-cpu-models/{cputype}` | `destructive` | `true` | Delete a custom CPU model definition. |
| `GET` | `/cluster/qemu/custom-cpu-models/{cputype}` | `read` | `true` | Retrieve details about a specific custom CPU model. |
| `PUT` | `/cluster/qemu/custom-cpu-models/{cputype}` | `update` | `true` | Update a custom CPU model definition. |
| `GET` | `/cluster/replication` | `read` | `true` | List replication jobs. |
| `POST` | `/cluster/replication` | `create` | `true` | Create a new replication job |
| `DELETE` | `/cluster/replication/{id}` | `destructive` | `true` | Mark replication job for removal. |
| `GET` | `/cluster/replication/{id}` | `read` | `true` | Read replication job configuration. |
| `PUT` | `/cluster/replication/{id}` | `update` | `true` | Update replication job configuration. |
| `GET` | `/cluster/resources` | `read` | `true` | Resources index (cluster wide). |
| `GET` | `/cluster/status` | `read` | `true` | Get cluster status information. |
| `GET` | `/cluster/tasks` | `read` | `true` | List recent tasks (cluster wide). |

### `firewall`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/cluster/firewall` | `read` | `true` | Directory index. |
| `GET` | `/cluster/firewall/aliases` | `read` | `true` | List aliases |
| `POST` | `/cluster/firewall/aliases` | `system` | `true` | Create IP or Network Alias. |
| `DELETE` | `/cluster/firewall/aliases/{name}` | `destructive` | `true` | Remove IP or Network alias. |
| `GET` | `/cluster/firewall/aliases/{name}` | `read` | `true` | Read alias. |
| `PUT` | `/cluster/firewall/aliases/{name}` | `system` | `true` | Update IP or Network alias. |
| `GET` | `/cluster/firewall/groups` | `read` | `true` | List security groups. |
| `POST` | `/cluster/firewall/groups` | `system` | `true` | Create new security group. |
| `DELETE` | `/cluster/firewall/groups/{group}` | `destructive` | `true` | Delete security group. |
| `GET` | `/cluster/firewall/groups/{group}` | `read` | `true` | List rules. |
| `POST` | `/cluster/firewall/groups/{group}` | `system` | `true` | Create new rule. |
| `DELETE` | `/cluster/firewall/groups/{group}/{pos}` | `destructive` | `true` | Delete rule. |
| `GET` | `/cluster/firewall/groups/{group}/{pos}` | `read` | `true` | Get single rule data. |
| `PUT` | `/cluster/firewall/groups/{group}/{pos}` | `system` | `true` | Modify rule data. |
| `GET` | `/cluster/firewall/ipset` | `read` | `true` | List IPSets |
| `POST` | `/cluster/firewall/ipset` | `system` | `true` | Create new IPSet |
| `DELETE` | `/cluster/firewall/ipset/{name}` | `destructive` | `true` | Delete IPSet |
| `GET` | `/cluster/firewall/ipset/{name}` | `read` | `true` | List IPSet content |
| `POST` | `/cluster/firewall/ipset/{name}` | `system` | `true` | Add IP or Network to IPSet. |
| `DELETE` | `/cluster/firewall/ipset/{name}/{cidr}` | `destructive` | `true` | Remove IP or Network from IPSet. |
| `GET` | `/cluster/firewall/ipset/{name}/{cidr}` | `read` | `true` | Read IP or Network settings from IPSet. |
| `PUT` | `/cluster/firewall/ipset/{name}/{cidr}` | `system` | `true` | Update IP or Network settings |
| `GET` | `/cluster/firewall/macros` | `read` | `true` | List available macros |
| `GET` | `/cluster/firewall/options` | `read` | `true` | Get Firewall options. |
| `PUT` | `/cluster/firewall/options` | `system` | `true` | Set Firewall options. |
| `GET` | `/cluster/firewall/refs` | `read` | `true` | Lists possible IPSet/Alias reference which are allowed in source/dest properties. |
| `GET` | `/cluster/firewall/rules` | `read` | `true` | List rules. |
| `POST` | `/cluster/firewall/rules` | `system` | `true` | Create new rule. |
| `DELETE` | `/cluster/firewall/rules/{pos}` | `destructive` | `true` | Delete rule. |
| `GET` | `/cluster/firewall/rules/{pos}` | `read` | `true` | Get single rule data. |
| `PUT` | `/cluster/firewall/rules/{pos}` | `system` | `true` | Modify rule data. |
| `GET` | `/nodes/{node}/firewall` | `read` | `true` | Directory index. |
| `GET` | `/nodes/{node}/firewall/log` | `read` | `true` | Read firewall log |
| `GET` | `/nodes/{node}/firewall/options` | `read` | `true` | Get host firewall options. |
| `PUT` | `/nodes/{node}/firewall/options` | `system` | `true` | Set Firewall options. |
| `GET` | `/nodes/{node}/firewall/rules` | `read` | `true` | List rules. |
| `POST` | `/nodes/{node}/firewall/rules` | `system` | `true` | Create new rule. |
| `DELETE` | `/nodes/{node}/firewall/rules/{pos}` | `destructive` | `true` | Delete rule. |
| `GET` | `/nodes/{node}/firewall/rules/{pos}` | `read` | `true` | Get single rule data. |
| `PUT` | `/nodes/{node}/firewall/rules/{pos}` | `system` | `true` | Modify rule data. |

### `ha`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/cluster/ha` | `read` | `true` | Directory index. |
| `GET` | `/cluster/ha/groups` | `read` | `true` | Get HA groups. (deprecated in favor of HA rules) |
| `POST` | `/cluster/ha/groups` | `create` | `true` | Create a new HA group. (deprecated in favor of HA rules) |
| `DELETE` | `/cluster/ha/groups/{group}` | `destructive` | `true` | Delete ha group configuration. (deprecated in favor of HA rules) |
| `GET` | `/cluster/ha/groups/{group}` | `read` | `true` | Read ha group configuration. (deprecated in favor of HA rules) |
| `PUT` | `/cluster/ha/groups/{group}` | `update` | `true` | Update ha group configuration. (deprecated in favor of HA rules) |
| `GET` | `/cluster/ha/resources` | `read` | `true` | List HA resources. |
| `POST` | `/cluster/ha/resources` | `create` | `true` | Create a new HA resource. |
| `DELETE` | `/cluster/ha/resources/{sid}` | `destructive` | `true` | Delete resource configuration. |
| `GET` | `/cluster/ha/resources/{sid}` | `read` | `true` | Read resource configuration. |
| `PUT` | `/cluster/ha/resources/{sid}` | `update` | `true` | Update resource configuration. |
| `POST` | `/cluster/ha/resources/{sid}/migrate` | `create` | `true` | Request resource migration (online) to another node. |
| `POST` | `/cluster/ha/resources/{sid}/relocate` | `create` | `true` | Request resource relocation to another node. This stops the service on the old node, and restarts it on the target node. |
| `GET` | `/cluster/ha/rules` | `read` | `true` | Get HA rules. |
| `POST` | `/cluster/ha/rules` | `create` | `true` | Create HA rule. |
| `DELETE` | `/cluster/ha/rules/{rule}` | `destructive` | `true` | Delete HA rule. |
| `GET` | `/cluster/ha/rules/{rule}` | `read` | `true` | Read HA rule. |
| `PUT` | `/cluster/ha/rules/{rule}` | `update` | `true` | Update HA rule. |
| `GET` | `/cluster/ha/status` | `read` | `true` | Directory index. |
| `POST` | `/cluster/ha/status/arm-ha` | `create` | `true` | Request re-arming the HA stack after it was disarmed. |
| `GET` | `/cluster/ha/status/current` | `read` | `true` | Get HA manager status. |
| `POST` | `/cluster/ha/status/disarm-ha` | `create` | `true` | Request disarming the HA stack, releasing all watchdogs cluster-wide. |
| `GET` | `/cluster/ha/status/manager_status` | `read` | `true` | Get full HA manager status, including LRM status. |

### `lxc`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/nodes/{node}/lxc` | `read` | `true` | LXC container index (per node). |
| `POST` | `/nodes/{node}/lxc` | `create` | `true` | Create or restore a container. |
| `DELETE` | `/nodes/{node}/lxc/{vmid}` | `destructive` | `true` | Destroy the container (also delete all uses files). |
| `GET` | `/nodes/{node}/lxc/{vmid}` | `read` | `true` | Directory index |
| `POST` | `/nodes/{node}/lxc/{vmid}/clone` | `create` | `true` | Create a container clone/copy |
| `GET` | `/nodes/{node}/lxc/{vmid}/config` | `read` | `true` | Get container configuration. |
| `PUT` | `/nodes/{node}/lxc/{vmid}/config` | `update` | `true` | Set container options. |
| `GET` | `/nodes/{node}/lxc/{vmid}/feature` | `read` | `true` | Check if feature for virtual machine is available. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall` | `read` | `true` | Directory index. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/aliases` | `read` | `true` | List aliases |
| `POST` | `/nodes/{node}/lxc/{vmid}/firewall/aliases` | `system` | `true` | Create IP or Network Alias. |
| `DELETE` | `/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}` | `destructive` | `true` | Remove IP or Network alias. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}` | `read` | `true` | Read alias. |
| `PUT` | `/nodes/{node}/lxc/{vmid}/firewall/aliases/{name}` | `system` | `true` | Update IP or Network alias. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/ipset` | `read` | `true` | List IPSets |
| `POST` | `/nodes/{node}/lxc/{vmid}/firewall/ipset` | `system` | `true` | Create new IPSet |
| `DELETE` | `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}` | `destructive` | `true` | Delete IPSet |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}` | `read` | `true` | List IPSet content |
| `POST` | `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}` | `system` | `true` | Add IP or Network to IPSet. |
| `DELETE` | `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr}` | `destructive` | `true` | Remove IP or Network from IPSet. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr}` | `read` | `true` | Read IP or Network settings from IPSet. |
| `PUT` | `/nodes/{node}/lxc/{vmid}/firewall/ipset/{name}/{cidr}` | `system` | `true` | Update IP or Network settings |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/log` | `read` | `true` | Read firewall log |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/options` | `read` | `true` | Get VM firewall options. |
| `PUT` | `/nodes/{node}/lxc/{vmid}/firewall/options` | `system` | `true` | Set Firewall options. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/refs` | `read` | `true` | Lists possible IPSet/Alias reference which are allowed in source/dest properties. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/rules` | `read` | `true` | List rules. |
| `POST` | `/nodes/{node}/lxc/{vmid}/firewall/rules` | `system` | `true` | Create new rule. |
| `DELETE` | `/nodes/{node}/lxc/{vmid}/firewall/rules/{pos}` | `destructive` | `true` | Delete rule. |
| `GET` | `/nodes/{node}/lxc/{vmid}/firewall/rules/{pos}` | `read` | `true` | Get single rule data. |
| `PUT` | `/nodes/{node}/lxc/{vmid}/firewall/rules/{pos}` | `system` | `true` | Modify rule data. |
| `GET` | `/nodes/{node}/lxc/{vmid}/interfaces` | `read` | `true` | Get IP addresses of the specified container interface. |
| `GET` | `/nodes/{node}/lxc/{vmid}/migrate` | `read` | `true` | Get preconditions for migration. |
| `POST` | `/nodes/{node}/lxc/{vmid}/migrate` | `create` | `true` | Migrate the container to another node. Creates a new migration task. |
| `POST` | `/nodes/{node}/lxc/{vmid}/move_volume` | `create` | `true` | Move a rootfs-/mp-volume to a different storage or to a different container. |
| `POST` | `/nodes/{node}/lxc/{vmid}/mtunnel` | `create` | `true` | Migration tunnel endpoint - only for internal use by CT migration. |
| `GET` | `/nodes/{node}/lxc/{vmid}/mtunnelwebsocket` | `read` | `true` | Migration tunnel endpoint for websocket upgrade - only for internal use by VM migration. |
| `GET` | `/nodes/{node}/lxc/{vmid}/pending` | `read` | `true` | Get container configuration, including pending changes. |
| `POST` | `/nodes/{node}/lxc/{vmid}/remote_migrate` | `create` | `true` | Migrate the container to another cluster. Creates a new migration task. EXPERIMENTAL feature! |
| `PUT` | `/nodes/{node}/lxc/{vmid}/resize` | `update` | `true` | Resize a container mount point. |
| `GET` | `/nodes/{node}/lxc/{vmid}/rrd` | `read` | `true` | Read VM RRD statistics (returns PNG) |
| `GET` | `/nodes/{node}/lxc/{vmid}/rrddata` | `read` | `true` | Read VM RRD statistics |
| `GET` | `/nodes/{node}/lxc/{vmid}/snapshot` | `read` | `true` | List all snapshots. |
| `POST` | `/nodes/{node}/lxc/{vmid}/snapshot` | `create` | `true` | Snapshot a container. |
| `DELETE` | `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}` | `destructive` | `true` | Delete a LXC snapshot. |
| `GET` | `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}` | `read` | `true` |  |
| `GET` | `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/config` | `read` | `true` | Get snapshot configuration |
| `PUT` | `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/config` | `update` | `true` | Update snapshot metadata. |
| `POST` | `/nodes/{node}/lxc/{vmid}/snapshot/{snapname}/rollback` | `create` | `true` | Rollback LXC state to specified snapshot. |
| `POST` | `/nodes/{node}/lxc/{vmid}/spiceproxy` | `create` | `true` | Returns a SPICE configuration to connect to the CT. |
| `GET` | `/nodes/{node}/lxc/{vmid}/status` | `read` | `true` | Directory index |
| `GET` | `/nodes/{node}/lxc/{vmid}/status/current` | `read` | `true` | Get virtual machine status. |
| `POST` | `/nodes/{node}/lxc/{vmid}/status/reboot` | `control` | `true` | Reboot the container by shutting it down, and starting it again. Applies pending changes. |
| `POST` | `/nodes/{node}/lxc/{vmid}/status/resume` | `control` | `true` | Resume the container. |
| `POST` | `/nodes/{node}/lxc/{vmid}/status/shutdown` | `control` | `true` | Shutdown the container. This will trigger a clean shutdown of the container, see lxc-stop(1) for details. |
| `POST` | `/nodes/{node}/lxc/{vmid}/status/start` | `control` | `true` | Start the container. |
| `POST` | `/nodes/{node}/lxc/{vmid}/status/stop` | `control` | `true` | Stop the container. This will abruptly stop all processes running in the container. |
| `POST` | `/nodes/{node}/lxc/{vmid}/status/suspend` | `control` | `true` | Suspend the container. This is experimental. |
| `POST` | `/nodes/{node}/lxc/{vmid}/template` | `create` | `true` | Create a Template. |
| `POST` | `/nodes/{node}/lxc/{vmid}/termproxy` | `create` | `true` | Creates a TCP proxy connection. |
| `POST` | `/nodes/{node}/lxc/{vmid}/vncproxy` | `create` | `true` | Creates a TCP VNC proxy connections. |
| `GET` | `/nodes/{node}/lxc/{vmid}/vncwebsocket` | `read` | `true` | Opens a websocket for VNC traffic. |

### `node`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/nodes` | `read` | `true` | Cluster node index. |
| `GET` | `/nodes/{node}` | `read` | `true` | Node index. |
| `GET` | `/nodes/{node}/aplinfo` | `read` | `true` | Get list of appliances. |
| `POST` | `/nodes/{node}/aplinfo` | `create` | `true` | Download appliance templates. |
| `GET` | `/nodes/{node}/apt` | `read` | `true` | Directory index for apt (Advanced Package Tool). |
| `GET` | `/nodes/{node}/apt/changelog` | `read` | `true` | Get package changelogs. |
| `GET` | `/nodes/{node}/apt/repositories` | `read` | `true` | Get APT repository information. |
| `POST` | `/nodes/{node}/apt/repositories` | `create` | `true` | Change the properties of a repository. Currently only allows enabling/disabling. |
| `PUT` | `/nodes/{node}/apt/repositories` | `update` | `true` | Add a standard repository to the configuration |
| `GET` | `/nodes/{node}/apt/update` | `read` | `true` | List available updates. |
| `POST` | `/nodes/{node}/apt/update` | `create` | `true` | This is used to resynchronize the package index files from their sources (apt-get update). |
| `GET` | `/nodes/{node}/apt/versions` | `read` | `true` | Get package information for important Proxmox packages. |
| `GET` | `/nodes/{node}/capabilities` | `read` | `true` | Node capabilities index. |
| `GET` | `/nodes/{node}/capabilities/qemu` | `read` | `true` | QEMU capabilities index. |
| `GET` | `/nodes/{node}/capabilities/qemu/cpu` | `read` | `true` | List all custom and default CPU models. |
| `GET` | `/nodes/{node}/capabilities/qemu/cpu-flags` | `read` | `true` | List of available VM-specific CPU flags. Returns an empty list for 'aarch64' as no VM-specific flags are defined for it yet. |
| `GET` | `/nodes/{node}/capabilities/qemu/machines` | `read` | `true` | Get available QEMU/KVM machine types. |
| `GET` | `/nodes/{node}/capabilities/qemu/migration` | `read` | `true` | Get node-specific QEMU migration capabilities of the node. Requires the 'Sys.Audit' permission on '/nodes/<node>'. |
| `GET` | `/nodes/{node}/ceph` | `read` | `true` | Directory index. |
| `GET` | `/nodes/{node}/ceph/cfg` | `read` | `true` | Directory index. |
| `GET` | `/nodes/{node}/ceph/cfg/db` | `read` | `true` | Get the Ceph configuration database. |
| `GET` | `/nodes/{node}/ceph/cfg/raw` | `read` | `true` | Get the Ceph configuration file. |
| `GET` | `/nodes/{node}/ceph/cfg/value` | `read` | `true` | Get configured values from either ceph.conf or the mon config DB. Underscores in section and key names are normalised to hyphens in the r... |
| `GET` | `/nodes/{node}/ceph/cmd-safety` | `read` | `true` | Heuristical check if it is safe to perform an action. |
| `GET` | `/nodes/{node}/ceph/crush` | `read` | `true` | Get OSD crush map |
| `GET` | `/nodes/{node}/ceph/fs` | `read` | `true` | Directory index. |
| `DELETE` | `/nodes/{node}/ceph/fs/{name}` | `destructive` | `true` | Destroy a Ceph filesystem. Refuses if any PVE storage entry of type 'cephfs' still references the filesystem and is not disabled. Optiona... |
| `POST` | `/nodes/{node}/ceph/fs/{name}` | `create` | `true` | Create a Ceph filesystem |
| `POST` | `/nodes/{node}/ceph/init` | `create` | `true` | Create the initial Ceph default configuration and set up symlinks. Idempotent on re-call: if a [global] section already exists in ceph.co... |
| `GET` | `/nodes/{node}/ceph/log` | `read` | `true` | Read ceph log |
| `GET` | `/nodes/{node}/ceph/mds` | `read` | `true` | MDS directory index. |
| `DELETE` | `/nodes/{node}/ceph/mds/{name}` | `destructive` | `true` | Destroy Ceph Metadata Server |
| `POST` | `/nodes/{node}/ceph/mds/{name}` | `create` | `true` | Create Ceph Metadata Server (MDS) |
| `GET` | `/nodes/{node}/ceph/mgr` | `read` | `true` | MGR directory index. |
| `DELETE` | `/nodes/{node}/ceph/mgr/{id}` | `destructive` | `true` | Destroy Ceph Manager. |
| `POST` | `/nodes/{node}/ceph/mgr/{id}` | `create` | `true` | Create Ceph Manager |
| `GET` | `/nodes/{node}/ceph/mon` | `read` | `true` | Get Ceph monitor list. |
| `DELETE` | `/nodes/{node}/ceph/mon/{monid}` | `destructive` | `true` | Destroy a Ceph Monitor. Refuses to remove the last monitor of the cluster. Does not destroy any Manager on the same node; use /nodes/{nod... |
| `POST` | `/nodes/{node}/ceph/mon/{monid}` | `create` | `true` | Create a Ceph Monitor. Also auto-creates a Manager for the first monitor. |
| `GET` | `/nodes/{node}/ceph/osd` | `read` | `true` | Get Ceph osd list/tree. |
| `POST` | `/nodes/{node}/ceph/osd` | `create` | `true` | Create OSD |
| `DELETE` | `/nodes/{node}/ceph/osd/{osdid}` | `destructive` | `true` | Destroy OSD |
| `GET` | `/nodes/{node}/ceph/osd/{osdid}` | `read` | `true` | OSD index. |
| `POST` | `/nodes/{node}/ceph/osd/{osdid}/in` | `create` | `true` | ceph osd in |
| `GET` | `/nodes/{node}/ceph/osd/{osdid}/lv-info` | `read` | `true` | Get OSD volume details |
| `GET` | `/nodes/{node}/ceph/osd/{osdid}/metadata` | `read` | `true` | Get OSD details |
| `POST` | `/nodes/{node}/ceph/osd/{osdid}/out` | `create` | `true` | ceph osd out |
| `POST` | `/nodes/{node}/ceph/osd/{osdid}/scrub` | `create` | `true` | Instruct the OSD to scrub. |
| `GET` | `/nodes/{node}/ceph/pool` | `read` | `true` | List all pools and their settings (which are settable by the POST/PUT endpoints). |
| `POST` | `/nodes/{node}/ceph/pool` | `create` | `true` | Create Ceph pool |
| `DELETE` | `/nodes/{node}/ceph/pool/{name}` | `destructive` | `true` | Destroy pool |
| `GET` | `/nodes/{node}/ceph/pool/{name}` | `read` | `true` | Pool index. |
| `PUT` | `/nodes/{node}/ceph/pool/{name}` | `update` | `true` | Change POOL settings |
| `GET` | `/nodes/{node}/ceph/pool/{name}/status` | `read` | `true` | Show the current pool status. |
| `POST` | `/nodes/{node}/ceph/restart` | `create` | `true` | Restart ceph services. |
| `GET` | `/nodes/{node}/ceph/rules` | `read` | `true` | List ceph rules. |
| `POST` | `/nodes/{node}/ceph/start` | `control` | `true` | Start ceph services. |
| `GET` | `/nodes/{node}/ceph/status` | `read` | `true` | Get the Ceph cluster status (raw 'ceph status' output). The response is cluster-wide and identical to /cluster/ceph/status; this node-lev... |
| `POST` | `/nodes/{node}/ceph/stop` | `control` | `true` | Stop ceph services. |
| `GET` | `/nodes/{node}/certificates` | `read` | `true` | Node index. |
| `GET` | `/nodes/{node}/certificates/acme` | `read` | `true` | ACME index. |
| `DELETE` | `/nodes/{node}/certificates/acme/certificate` | `destructive` | `true` | Revoke existing certificate from CA. |
| `POST` | `/nodes/{node}/certificates/acme/certificate` | `secret` | `true` | Order a new certificate from ACME-compatible CA. |
| `PUT` | `/nodes/{node}/certificates/acme/certificate` | `secret` | `true` | Renew existing certificate from CA. |
| `DELETE` | `/nodes/{node}/certificates/custom` | `destructive` | `true` | DELETE custom certificate chain and key. |
| `POST` | `/nodes/{node}/certificates/custom` | `secret` | `true` | Upload or update custom certificate chain and key. |
| `GET` | `/nodes/{node}/certificates/info` | `read` | `true` | Get information about node's certificates. |
| `GET` | `/nodes/{node}/config` | `read` | `true` | Get node configuration options. |
| `PUT` | `/nodes/{node}/config` | `update` | `true` | Set node configuration options. |
| `GET` | `/nodes/{node}/disks` | `read` | `true` | Node index. |
| `GET` | `/nodes/{node}/disks/directory` | `read` | `true` | PVE Managed Directory storages. |
| `POST` | `/nodes/{node}/disks/directory` | `create` | `true` | Create a Filesystem on an unused disk. Will be mounted under '/mnt/pve/NAME'. |
| `DELETE` | `/nodes/{node}/disks/directory/{name}` | `destructive` | `true` | Unmounts the storage and removes the mount unit. |
| `POST` | `/nodes/{node}/disks/initgpt` | `create` | `true` | Initialize Disk with GPT |
| `GET` | `/nodes/{node}/disks/list` | `read` | `true` | List local disks. |
| `GET` | `/nodes/{node}/disks/lvm` | `read` | `true` | List LVM Volume Groups |
| `POST` | `/nodes/{node}/disks/lvm` | `create` | `true` | Create an LVM Volume Group |
| `DELETE` | `/nodes/{node}/disks/lvm/{name}` | `destructive` | `true` | Remove an LVM Volume Group. |
| `GET` | `/nodes/{node}/disks/lvmthin` | `read` | `true` | List LVM thinpools |
| `POST` | `/nodes/{node}/disks/lvmthin` | `create` | `true` | Create an LVM thinpool |
| `DELETE` | `/nodes/{node}/disks/lvmthin/{name}` | `destructive` | `true` | Remove an LVM thin pool. |
| `GET` | `/nodes/{node}/disks/smart` | `read` | `true` | Get SMART Health of a disk. |
| `PUT` | `/nodes/{node}/disks/wipedisk` | `update` | `true` | Wipe a disk or partition. |
| `GET` | `/nodes/{node}/disks/zfs` | `read` | `true` | List Zpools. |
| `POST` | `/nodes/{node}/disks/zfs` | `create` | `true` | Create a ZFS pool. |
| `DELETE` | `/nodes/{node}/disks/zfs/{name}` | `destructive` | `true` | Destroy a ZFS pool. |
| `GET` | `/nodes/{node}/disks/zfs/{name}` | `read` | `true` | Get details about a zpool. |
| `GET` | `/nodes/{node}/dns` | `read` | `true` | Read DNS settings. |
| `PUT` | `/nodes/{node}/dns` | `update` | `true` | Write DNS settings. |
| `POST` | `/nodes/{node}/execute` | `create` | `true` | Execute multiple commands in order, root only. |
| `GET` | `/nodes/{node}/hardware` | `read` | `true` | Index of hardware types |
| `GET` | `/nodes/{node}/hardware/pci` | `read` | `true` | List local PCI devices. |
| `GET` | `/nodes/{node}/hardware/pci/{pci-id-or-mapping}` | `read` | `true` | Index of available pci methods |
| `GET` | `/nodes/{node}/hardware/pci/{pci-id-or-mapping}/mdev` | `read` | `true` | List mediated device types for given PCI device. |
| `GET` | `/nodes/{node}/hardware/usb` | `read` | `true` | List local USB devices. |
| `GET` | `/nodes/{node}/hosts` | `read` | `true` | Get the content of /etc/hosts. |
| `POST` | `/nodes/{node}/hosts` | `create` | `true` | Write /etc/hosts. |
| `GET` | `/nodes/{node}/journal` | `read` | `true` | Read Journal |
| `POST` | `/nodes/{node}/migrateall` | `create` | `true` | Migrate all VMs and Containers. |
| `GET` | `/nodes/{node}/netstat` | `read` | `true` | Read tap/vm network device interface counters |
| `DELETE` | `/nodes/{node}/network` | `destructive` | `true` | Revert network configuration changes. |
| `GET` | `/nodes/{node}/network` | `read` | `true` | List available networks |
| `POST` | `/nodes/{node}/network` | `create` | `true` | Create network device configuration |
| `PUT` | `/nodes/{node}/network` | `update` | `true` | Reload network configuration |
| `DELETE` | `/nodes/{node}/network/{iface}` | `destructive` | `true` | Delete network device configuration |
| `GET` | `/nodes/{node}/network/{iface}` | `read` | `true` | Read network device configuration |
| `PUT` | `/nodes/{node}/network/{iface}` | `update` | `true` | Update network device configuration |
| `GET` | `/nodes/{node}/query-oci-repo-tags` | `read` | `true` | List all tags for an OCI repository reference. |
| `GET` | `/nodes/{node}/query-url-metadata` | `read` | `true` | Query metadata of an URL: file size, file name and mime type. |
| `GET` | `/nodes/{node}/replication` | `read` | `true` | List status of all replication jobs on this node. |
| `GET` | `/nodes/{node}/replication/{id}` | `read` | `true` | Directory index. |
| `GET` | `/nodes/{node}/replication/{id}/log` | `read` | `true` | Read replication job log. |
| `POST` | `/nodes/{node}/replication/{id}/schedule_now` | `create` | `true` | Schedule replication job to start as soon as possible. |
| `GET` | `/nodes/{node}/replication/{id}/status` | `read` | `true` | Get replication job status. |
| `GET` | `/nodes/{node}/report` | `read` | `true` | Gather various systems information about a node |
| `GET` | `/nodes/{node}/rrd` | `read` | `true` | Read node RRD statistics (returns PNG) |
| `GET` | `/nodes/{node}/rrddata` | `read` | `true` | Read node RRD statistics |
| `GET` | `/nodes/{node}/scan` | `read` | `true` | Index of available scan methods |
| `GET` | `/nodes/{node}/scan/cifs` | `read` | `true` | Scan remote CIFS server. |
| `GET` | `/nodes/{node}/scan/iscsi` | `read` | `true` | Scan remote iSCSI server. |
| `GET` | `/nodes/{node}/scan/lvm` | `read` | `true` | List local LVM volume groups. |
| `GET` | `/nodes/{node}/scan/lvmthin` | `read` | `true` | List local LVM Thin Pools. |
| `GET` | `/nodes/{node}/scan/nfs` | `read` | `true` | Scan remote NFS server. |
| `GET` | `/nodes/{node}/scan/pbs` | `read` | `true` | Scan remote Proxmox Backup Server. |
| `GET` | `/nodes/{node}/scan/zfs` | `read` | `true` | Scan zfs pool list on local node. |
| `GET` | `/nodes/{node}/services` | `read` | `true` | Service list. |
| `GET` | `/nodes/{node}/services/{service}` | `read` | `true` | Directory index |
| `POST` | `/nodes/{node}/services/{service}/reload` | `create` | `true` | Reload service. Falls back to restart if service cannot be reloaded. |
| `POST` | `/nodes/{node}/services/{service}/restart` | `create` | `true` | Hard restart service. Use reload if you want to reduce interruptions. |
| `POST` | `/nodes/{node}/services/{service}/start` | `control` | `true` | Start service. |
| `GET` | `/nodes/{node}/services/{service}/state` | `read` | `true` | Read service properties |
| `POST` | `/nodes/{node}/services/{service}/stop` | `control` | `true` | Stop service. |
| `POST` | `/nodes/{node}/spiceshell` | `create` | `true` | Creates a SPICE shell. |
| `POST` | `/nodes/{node}/startall` | `control` | `true` | Start all VMs and containers located on this node (by default only those with onboot=1). |
| `GET` | `/nodes/{node}/status` | `read` | `true` | Read node status |
| `POST` | `/nodes/{node}/status` | `create` | `true` | Reboot or shutdown a node. |
| `POST` | `/nodes/{node}/stopall` | `control` | `true` | Stop all VMs and Containers. |
| `DELETE` | `/nodes/{node}/subscription` | `destructive` | `true` | Delete subscription key of this node. |
| `GET` | `/nodes/{node}/subscription` | `read` | `true` | Read subscription info. |
| `POST` | `/nodes/{node}/subscription` | `create` | `true` | Update subscription info. |
| `PUT` | `/nodes/{node}/subscription` | `update` | `true` | Set subscription key. |
| `POST` | `/nodes/{node}/suspendall` | `control` | `true` | Suspend all VMs. |
| `GET` | `/nodes/{node}/syslog` | `read` | `true` | Read system log |
| `GET` | `/nodes/{node}/tasks` | `read` | `true` | Read task list for one node (finished tasks). |
| `DELETE` | `/nodes/{node}/tasks/{upid}` | `destructive` | `true` | Stop a task. |
| `GET` | `/nodes/{node}/tasks/{upid}` | `read` | `true` |  |
| `GET` | `/nodes/{node}/tasks/{upid}/log` | `read` | `true` | Read task log. |
| `GET` | `/nodes/{node}/tasks/{upid}/status` | `read` | `true` | Read task status. |
| `POST` | `/nodes/{node}/termproxy` | `create` | `true` | Creates a VNC Shell proxy. |
| `GET` | `/nodes/{node}/time` | `read` | `true` | Read server time and time zone settings. |
| `PUT` | `/nodes/{node}/time` | `update` | `true` | Set time zone. |
| `GET` | `/nodes/{node}/version` | `read` | `true` | API version details |
| `POST` | `/nodes/{node}/vncshell` | `create` | `true` | Creates a VNC Shell proxy. |
| `GET` | `/nodes/{node}/vncwebsocket` | `read` | `true` | Opens a websocket for VNC traffic. |
| `POST` | `/nodes/{node}/wakeonlan` | `create` | `true` | Try to wake a node via 'wake on LAN' network packet. |

### `pools`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `DELETE` | `/pools` | `destructive` | `true` | Delete pool. |
| `GET` | `/pools` | `read` | `true` | List pools or get pool configuration. |
| `POST` | `/pools` | `create` | `true` | Create new pool. |
| `PUT` | `/pools` | `update` | `true` | Update pool. |
| `DELETE` | `/pools/{poolid}` | `destructive` | `true` | Delete pool (deprecated, no support for nested pools, use 'DELETE /pools/?poolid={poolid}'). |
| `GET` | `/pools/{poolid}` | `read` | `true` | Get pool configuration (deprecated, no support for nested pools, use 'GET /pools/?poolid={poolid}'). |
| `PUT` | `/pools/{poolid}` | `update` | `true` | Update pool data (deprecated, no support for nested pools - use 'PUT /pools/?poolid={poolid}' instead). |

### `qemu`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/nodes/{node}/qemu` | `read` | `true` | Virtual machine index (per node). |
| `POST` | `/nodes/{node}/qemu` | `create` | `true` | Create or restore a virtual machine. |
| `DELETE` | `/nodes/{node}/qemu/{vmid}` | `destructive` | `true` | Destroy the VM and  all used/owned volumes. Removes any VM specific permissions and firewall rules |
| `GET` | `/nodes/{node}/qemu/{vmid}` | `read` | `true` | Directory index |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent` | `read` | `true` | QEMU Guest Agent command index. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent` | `create` | `true` | Execute QEMU Guest Agent commands. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/exec` | `create` | `true` | Executes the given command in the vm via the guest-agent and returns an object with the pid. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/exec-status` | `read` | `true` | Gets the status of the given pid started by the guest-agent |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/file-read` | `read` | `true` | Reads the given file via guest agent. Is limited to 16777216 bytes. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/file-write` | `create` | `true` | Writes the given file via guest agent. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/fsfreeze-freeze` | `create` | `true` | Execute fsfreeze-freeze. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/fsfreeze-status` | `create` | `true` | Execute fsfreeze-status. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/fsfreeze-thaw` | `create` | `true` | Execute fsfreeze-thaw. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/fstrim` | `create` | `true` | Execute fstrim. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-fsinfo` | `read` | `true` | Execute get-fsinfo. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-host-name` | `read` | `true` | Execute get-host-name. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-memory-block-info` | `read` | `true` | Execute get-memory-block-info. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-memory-blocks` | `read` | `true` | Execute get-memory-blocks. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-osinfo` | `read` | `true` | Execute get-osinfo. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-time` | `read` | `true` | Execute get-time. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-timezone` | `read` | `true` | Execute get-timezone. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-users` | `read` | `true` | Execute get-users. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/get-vcpus` | `read` | `true` | Execute get-vcpus. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/info` | `read` | `true` | Execute info. |
| `GET` | `/nodes/{node}/qemu/{vmid}/agent/network-get-interfaces` | `read` | `true` | Execute network-get-interfaces. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/ping` | `create` | `true` | Execute ping. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/set-user-password` | `create` | `true` | Sets the password for the given user to the given password |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/shutdown` | `control` | `true` | Execute shutdown. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/suspend-disk` | `control` | `true` | Execute suspend-disk. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/suspend-hybrid` | `control` | `true` | Execute suspend-hybrid. |
| `POST` | `/nodes/{node}/qemu/{vmid}/agent/suspend-ram` | `control` | `true` | Execute suspend-ram. |
| `POST` | `/nodes/{node}/qemu/{vmid}/clone` | `create` | `true` | Create a copy of virtual machine/template. |
| `GET` | `/nodes/{node}/qemu/{vmid}/cloudinit` | `read` | `true` | Get the cloudinit configuration with both current and pending values. |
| `PUT` | `/nodes/{node}/qemu/{vmid}/cloudinit` | `update` | `true` | Regenerate and change cloudinit config drive. |
| `GET` | `/nodes/{node}/qemu/{vmid}/cloudinit/dump` | `read` | `true` | Get automatically generated cloudinit config. |
| `GET` | `/nodes/{node}/qemu/{vmid}/config` | `read` | `true` | Get the virtual machine configuration with pending configuration changes applied. Set the 'current' parameter to get the current configur... |
| `POST` | `/nodes/{node}/qemu/{vmid}/config` | `update` | `true` | Set virtual machine options (asynchronous API). |
| `PUT` | `/nodes/{node}/qemu/{vmid}/config` | `update` | `true` | Set virtual machine options (synchronous API) - You should consider using the POST method instead for any actions involving hotplug or st... |
| `POST` | `/nodes/{node}/qemu/{vmid}/dbus-vmstate` | `create` | `true` | Control the dbus-vmstate helper for a given running VM. |
| `GET` | `/nodes/{node}/qemu/{vmid}/feature` | `read` | `true` | Check if feature for virtual machine is available. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall` | `read` | `true` | Directory index. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/aliases` | `read` | `true` | List aliases |
| `POST` | `/nodes/{node}/qemu/{vmid}/firewall/aliases` | `system` | `true` | Create IP or Network Alias. |
| `DELETE` | `/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}` | `destructive` | `true` | Remove IP or Network alias. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}` | `read` | `true` | Read alias. |
| `PUT` | `/nodes/{node}/qemu/{vmid}/firewall/aliases/{name}` | `system` | `true` | Update IP or Network alias. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/ipset` | `read` | `true` | List IPSets |
| `POST` | `/nodes/{node}/qemu/{vmid}/firewall/ipset` | `system` | `true` | Create new IPSet |
| `DELETE` | `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}` | `destructive` | `true` | Delete IPSet |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}` | `read` | `true` | List IPSet content |
| `POST` | `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}` | `system` | `true` | Add IP or Network to IPSet. |
| `DELETE` | `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr}` | `destructive` | `true` | Remove IP or Network from IPSet. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr}` | `read` | `true` | Read IP or Network settings from IPSet. |
| `PUT` | `/nodes/{node}/qemu/{vmid}/firewall/ipset/{name}/{cidr}` | `system` | `true` | Update IP or Network settings |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/log` | `read` | `true` | Read firewall log |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/options` | `read` | `true` | Get VM firewall options. |
| `PUT` | `/nodes/{node}/qemu/{vmid}/firewall/options` | `system` | `true` | Set Firewall options. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/refs` | `read` | `true` | Lists possible IPSet/Alias reference which are allowed in source/dest properties. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/rules` | `read` | `true` | List rules. |
| `POST` | `/nodes/{node}/qemu/{vmid}/firewall/rules` | `system` | `true` | Create new rule. |
| `DELETE` | `/nodes/{node}/qemu/{vmid}/firewall/rules/{pos}` | `destructive` | `true` | Delete rule. |
| `GET` | `/nodes/{node}/qemu/{vmid}/firewall/rules/{pos}` | `read` | `true` | Get single rule data. |
| `PUT` | `/nodes/{node}/qemu/{vmid}/firewall/rules/{pos}` | `system` | `true` | Modify rule data. |
| `GET` | `/nodes/{node}/qemu/{vmid}/migrate` | `read` | `true` | Get preconditions for migration. |
| `POST` | `/nodes/{node}/qemu/{vmid}/migrate` | `create` | `true` | Migrate virtual machine. Creates a new migration task. |
| `POST` | `/nodes/{node}/qemu/{vmid}/monitor` | `create` | `true` | Execute QEMU monitor commands. |
| `POST` | `/nodes/{node}/qemu/{vmid}/move_disk` | `create` | `true` | Move volume to different storage or to a different VM. |
| `POST` | `/nodes/{node}/qemu/{vmid}/mtunnel` | `create` | `true` | Migration tunnel endpoint - only for internal use by VM migration. |
| `GET` | `/nodes/{node}/qemu/{vmid}/mtunnelwebsocket` | `read` | `true` | Migration tunnel endpoint for websocket upgrade - only for internal use by VM migration. |
| `GET` | `/nodes/{node}/qemu/{vmid}/pending` | `read` | `true` | Get the virtual machine configuration with both current and pending values. |
| `POST` | `/nodes/{node}/qemu/{vmid}/remote_migrate` | `create` | `true` | Migrate virtual machine to a remote cluster. Creates a new migration task. EXPERIMENTAL feature! |
| `PUT` | `/nodes/{node}/qemu/{vmid}/resize` | `update` | `true` | Extend volume size. |
| `GET` | `/nodes/{node}/qemu/{vmid}/rrd` | `read` | `true` | Read VM RRD statistics (returns PNG) |
| `GET` | `/nodes/{node}/qemu/{vmid}/rrddata` | `read` | `true` | Read VM RRD statistics |
| `PUT` | `/nodes/{node}/qemu/{vmid}/sendkey` | `update` | `true` | Send key event to virtual machine. |
| `GET` | `/nodes/{node}/qemu/{vmid}/snapshot` | `read` | `true` | List all snapshots. |
| `POST` | `/nodes/{node}/qemu/{vmid}/snapshot` | `create` | `true` | Snapshot a VM. |
| `DELETE` | `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}` | `destructive` | `true` | Delete a VM snapshot. |
| `GET` | `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}` | `read` | `true` |  |
| `GET` | `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/config` | `read` | `true` | Get snapshot configuration |
| `PUT` | `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/config` | `update` | `true` | Update snapshot metadata. |
| `POST` | `/nodes/{node}/qemu/{vmid}/snapshot/{snapname}/rollback` | `create` | `true` | Rollback VM state to specified snapshot. |
| `POST` | `/nodes/{node}/qemu/{vmid}/spiceproxy` | `create` | `true` | Returns a SPICE configuration to connect to the VM. |
| `GET` | `/nodes/{node}/qemu/{vmid}/status` | `read` | `true` | Directory index |
| `GET` | `/nodes/{node}/qemu/{vmid}/status/current` | `read` | `true` | Get virtual machine status. |
| `POST` | `/nodes/{node}/qemu/{vmid}/status/reboot` | `control` | `true` | Reboot the VM by shutting it down, and starting it again. Applies pending changes. |
| `POST` | `/nodes/{node}/qemu/{vmid}/status/reset` | `control` | `true` | Reset virtual machine. |
| `POST` | `/nodes/{node}/qemu/{vmid}/status/resume` | `control` | `true` | Resume virtual machine. |
| `POST` | `/nodes/{node}/qemu/{vmid}/status/shutdown` | `control` | `true` | Shutdown virtual machine. This is similar to pressing the power button on a physical machine. This will send an ACPI event for the guest ... |
| `POST` | `/nodes/{node}/qemu/{vmid}/status/start` | `control` | `true` | Start virtual machine. |
| `POST` | `/nodes/{node}/qemu/{vmid}/status/stop` | `control` | `true` | Stop virtual machine. The qemu process will exit immediately. This is akin to pulling the power plug of a running computer and may damage... |
| `POST` | `/nodes/{node}/qemu/{vmid}/status/suspend` | `control` | `true` | Suspend virtual machine. |
| `POST` | `/nodes/{node}/qemu/{vmid}/template` | `create` | `true` | Create a Template. |
| `POST` | `/nodes/{node}/qemu/{vmid}/termproxy` | `create` | `true` | Creates a TCP proxy connections. |
| `PUT` | `/nodes/{node}/qemu/{vmid}/unlink` | `destructive` | `true` | Unlink/delete disk images. |
| `POST` | `/nodes/{node}/qemu/{vmid}/vncproxy` | `create` | `true` | Creates a TCP VNC proxy connections. |
| `GET` | `/nodes/{node}/qemu/{vmid}/vncwebsocket` | `read` | `true` | Opens a websocket for VNC traffic. |

### `sdn`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/cluster/sdn` | `read` | `true` | Directory index. |
| `PUT` | `/cluster/sdn` | `system` | `true` | Apply sdn controller changes && reload. |
| `GET` | `/cluster/sdn/controllers` | `read` | `true` | SDN controllers index. |
| `POST` | `/cluster/sdn/controllers` | `system` | `true` | Create a new sdn controller object. |
| `DELETE` | `/cluster/sdn/controllers/{controller}` | `destructive` | `true` | Delete sdn controller object configuration. |
| `GET` | `/cluster/sdn/controllers/{controller}` | `read` | `true` | Read sdn controller configuration. |
| `PUT` | `/cluster/sdn/controllers/{controller}` | `system` | `true` | Update sdn controller object configuration. |
| `GET` | `/cluster/sdn/dns` | `read` | `true` | SDN dns index. |
| `POST` | `/cluster/sdn/dns` | `system` | `true` | Create a new sdn dns object. |
| `DELETE` | `/cluster/sdn/dns/{dns}` | `destructive` | `true` | Delete sdn dns object configuration. |
| `GET` | `/cluster/sdn/dns/{dns}` | `read` | `true` | Read sdn dns configuration. |
| `PUT` | `/cluster/sdn/dns/{dns}` | `system` | `true` | Update sdn dns object configuration. |
| `GET` | `/cluster/sdn/dry-run` | `read` | `true` | Dry-run the SDN apply action and return the difference between the current configuration and the pending configuration |
| `GET` | `/cluster/sdn/fabrics` | `read` | `true` | SDN Fabrics Index |
| `GET` | `/cluster/sdn/fabrics/all` | `read` | `true` | SDN Fabrics Index |
| `GET` | `/cluster/sdn/fabrics/fabric` | `read` | `true` | SDN Fabrics Index |
| `POST` | `/cluster/sdn/fabrics/fabric` | `system` | `true` | Add a fabric |
| `DELETE` | `/cluster/sdn/fabrics/fabric/{id}` | `destructive` | `true` | Add a fabric |
| `GET` | `/cluster/sdn/fabrics/fabric/{id}` | `read` | `true` | Update a fabric |
| `PUT` | `/cluster/sdn/fabrics/fabric/{id}` | `system` | `true` | Update a fabric |
| `GET` | `/cluster/sdn/fabrics/node` | `read` | `true` | SDN Fabrics Index |
| `GET` | `/cluster/sdn/fabrics/node/{fabric_id}` | `read` | `true` | SDN Fabrics Index |
| `POST` | `/cluster/sdn/fabrics/node/{fabric_id}` | `system` | `true` | Add a node |
| `DELETE` | `/cluster/sdn/fabrics/node/{fabric_id}/{node_id}` | `destructive` | `true` | Add a node |
| `GET` | `/cluster/sdn/fabrics/node/{fabric_id}/{node_id}` | `read` | `true` | Get a node |
| `PUT` | `/cluster/sdn/fabrics/node/{fabric_id}/{node_id}` | `system` | `true` | Update a node |
| `GET` | `/cluster/sdn/ipams` | `read` | `true` | SDN ipams index. |
| `POST` | `/cluster/sdn/ipams` | `system` | `true` | Create a new sdn ipam object. |
| `DELETE` | `/cluster/sdn/ipams/{ipam}` | `destructive` | `true` | Delete sdn ipam object configuration. |
| `GET` | `/cluster/sdn/ipams/{ipam}` | `read` | `true` | Read sdn ipam configuration. |
| `PUT` | `/cluster/sdn/ipams/{ipam}` | `system` | `true` | Update sdn ipam object configuration. |
| `GET` | `/cluster/sdn/ipams/{ipam}/status` | `read` | `true` | List PVE IPAM Entries |
| `DELETE` | `/cluster/sdn/lock` | `destructive` | `true` | Release global lock for SDN configuration |
| `POST` | `/cluster/sdn/lock` | `system` | `true` | Acquire global lock for SDN configuration |
| `GET` | `/cluster/sdn/prefix-lists` | `read` | `true` | List Prefix Lists |
| `POST` | `/cluster/sdn/prefix-lists` | `system` | `true` | Create Prefix List |
| `DELETE` | `/cluster/sdn/prefix-lists/{id}` | `destructive` | `true` | Delete Prefix List |
| `GET` | `/cluster/sdn/prefix-lists/{id}` | `read` | `true` | Get Prefix List |
| `PUT` | `/cluster/sdn/prefix-lists/{id}` | `system` | `true` | Update Prefix List |
| `GET` | `/cluster/sdn/prefix-lists/{id}/entries` | `read` | `true` | List Prefix List Entries |
| `POST` | `/cluster/sdn/prefix-lists/{id}/entries` | `system` | `true` | Create Prefix List Entry |
| `DELETE` | `/cluster/sdn/prefix-lists/{id}/entries/{url_seq}` | `destructive` | `true` | Delete Prefix List Entry |
| `GET` | `/cluster/sdn/prefix-lists/{id}/entries/{url_seq}` | `read` | `true` | Get Prefix List Entry |
| `PUT` | `/cluster/sdn/prefix-lists/{id}/entries/{url_seq}` | `system` | `true` | Update Prefix List Entry |
| `POST` | `/cluster/sdn/rollback` | `system` | `true` | Rollback pending changes to SDN configuration |
| `GET` | `/cluster/sdn/route-maps` | `read` | `true` | List Route Maps |
| `GET` | `/cluster/sdn/route-maps/entries` | `read` | `true` | Lists all route map entries. |
| `POST` | `/cluster/sdn/route-maps/entries` | `system` | `true` | Create Route Map entry |
| `GET` | `/cluster/sdn/route-maps/entries/{route-map-id}` | `read` | `true` | List all entries for a given Route Map |
| `DELETE` | `/cluster/sdn/route-maps/entries/{route-map-id}/entry/{order}` | `destructive` | `true` | Delete Route Map Entry |
| `GET` | `/cluster/sdn/route-maps/entries/{route-map-id}/entry/{order}` | `read` | `true` | Get Route Map Entry |
| `PUT` | `/cluster/sdn/route-maps/entries/{route-map-id}/entry/{order}` | `system` | `true` | Update Route Map Entry |
| `GET` | `/cluster/sdn/vnets` | `read` | `true` | SDN vnets index. |
| `POST` | `/cluster/sdn/vnets` | `system` | `true` | Create a new sdn vnet object. |
| `DELETE` | `/cluster/sdn/vnets/{vnet}` | `destructive` | `true` | Delete sdn vnet object configuration. |
| `GET` | `/cluster/sdn/vnets/{vnet}` | `read` | `true` | Read sdn vnet configuration. |
| `PUT` | `/cluster/sdn/vnets/{vnet}` | `system` | `true` | Update sdn vnet object configuration. |
| `GET` | `/cluster/sdn/vnets/{vnet}/firewall` | `read` | `true` | Directory index. |
| `GET` | `/cluster/sdn/vnets/{vnet}/firewall/options` | `read` | `true` | Get vnet firewall options. |
| `PUT` | `/cluster/sdn/vnets/{vnet}/firewall/options` | `system` | `true` | Set Firewall options. |
| `GET` | `/cluster/sdn/vnets/{vnet}/firewall/rules` | `read` | `true` | List rules. |
| `POST` | `/cluster/sdn/vnets/{vnet}/firewall/rules` | `system` | `true` | Create new rule. |
| `DELETE` | `/cluster/sdn/vnets/{vnet}/firewall/rules/{pos}` | `destructive` | `true` | Delete rule. |
| `GET` | `/cluster/sdn/vnets/{vnet}/firewall/rules/{pos}` | `read` | `true` | Get single rule data. |
| `PUT` | `/cluster/sdn/vnets/{vnet}/firewall/rules/{pos}` | `system` | `true` | Modify rule data. |
| `DELETE` | `/cluster/sdn/vnets/{vnet}/ips` | `destructive` | `true` | Delete IP Mappings in a VNet |
| `POST` | `/cluster/sdn/vnets/{vnet}/ips` | `system` | `true` | Create IP Mapping in a VNet |
| `PUT` | `/cluster/sdn/vnets/{vnet}/ips` | `system` | `true` | Update IP Mapping in a VNet |
| `GET` | `/cluster/sdn/vnets/{vnet}/subnets` | `read` | `true` | SDN subnets index. |
| `POST` | `/cluster/sdn/vnets/{vnet}/subnets` | `system` | `true` | Create a new sdn subnet object. |
| `DELETE` | `/cluster/sdn/vnets/{vnet}/subnets/{subnet}` | `destructive` | `true` | Delete sdn subnet object configuration. |
| `GET` | `/cluster/sdn/vnets/{vnet}/subnets/{subnet}` | `read` | `true` | Read sdn subnet configuration. |
| `PUT` | `/cluster/sdn/vnets/{vnet}/subnets/{subnet}` | `system` | `true` | Update sdn subnet object configuration. |
| `GET` | `/cluster/sdn/zones` | `read` | `true` | SDN zones index. |
| `POST` | `/cluster/sdn/zones` | `system` | `true` | Create a new sdn zone object. |
| `DELETE` | `/cluster/sdn/zones/{zone}` | `destructive` | `true` | Delete sdn zone object configuration. |
| `GET` | `/cluster/sdn/zones/{zone}` | `read` | `true` | Read sdn zone configuration. |
| `PUT` | `/cluster/sdn/zones/{zone}` | `system` | `true` | Update sdn zone object configuration. |
| `GET` | `/nodes/{node}/sdn` | `read` | `true` | SDN index. |
| `GET` | `/nodes/{node}/sdn/fabrics/{fabric}` | `read` | `true` | Directory index for SDN fabric status. |
| `GET` | `/nodes/{node}/sdn/fabrics/{fabric}/interfaces` | `read` | `true` | Get all interfaces for a fabric. |
| `GET` | `/nodes/{node}/sdn/fabrics/{fabric}/neighbors` | `read` | `true` | Get all neighbors for a fabric. |
| `GET` | `/nodes/{node}/sdn/fabrics/{fabric}/routes` | `read` | `true` | Get all routes for a fabric. |
| `GET` | `/nodes/{node}/sdn/vnets/{vnet}` | `read` | `true` |  |
| `GET` | `/nodes/{node}/sdn/vnets/{vnet}/mac-vrf` | `read` | `true` | Get the MAC VRF for a VNet in an EVPN zone. |
| `GET` | `/nodes/{node}/sdn/zones` | `read` | `true` | Get status for all zones. |
| `GET` | `/nodes/{node}/sdn/zones/{zone}` | `read` | `true` | Directory index for SDN zone status. |
| `GET` | `/nodes/{node}/sdn/zones/{zone}/bridges` | `read` | `true` | Get a list of all bridges (vnets) that are part of a zone, as well as the ports that are members of that bridge. |
| `GET` | `/nodes/{node}/sdn/zones/{zone}/content` | `read` | `true` | List zone content. |
| `GET` | `/nodes/{node}/sdn/zones/{zone}/ip-vrf` | `read` | `true` | Get the IP VRF of an EVPN zone. |

### `storage`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/nodes/{node}/storage` | `read` | `true` | Get status for all datastores. |
| `GET` | `/nodes/{node}/storage/{storage}` | `read` | `true` |  |
| `GET` | `/nodes/{node}/storage/{storage}/content` | `read` | `true` | List storage content. |
| `POST` | `/nodes/{node}/storage/{storage}/content` | `create` | `true` | Allocate disk images. |
| `DELETE` | `/nodes/{node}/storage/{storage}/content/{volume}` | `destructive` | `true` | Delete volume |
| `GET` | `/nodes/{node}/storage/{storage}/content/{volume}` | `read` | `true` | Get volume attributes |
| `POST` | `/nodes/{node}/storage/{storage}/content/{volume}` | `create` | `true` | Copy a volume. This is experimental code - do not use. |
| `PUT` | `/nodes/{node}/storage/{storage}/content/{volume}` | `update` | `true` | Update volume attributes |
| `POST` | `/nodes/{node}/storage/{storage}/download-url` | `create` | `true` | Download templates, ISO images, OVAs and VM images by using an URL. |
| `GET` | `/nodes/{node}/storage/{storage}/file-restore/download` | `read` | `true` | Extract a file or directory (as zip archive) from a PBS backup. |
| `GET` | `/nodes/{node}/storage/{storage}/file-restore/list` | `read` | `true` | List files and directories for single file restore under the given path. |
| `GET` | `/nodes/{node}/storage/{storage}/identity` | `read` | `true` | Return identity information for this storage instance. |
| `GET` | `/nodes/{node}/storage/{storage}/import-metadata` | `read` | `true` | Get the base parameters for creating a guest which imports data from a foreign importable guest, like an ESXi VM |
| `POST` | `/nodes/{node}/storage/{storage}/oci-registry-pull` | `create` | `true` | Pull an OCI image from a registry. |
| `DELETE` | `/nodes/{node}/storage/{storage}/prunebackups` | `destructive` | `true` | Prune backups. Only those using the standard naming scheme are considered. |
| `GET` | `/nodes/{node}/storage/{storage}/prunebackups` | `read` | `true` | Get prune information for backups. NOTE: this is only a preview and might not be what a subsequent prune call does if backups are removed... |
| `GET` | `/nodes/{node}/storage/{storage}/rrd` | `read` | `true` | Read storage RRD statistics (returns PNG). |
| `GET` | `/nodes/{node}/storage/{storage}/rrddata` | `read` | `true` | Read storage RRD statistics. |
| `GET` | `/nodes/{node}/storage/{storage}/status` | `read` | `true` | Read storage status. |
| `POST` | `/nodes/{node}/storage/{storage}/upload` | `create` | `true` | Upload templates, ISO images, OVAs and VM images. |
| `GET` | `/storage` | `read` | `true` | Storage index. |
| `POST` | `/storage` | `create` | `true` | Create a new storage. |
| `DELETE` | `/storage/{storage}` | `destructive` | `true` | Delete storage configuration. |
| `GET` | `/storage/{storage}` | `read` | `true` | Read storage configuration. |
| `PUT` | `/storage/{storage}` | `update` | `true` | Update storage configuration. |

### `system`

| Method | Path | Risk | Token | Description |
|---|---|---|---|---|
| `GET` | `/version` | `read` | `true` | API version details, including some parts of the global datacenter config. |
