# Proxmox MCP 10/10 knowledge plan

The target is not memorization. The target is an implementation-grade knowledge base that can be verified against official docs and a live Proxmox system.

## Phase 1: Official API map

- [x] Fetch official API viewer schema.
- [x] Generate endpoint inventory.
- [ ] Classify every endpoint by domain.
- [ ] Classify every endpoint by risk.
- [ ] Identify which endpoints return `UPID`.
- [ ] Extract required and optional parameters for each endpoint.
- [ ] Extract permissions and `allowtoken` metadata.

## Phase 2: MCP tool contract

- [ ] Map endpoint groups to MCP tools.
- [ ] Decide which endpoints remain internal helper calls.
- [ ] Define input schemas for read-only core tools.
- [ ] Define write contract shared by mutating tools.
- [ ] Define normalized response and error shapes.

## Phase 3: Safety and dry-run

- [ ] Define operation classes for every tool.
- [ ] Define dry-run behavior for each mutating tool.
- [ ] Define hard blocks and override policy.
- [ ] Define audit log fields.
- [ ] Define redaction rules.

## Phase 4: Live Proxmox validation

- [ ] Cross-check core read endpoints with `pvesh` on the target node.
- [ ] Confirm API token auth against harmless endpoints.
- [ ] Confirm `UPID` status/log behavior with a harmless completed task.
- [ ] Validate permission errors are clean and redacted.

## Phase 5: Implementation readiness

- [ ] Choose final implementation language and repository layout.
- [ ] Create read-only MCP core.
- [ ] Add unit tests for safety and task polling.
- [ ] Add non-mutating live smoke script.
- [ ] Only then enable guarded admin writes.
