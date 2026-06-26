#!/usr/bin/env python3
"""Fetch and normalize the official Proxmox VE API viewer schema."""

from __future__ import annotations

import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DOCS_GENERATED = ROOT / "docs" / "generated"
API_SCHEMA_URL = "https://pve.proxmox.com/pve-docs/api-viewer/apidoc.js"
API_VIEWER_URL = "https://pve.proxmox.com/pve-docs/api-viewer/"
API_WIKI_URL = "https://pve.proxmox.com/wiki/Proxmox_VE_API"


def fetch(url: str) -> str:
    req = Request(url, headers={"User-Agent": "proxmox-mcp-full-admin knowledge refresh"})
    with urlopen(req, timeout=45) as response:
        return response.read().decode("utf-8", errors="replace")


def extract_api_schema(js: str) -> list[dict[str, Any]]:
    marker = "const apiSchema = "
    start = js.index(marker) + len(marker)
    if js[start] != "[":
        raise ValueError("apiSchema did not start with '['")
    depth = 0
    in_string = False
    escaped = False
    for pos, ch in enumerate(js[start:], start=start):
        if in_string:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == '"':
                in_string = False
            continue
        if ch == '"':
            in_string = True
        elif ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                return json.loads(js[start : pos + 1])
    raise ValueError("could not find end of apiSchema array")


def classify_domain(path: str) -> str:
    if path.startswith("/nodes/{node}/qemu"):
        return "qemu"
    if path.startswith("/nodes/{node}/lxc"):
        return "lxc"
    if "/storage" in path:
        return "storage"
    if path.startswith("/cluster/sdn") or "/sdn" in path:
        return "sdn"
    if path.startswith("/access"):
        return "access"
    if "firewall" in path:
        return "firewall"
    if path.startswith("/cluster/ha"):
        return "ha"
    if path.startswith("/cluster/backup") or "vzdump" in path:
        return "backup"
    if path.startswith("/nodes"):
        return "node"
    if path.startswith("/cluster"):
        return "cluster"
    if path.startswith("/pools"):
        return "pools"
    if path.startswith("/version"):
        return "system"
    return path.strip("/").split("/", 1)[0] or "root"


def classify_risk(method: str, path: str, spec: dict[str, Any]) -> str:
    text = " ".join(str(spec.get(k, "")) for k in ["name", "description"]).lower()
    low_path = path.lower()
    if method == "GET":
        return "read"
    if method == "DELETE" or any(w in text for w in ["delete", "remove", "destroy"]):
        return "destructive"
    if any(w in low_path for w in ["/shutdown", "/reboot", "/reset", "/stop", "/suspend", "/resume", "/start"]):
        return "control"
    if any(w in low_path for w in ["/ticket", "/token", "/password", "/certificate", "/acme"]):
        return "secret"
    if any(w in low_path for w in ["/sdn", "/firewall", "/acl", "/access", "/config"]):
        return "system" if method in {"POST", "PUT"} and ("/sdn" in low_path or "/firewall" in low_path) else "update"
    if method == "POST":
        return "create"
    if method == "PUT":
        return "update"
    return "update"


def parameter_summary(spec: dict[str, Any]) -> tuple[list[str], list[str]]:
    params = ((spec.get("parameters") or {}).get("properties") or {})
    names = sorted(params.keys())
    required = sorted(k for k, v in params.items() if not v.get("optional"))
    return names, required


def permissions_summary(spec: dict[str, Any]) -> str:
    perms = spec.get("permissions")
    if not perms:
        return ""
    if isinstance(perms, str):
        return perms
    if isinstance(perms, dict):
        desc = perms.get("description")
        if desc:
            return str(desc)
        return json.dumps(perms, sort_keys=True)
    return str(perms)


def walk(nodes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    endpoints: list[dict[str, Any]] = []
    for node in nodes:
        path = node.get("path") or "/"
        info = node.get("info") or {}
        for method, spec in sorted(info.items()):
            parameter_names, required_parameters = parameter_summary(spec)
            returns = spec.get("returns") or {}
            endpoints.append(
                {
                    "method": method,
                    "path": path,
                    "name": spec.get("name"),
                    "description": spec.get("description"),
                    "domain": classify_domain(path),
                    "risk": classify_risk(method, path, spec),
                    "allowtoken": bool(spec.get("allowtoken")),
                    "protected": bool(spec.get("protected")),
                    "parameter_names": parameter_names,
                    "required_parameters": required_parameters,
                    "permissions": permissions_summary(spec),
                    "returns_type": returns.get("type"),
                }
            )
        endpoints.extend(walk(node.get("children") or []))
    return endpoints


def write_markdown(endpoints: list[dict[str, Any]], retrieved_at: str) -> None:
    by_domain: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for endpoint in endpoints:
        by_domain[endpoint["domain"]].append(endpoint)
    method_counts = Counter(e["method"] for e in endpoints)
    risk_counts = Counter(e["risk"] for e in endpoints)
    lines = [
        "# Generated Proxmox VE endpoint inventory",
        "",
        f"Generated at: `{retrieved_at}`",
        "",
        "Source: <https://pve.proxmox.com/pve-docs/api-viewer/apidoc.js>",
        "",
        f"Total method endpoints: **{len(endpoints)}**",
        "",
        "## Method counts",
        "",
        "| Method | Count |",
        "|---|---:|",
    ]
    for method, count in sorted(method_counts.items()):
        lines.append(f"| `{method}` | {count} |")
    lines += ["", "## Risk counts", "", "| Risk | Count |", "|---|---:|"]
    for risk, count in sorted(risk_counts.items()):
        lines.append(f"| `{risk}` | {count} |")
    lines += ["", "## Endpoints by domain", ""]
    for domain in sorted(by_domain):
        items = sorted(by_domain[domain], key=lambda e: (e["path"], e["method"]))
        lines += [f"### `{domain}`", "", "| Method | Path | Risk | Token | Description |", "|---|---|---|---|---|"]
        for e in items:
            desc = (e.get("description") or "").replace("|", "\\|").replace("\n", " ")
            if len(desc) > 140:
                desc = desc[:137] + "..."
            lines.append(f"| `{e['method']}` | `{e['path']}` | `{e['risk']}` | `{str(e['allowtoken']).lower()}` | {desc} |")
        lines.append("")
    (DOCS_GENERATED / "endpoint-inventory.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    DOCS_GENERATED.mkdir(parents=True, exist_ok=True)
    retrieved_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    js = fetch(API_SCHEMA_URL)
    schema = extract_api_schema(js)
    endpoints = sorted(walk(schema), key=lambda e: (e["domain"], e["path"], e["method"]))
    payload = {
        "retrieved_at": retrieved_at,
        "sources": {
            "api_schema": API_SCHEMA_URL,
            "api_viewer": API_VIEWER_URL,
            "api_wiki": API_WIKI_URL,
        },
        "endpoint_count": len(endpoints),
        "method_counts": dict(Counter(e["method"] for e in endpoints)),
        "risk_counts": dict(Counter(e["risk"] for e in endpoints)),
        "domain_counts": dict(Counter(e["domain"] for e in endpoints)),
        "endpoints": endpoints,
    }
    (DATA_DIR / "proxmox-api-endpoints.json").write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
    write_markdown(endpoints, retrieved_at)
    print(f"wrote {len(endpoints)} endpoints")


if __name__ == "__main__":
    main()
