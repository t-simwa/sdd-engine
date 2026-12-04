from __future__ import annotations

import json
from pathlib import Path

from conftest import run_sdd


def _start(project: Path) -> dict:
    return run_sdd(
        "playbook",
        "start",
        "product-zero-to-one",
        "--param",
        "product=Demo",
        "--param",
        "stack=Python",
        root=project,
    )


def test_product_zero_to_one_has_fourteen_evidence_stages(project: Path):
    book = run_sdd("playbook", "show", "product-zero-to-one")
    assert len(book["stages"]) == 14
    assert [s["id"] for s in book["stages"]] == [
        "discovery",
        "research",
        "business-case",
        "constitution",
        "requirements",
        "ux",
        "architecture",
        "security",
        "delivery-plan",
        "backlog",
        "build",
        "qa",
        "release",
        "operate",
    ]
    for stage in book["stages"]:
        assert stage["questions"]
        assert stage["research"]["required"] is True
        assert stage["industry_standards"]
        assert stage["brainstorm"]
        for question in stage["questions"]:
            assert question["allow_defer"] is True
            assert question["allow_unknown"] is True
            assert question["allow_decide"] is True
            assert question["allow_custom"] is True
            assert question["allow_research"] is True
            assert len(question["options"]) >= 4
            assert any(o["value"] == "research" for o in question["options"])
            assert any(o["label"] == "Brainstorm with me" for o in question["options"])
            assert any(o["label"] == "Defer to discovery" for o in question["options"])
            assert all(o["description"] for o in question["options"])
            assert question["help"]
            assert question["why"]


def test_start_returns_interview_and_next_step_menu(project: Path):
    started = _start(project)
    assert started["question_count"] >= 10
    assert started["status_update"].startswith("Stage 1 of 14")
    assert started["next_question"]["options"]
    assert started["research"]["required"] is True
    assert started["research"]["path"].endswith("research.md")


def test_answer_is_resumable_after_partial_capture(project: Path):
    _start(project)
    interview = run_sdd("playbook", "interview", "product-zero-to-one", root=project)
    first = interview["questions"][0]
    second = interview["questions"][1]
    saved = run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "1",
        "--question",
        first["id"],
        "--value",
        "Reduce reconciliation time by 50%",
        "--evidence",
        "interview-01.md",
        root=project,
    )
    assert saved["saved"] == first["id"]
    assert saved["progress"]["answered"] == 1
    run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        second["id"],
        "--value",
        "Finance operations lead",
        "--defer",
        "--note",
        "Validate with three more interviews.",
        root=project,
    )
    resumed = run_sdd("playbook", "resume", "product-zero-to-one", root=project)
    assert resumed["progress"]["answered"] == 2
    assert (
        first["id"]
        in resumed["progress"]["deferred"]
        + [q for q in resumed["questions"] if q["id"] == first["id"]]
        or resumed["progress"]["answered"] == 2
    )
    answers = json.loads((Path(resumed["resume_with"])).read_text(encoding="utf-8"))["answers"]
    assert answers[first["id"]]["values"] == ["Reduce reconciliation time by 50%"]
    assert answers[second["id"]]["choice"] == "deferred"
    assert answers[second["id"]]["note"] == "Validate with three more interviews."


def test_research_cache_is_cited_and_persisted(project: Path):
    _start(project)
    result = run_sdd(
        "playbook",
        "research",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--status",
        "complete",
        "--query",
        "jobs to be done product discovery",
        "--source",
        "https://www.producttalk.org/opportunity-solution-trees/",
        "--title",
        "Opportunity Solution Trees",
        "--published",
        "2023-12-06",
        "--finding",
        "Use outcome-first discovery before proposing a solution.",
        "--brief",
        "Start from the customer outcome and test the riskiest assumptions.",
        root=project,
    )
    assert result["research"]["status"] == "complete"
    assert result["research"]["sources"] == 1
    research_path = Path(result["research"]["path"])
    assert research_path.is_file()
    text = research_path.read_text(encoding="utf-8")
    assert "Opportunity Solution Trees" in text
    assert "https://www.producttalk.org/opportunity-solution-trees/" in text


def test_decide_and_unknown_choices_are_recorded(project: Path):
    _start(project)
    result = run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "assumptions",
        "--decide",
        "--note",
        "Facilitate assumption mapping with the team.",
        root=project,
    )
    assert result["choice"] == "decide"
    assert result["progress"]["needs_decision"] == ["assumptions"]
    unknown = run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "why-now",
        "--unknown",
        root=project,
    )
    assert unknown["choice"] == "unknown"
    assert "why-now" in unknown["progress"]["missing_required"]


def test_resume_can_jump_to_any_stage(project: Path):
    _start(project)
    resumed = run_sdd(
        "playbook",
        "resume",
        "product-zero-to-one",
        "--stage",
        "architecture",
        root=project,
    )
    assert resumed["stage"]["id"] == "architecture"
    assert resumed["stage"]["index"] == 7
    status = run_sdd("playbook", "status", "product-zero-to-one", root=project)
    assert status["current"] == 6
    assert status["stages"][0]["status"] == "skipped"


