import importlib.util
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('release_notes', ROOT / 'scripts/sudoctor-release-notes.py')
release_notes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release_notes)

SAMPLE = """# Changelog

## [Unreleased]

### Added

- Pending change.

## [0.2.0] - 2026-12-01

### Fixed

- A fix.

## [0.1.0] - 2026-11-18

- First.

[Unreleased]: https://example.test/compare/v0.2.0...HEAD
[0.2.0]: https://example.test/v0.2.0
"""


class ChangelogTests(unittest.TestCase):
    def test_extracts_section_body(self):
        self.assertEqual(release_notes.release_notes(SAMPLE, '0.2.0'), '### Fixed\n\n- A fix.')

    def test_accepts_tag_prefix_and_skips_link_references(self):
        self.assertEqual(release_notes.release_notes(SAMPLE, 'v0.1.0'), '- First.')

    def test_missing_or_empty_version(self):
        self.assertIsNone(release_notes.release_notes(SAMPLE, '0.3.0'))
        self.assertIsNone(release_notes.release_notes('## [0.4.0] - 2027-01-01\n\n## [0.3.0]\n- x\n', '0.4.0'))

    def test_current_version_has_dated_entry(self):
        version = (ROOT / 'VERSION').read_text().strip()
        changelog = (ROOT / 'CHANGELOG.md').read_text()
        self.assertRegex(changelog, rf'(?m)^## \[{re.escape(version)}\] - \d{{4}}-\d{{2}}-\d{{2}}$',
                         'bump VERSION together with a dated CHANGELOG.md section')
        self.assertTrue(release_notes.release_notes(changelog, version))

    def test_changelog_keeps_unreleased_section(self):
        self.assertIn('## [Unreleased]', (ROOT / 'CHANGELOG.md').read_text())


if __name__ == '__main__':
    unittest.main()
