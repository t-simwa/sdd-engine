#!/usr/bin/env python3
"""End-to-end self test for sdd-engine. Creates and removes a temp project."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ENGINE = Path(__file__).resolve().with_name("sdd.py")
ASSETS = ENGINE.parent.parent / "assets"
RESULTS: list[tuple[str, bool, str]] = []


def run(*args, expect: int | None = 0):
    proc = subprocess.run(
        [sys.executable, str(ENGINE), *map(str, args)], capture_output=True, text=True
    )
    if expect is not None and proc.returncode != expect:
        RESULTS.append(
            (
                " ".join(map(str, args)),
                False,
                f"exit {proc.returncode}: {proc.stdout or proc.stderr}",
            )
        )
        return None
    try:
        return json.loads(proc.stdout) if proc.stdout.strip() else {}
    except ValueError:
        return {"raw": proc.stdout.strip()}


def check(name: str, condition: bool, detail: str = "") -> None:
    RESULTS.append((name, condition, detail))


def main() -> int:
    root = Path(tempfile.mkdtemp(prefix="sdd-selftest-"))
    try:
        init = run("init", root, "--script", "ps", "--force")
        check("init", bool(init and init.get("state")), str(init))

        feature = run(
            "feature",
            "new",
            "Add OAuth login with refresh tokens",
            "--slug",
            "oauth-login",
            "--root",
            root,
        )
        check(
            "feature new",
            bool(feature and feature.get("name", "").startswith("001-")),
            str(feature),
        )

        ext = run("extension", "add", "bug", "--root", root)
        check("extension add", bool(ext and ext.get("id") == "bug"), str(ext))
        run("extension", "add", "assess", "--root", root)
        rendered = list((root / ".kilo" / "commands").glob("sdd.bug.*.md"))
        check("rendered commands", len(rendered) == 3, f"{len(rendered)} files")

        preset = run("preset", "add", "lean", "--root", root)
        check("preset add", bool(preset and preset.get("id") == "lean"), str(preset))
        resolved = run("preset", "resolve", "spec-template", "--root", root)
        check("preset resolve", bool(resolved and resolved.get("stack")), str(resolved))
        run("preset", "remove", "lean", "--root", root)

        validated = run("bundle", "validate", ASSETS / "bundles" / "assess", "--root", root)
        check("bundle validate", bool(validated and validated.get("ok")), str(validated))
        bundle = run("bundle", "install", "bugfix", "--root", root)
        check("bundle install", bool(bundle and bundle.get("bundle") == "bugfix"), str(bundle))

        start = run(
            "workflow", "run", "speckit", "--input", "spec=Build X", "--root", root, expect=None
        )
        check("workflow start", bool(start and start.get("status") == "pending_agent"), str(start))
        run_id = (start or {}).get("run_id")
        gate = run(
            "workflow",
            "resume",
            run_id,
            "--complete-step",
            "specify",
            "--output",
            "spec",
            "--root",
            root,
            expect=None,
        )
        check("workflow gate", bool(gate and gate.get("status") == "paused"), str(gate))
        plan = run(
            "workflow",
            "resume",
            run_id,
            "--input",
            "speckit_review_spec_verdict=approve",
            "--root",
            root,
            expect=None,
        )
        check("workflow approve", bool(plan and plan.get("step") == "plan"), str(plan))
        run(
            "workflow",
            "resume",
            run_id,
            "--complete-step",
            "plan",
            "--output",
            "plan",
            "--root",
            root,
            expect=None,
        )
        run(
            "workflow",
            "resume",
            run_id,
            "--input",
            "speckit_review_plan_verdict=approve",
            "--root",
            root,
            expect=None,
        )
        run(
            "workflow",
            "resume",
            run_id,
            "--complete-step",
            "tasks",
            "--output",
            "tasks",
            "--root",
            root,
            expect=None,
        )
        done = run(
            "workflow",
            "resume",
            run_id,
            "--complete-step",
            "implement",
            "--output",
            "impl",
            "--root",
            root,
            expect=None,
        )
        check("workflow complete", bool(done and done.get("status") == "completed"), str(done))

        art = run("artifact", "list", "--root", root)
        check(
            "artifact inventory",
            isinstance(art, list) and len(art) > 15,
            f"{len(art) if isinstance(art, list) else art}",
        )

        status = run("status", "--root", root)
        check("status", bool(status and "installed" in status), str(status))
        check("check", bool(run("check", "--root", root) is not None))

        uninstall = run("uninstall", "--root", root, "--remove-commands")
        check("uninstall", bool(uninstall) and not (root / ".specify").exists(), str(uninstall))

        plan_dir = root / "plan"
        plan_dir.mkdir()
        (plan_dir / "01-phase-months-0-3.md").write_text(
            "# Phase 1\n\n## 1. Phase purpose and gate\n\n### The gate\n\n"
            "> 1. Four systems live.\n> 2. One paid engagement.\n\n"
            "## 4. Schedule\n\n### Week 1 — Setup\n\n"
            "| Day | Block | Task | Proof |\n| --- | --- | --- | --- |\n"
            "| Mon | AM | Install tools | versions run |\n"
            "| Tue | AM | Create accounts | accounts exist |\n\n"
            "## 14. Evidence\n\n- [ ] send 60 outreaches\n",
            encoding="utf-8",
        )
        plan = run("plan", plan_dir, "init", "--vault", root / "vault")
        check("plan init", bool(plan and plan.get("phases") == 1), str(plan))
        today = run("plan", plan_dir, "today")
        check("plan today", bool(today and today.get("tasks")), str(today))
        task = today["tasks"][0]["id"]
        tick = run("plan", plan_dir, "tick", task, "--evidence", "https://example.com/proof")
        check("plan evidence required", bool(tick and tick.get("done")), str(tick))
        gate = run("plan", plan_dir, "gate", "1")
        check("plan gate", bool(gate and gate.get("decision") == "hold"), str(gate))
        days = run("plan", plan_dir, "days", "--phase", "1")
        check("plan days", bool(days and days.get("written") == 7), str(days))
        vault = run("plan", plan_dir, "vault")
        check("plan vault", bool(vault and Path(vault["vault"]).is_dir()), str(vault))

        books = run("playbook", "list")
        check(
            "playbook catalog",
            isinstance(books, list) and len(books) >= 16,
            f"{len(books) if isinstance(books, list) else books}",
        )
        started = run(
            "playbook",
            "start",
            "product-zero-to-one",
            "--path",
            root / "pb",
            "--param",
            "product=Test",
            "--param",
            "stack=Python",
        )
        check("playbook start", bool(started and started.get("stage")), str(started))
        passed = run(
            "playbook",
            "gate",
            "product-zero-to-one",
            "--path",
            root / "pb",
            "--evidence",
            "https://example.com/decision",
        )
        check("playbook gate", bool(passed and passed.get("status") == "passed"), str(passed))
        nxt = run("playbook", "next", "product-zero-to-one", "--path", root / "pb")
        check("playbook next", bool(nxt and nxt.get("status") == "running"), str(nxt))
    finally:
        shutil.rmtree(root, ignore_errors=True)

    passed = sum(1 for _, ok, _ in RESULTS if ok)
    for name, ok, detail in RESULTS:
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"  -> {detail[:300]}"))
    print(f"\n{passed}/{len(RESULTS)} checks passed")
    return 0 if passed == len(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
