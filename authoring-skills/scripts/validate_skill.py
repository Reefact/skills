#!/usr/bin/env python3
"""Check a skill folder against the Agent Skills specification and Anthropic's authoring rules.

Usage: python3 validate_skill.py <skill-folder> [<skill-folder> ...]
Exit code: 0 when no error (warnings allowed), 1 when at least one error.
Only the standard library is needed.
"""
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")  # no leading/trailing/double hyphen
RESERVED = ("anthropic", "claude")
LINK_RE = re.compile(r"\]\(([^)#\s]+)")  # relative markdown link target, without anchor


def parse_frontmatter(text):
    """Return (fields, body, error). Handles `key: value`, quoted values and `>`/`|` blocks."""
    if not text.startswith("---"):
        return None, text, "SKILL.md must start with a '---' frontmatter block"
    parts = text.split("\n---", 1)
    if len(parts) < 2:
        return None, text, "frontmatter is not closed by '---'"
    head, body = parts[0][3:].strip("\n"), parts[1].split("\n", 1)[-1]
    fields, key, buf, block = {}, None, [], False
    for line in head.splitlines():
        m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if m and not line.startswith(" "):
            if key:
                fields[key] = " ".join(buf).strip()
            key, val = m.group(1), m.group(2)
            block = val in (">", "|", ">-", "|-")
            buf = [] if block else [val.strip().strip("\"'")]
        elif key:
            buf.append(line.strip())
    if key:
        fields[key] = " ".join(buf).strip()
    return fields, body, None


def check(folder):
    errors, warnings = [], []
    folder = Path(folder).resolve()
    skill_md = folder / "SKILL.md"
    if not skill_md.is_file():
        return [f"{folder}: SKILL.md not found"], []
    text = skill_md.read_text(encoding="utf-8")
    fields, body, err = parse_frontmatter(text)
    if err:
        return [err], []

    name, desc = fields.get("name", ""), fields.get("description", "")
    if not name:
        errors.append("name is missing")
    else:
        if len(name) > 64:
            errors.append(f"name is {len(name)} characters (max 64)")
        if not NAME_RE.match(name):
            errors.append("name must be lowercase letters, digits and single hyphens, not starting or ending with a hyphen")
        if name != folder.name:
            errors.append(f"name '{name}' must match the folder name '{folder.name}'")
        if any(r in name for r in RESERVED):
            errors.append(f"name must not contain a reserved word ({', '.join(RESERVED)})")
    if not desc:
        errors.append("description is missing or empty")
    else:
        if len(desc) > 1024:
            errors.append(f"description is {len(desc)} characters (max 1024)")
        if re.search(r"<[^>]+>", desc):
            errors.append("description must not contain XML tags")
        if re.match(r"(?i)^(i |you |we |my )", desc) or re.search(r"(?i)\b(i can|you can use)\b", desc):
            warnings.append("description should be in the third person")
        if not re.search(r"(?i)\buse (it |this )?(when|for|whenever)|\bwhen\b|\btrigger", desc):
            warnings.append("description should say when to use the skill")
        if len(desc) > 500:
            warnings.append(f"description is {len(desc)} characters: long descriptions get truncated when many skills are installed")
    for field in fields:
        if field not in ("name", "description", "license", "compatibility", "metadata", "allowed-tools"):
            warnings.append(f"frontmatter field '{field}' is not in the specification")
    if len(fields.get("compatibility", "")) > 500:
        errors.append("compatibility is longer than 500 characters")

    lines = len(body.splitlines())
    if lines > 500:
        errors.append(f"SKILL.md body has {lines} lines (max 500): move detail to references/")
    elif lines > 400:
        warnings.append(f"SKILL.md body has {lines} lines: approaching the 500-line limit")

    if "\\" in "".join(LINK_RE.findall(body)):
        warnings.append("use forward slashes in file paths")
    linked = set()
    for target in LINK_RE.findall(body):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        path = (folder / target).resolve()
        if not path.exists():
            errors.append(f"SKILL.md links to a missing file: {target}")
        elif folder in path.parents:
            linked.add(path)

    for ref in sorted(linked):
        if ref.suffix != ".md":
            continue
        ref_text = ref.read_text(encoding="utf-8")
        n = len(ref_text.splitlines())
        rel = ref.relative_to(folder)
        if n > 100 and not re.search(r"(?im)^#{1,3}\s*(table of )?contents?\b", ref_text):
            warnings.append(f"{rel} has {n} lines and no table of contents")
        for target in LINK_RE.findall(ref_text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            nested = (ref.parent / target).resolve()
            if nested.suffix == ".md" and folder in nested.parents and nested != skill_md.resolve():
                warnings.append(f"{rel} links to {target}: keep references one level deep from SKILL.md")

    for sub in ("references", "scripts", "assets"):
        d = folder / sub
        if d.is_dir():
            for f in d.rglob("*"):
                if f.is_file() and f.resolve() not in linked and sub == "references" and f.suffix == ".md":
                    warnings.append(f"{f.relative_to(folder)} is not linked from SKILL.md, so the agent will never find it")
    return errors, warnings


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    failed = False
    for folder in argv:
        errors, warnings = check(folder)
        print(f"== {folder}")
        for e in errors:
            print(f"  ERROR   {e}")
        for w in warnings:
            print(f"  warning {w}")
        if not errors and not warnings:
            print("  ok")
        failed = failed or bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
