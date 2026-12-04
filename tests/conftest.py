from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]
ENGINE = REPO / "scripts" / "sdd.py"
TEST_STATE = Path(tempfile.mkdtemp(prefix="sdd-test-"))
os.environ.setdefault("SDD_PROJECTS_REGISTRY", str(TEST_STATE / "projects.json"))
os.environ.setdefault("SDD_PROJECTS_ROOT", str(TEST_STATE / "projects"))
if str(REPO / "src") not in sys.path:
    sys.path.insert(0, str(REPO / "src"))


def run_sdd(*args, root: Path | None = None, expect: int | None = 0):
    env = dict(os.environ)
    env["SDD_ENGINE_HOME"] = str(REPO)
    env["PYTHONPATH"] = str(REPO / "src") + os.pathsep + env.get("PYTHONPATH", "")
    env.setdefault("SDD_PROJECTS_REGISTRY", str(TEST_STATE / "projects.json"))
    env.setdefault("SDD_PROJECTS_ROOT", str(TEST_STATE / "projects"))
    cmd = [sys.executable, str(ENGINE), *map(str, args)]
    if root is not None:
        cmd += ["--root", str(root)]
    proc = subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env
    )
    if expect is not None and proc.returncode != expect:
        raise AssertionError(f"exit {proc.returncode}: {proc.stdout}{proc.stderr}")
    text = proc.stdout.strip()
    try:
        data = json.loads(text) if text else None
    except ValueError:
        data = None
    if isinstance(data, dict):
        data["__exit__"] = proc.returncode
        return data
    if isinstance(data, list):
        return data
    if proc.returncode != 0:
        return {"__exit__": proc.returncode, "error": (proc.stdout or proc.stderr).strip()}
    return {"__raw__": text}


@pytest.fixture
def project(tmp_path: Path) -> Path:
    root = tmp_path / "project"
    root.mkdir()
    run_sdd("init", root, "--script", "ps", "--force")
    return root


@pytest.fixture
def plan_folder(tmp_path: Path) -> Path:
    root = tmp_path / "plan"
    root.mkdir()
    for name in (
        "01-phase-months-0-3.md",
        "13-projects-and-shipped-systems.md",
        "14-tracking-and-tooling.md",
    ):
        src = REPO / "examples" / "example-plan-2026" / name
        (root / name).write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    return root
