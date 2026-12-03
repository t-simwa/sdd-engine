"""Resolve the skill root, assets and modes for repo or installed skill use."""

from __future__ import annotations

import os
from pathlib import Path


def _candidate(path: Path) -> Path | None:
    path = path.resolve()
    if (path / "SKILL.md").is_file() and (path / "assets").is_dir():
        return path
    return None


def resolve_paths() -> tuple[Path, Path, Path]:
    env = os.environ.get("SDD_ENGINE_HOME")
    if env:
        found = _candidate(Path(env).expanduser())
        if found:
            return found, found / "assets", found / "modes"
    here = Path(__file__).resolve()
    for parent in here.parents:
        found = _candidate(parent)
        if found:
            return found, found / "assets", found / "modes"
    skill = Path.home() / ".config" / "kilo" / "skills" / "sdd-engine"
    found = _candidate(skill)
    if found:
        return found, found / "assets", found / "modes"
    raise SystemExit("SDD engine assets not found; set SDD_ENGINE_HOME to the skill root")
