#!/usr/bin/env python3
"""Validate every plugin manifest in the repository."""

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

PLUGIN_MANIFEST_PATHS = [
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".mcp.json",
]


def check_manifest_json(name: str) -> str | None:
    """Check the manifest is valid JSON. A manifest that does not exist is skipped."""
    path = REPO_ROOT / name
    if not path.is_file():
        return None
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        return f"invalid JSON: {error}"
    return None


def main() -> int:
    errors = []
    for name in PLUGIN_MANIFEST_PATHS:
        error = check_manifest_json(name)
        if error:
            errors.append(f"{name}: {error}")
    for error in errors:
        print(error)
    if errors:
        return 1
    print("OK: plugin manifests valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
