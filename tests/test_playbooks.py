from __future__ import annotations

from pathlib import Path

from conftest import REPO, run_sdd


def test_catalog_complete():
    books = run_sdd("playbook", "list")
    assert len(books) == 27
    assert {b["domain"] for b in books} >= {
        "software",
        "business",
        "plan",
        "research",
        "writing",
        "data",
        "security",
        "career",
        "automation",
    }
    for book in books:
        full = run_sdd("playbook", "show", book["id"])
        assert full["stages"]
        for s in full["stages"]:
            assert s["modes"]
            assert s["gate"]["items"]
            for item in s["gate"]["items"]:
                assert item["criterion"] and item["evidence"]


def test_stage_library_and_compose(project: Path):
    lib = run_sdd("playbook", "stages")
    assert len(lib) > 20
    composed = run_sdd(
        "playbook",
        "compose",
        "--name",
        "My Delivery",
        "--stages",
        "setup,specify,closeout",
        root=project,
    )
    assert composed["composed"].startswith("custom-")
    started = run_sdd("playbook", "start", composed["composed"], root=project)
    assert started["stage"]


def test_playbook_gate_items_and_advance(project: Path):
    run_sdd(
        "playbook",
        "start",
        "product-zero-to-one",
        "--param",
        "product=Test",
        "--param",
        "stack=Python",
        root=project,
    )
    items = [
        f"{i['id']}=evidence"
        for i in run_sdd("playbook", "show", "product-zero-to-one")["stages"][0]["gate"]["items"]
    ]
    args = ["playbook", "gate", "product-zero-to-one"]
    for item in items:
        args += ["--item", item]
    passed = run_sdd(*args, root=project)
    assert passed["status"] == "passed"
    nxt = run_sdd("playbook", "next", "product-zero-to-one", root=project)
    assert nxt["status"] == "running"


def test_every_mode_used_and_valid():
    cat = run_sdd("playbook", "list")
    used = set()
    for book in cat:
        for s in run_sdd("playbook", "show", book["id"])["stages"]:
            used.update(s["modes"])
    modes = {p.stem for p in (REPO / "modes").glob("*.md")}
    assert modes <= used, f"unused modes: {sorted(modes - used)}"
    for mode in modes:
        assert "path" in run_sdd("mode", mode)


def test_workflows_install(project: Path):
    for _wf in sorted((REPO / "assets" / "playbooks").glob("pb-*")):
        pass
    wfs = [
        p
        for p in (REPO / "assets" / "workflows").iterdir()
        if p.is_dir() and p.name.startswith("pb-")
    ]
    assert len(wfs) == 27
    for wf in wfs:
        assert (
            run_sdd("workflow", "add", wf.name, "--dev", wf, root=project, expect=None)["__exit__"]
            == 0
        )


def test_no_personal_paths_or_secrets():
    roots = [
        REPO / "src",
        REPO / "scripts",
        REPO / "modes",
        REPO / "references",
        REPO / "assets",
        REPO / ".github",
    ]
    text = "\n".join(
        p.read_text(encoding="utf-8")
        for root in roots
        if root.exists()
        for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in {".md", ".py", ".toml", ".yml", ".yaml"}
    )
    assert "C:\\Users\\Ted" not in text
    assert "github_pat_" not in text
    assert "ghp_" not in text
