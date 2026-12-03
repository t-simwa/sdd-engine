#!/usr/bin/env python3
"""Console shim: repo or installed skill. Keeps the launcher path stable."""

from __future__ import annotations

import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
installed = Path.home() / ".config" / "kilo" / "skills" / "sdd-engine" / "src"
repo_src = root / "src"
if installed.is_dir() and str(installed) not in sys.path:
    sys.path.insert(0, str(installed))
if repo_src.is_dir():
    repo_text = str(repo_src)
    while repo_text in sys.path:
        sys.path.remove(repo_text)
    sys.path.insert(0, repo_text)

from sdd_engine.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
