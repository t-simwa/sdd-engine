from __future__ import annotations

from pathlib import Path

from conftest import run_sdd


def test_plan_import_today_tick(plan_folder: Path):
    imported = run_sdd("plan", plan_folder, "init", "--vault", plan_folder / "vault")
    assert imported["phases"] == 1
    assert imported["tasks"] >= 5
    today = run_sdd("plan", plan_folder, "today")
    assert today["tasks"]
    tick = run_sdd(
        "plan",
        plan_folder,
        "tick",
        today["tasks"][0]["id"],
        "--evidence",
        "https://example.com/proof",
    )
    assert tick["done"] is True


def test_plan_gate_requires_evidence(plan_folder: Path):
    run_sdd("plan", plan_folder, "init", "--vault", plan_folder / "vault")
    hold = run_sdd("plan", plan_folder, "gate", "1")
    assert hold["decision"] == "hold"
    assert hold["missing_total"] >= 1
    override = run_sdd("plan", plan_folder, "gate", "1", "--override", "--reason", "example")
    assert override.get("override")


def test_plan_days_close_week_month_docs(plan_folder: Path):
    run_sdd("plan", plan_folder, "init", "--vault", plan_folder / "vault")
    days = run_sdd("plan", plan_folder, "days", "--phase", "1")
    assert days["written"] == 7
    assert run_sdd("plan", plan_folder, "close", "--shipped", "setup")["advanced"] is True
    assert Path(run_sdd("plan", plan_folder, "week")["weekly"]).is_file()
    assert Path(run_sdd("plan", plan_folder, "month")["monthly"]).is_file()
    assert run_sdd("plan", plan_folder, "doc", "sync", "--phase", "1", "--yes")["backup"]
    rendered = run_sdd("plan", plan_folder, "doc", "render", "--phase", "1")
    assert Path(rendered["txt"]).is_file() and Path(rendered["pdf"]).is_file()
    assert Path(run_sdd("plan", plan_folder, "vault")["vault"]).is_dir()
