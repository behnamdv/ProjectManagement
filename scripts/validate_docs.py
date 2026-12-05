#!/usr/bin/env python3
"""Validate repository-local Markdown links and essential template files.

This check intentionally uses only the Python standard library so the
technology-agnostic template does not acquire a runtime dependency.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MARKDOWN_LINK = re.compile(r"!?(?:\[[^\]]*\])\((<[^>]+>|[^)\s]+)(?:\s+[^)]*)?\)")
REQUIRED_FILES = (
    "AI_GUIDE.md",
    "AGENTS.md",
    "README.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "docs/ARCHITECTURE.md",
    "docs/ENGINEERING_CONTROLS.md",
    "docs/PROJECT_SETUP.md",
    "docs/playbooks/STACK_BOOTSTRAP.md",
    "docs/playbooks/STACK_PROFILE_CATALOG.md",
)


def markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and path.suffix.lower() in {".md", ".markdown"}
        and ".git" not in path.parts
    )


def validate_required_files() -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"Missing required template file: {relative}")
    return errors


def validate_links(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for source in files:
        text = source.read_text(encoding="utf-8")
        for line_number, line in enumerate(text.splitlines(), start=1):
            for match in MARKDOWN_LINK.finditer(line):
                target = match.group(1)
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1]
                target = target.strip()
                if not target or target.startswith("#"):
                    continue

                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    continue

                raw_path = unquote(parsed.path)
                if not raw_path:
                    continue

                if raw_path.startswith("/"):
                    destination = (ROOT / raw_path.lstrip("/")).resolve()
                else:
                    destination = (source.parent / raw_path).resolve()

                try:
                    destination.relative_to(ROOT)
                except ValueError:
                    errors.append(
                        f"{source.relative_to(ROOT)}:{line_number}: "
                        f"link escapes repository: {target}"
                    )
                    continue

                if not destination.exists():
                    errors.append(
                        f"{source.relative_to(ROOT)}:{line_number}: "
                        f"broken local link: {target}"
                    )
    return errors


def main() -> int:
    files = markdown_files()
    errors = validate_required_files() + validate_links(files)
    if errors:
        print("Documentation validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1

    print(
        f"Documentation validation passed: {len(files)} Markdown files checked; "
        f"{len(REQUIRED_FILES)} required template files present."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
