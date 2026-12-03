from __future__ import annotations

from pathlib import Path

from conftest import REPO, run_sdd


def test_version():
    assert "engine_version" in run_sdd("version")


def test_init_and_check(project: Path):
    assert (project / ".specify" / "state.json").is_file()
    assert (project / ".kilo" / "commands").is_dir()
    assert run_sdd("check", root=project)["ok"] is True


def test_feature_lifecycle(project: Path):
    feature = run_sdd("feature", "new", "Add OAuth login", "--slug", "oauth-login", root=project)
    assert feature["name"].startswith("001-")
    assert (project / "specs" / feature["name"] / "spec.md").is_file()
    assert any(f["name"] == feature["name"] for f in run_sdd("feature", "list", root=project))


def test_templates_and_layers(project: Path):
    resolved = run_sdd("template", "resolve", "spec-template", root=project)
    assert resolved["stack"][0]["layer"] == "core"
    assert "template" in resolved["name"] or resolved["name"] == "spec-template"


def test_extensions_lifecycle(project: Path):
    rec = run_sdd("extension", "add", "bug", root=project)
    assert rec["id"] == "bug"
    rendered = sorted(p.name for p in (project / ".kilo" / "commands").glob("sdd.bug.*.md"))
    assert rendered == ["sdd.bug.assess.md", "sdd.bug.fix.md", "sdd.bug.test.md"]
    assert run_sdd("extension", "disable", "bug", root=project)["enabled"] is False
    assert run_sdd("extension", "enable", "bug", root=project)["enabled"] is True
    assert run_sdd("extension", "set-priority", "bug", "5", root=project)["priority"] == 5
    run_sdd("extension", "update", "bug", root=project)
    assert run_sdd("extension", "remove", "bug", "--force", root=project)["id"] == "bug"
    assert not list((project / ".kilo" / "commands").glob("sdd.bug.*.md"))


def test_presets(project: Path):
    run_sdd("preset", "add", "lean", "--priority", "5", root=project)
    assert any(
        p["layer"] == "preset"
        for p in run_sdd("preset", "resolve", "speckit.plan", root=project)["stack"]
    )
    run_sdd("preset", "disable", "lean", root=project)
    assert all(
        p["layer"] != "preset"
        for p in run_sdd("preset", "resolve", "speckit.plan", root=project)["stack"]
    )
    run_sdd("preset", "remove", "lean", root=project)


def test_bundles(project: Path):
    validated = run_sdd("bundle", "validate", REPO / "assets" / "bundles" / "assess", root=project)
    assert validated["ok"] is True
    installed = run_sdd("bundle", "install", "assess", root=project)
    assert installed["bundle"] == "assess"
    archive = project / "assess.zip"
    assert (
        run_sdd(
            "bundle",
            "build",
            REPO / "assets" / "bundles" / "assess",
            "--out",
            archive,
            root=project,
        )["bytes"]
        > 0
    )


def test_workflow_full_run(project: Path):
    run_sdd("workflow", "add", "bugfix", root=project)
    started = run_sdd(
        "workflow", "run", "speckit", "--input", "spec=Build X", root=project, expect=None
    )
    assert started["status"] == "pending_agent"
    rid = started["run_id"]
    step = run_sdd(
        "workflow",
        "resume",
        rid,
        "--complete-step",
        "specify",
        "--output",
        "spec",
        root=project,
        expect=None,
    )
    assert step["status"] == "paused"
    step = run_sdd(
        "workflow",
        "resume",
        rid,
        "--input",
        "speckit_review_spec_verdict=approve",
        root=project,
        expect=None,
    )
    assert step["step"] == "plan"
    step = run_sdd(
        "workflow",
        "resume",
        rid,
        "--complete-step",
        "plan",
        "--output",
        "plan",
        root=project,
        expect=None,
    )
    assert step["status"] == "paused"
    step = run_sdd(
        "workflow",
        "resume",
        rid,
        "--input",
        "speckit_review_plan_verdict=approve",
        root=project,
        expect=None,
    )
    assert step["step"] == "tasks"
    step = run_sdd(
        "workflow",
        "resume",
        rid,
        "--complete-step",
        "tasks",
        "--output",
        "tasks",
        root=project,
        expect=None,
    )
    assert step["step"] == "implement"
    done = run_sdd(
        "workflow",
        "resume",
        rid,
        "--complete-step",
        "implement",
        "--output",
        "impl",
        root=project,
        expect=None,
    )
    assert done["status"] == "completed"


def test_shell_approval_and_gate(project: Path, tmp_path: Path):
    wf = tmp_path / "wf"
    wf.mkdir()
    (wf / "workflow.yml").write_text(
        """schema_version: "1.0"
workflow:
  id: shelltest
  name: Shell Test
  version: 1.0.0
steps:
  - id: echo
    type: shell
    run: "echo hello"
  - id: gate
    type: gate
    message: "Continue?"
    options: [approve, reject]
  - id: done
    type: shell
    run: "echo done"
""",
        encoding="utf-8",
    )
    run_sdd("workflow", "add", "shelltest", "--dev", wf, root=project)
    need = run_sdd("workflow", "run", "shelltest", root=project, expect=None)
    assert need["__exit__"] == 5
    paused = run_sdd("workflow", "run", "shelltest", "--approve", root=project, expect=None)
    assert paused["__exit__"] == 3
    done = run_sdd(
        "workflow",
        "resume",
        paused["run_id"],
        "--input",
        "choice=approve",
        "--approve",
        root=project,
        expect=None,
    )
    assert done["__exit__"] == 0 and done["status"] == "completed"


def test_custom_step_trust(project: Path, tmp_path: Path):
    step = tmp_path / "step"
    step.mkdir()
    (step / "step.yml").write_text(
        """schema_version: "1.0"
step:
  id: shout
  name: Shout
  version: 1.0.0
""",
        encoding="utf-8",
    )
    (step / "step.py").write_text(
        """def run(context, config):
    return {"shouted": str(config.get("text", "")).upper()}
""",
        encoding="utf-8",
    )
    run_sdd("step", "add", "--dev", step, root=project)
    wf = tmp_path / "wf"
    wf.mkdir()
    (wf / "workflow.yml").write_text(
        """schema_version: "1.0"
workflow:
  id: customtest
  name: Custom Test
  version: 1.0.0
steps:
  - id: shout-step
    type: shout
    text: hello
""",
        encoding="utf-8",
    )
    run_sdd("workflow", "add", "customtest", "--dev", wf, root=project)
    untrusted = run_sdd("workflow", "run", "customtest", "--approve", root=project, expect=None)
    assert untrusted["__exit__"] == 1
    trusted = run_sdd("workflow", "run", "customtest", "--approve", "--trust", root=project)
    assert trusted["status"] == "completed"


def test_artifact_inventory(project: Path):
    rows = run_sdd("artifact", "list", root=project)
    assert len(rows) > 20
    assert run_sdd("artifact", "info", "spec-template", root=project)["kind"] == "template"


def test_upgrade_uninstall(tmp_path: Path):
    root = tmp_path / "p"
    root.mkdir()
    run_sdd("init", root, "--script", "py", "--force")
    assert "changed" in run_sdd("upgrade", root=root)
    run_sdd("uninstall", "--remove-commands", "--remove-specs", "--yes", root=root)
    assert not (root / ".specify").exists()
