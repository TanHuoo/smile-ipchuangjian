#!/usr/bin/env python3
"""Create an independent illustration skill from a confirmed JSON specification."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path


SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*-illustrations$")
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp"}
ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "assets" / "illustration-skill-template"

IP_FIELDS = (
    "character_definition", "appearance", "body_proportion", "face",
    "hair_head_feature", "clothing", "colors", "personality",
    "signature_features", "common_actions", "role_in_illustrations",
    "must_preserve", "forbidden_changes",
)
STYLE_FIELDS = (
    "canvas_aspect_ratio", "background", "line_style", "rendering",
    "color_palette", "spacing", "composition_density",
    "typography_annotation", "texture", "lighting", "visual_mood",
    "must", "avoid",
)


def fail(message: str) -> None:
    raise ValueError(message)


def require_text(value: object, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        fail(f"{label} must be a non-empty string")
    return value.strip()


def require_list(value: object, label: str) -> list[str]:
    if not isinstance(value, list) or not value:
        fail(f"{label} must be a non-empty list")
    result = [require_text(item, f"{label} item") for item in value]
    return result


def validate_spec(spec: dict) -> None:
    for key in ("skill_name", "display_name", "character_name", "source_mode"):
        require_text(spec.get(key), key)
    name = spec["skill_name"]
    if len(name) > 64 or not SKILL_NAME_RE.fullmatch(name):
        fail("skill_name must be <=64 chars, kebab-case, and end in -illustrations")
    if spec["source_mode"] not in {"existing", "references", "scratch"}:
        fail("source_mode must be existing, references, or scratch")

    images = require_list(spec.get("reference_images"), "reference_images")
    if not 1 <= len(images) <= 5:
        fail("reference_images must contain 1-5 paths")
    for raw in images:
        path = Path(raw).expanduser()
        if not path.is_absolute() or not path.is_file():
            fail(f"reference image must be an existing absolute file: {raw}")
        if path.suffix.lower() not in IMAGE_SUFFIXES or path.stat().st_size == 0:
            fail(f"unsupported or empty reference image: {raw}")

    character_sheet = spec.get("character_sheet")
    if character_sheet is not None:
        raw_sheet = require_text(character_sheet, "character_sheet")
        sheet = Path(raw_sheet).expanduser()
        if not sheet.is_absolute() or not sheet.is_file():
            fail(f"character_sheet must be an existing absolute file: {raw_sheet}")
        if sheet.suffix.lower() not in IMAGE_SUFFIXES or sheet.stat().st_size == 0:
            fail(f"unsupported or empty character_sheet: {raw_sheet}")

    ip = spec.get("ip")
    style = spec.get("style")
    if not isinstance(ip, dict) or not isinstance(style, dict):
        fail("ip and style must be objects")
    for field in IP_FIELDS:
        (require_list if field in {"signature_features", "common_actions", "must_preserve", "forbidden_changes"} else require_text)(ip.get(field), f"ip.{field}")
    for field in STYLE_FIELDS:
        (require_list if field in {"must", "avoid"} else require_text)(style.get(field), f"style.{field}")


def bullets(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def build_ip_dna(spec: dict) -> str:
    ip = spec["ip"]
    return f"""# IP DNA — {spec['character_name']}

## Character Definition

{ip['character_definition']}

## Appearance

{ip['appearance']}

## Body Proportion

{ip['body_proportion']}

## Face

{ip['face']}

## Hair / Head Feature

{ip['hair_head_feature']}

## Clothing

{ip['clothing']}

## Colors

{ip['colors']}

## Personality

{ip['personality']}

## Signature Features

{bullets(ip['signature_features'])}

## Common Actions

{bullets(ip['common_actions'])}

## Role in Illustrations

{ip['role_in_illustrations']}

The character must participate in the concept's indispensable action. If removing the character leaves the visual metaphor intact, redesign the composition.

## Must Preserve

{bullets(ip['must_preserve'])}

## Forbidden Changes

