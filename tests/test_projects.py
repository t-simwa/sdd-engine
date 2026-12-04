from __future__ import annotations

import json
import os
from pathlib import Path

import pytest
from conftest import run_sdd


@pytest.fixture(autouse=True)
def _isolate_registry(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("SDD_PROJECTS_REGISTRY", str(tmp_path / "projects.json"))
    monkeypatch.setenv("SDD_PROJECTS_ROOT", str(tmp_path / "projects"))
    (tmp_path / "projects").mkdir(parents=True, exist_ok=True)


def _new(project: Path, name: str = "Demo Product") -> dict:
    return run_sdd(
        "playbook",
        "new",
        "product-zero-to-one",
        "--name",
        name,
        "--param",
        f"product={name}",
        "--param",
        "stack=Python",
        "--path",
        project,
        root=project,
    )


def test_new_project_is_registered_immediately(tmp_path: Path):
    project = tmp_path / "demo"
    result = _new(project)
    assert result["started"] == "product-zero-to-one"
    registry = Path(os.environ["SDD_PROJECTS_REGISTRY"])
    data = json.loads(registry.read_text(encoding="utf-8"))
    assert len(data["projects"]) == 1
    record = next(iter(data["projects"].values()))
    assert record["name"] == "Demo Product"
    assert Path(record["path"]) == project.resolve()
    assert "product-zero-to-one" in record["playbooks"]
    mirror = json.loads((project / ".specify" / "sdd-project.json").read_text(encoding="utf-8"))
    assert mirror["id"] == record["id"]


def test_open_lists_projects_and_offers_resume_or_new(tmp_path: Path):
    project = tmp_path / "demo"
    _new(project)
    opened = run_sdd("playbook", "open", "product-zero-to-one", root=project)
    assert opened["projects"]
    labels = [o["label"] for o in opened["next_question"]["options"]]
    assert "Start a new project" in labels
    assert "Open another project" in labels
    assert any(
        o["description"].startswith(str(project.resolve()))
        for o in opened["next_question"]["options"]
    )


def test_resume_restores_exact_stage_and_partial_answer(tmp_path: Path):
    project = tmp_path / "demo"
    _new(project)
    started = run_sdd("playbook", "status", "product-zero-to-one", root=project)
    run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "outcome",
        "--value",
        "Cut reconciliation time",
        "--path",
        project,
    )
    resumed = run_sdd(
        "playbook",
        "resume",
        "product-zero-to-one",
        "--stage",
        started["stages"][0]["id"],
        root=project,
    )
    assert resumed["stage"]["id"] == "discovery"
    assert resumed["progress"]["answered"] == 1
    assert resumed["next_interview_question"]["question"] != "outcome"


def test_projects_verify_detects_changed_state(tmp_path: Path):
    project = tmp_path / "demo"
    _new(project)
    state = project / ".specify" / "playbooks" / "product-zero-to-one.json"
    data = json.loads(state.read_text(encoding="utf-8"))
    data["updated_at"] = "external-change"
    state.write_text(json.dumps(data), encoding="utf-8")
    listed = run_sdd(
        "playbook",
        "projects",
        "--playbook",
        "product-zero-to-one",
        "--verify",
        root=project,
    )
    assert listed["projects"][0]["integrity"] == "changed"


def test_project_pin_rename_and_dashboard(tmp_path: Path):
    project = tmp_path / "demo"
    _new(project)
    listed = run_sdd("playbook", "projects", root=project)
    project_id = listed["projects"][0]["id"]
    renamed = run_sdd("playbook", "project", project_id, "--rename", "Renamed", root=project)
    assert renamed["name"] == "Renamed"
    pinned = run_sdd("playbook", "project", project_id, "--pin", root=project)
    assert pinned["pinned"] is True
    dashboard = run_sdd("playbook", "dashboard", root=project)
    assert dashboard["projects"][0]["project"] == "Renamed"


