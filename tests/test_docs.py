from __future__ import annotations

import json
from pathlib import Path

from conftest import REPO, run_sdd


def test_handbook_chapters_and_pdf():
    guide = REPO / "docs" / "guide"
    chapters = sorted(guide.glob("[0-9][0-9]-*.md"))
    assert len(chapters) == 23
    pdfs = sorted((guide / "pdf").glob("*.pdf"))
    assert len(pdfs) == 23
    for pdf in pdfs:
        assert pdf.read_bytes()[:4] == b"%PDF"
    combined = REPO / "guide" / "sdd-engine-handbook.md"
    assert combined.is_file() and len(combined.read_text(encoding="utf-8").split()) > 25000
    assert (REPO / "guide" / "sdd-engine-handbook.pdf").read_bytes()[:4] == b"%PDF"


def test_docs_cover_every_mode_and_stage():
    text = "\n".join(p.read_text(encoding="utf-8") for p in (REPO / "docs" / "guide").glob("*.md"))
    for mode in (REPO / "modes").glob("*.md"):
        assert mode.stem in text
    cat = json.loads((REPO / "assets/playbooks/catalog.json").read_text(encoding="utf-8"))
    for pb in cat["playbooks"]:
        assert pb["id"] in text
        for stage in pb["stages"]:
            assert stage["name"] in text


def test_docs_have_no_personal_paths_and_valid_links():
    guide = REPO / "docs" / "guide"
    for path in guide.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert "C:\\Users\\Ted" not in text
        for link in __import__("re").findall(r"\]\(([^)#]+)\)", text):
            if link.startswith(("http", "mailto")):
                continue
            target = (path.parent / link).resolve()
            assert target.exists(), f"{path.name}: missing link {link}"


def test_doc_pdf_command(tmp_path: Path):
    src = tmp_path / "doc.md"
    src.write_text(
        "# Title\n\nBody with a table.\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n", encoding="utf-8"
    )
    out = tmp_path / "doc.pdf"
    result = run_sdd("doc", "pdf", "--text", src, "--output", out)
    assert result["bytes"] > 0 and out.read_bytes()[:4] == b"%PDF"