def test_legacy_nine_stage_state_migrates_on_resume(project: Path):
    started = _start(project)
    state_path = Path(started["state"])
    state = json.loads(state_path.read_text(encoding="utf-8"))
    state["stages"] = [
        {"id": sid, "name": sid.title(), "status": "pending", "evidence": [], "gate": None}
        for sid in (
            "setup",
            "validate",
            "constitution",
            "specify",
            "design",
            "build",
            "harden",
            "release",
            "closeout",
        )
    ]
    state["stages"][1]["status"] = "passed"
    state["stages"][1]["evidence"] = [{"criterion": "c1", "value": "old evidence"}]
    state["current"] = 3
    state["stages"][3]["status"] = "active"
    state_path.write_text(json.dumps(state), encoding="utf-8")
    resumed = run_sdd("playbook", "resume", "product-zero-to-one", root=project)
    assert resumed["stage"]["id"] == "requirements"
    status = run_sdd("playbook", "status", "product-zero-to-one", root=project)
    assert len(status["stages"]) == 14
    assert status["stages"][0]["status"] == "passed"
    assert status["stages"][0]["evidence"][0]["value"] == "old evidence"


def test_gate_response_always_contains_next_step_menu(project: Path):
    _start(project)
    book = run_sdd("playbook", "show", "product-zero-to-one")
    args = ["playbook", "gate", "product-zero-to-one"]
    for item in book["stages"][0]["gate"]["items"]:
        args += ["--item", f"{item['id']}=evidence"]
    passed = run_sdd(*args, root=project)
    assert passed["status"] == "passed"
    assert passed["next_question"]["options"]
    nxt = run_sdd("playbook", "next", "product-zero-to-one", root=project)
    assert nxt["status"] == "running"
    assert nxt["stage"] == "Market and user research"
    assert nxt["next_question"]["options"]


def test_question_batches_always_have_multiple_detailed_options(project: Path):
    started = _start(project)
    assert started["question_batches"]
    assert started["next_interview_question"]["research_required"] is True
    assert started["next_interview_question"]["research_request"]["queries"]
    for batch in started["question_batches"]:
        assert batch["question_tool"]["questions"]
        for question in batch["question_tool"]["questions"]:
            assert len(question["options"]) >= 4
            assert all(option["description"] for option in question["options"])
            assert any(option["label"].startswith("Research") for option in question["options"])


def test_research_request_options_are_persisted_and_reused(project: Path):
    started = _start(project)
    first = started["next_interview_question"]
    result = run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        first["question"],
        "--research-request",
        "--path",
        project,
    )
    assert result["choice"] == "research"
    assert result["research_request"]["question"] == "outcome"
    assert first["question"] in result["progress"]["research_pending"]
    researched = run_sdd(
        "playbook",
        "research",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "outcome",
        "--status",
        "complete",
        "--option",
        "Increase revenue|Create new sales or expansion revenue.",
        "--option",
        "Reduce operating cost|Remove manual work and rework.",
        "--finding",
        "Outcome must be measurable.",
        "--source",
        "https://example.com/source",
        "--title",
        "Example source",
        "--path",
        project,
    )
    assert researched["research"]["questions"] == 1
    interview = run_sdd(
        "playbook",
        "interview",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--path",
        project,
    )
    assert interview["questions"][0]["researched"] is True
    labels = [o["label"] for o in interview["questions"][0]["options"]]
    assert "Increase revenue" in labels
    assert "Reduce operating cost" in labels
    assert interview["next_interview_question"]["question"] != "outcome"


def test_first_question_has_brainstorm_and_defer_actions(project: Path):
    book = run_sdd("playbook", "show", "product-zero-to-one")
    options = book["stages"][0]["questions"][0]["options"]
    assert any(o["label"] == "Brainstorm with me" for o in options)
    assert any(o["label"] == "Defer to discovery" for o in options)


def test_brainstorm_returns_focused_question_tool(project: Path):
    _start(project)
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
    assert result["choice"] == "brainstorm"
    assert "outcome" in result["progress"]["brainstorm_pending"]
    request = result["brainstorm_request"]
    questions = request["question_tool"]["questions"]
    assert 3 <= len(questions) <= 5
    assert all(q["multiple"] is True for q in questions)
    assert all(len(q["options"]) >= 4 for q in questions)
    assert all(o["description"] for q in questions for o in q["options"])


def test_defer_to_discovery_blocks_gate_until_override(project: Path):
    _start(project)
    deferred = run_sdd(
        "playbook",
        "answer",
        "product-zero-to-one",
        "--stage",
        "discovery",
        "--question",
        "outcome",
        "--defer-to-discovery",
        "--note",
        "Assume finance teams reconcile weekly; validate with interviews.",
        "--path",
        project,
    )
    assert deferred["choice"] == "discovery"
    assert deferred["progress"]["open_discovery"] == ["outcome"]
    book = run_sdd("playbook", "show", "product-zero-to-one")
    args = ["playbook", "gate", "product-zero-to-one"]
    for item in book["stages"][0]["gate"]["items"]:
        args += ["--item", f"{item['id']}=evidence"]
    blocked = run_sdd(*args, root=project, expect=1)
    assert blocked["__exit__"] == 1
    assert "deferred discovery" in blocked["error"]
    overridden = run_sdd(
        *args,
        "--override",
        "--reason",
        "User accepts the discovery risk for this gate.",
        root=project,
    )
    assert overridden["status"] == "passed"
