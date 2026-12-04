from __future__ import annotations

from conftest import run_sdd


def test_root_menu_has_only_two_choices():
    menu = run_sdd("menu")
    labels = [o["label"] for o in menu["root"]["options"]]
    assert labels == ["Start a playbook", "Explore all features"]
    assert menu["playbook_flow"] == ["domain", "playbook", "project"]


def test_feature_catalog_covers_every_mode_and_internal_category():
    menu = run_sdd("menu")
    ids = {f["id"] for f in menu["features"]}
    assert len(ids) == 62
    assert {"specify", "bug-assess", "plan-init", "doctor", "artifact", "playbook-start"} <= ids
    categories = {c["id"] for c in menu["categories"]}
    assert {
        "playbooks",
        "build",
        "bug",
        "assessment",
        "plan",
        "project",
        "customize",
        "inspect",
    } <= categories
    for feature in menu["features"]:
        assert feature["name"]
        assert feature["purpose"]
        assert feature["inputs"]
        assert feature["usage"]
        assert feature["category"]


def test_feature_category_and_search_filters():
    build = run_sdd("menu", "--category", "build")
    assert build["category"]["id"] == "build"
    assert all(f["category"] == "build" for f in build["features"])
    search = run_sdd("menu", "--search", "bug")
    assert search["features"]
    assert all("bug" in (f["id"] + f["name"] + f["purpose"]).lower() for f in search["features"])