def test_export_import_round_trip(tmp_path: Path):
    project = tmp_path / "demo"
    _new(project)
    bundle = tmp_path / "state.zip"
    exported = run_sdd(
        "playbook",
        "export",
        "product-zero-to-one",
        "--path",
        project,
        "--output",
        bundle,
        root=project,
    )
    assert exported["bytes"] > 0
    target = tmp_path / "imported"
    imported = run_sdd("playbook", "import", bundle, "--path", target, root=target)
    assert imported["playbooks"] == ["product-zero-to-one"]
    assert (target / ".specify" / "playbooks" / "product-zero-to-one.json").is_file()


def test_open_existing_sdd_project_registers_it(tmp_path: Path):
    project = tmp_path / "existing"
    run_sdd("init", project, "--script", "ps", "--force")
    opened = run_sdd(
        "playbook",
        "open",
        "product-zero-to-one",
        "--project",
        project,
        root=project,
    )
    assert opened["started"] is False
    assert opened["project"]["path"] == str(project.resolve())
    assert (project / ".specify" / "sdd-project.json").is_file()


def test_start_and_answer_write_event_history(tmp_path: Path):
    project = tmp_path / "demo"
    _new(project)
    run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "outcome",
        "--value",
        "Cut reconciliation time",
        "--path",
        project,
    )
    events = project / ".specify" / "playbooks" / "product-zero-to-one" / "events.jsonl"
    lines = [json.loads(line) for line in events.read_text(encoding="utf-8").splitlines()]
    kinds = [line["event"] for line in lines]
    assert "start" in kinds
    assert "answer" in kinds
    assert any(line["detail"].get("question") == "outcome" for line in lines)


def test_default_projects_root_is_d_projects(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    from sdd_engine.cli import _projects_root, _projects_root_health

    monkeypatch.delenv("SDD_PROJECTS_ROOT", raising=False)
    assert _projects_root() == Path("D:/Projects").resolve()
    assert _projects_root_health()["drive_available"] is True


def test_new_project_without_path_uses_default_root(tmp_path: Path):
    Path(os.environ["SDD_PROJECTS_ROOT"]).mkdir(parents=True, exist_ok=True)
    result = run_sdd(
        "playbook",
        "new",
        "product-zero-to-one",
        "--name",
        "Default Root Demo",
        "--param",
        "product=Default Root Demo",
        "--param",
        "stack=Python",
        root=tmp_path,
    )
    expected = Path(os.environ["SDD_PROJECTS_ROOT"])
    assert Path(result["state"]).is_relative_to(expected.resolve())
    assert Path(result["state"]).is_file()
    assert result["intake_required"] is True
    assert result["intake_question"]["options"]


def test_every_question_has_recommended_options(tmp_path: Path):
    book = run_sdd("playbook", "show", "product-zero-to-one")
    for stage in book["stages"]:
        for question in stage["questions"]:
            assert any(o.get("recommended") for o in question["options"])
            normal = [
                o
                for o in question["options"]
                if not o.get("action") and o.get("value") != "research"
            ]
            recommended = [o for o in normal if o.get("recommended")]
            if question["multiple"]:
                assert len(recommended) == len(normal)
            else:
                assert len(recommended) == 1
            assert question["select_all_recommended"] is True
            assert all(o.get("rationale") for o in question["options"])
            assert all(o.get("confidence") for o in question["options"])


def test_intake_ingests_plan_and_records_conflicts(tmp_path: Path):
    project = tmp_path / "demo"
    _new(project)
    result = run_sdd(
        "playbook",
        "intake",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--source",
        "both",
        "--plan-text",
        "Outcome: reduce reconciliation time. Customer: finance teams. Job: close the books.",
        "--source-url",
        "https://example.com/plan",
        "--finding",
        "Plan states the baseline.",
        "--title",
        "Plan",
        "--conflict",
        "Plan says weekly; research says daily.",
        "--path",
        project,
    )
    summary = result["intake_summary"]
    assert summary["source"] == "both"
    assert summary["files"] >= 1
    assert summary["words"] > 5
    assert summary["review_required"] is True
    assert summary["conflicts"] == ["Plan says weekly; research says daily."]
    assert result["input_source"] == "both"
    assert result["stage_research_required"] is True
    assert any(
        o["label"] == "Use both and show conflicts" and o["recommended"]
        for o in result["input_source_prompt"]["options"]
    )


def test_question_tool_puts_recommended_options_first(project: Path):
    started = _new(project)
    for batch in started["question_batches"]:
        for question in batch["question_tool"]["questions"]:
            flags = [bool(o.get("recommended")) for o in question["options"]]
            first_non = flags.index(False) if False in flags else len(flags)
            assert all(flags[:first_non])
            assert not any(flags[first_non:])


def test_brainstorm_recommendations_are_first_and_multiple(project: Path):
    _new(project)
    result = run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "outcome",
        "--brainstorm",
        "--path",
        project,
    )
    for question in result["brainstorm_request"]["question_tool"]["questions"]:
        options = question["options"]
        assert sum(1 for o in options if o["recommended"]) >= 2
        flags = [bool(o["recommended"]) for o in options]
        first_non = flags.index(False) if False in flags else len(flags)
        assert all(flags[:first_non])


