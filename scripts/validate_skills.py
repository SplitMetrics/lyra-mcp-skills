#!/usr/bin/env python3
"""Validate every skill and plugin manifest in the repository."""

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".mcp.json",
]
ALLOWED_KEYS = {"name", "description"}
MAX_DESCRIPTION = 1024
# Names that look like skills but are not.
NON_SKILL_NAMES = {"lyra-fix-test-plan"}
SKILL_NAME = re.compile(r"lyra-[a-z0-9]+(?:-[a-z0-9]+)*")
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)


def check_skill(path: Path, skill_names: set[str]) -> list[str]:
    errors = []
    folder = path.parent.name
    text = path.read_text(encoding="utf-8")

    match = FRONTMATTER.match(text)
    if not match:
        return ["missing frontmatter (--- block at the top of the file)"]
    try:
        meta = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        return [f"invalid YAML frontmatter: {str(error).splitlines()[0]}. Quote values that contain ': '"]
    if not isinstance(meta, dict):
        return ["frontmatter must be a key: value mapping"]

    extra = set(meta) - ALLOWED_KEYS
    if extra:
        errors.append(f"unknown frontmatter keys: {', '.join(sorted(extra))}")
    if meta.get("name") != folder:
        errors.append(f"name {meta.get('name')!r} must match the folder name {folder!r}")
    description = meta.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("description must be a non-empty string")
    elif len(description) > MAX_DESCRIPTION:
        errors.append(f"description is {len(description)} characters, the limit is {MAX_DESCRIPTION}")

    unknown = {n for n in SKILL_NAME.findall(text) if n not in skill_names | NON_SKILL_NAMES}
    if unknown:
        errors.append(f"references to skills that do not exist: {', '.join(sorted(unknown))}")
    return errors


def main() -> int:
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    skill_names = {p.parent.name for p in skill_files}
    failed = False

    for path in skill_files:
        for error in check_skill(path, skill_names):
            failed = True
            print(f"{path.relative_to(ROOT)}: {error}")

    for folder in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        if not (folder / "SKILL.md").is_file():
            failed = True
            print(f"{folder.relative_to(ROOT)}: missing SKILL.md")

    for name in MANIFESTS:
        path = ROOT / name
        if not path.is_file():
            continue
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            failed = True
            print(f"{name}: invalid JSON: {error}")

    if failed:
        return 1
    print(f"OK: {len(skill_files)} skills valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
