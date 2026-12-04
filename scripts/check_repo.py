#!/usr/bin/env python3
"""Check a repository against the handbook's required-files list.

Usage: python scripts/check_repo.py PATH [PATH ...]
Exit 0 if every repository has every required file, 1 otherwise.
"""

from __future__ import annotations

import sys
from pathlib import Path

REQUIRED = [
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    ".gitignore",
    ".github/workflows/ci.yml",
]
PYTHON_EXTRA = ["tests"]


def missing(repo: Path) -> list[str]:
    need = list(REQUIRED)
    if (repo / "pyproject.toml").exists():
        need += PYTHON_EXTRA
    return [n for n in need if not (repo / n).exists()]


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    ok = True
    for arg in argv:
        repo = Path(arg).resolve()
        gaps = missing(repo)
        ok &= not gaps
        print(f"{repo.name}: {'ok' if not gaps else 'missing ' + ', '.join(gaps)}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
