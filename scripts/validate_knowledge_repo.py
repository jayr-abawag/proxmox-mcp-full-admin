#!/usr/bin/env python3
"""Static validation for the Proxmox MCP knowledge repository."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "SECURITY.md",
    "NOTICE.md",
    "docs/README.md",
    "docs/proxmox-api-overview.md",
    "docs/safety-model.md",
    "docs/tool-taxonomy.md",
    "docs/task-engine.md",
    "docs/permissions-model.md",
    "docs/implementation-blueprint.md",
    "docs/testing-strategy.md",
    "docs/research/10-10-knowledge-plan.md",
    "docs/generated/endpoint-inventory.md",
    "data/proxmox-api-endpoints.json",
]
SECRET_PATTERNS = [
    re.compile("PVEAPI" + r"Token=[^\s]+=[^\s]+"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"),
    re.compile(r"glpat-[A-Za-z0-9_\-]{20,}"),
]


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    missing = [p for p in REQUIRED_FILES if not (ROOT / p).exists()]
    if missing:
        fail("missing required files: " + ", ".join(missing))

    data = json.loads((ROOT / "data/proxmox-api-endpoints.json").read_text(encoding="utf-8"))
    endpoints = data.get("endpoints") or []
    if data.get("endpoint_count") != len(endpoints):
        fail("endpoint_count does not match endpoints length")
    if len(endpoints) < 500:
        fail(f"endpoint inventory unexpectedly small: {len(endpoints)}")
    methods = {e.get("method") for e in endpoints}
    for method in ["GET", "POST", "PUT", "DELETE"]:
        if method not in methods:
            fail(f"missing method in endpoint inventory: {method}")
    domains = {e.get("domain") for e in endpoints}
    for domain in ["qemu", "lxc", "storage", "access", "cluster", "node"]:
        if domain not in domains:
            fail(f"missing expected domain in endpoint inventory: {domain}")

    for path in ROOT.rglob("*"):
        if path.is_dir() or ".git" in path.parts or path == Path(__file__).resolve():
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                fail(f"secret-like pattern in {path.relative_to(ROOT)}")

    print("knowledge repo validation passed")
    print(f"endpoints={len(endpoints)} domains={len(domains)} methods={sorted(methods)}")


if __name__ == "__main__":
    main()
