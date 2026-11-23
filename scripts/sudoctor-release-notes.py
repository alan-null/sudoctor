#!/usr/bin/env python3
"""Print one version's section of CHANGELOG.md, for use as GitHub release notes.

Usage: sudoctor-release-notes.py VERSION [CHANGELOG]
Exits with status 1 when the version has no entry or the entry is empty.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r'^## \[([^\]]+)\]')


def release_notes(changelog, version):
    """Return the body under `## [version]`, without the heading or link references."""
    version = version.strip().removeprefix('v')
    body, found = [], False
    for line in changelog.splitlines():
        match = HEADING.match(line)
        if match:
            if found:
                break
            found = match.group(1) == version
            continue
        if found and not re.match(r'^\[[^\]]+\]:\s', line):
            body.append(line)
    text = '\n'.join(body).strip()
    return text or None


def main(argv):
    if len(argv) not in (2, 3):
        print(__doc__.strip(), file=sys.stderr)
        return 2
    path = Path(argv[2]) if len(argv) == 3 else ROOT / 'CHANGELOG.md'
    notes = release_notes(path.read_text(), argv[1])
    if not notes:
        print(f'{path.name} has no entry for {argv[1]}; add a "## [{argv[1].removeprefix("v")}] - YYYY-MM-DD" section', file=sys.stderr)
        return 1
    print(notes)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
