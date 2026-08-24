#!/usr/bin/env python3
"""Validate the structure and independence of a generated illustration skill."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


REQUIRED = (
    "SKILL.md",
    "agents/openai.yaml",
    "references/ip-dna.md",
    "references/style-dna.md",
    "references/content-mapping.md",
    "references/annotation-system.md",
    "references/pose-and-anatomy.md",
    "references/composition-patterns.md",
    "references/prompt-template.md",
    "references/qa-checklist.md",
)
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*-illustrations$")


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    if not root.is_dir():
        return [f"not a directory: {root}"]
    for relative in REQUIRED:
        path = root / relative
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"missing or empty: {relative}")

    references = list((root / "assets").glob("ip-reference.*"))
    reference_dir = root / "assets" / "ip-reference"
    if reference_dir.is_dir():
        references.extend(path for path in reference_dir.iterdir() if path.is_file())
    if not references:
        errors.append("missing character reference asset")

    skill_file = root / "SKILL.md"
    if skill_file.is_file():
        text = skill_file.read_text(encoding="utf-8")
        frontmatter = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
        if not frontmatter:
            errors.append("SKILL.md has invalid frontmatter")
        else:
            name_match = re.search(r"^name:\s*(.+)$", frontmatter.group(1), re.MULTILINE)
            description_match = re.search(r"^description:\s*(.+)$", frontmatter.group(1), re.MULTILINE)
            if not name_match or not SKILL_NAME_RE.fullmatch(name_match.group(1).strip()):
                errors.append("invalid generated skill name")
            if not description_match or not description_match.group(1).strip():
                errors.append("missing generated skill description")
        for relative in REQUIRED[2:]:
            if relative not in text:
                errors.append(f"SKILL.md does not reference {relative}")

    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".md", ".yaml", ".yml", ".json", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8")
        if "{{" in text or "}}" in text:
            errors.append(f"unresolved template token: {path.relative_to(root)}")
        lowered = text.lower()
        if "smile-ipchuangjian" in lowered or "illustration-skill-template" in lowered:
            errors.append(f"builder dependency leaked into {path.relative_to(root)}")
    return sorted(set(errors))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill_dir", type=Path)
    args = parser.parse_args()
    errors = validate(args.skill_dir.expanduser().resolve())
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: {args.skill_dir.expanduser().resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
