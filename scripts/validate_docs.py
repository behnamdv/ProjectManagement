#!/usr/bin/env python3
"""Validate repository Markdown structure, local links, and required template files."""
from __future__ import annotations
import html
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "AI_GUIDE.md", "AGENTS.md", "README.md", "CONTRIBUTING.md", "SECURITY.md",\n    "docs/PROJECT_AI_RULES_TEMPLATE.md",
    "docs/ARCHITECTURE.md", "docs/ENGINEERING_CONTROLS.md", "docs/PROJECT_SETUP.md",
    "docs/QUALITY_ASSURANCE.md", "docs/POLICY_CONFLICT_RESOLUTION.md",
    "docs/REPOSITORY_ASSURANCE.md", "docs/QUALITY_SCORECARD.md", "docs/decisions/ADR_TEMPLATE.md",
    "docs/playbooks/STACK_BOOTSTRAP.md", "docs/playbooks/STACK_PROFILE_CATALOG.md",
)
FENCE = re.compile(r"^\s{0,3}(" + re.escape(chr(96)) + r"{3,}|~{3,})")
HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
LINK = re.compile(r"""!?\[[^\]]*\]\((<[^>]+>|(?:\.|[^)\s]|\([^)]*\))+)(?:\s+(?:"[^"]*"|'[^']*'))?\)""")
REFERENCE_USE = re.compile(r"""!?\[[^\]]*\]\[([^\]]*)\]""")
INLINE_CODE = re.compile(re.escape(chr(96)) + r"+[^" + re.escape(chr(96)) + r"]*" + re.escape(chr(96)) + r"+")


def markdown_files(root: Path = ROOT) -> list[Path]:
    """Return repository Markdown files, excluding generated/vendor folders."""
    excluded = {".git", ".venv", "venv", "node_modules", "__pycache__"}
    return sorted(
        path for path in root.rglob("*")
        if path.is_file() and path.suffix.lower() in {".md", ".markdown"}
        and not excluded.intersection(path.parts)
    )


def visible_lines(path: Path) -> tuple[list[tuple[int, str]], list[str]]:
    """Return lines outside fenced code blocks and report unclosed fences."""
    visible: list[tuple[int, str]] = []
    errors: list[str] = []
    fence_char: str | None = None
    fence_size = 0
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if fence_char is None:
                fence_char, fence_size = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_size:
                fence_char, fence_size = None, 0
            continue
        if fence_char is None:
            visible.append((number, line))
    if fence_char is not None:
        errors.append(f"{path}: unclosed fenced code block")
    return visible, errors


def slugify_heading(heading: str) -> str:
    """Approximate GitHub heading-anchor generation, retaining Unicode."""
    tick = chr(96)
    value = html.unescape(heading)
    value = re.sub(tick + r"([^" + tick + r"]*)" + tick, r"\1", value)
    value = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", value)
    value = re.sub(r"<[^>]*>", "", value).lower()
    kept = []
    for char in value:
        category = unicodedata.category(char)
        if char.isalnum() or char in " -_" or category.startswith("M"):
            kept.append(char)
    value = "".join(kept)
    value = re.sub(r"[\s_]+", "-", value)
    return re.sub(r"-{2,}", "-", value).strip("-")


def heading_anchors(path: Path) -> set[str]:
    """Build heading anchors, including GitHub-style duplicate suffixes."""
    lines, _ = visible_lines(path)
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for _, line in lines:
        match = HEADING.match(line)
        if match:
            base = slugify_heading(match.group(2))
            if base:
                count = counts.get(base, 0)
                anchors.add(base if count == 0 else f"{base}-{count}")
                counts[base] = count + 1
        explicit = re.search(
            r"""<(?:a|span|div)\s+[^>]*(?:id|name)=["']([^"']+)["']""",
            line, flags=re.IGNORECASE,
        )
        if explicit:
            anchors.add(unquote(explicit.group(1)))
    return anchors


def validate_required_files(root: Path = ROOT) -> list[str]:
    return [
        f"Missing required template file: {relative}"
        for relative in REQUIRED_FILES if not (root / relative).is_file()
    ]


def validate_links(files: list[Path], root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    resolved_root = root.resolve()
    for source in files:
        lines, fence_errors = visible_lines(source)
        errors.extend(fence_errors)
        source_anchors: set[str] | None = None
        references: dict[str, str] = {}
        for _, original_line in lines:
            definition_line = original_line.strip()
            if definition_line.startswith("[") and "]:" in definition_line:
                label_text, destination_text = definition_line[1:].split("]:", 1)
                destination_text = destination_text.strip()
                if destination_text.startswith("<") and ">" in destination_text:
                    destination_text = destination_text[1:destination_text.index(">")]
                else:
                    destination_text = destination_text.split()[0] if destination_text else ""
                if label_text.strip() and destination_text:
                    references[label_text.strip().casefold()] = destination_text
        for line_number, original_line in lines:
            line = INLINE_CODE.sub("", original_line)
            targets = [match.group(1) for match in LINK.finditer(line)]
            for match in REFERENCE_USE.finditer(line):
                label = (match.group(1) or "").strip().casefold()
                if not label:
                    continue
                if label not in references:
                    errors.append(
                        f"{source.relative_to(resolved_root)}:{line_number}: "
                        f"undefined Markdown link reference: [{label}]"
                    )
                else:
                    targets.append(references[label])
            for target in targets:
                if target.startswith("<") and target.endswith(">"):
                    target = target[1:-1]
                target = target.strip()
                if not target:
                    continue
                parsed = urlsplit(target)
                if parsed.scheme or parsed.netloc:
                    continue
                raw_path = unquote(parsed.path)
                if raw_path:
                    destination = (
                        (resolved_root / raw_path.lstrip("/")).resolve()
                        if raw_path.startswith("/")
                        else (source.parent / raw_path).resolve()
                    )
                else:
                    destination = source.resolve()
                try:
                    destination.relative_to(resolved_root)
                except ValueError:
                    errors.append(
                        f"{source.relative_to(resolved_root)}:{line_number}: "
                        f"link escapes repository: {target}"
                    )
                    continue
                if not destination.exists():
                    errors.append(
                        f"{source.relative_to(resolved_root)}:{line_number}: "
                        f"broken local link: {target}"
                    )
                    continue
                fragment = unquote(parsed.fragment)
                if fragment:
                    if destination == source.resolve():
                        if source_anchors is None:
                            source_anchors = heading_anchors(source)
                        anchors = source_anchors
                    elif destination.is_file() and destination.suffix.lower() in {".md", ".markdown"}:
                        anchors = heading_anchors(destination)
                    else:
                        anchors = set()
                    if fragment not in anchors:
                        errors.append(
                            f"{source.relative_to(resolved_root)}:{line_number}: "
                            f"missing heading anchor in {parsed.path or source.name}: #{fragment}"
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
        f"{len(REQUIRED_FILES)} required template files present; "
        "local paths, heading anchors, and fenced code blocks validated."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
