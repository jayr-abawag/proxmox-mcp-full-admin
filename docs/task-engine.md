# Task engine design

## Why tasks matter

Proxmox returns `UPID` task IDs for many asynchronous operations. The MCP must separate "request accepted" from "operation completed".

## Task response contract

Mutating tools should return a normalized shape:

```json
{
  "submitted": true,
  "upid": "UPID:pve:...",
  "node": "pve",
  "operation": "qemu_start",
  "target": { "type": "qemu", "vmid": 201 },
  "waited": true,
  "status": "stopped",
  "exitstatus": "OK",
  "log_tail": []
}
```

If `wait` is false or timeout is reached:

```json
{
  "submitted": true,
  "upid": "UPID:pve:...",
  "waited": false,
  "next_step": "Call get_task_status or wait_task with this UPID."
}
```

## Polling behavior

Default polling strategy:

- initial delay: 1s;
- interval: 2s with modest backoff;
- default timeout: 120s for normal operations;
- longer timeout: clone, backup, restore, migration, storage upload/download;
- always fetch task log tail on failure.

## UPID parsing

UPIDs include node and process metadata. The MCP should still require or infer `node` safely. If a tool receives only `upid`, it should parse the node when possible and fall back to cluster task search if necessary.

## Cancellation

`cancel_task` is a control/destructive operation. Some Proxmox tasks cannot be safely cancelled. The tool should:

1. read task status;
2. report task type and target;
3. require confirmation;
4. call the task stop endpoint only when supported;
5. re-read status and log tail.
