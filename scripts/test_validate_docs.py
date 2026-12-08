"""Unit tests for the dependency-free documentation validator."""
from pathlib import Path
import tempfile
import unittest
from validate_docs import heading_anchors, validate_links, validate_required_files, visible_lines


class DocumentationValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "docs").mkdir()

    def tearDown(self) -> None:
        self.temp.cleanup()

    def write(self, relative: str, content: str) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def test_valid_relative_link_and_heading_anchor(self) -> None:
        target = self.write("docs/guide.md", "# Setup Guide\n\n## Next Steps\n")
        source = self.write("README.md", "[Guide](docs/guide.md#next-steps)\n")
        self.assertEqual(validate_links([source], self.root), [])
        self.assertIn("next-steps", heading_anchors(target))

    def test_missing_local_file_is_reported(self) -> None:
        source = self.write("README.md", "[Missing](docs/not-here.md)\n")
        self.assertTrue(any("broken local link" in e for e in validate_links([source], self.root)))

    def test_missing_heading_anchor_is_reported(self) -> None:
        self.write("docs/guide.md", "# Existing Heading\n")
        source = self.write("README.md", "[Guide](docs/guide.md#not-here)\n")
        self.assertTrue(any("missing heading anchor" in e for e in validate_links([source], self.root)))

    def test_duplicate_heading_anchors_receive_suffixes(self) -> None:
        target = self.write("docs/guide.md", "# Install\n\n# Install\n")
        self.assertTrue({"install", "install-1"}.issubset(heading_anchors(target)))

    def test_fenced_code_links_are_ignored(self) -> None:
        fence = chr(96) * 3
        source = self.write("README.md", "Example:\n\n" + fence + "markdown\n[not a link](missing.md)\n" + fence + "\n")
        self.assertEqual(validate_links([source], self.root), [])

    def test_unclosed_fence_is_reported(self) -> None:
        source = self.write("README.md", chr(96) * 3 + "python\nprint('hello')\n")
        _, errors = visible_lines(source)
        self.assertTrue(any("unclosed fenced code block" in e for e in errors))

    def test_reference_style_link_is_validated(self) -> None:
        self.write("docs/guide.md", "# Guide\\n")
        source = self.write(
            "README.md",
            "[Guide][project-guide]\\n\\n[project-guide]: docs/guide.md\\n",
        )
        self.assertEqual(validate_links([source], self.root), [])

    def test_undefined_reference_style_link_is_reported(self) -> None:
        source = self.write("README.md", "[Guide][missing-guide]\\n")
        self.assertTrue(any("undefined Markdown link reference" in e for e in validate_links([source], self.root)))

    def test_nested_parentheses_in_angle_bracket_link(self) -> None:
        self.write("docs/guide (draft).md", "# Guide\\n")
        source = self.write("README.md", "[Guide](<docs/guide (draft).md>)\\n")
        self.assertEqual(validate_links([source], self.root), [])

    def test_external_links_are_not_checked(self) -> None:
        source = self.write("README.md", "[External](https://example.com/path)\n")
        self.assertEqual(validate_links([source], self.root), [])

    def test_repository_escape_is_reported(self) -> None:
        source = self.write("README.md", "[Escape](../outside.md)\n")
        self.assertTrue(any("escapes repository" in e for e in validate_links([source], self.root)))

    def test_required_file_check_reports_missing_items(self) -> None:
        errors = validate_required_files(self.root)
        self.assertTrue(any("AI_GUIDE.md" in e for e in errors))
        self.assertTrue(any("docs/QUALITY_ASSURANCE.md" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