def test_stage_navigator_lists_all_stages_and_actions(project: Path):
    started = _new(project)
    navigator = started["stage_navigator"]
    assert navigator["total"] == 14
    assert len(navigator["options"]) == 17
    assert any(o["label"] == "Skip a stage" for o in navigator["options"])
    assert any(o["label"] == "Redo a stage" for o in navigator["options"])
    assert len(started["stage_todos"]) > 10


def test_stage_skip_and_redo_preserve_history(project: Path):
    _new(project)
    skipped = run_sdd(
        "playbook",
        "stage",
        "product-zero-to-one",
        "--stage",
        "3",
        "--action",
        "skip",
        "--path",
        project,
    )
    assert skipped["stage"]["id"] == "business-case"
    assert skipped["stage_navigator"]["completed"] >= 0
    run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "3",
        "--question",
        "value-prop",
        "--value",
        "Old value",
        "--path",
        project,
    )
    redone = run_sdd(
        "playbook",
        "stage",
        "product-zero-to-one",
        "--stage",
        "3",
        "--action",
        "redo",
        "--path",
        project,
    )
    assert redone["progress"]["answered"] == 0
    archive = project / ".specify" / "playbooks" / "product-zero-to-one" / "archive"
    assert any(archive.iterdir())


def test_change_approval_and_rejection_are_recorded(project: Path):
    _new(project)
    proposed = run_sdd(
        "playbook",
        "change",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--aspect",
        "Problem frequency",
        "--current",
        "weekly",
        "--proposed",
        "daily",
        "--reason",
        "Research shows daily reconciliation.",
        "--source",
        "https://example.com/source",
        "--path",
        project,
    )
    assert proposed["change"]["decision"] == "propose"
    assert proposed["pending"]
    approved = run_sdd(
        "playbook",
        "change",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--aspect",
        "Problem frequency",
        "--current",
        "weekly",
        "--proposed",
        "daily",
        "--reason",
        "Research shows daily reconciliation.",
        "--source",
        "https://example.com/source",
        "--approve",
        "--path",
        project,
    )
    assert approved["approved"]
    assert approved["approved"][0]["aspect"] == "Problem frequency"


def test_brainstorm_requires_research_before_questions(project: Path):
    _new(project)
    result = run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "outcome",
        "--brainstorm",
        "--path",
        project,
    )
    request = result["brainstorm_request"]
    assert request["research_required"] is True
    assert request["research_request"]["queries"]
    assert request["question_tool"]["questions"]
    for question in request["question_tool"]["questions"]:
        options = question["options"]
        assert sum(1 for o in options if o["recommended"]) >= 2
        flags = [bool(o["recommended"]) for o in options]
        first_non = flags.index(False) if False in flags else len(flags)
        assert all(flags[:first_non])
