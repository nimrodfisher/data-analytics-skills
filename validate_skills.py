#!/usr/bin/env python3
"""
Validate every skill in the repository.

Errors (exit 1):
- SKILL.md missing, or frontmatter without `name` / `description`
- `name` is not kebab-case or does not equal the skill's folder name
- description empty or over 1024 characters (Agent Skills limit)
- a required `##` section is missing
- a referenced file (scripts/, references/, assets/) does not exist
- a `--flag` shown next to a script in SKILL.md is not defined in that script

Warnings (reported, do not fail):
- no `## Common traps` section (house standard)
- description under 100 characters (too thin to trigger reliably)
- SKILL.md over 80 lines (keep depth in references/)

Usage: python validate_skills.py [--strict]   (--strict also fails on warnings)
"""

import re
import sys
from pathlib import Path

BASE_PATH = Path(__file__).resolve().parent
REQUIRED_SECTIONS = ["When to use", "Process", "Inputs the skill needs", "Output"]
MAX_DESC, MIN_DESC, MAX_LINES = 1024, 100, 80
FILE_REF = re.compile(r"(?<![\w/])((?:scripts|references|assets)/[\w./-]*\w\.\w+)")
SCRIPT_CMD = re.compile(r"scripts/([\w-]+\.py)")
FLAG = re.compile(r"(?<![\w-])(--[a-z][\w-]*)")


def parse_frontmatter(content):
    m = re.match(r"---\r?\n(.*?)\r?\n---", content, re.DOTALL)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith((" ", "\t")):
            fields[key.strip()] = value.strip().strip("\"'")
    return fields


def validate_skill(skill_path):
    """Return (errors, warnings) for one skill folder."""
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        return ["SKILL.md not found"], []
    content = skill_md.read_text(encoding="utf-8-sig", errors="replace")
    errors, warnings = [], []

    fm = parse_frontmatter(content)
    if fm is None:
        return ["missing or invalid YAML frontmatter"], []
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not name:
        errors.append("frontmatter: missing 'name'")
    elif name != skill_path.name:
        errors.append(f"frontmatter: name '{name}' != folder '{skill_path.name}'")
    elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        errors.append(f"frontmatter: name '{name}' must be kebab-case, max 64 chars")
    if not desc:
        errors.append("frontmatter: missing 'description'")
    elif len(desc) > MAX_DESC:
        errors.append(f"description is {len(desc)} chars (max {MAX_DESC})")
    elif len(desc) < MIN_DESC:
        warnings.append(f"description is only {len(desc)} chars: add what it does and trigger phrases")

    headings = set(re.findall(r"^##\s+(.+?)\s*$", content, re.MULTILINE))
    missing = [s for s in REQUIRED_SECTIONS if s not in headings]
    if missing:
        errors.append(f"missing sections: {', '.join(missing)}")
    if "Common traps" not in headings:
        warnings.append("no '## Common traps' section")

    for ref in sorted(set(FILE_REF.findall(content))):
        if not (skill_path / ref).exists():
            errors.append(f"referenced file not found: {ref}")

    for line in content.splitlines():
        for script in SCRIPT_CMD.findall(line):
            path = skill_path / "scripts" / script
            if not path.exists():
                continue  # already reported as a missing file
            source = path.read_text(encoding="utf-8", errors="replace")
            for flag in FLAG.findall(line):
                if f"'{flag}'" not in source and f'"{flag}"' not in source:
                    errors.append(f"{script} has no flag {flag}")

    n_lines = content.count("\n") + 1
    if n_lines > MAX_LINES:
        warnings.append(f"SKILL.md is {n_lines} lines (aim for under {MAX_LINES})")
    return errors, warnings


def main():
    strict = "--strict" in sys.argv
    print("🔍 Validating Data Analytics Skills Repository")
    total = failed = n_warn = 0
    categories = sorted(d for d in BASE_PATH.iterdir() if d.is_dir() and d.name[:2].isdigit())
    for category in categories:
        print(f"\n📁 {category.name}\n" + "-" * 60)
        for skill in sorted(d for d in category.iterdir() if d.is_dir()):
            total += 1
            errors, warnings = validate_skill(skill)
            n_warn += len(warnings)
            bad = errors or (strict and warnings)
            failed += bool(bad)
            print(f"  {'✗' if bad else '✓'} {skill.name}")
            for msg in errors:
                print(f"      ERROR  {msg}")
            for msg in warnings:
                print(f"      WARN   {msg}")

    print("\n" + "=" * 60)
    print(f"📊 {total} skills · {total - failed} valid · {failed} failed · {n_warn} warnings")
    if failed:
        print("❌ Fix the errors above.")
        return 1
    print("✅ All skills validated successfully!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
