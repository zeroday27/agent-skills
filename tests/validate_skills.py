#!/usr/bin/env python3
"""Validate Agent Skills in this repository against agentskills.io constraints."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def parse_frontmatter(text: str) -> dict[str, str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError("missing YAML frontmatter delimited by ---")

    data: dict[str, str] = {}
    key: str | None = None
    chunks: list[str] = []

    def commit() -> None:
        nonlocal key, chunks
        if key is None:
            return
        data[key] = " ".join(line.strip() for line in chunks if line.strip())
        key = None
        chunks = []

    for raw in match.group(1).splitlines():
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if raw.startswith("  ") or raw.startswith("\t"):
            if key is None:
                continue
            chunks.append(raw.strip().lstrip("> ").strip())
            continue
        if ":" in raw and not raw.startswith(" "):
            commit()
            left, right = raw.split(":", 1)
            key = left.strip()
            value = right.strip().strip('"').strip("'")
            if value == ">" or value == "|":
                chunks = []
            else:
                chunks = [value] if value else []
            continue
        if key is not None:
            chunks.append(raw.strip())
    commit()
    return data


def skill_dirs() -> list[Path]:
    if not SKILLS_ROOT.is_dir():
        return []
    dirs = sorted({path.parent for path in SKILLS_ROOT.rglob("SKILL.md")})
    return dirs


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    relative = skill_dir.relative_to(ROOT)
    folder_name = skill_dir.name

    text = skill_md.read_text(encoding="utf-8")
    try:
        meta = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{relative}: {exc}"]

    name = meta.get("name", "")
    description = meta.get("description", "")

    if not name:
        errors.append(f"{relative}: frontmatter missing name")
    else:
        if name != folder_name:
            errors.append(f"{relative}: name {name!r} does not match folder {folder_name!r}")
        if len(name) > 64:
            errors.append(f"{relative}: name longer than 64 characters")
        if not NAME_RE.fullmatch(name):
            errors.append(f"{relative}: name {name!r} must be lowercase alphanumeric + single hyphens")

    if not description:
        errors.append(f"{relative}: frontmatter missing description")
    elif len(description) > 1024:
        errors.append(f"{relative}: description longer than 1024 characters ({len(description)})")

    line_count = text.count("\n") + (0 if text.endswith("\n") else 1)
    if line_count > 500:
        errors.append(f"{relative}/SKILL.md has {line_count} lines (limit 500; move bulk to references/)")

    readme = skill_dir / "README.md"
    if not readme.is_file():
        errors.append(f"{relative}: missing README.md")

    return errors


def main() -> int:
    dirs = skill_dirs()
    if not dirs:
        print("No skills found under skills/", file=sys.stderr)
        return 1

    errors: list[str] = []
    for skill_dir in dirs:
        errors.extend(validate_skill(skill_dir))

    print(f"Checked {len(dirs)} skill(s)")
    if errors:
        print("FAILED")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK")
    for skill_dir in dirs:
        print(f"  - {skill_dir.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
