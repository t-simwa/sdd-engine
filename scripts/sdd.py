#!/usr/bin/env python3
"""Console shim: repo or installed skill. Keeps the launcher path stable."""

from __future__ import annotations

import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
for candidate in (root / "src", Path.home() / ".config" / "kilo" / "skills" / "sdd-engine" / "src"):
    if candidate.is_dir() and str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from sdd_engine.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