{bullets(ip['forbidden_changes'])}
"""


def build_style_dna(spec: dict) -> str:
    style = spec["style"]
    labels = (
        ("Canvas / Aspect Ratio", "canvas_aspect_ratio"),
        ("Background", "background"),
        ("Line Style", "line_style"),
        ("Rendering", "rendering"),
        ("Color Palette", "color_palette"),
        ("Spacing", "spacing"),
        ("Composition Density", "composition_density"),
        ("Typography / Annotation", "typography_annotation"),
        ("Texture", "texture"),
        ("Lighting", "lighting"),
        ("Visual Mood", "visual_mood"),
    )
    sections = ["# Style DNA"]
    for title, key in labels:
        sections.extend([f"## {title}", style[key]])
    sections.extend(["## Must", bullets(style["must"]), "## Avoid", bullets(style["avoid"])])
    return "\n\n".join(sections) + "\n"


def copy_template(destination: Path, replacements: dict[str, str]) -> None:
    for source in TEMPLATE.rglob("*"):
        if source.is_dir():
            continue
        relative = source.relative_to(TEMPLATE)
        output_name = relative.name.removesuffix(".tmpl")
        target = destination / relative.parent / output_name
        target.parent.mkdir(parents=True, exist_ok=True)
        text = source.read_text(encoding="utf-8")
        for token, value in replacements.items():
            text = text.replace("{{" + token + "}}", value)
        if "{{" in text or "}}" in text:
            fail(f"unresolved template token in {source}")
        target.write_text(text, encoding="utf-8")


def copy_reference_images(raw_images: list[str], assets: Path) -> None:
    sources = [Path(raw).expanduser().resolve() for raw in raw_images]
    if len(sources) == 1:
        shutil.copy2(sources[0], assets / f"ip-reference{sources[0].suffix.lower()}")
        return
    target_dir = assets / "ip-reference"
    target_dir.mkdir(parents=True)
    for index, source in enumerate(sources, 1):
        safe_stem = re.sub(r"[^a-zA-Z0-9_-]+", "-", source.stem).strip("-") or "reference"
        shutil.copy2(source, target_dir / f"{index:02d}-{safe_stem}{source.suffix.lower()}")


def copy_character_sheet(raw_sheet: str | None, assets: Path) -> None:
    if raw_sheet is None:
        return
    source = Path(raw_sheet).expanduser().resolve()
    shutil.copy2(source, assets / f"character-sheet{source.suffix.lower()}")


def create_skill(spec: dict, output_parent: Path) -> Path:
    validate_spec(spec)
    output_parent.mkdir(parents=True, exist_ok=True)
    destination = output_parent / spec["skill_name"]
    if destination.exists():
        fail(f"destination already exists; refusing to overwrite: {destination}")

    temporary = Path(tempfile.mkdtemp(prefix=f".{spec['skill_name']}-", dir=output_parent))
    try:
        replacements = {
            "SKILL_NAME": spec["skill_name"],
            "DISPLAY_NAME": spec["display_name"],
            "CHARACTER_NAME": spec["character_name"],
        }
        copy_template(temporary, replacements)
        references = temporary / "references"
        references.mkdir(parents=True, exist_ok=True)
        (references / "ip-dna.md").write_text(build_ip_dna(spec), encoding="utf-8")
        (references / "style-dna.md").write_text(build_style_dna(spec), encoding="utf-8")
        assets = temporary / "assets"
        assets.mkdir(parents=True, exist_ok=True)
        copy_reference_images(spec["reference_images"], assets)
        copy_character_sheet(spec.get("character_sheet"), assets)
        temporary.rename(destination)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", required=True, type=Path, help="UTF-8 JSON specification")
    parser.add_argument("--output-parent", required=True, type=Path, help="Parent directory for the generated skill")
    args = parser.parse_args()
    try:
        spec = json.loads(args.spec.expanduser().read_text(encoding="utf-8"))
        if not isinstance(spec, dict):
            fail("spec root must be a JSON object")
        result = create_skill(spec, args.output_parent.expanduser().resolve())
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
