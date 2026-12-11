#!/usr/bin/env python3
"""Validate every skill in the repository."""

import re
import sys
from dataclasses import dataclass
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

FRONTMATTER_PATTERN = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FRONTMATTER_ALLOWED_KEYS = {"name", "description"}

SKILL_REFERENCE_PATTERN = re.compile(r"lyra-[a-z0-9]+(?:-[a-z0-9]+)*")
# Names that look like skills but are not.
IGNORED_SKILL_REFERENCES = {"lyra-fix-test-plan"}

# A mention of a reference file, like references/audio.md. Group 1 is anything
# written before "references/" (such as "./" or "skills/lyra-x/"), group 2 is
# the file name.
REFERENCE_FILE_PATTERN = re.compile(r"([\w./-]*?)(?<![\w.-])references/([\w.-]+\.md)")
# Allowed prefixes: none (the skill's own file), or "../<skill>/" (another skill's file).
REFERENCE_PREFIX_PATTERN = re.compile(r"(\.\./[\w-]+/)?")

# Hard limit from the Skills spec.
DESCRIPTION_MAX_LENGTH = 1024
# The Skills spec recommends ~100 tokens of metadata and under 5000 tokens of
# instructions. At roughly 4 characters per token, that is:
DESCRIPTION_RECOMMENDED_MAX_LENGTH = 400
INSTRUCTIONS_RECOMMENDED_MAX_LENGTH = 20000


@dataclass
class Skill:
    path: Path
    metadata: dict
    body: str

    @property
    def folder(self) -> str:
        return self.path.parent.name

    @property
    def references_dir(self) -> Path:
        return self.path.parent / "references"

    def reference_mentions(self) -> list[tuple[str, str]]:
        """Return (prefix, file name) for every references/*.md mentioned in the body."""
        return REFERENCE_FILE_PATTERN.findall(self.body)

    def referenced_files(self) -> list[tuple[str, Path]]:
        """Return (path as written, resolved path) for every reference mentioned with an allowed prefix."""
        return [
            (f"{prefix}references/{name}", (self.path.parent / prefix / "references" / name).resolve())
            for prefix, name in self.reference_mentions()
            if REFERENCE_PREFIX_PATTERN.fullmatch(prefix)
        ]


def load_skill(path: Path) -> tuple[Skill | None, str | None]:
    """Load one SKILL.md.

    Returns (skill, None) on success, or (None, error) if the frontmatter is
    missing, is not valid YAML, or is not a key: value mapping.
    """
    text = path.read_text(encoding="utf-8")
    match = FRONTMATTER_PATTERN.match(text)
    if not match:
        return None, "missing frontmatter (--- block at the top of the file)"
    try:
        metadata = yaml.safe_load(match.group(1))
    except yaml.YAMLError as error:
        return None, f"invalid YAML frontmatter: {str(error).splitlines()[0]}. Quote values that contain ': '"
    if not isinstance(metadata, dict):
        return None, "frontmatter must be a key: value mapping"
    return Skill(path, metadata, text[match.end():]), None


def load_skills() -> tuple[list[Skill], list[str]]:
    """Load every skill under skills/.

    Returns the skills that loaded, and "path: error" lines for folders
    without a SKILL.md and for files that could not be loaded.
    """
    skills, errors = [], []
    for folder in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        path = folder / "SKILL.md"
        if not path.is_file():
            errors.append(f"{folder.relative_to(REPO_ROOT)}: missing SKILL.md")
            continue
        skill, error = load_skill(path)
        if error:
            errors.append(f"{path.relative_to(REPO_ROOT)}: {error}")
        else:
            skills.append(skill)
    return skills, errors


def check_allowed_keys(skill: Skill) -> str | None:
    """Check the frontmatter has no keys other than FRONTMATTER_ALLOWED_KEYS."""
    extra = set(skill.metadata) - FRONTMATTER_ALLOWED_KEYS
    if extra:
        return f"unknown frontmatter keys: {', '.join(sorted(extra))}"
    return None


def check_name_matches_folder(skill: Skill) -> str | None:
    """Check the frontmatter name equals the skill's folder name."""
    name = skill.metadata.get("name")
    if name != skill.folder:
        return f"name {name!r} must match the folder name {skill.folder!r}"
    return None


def check_description(skill: Skill) -> str | None:
    """Check the description is a non-empty string within DESCRIPTION_MAX_LENGTH characters."""
    description = skill.metadata.get("description")
    if not isinstance(description, str) or not description.strip():
        return "description must be a non-empty string"
    if len(description) > DESCRIPTION_MAX_LENGTH:
        return f"description is {len(description)} characters, the limit is {DESCRIPTION_MAX_LENGTH}"
    return None


def check_skill_references(skill: Skill) -> str | None:
    """Check every lyra-* name mentioned in the file is an existing skill."""
    text = f"{skill.metadata.get('description')}\n{skill.body}"
    unknown = {
        name
        for name in SKILL_REFERENCE_PATTERN.findall(text)
        if name not in IGNORED_SKILL_REFERENCES and not (SKILLS_DIR / name / "SKILL.md").is_file()
    }
    if unknown:
        return f"references to skills that do not exist: {', '.join(sorted(unknown))}"
    return None


def check_reference_paths_relative(skill: Skill) -> str | None:
    """Check reference files are mentioned as references/<name>.md or ../<skill>/references/<name>.md."""
    bad = sorted({
        f"{prefix}references/{name}"
        for prefix, name in skill.reference_mentions()
        if not REFERENCE_PREFIX_PATTERN.fullmatch(prefix)
    })
    if bad:
        return (
            "reference paths must be references/<name>.md or ../<skill>/references/<name>.md: "
            f"{', '.join(bad)}"
        )
    return None


def check_references_exist(skill: Skill) -> str | None:
    """Check every reference file mentioned in the body exists."""
    missing = sorted({written for written, path in skill.referenced_files() if not path.is_file()})
    if missing:
        return f"references to files that do not exist: {', '.join(missing)}"
    return None


def mentioned_reference_files() -> set[Path]:
    """Return the resolved path of every reference file mentioned in any SKILL.md."""
    mentioned = set()
    for path in SKILLS_DIR.glob("*/SKILL.md"):
        skill, _ = load_skill(path)
        if skill:
            mentioned |= {resolved for _, resolved in skill.referenced_files()}
    return mentioned


def check_references_used(skill: Skill) -> str | None:
    """Check every .md file in the skill's references/ folder is mentioned in this or another SKILL.md."""
    mentioned = mentioned_reference_files()
    unused = sorted(
        f"references/{path.name}"
        for path in skill.references_dir.glob("*.md")
        if path.resolve() not in mentioned
    )
    if unused:
        return f"reference files not mentioned in any SKILL.md: {', '.join(unused)}"
    return None


def check_references_length(skill: Skill) -> str | None:
    """Check every .md file in the skill's references/ folder is at most INSTRUCTIONS_RECOMMENDED_MAX_LENGTH characters."""
    too_long = [
        f"references/{path.name} ({length})"
        for path in sorted(skill.references_dir.glob("*.md"))
        if (length := len(path.read_text(encoding="utf-8"))) > INSTRUCTIONS_RECOMMENDED_MAX_LENGTH
    ]
    if too_long:
        return f"reference files over the recommended limit of {INSTRUCTIONS_RECOMMENDED_MAX_LENGTH} characters: {', '.join(too_long)}"
    return None


def check_description_length(skill: Skill) -> str | None:
    """Check the description is at most DESCRIPTION_RECOMMENDED_MAX_LENGTH characters."""
    description = skill.metadata.get("description")
    if isinstance(description, str) and len(description) > DESCRIPTION_RECOMMENDED_MAX_LENGTH:
        return f"description is {len(description)} characters, the recommended limit is {DESCRIPTION_RECOMMENDED_MAX_LENGTH}"
    return None


def check_instructions_length(skill: Skill) -> str | None:
    """Check the body after the frontmatter is at most INSTRUCTIONS_RECOMMENDED_MAX_LENGTH characters."""
    length = len(skill.body)
    if length > INSTRUCTIONS_RECOMMENDED_MAX_LENGTH:
        return f"instructions are {length} characters, the recommended limit is {INSTRUCTIONS_RECOMMENDED_MAX_LENGTH}"
    return None


CHECKS_WARNING = [
    check_description_length,
    check_instructions_length,
    check_references_length,
]

CHECKS_FAIL = [
    check_allowed_keys,
    check_name_matches_folder,
    check_description,
    check_skill_references,
    check_reference_paths_relative,
    check_references_exist,
    check_references_used,
]


def main() -> int:
    skills, errors = load_skills()
    for skill in skills:
        for check in CHECKS_WARNING:
            if message := check(skill):
                print(f"{skill.path.relative_to(REPO_ROOT)}: warning: {message}")
        for check in CHECKS_FAIL:
            if message := check(skill):
                errors.append(f"{skill.path.relative_to(REPO_ROOT)}: {message}")
    for error in errors:
        print(error)
    if errors:
        return 1
    print(f"OK: {len(skills)} skills valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
