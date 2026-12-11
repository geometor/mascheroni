"""Tests for the source-first folio-to-codex assembly pipeline in ``geometor.mascheroni``."""

from __future__ import annotations

import json
import os
import shutil
from pathlib import Path

from geometor.mascheroni.assemble import (
    EDITION_SLUG,
    PROVENANCE_BEGIN,
    PROVENANCE_END,
    assemble_edition,
    discover_ordered_units,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
EDITION_DIR = REPO_ROOT / "resources" / EDITION_SLUG
BOOK_DIR = REPO_ROOT / "docsrc" / EDITION_SLUG


def _clone_edition_sources(src_edition: Path, dst_edition: Path) -> None:
    """Copy/hardlink source-first edition assets (excluding large PDFs) into ``dst_edition``."""
    dst_edition.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_edition / "structure_map.json", dst_edition / "structure_map.json")
    for folder in ("en", "summaries", "notes", "frontmatter", "folios"):
        src_dir = src_edition / folder
        dst_dir = dst_edition / folder
        for src_file in src_dir.rglob("*"):
            if not src_file.is_file():
                continue
            dst_file = dst_dir / src_file.relative_to(src_dir)
            dst_file.parent.mkdir(parents=True, exist_ok=True)
            try:
                os.link(src_file, dst_file)
            except OSError:
                shutil.copy2(src_file, dst_file)


def test_mascheroni_auditable_folio_pipeline_dry_run() -> None:
    """Verify 181 scans, 162 content folios, 107 crops, 15 containers, and 55 units pass check."""
    report = assemble_edition(REPO_ROOT, write=False)
    audit = report["audit"]

    assert report["ok"] is True
    assert report["diffs"] == []
    assert report["collections_count"] == 15
    assert all(not c["changed"] for c in report["collections"])
    assert report["frontmatter"] == ["title-it.rst"]
    assert len(report["container_summaries"]) == 15
    assert audit["has_structure_map"] is True
    assert audit["total_scans"] == 181
    assert audit["content_folios"] == 162
    assert audit["unmapped_scans"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["missing_crops"] == []
    assert audit["missing_svgs"] == []
    assert audit["ok"] is True
    assert len(report["units"]) == 55


def test_source_first_resources_completeness() -> None:
    """Verify canonical ``resources/geometria_del_compasso/{en,summaries,notes,frontmatter}/``."""
    smap = json.loads((EDITION_DIR / "structure_map.json").read_text(encoding="utf-8"))
    units = discover_ordered_units(EDITION_DIR)
    assert len(units) == 55

    en_files = sorted(
        p.relative_to(EDITION_DIR / "en").with_suffix("").as_posix()
        for p in (EDITION_DIR / "en").rglob("*.rst")
    )
    assert en_files == sorted(units)

    notes_files = sorted(
        p.relative_to(EDITION_DIR / "notes").with_suffix("").as_posix()
        for p in (EDITION_DIR / "notes").rglob("*.rst")
    )
    assert notes_files == sorted(units)

    for rel in units:
        notes_src = (EDITION_DIR / "notes" / f"{rel}.rst").read_text(encoding="utf-8")
        assert PROVENANCE_BEGIN not in notes_src, f"Generated provenance leaked into {rel}"
        assert PROVENANCE_END not in notes_src, f"Generated provenance leaked into {rel}"

    expected_summaries: set[str] = {f"{rel}.rst" for rel in units}
    for coll in smap["collections"]:
        rel_c = str(coll.get("path") or "").strip().strip("/")
        expected_summaries.add(f"{rel_c}/index.rst" if rel_c else "index.rst")
    actual_summaries = {
        p.relative_to(EDITION_DIR / "summaries").as_posix()
        for p in (EDITION_DIR / "summaries").rglob("*.rst")
    }
    assert actual_summaries == expected_summaries
    assert len(actual_summaries) == 70

    assert (EDITION_DIR / "frontmatter" / "title-it.rst").is_file()

    for sec in smap["sections"]:
        for leaf in sec["leaves"]:
            for key in (
                "order",
                "nav_title",
                "breadcrumb_title",
                "nav_title_it",
                "breadcrumb_title_it",
                "page",
                "tracks",
                "anchors_it",
            ):
                assert key in leaf and leaf[key], f"Missing {key!r} on leaf {leaf['path']}"


def test_source_first_clean_room_rebuild_and_idempotence(tmp_path: Path) -> None:
    """Verify 100% of ``docsrc/geometria_del_compasso/`` rebuilds byte-for-byte from source."""
    tmp_repo = tmp_path / "mascheroni"
    _clone_edition_sources(EDITION_DIR, tmp_repo / "resources" / EDITION_SLUG)
    (tmp_repo / "docsrc").mkdir(parents=True, exist_ok=True)

    # Empty docsrc fails --check with all 359 expected files reported as diffs
    pre_check = assemble_edition(tmp_repo, write=False)
    assert pre_check["ok"] is False
    assert len(pre_check["diffs"]) == 359

    # Full assembly builds the entire codex cleanly from scratch
    built = assemble_edition(tmp_repo, write=True)
    assert built["ok"] is True
    assert built["audit"]["ok"] is True
    assert built["collections_count"] == 15
    assert len(built["units"]) == 55

    # Immediate --check confirms zero diffs (100% idempotence)
    post_check = assemble_edition(tmp_repo, write=False)
    assert post_check["ok"] is True
    assert post_check["diffs"] == []

    # Every single compiled file matches committed docsrc/geometria_del_compasso/ byte-for-byte
    rebuilt_book = tmp_repo / "docsrc" / EDITION_SLUG
    expected_rel = sorted(
        p.relative_to(BOOK_DIR).as_posix() for p in BOOK_DIR.rglob("*") if p.is_file()
    )
    rebuilt_rel = sorted(
        p.relative_to(rebuilt_book).as_posix() for p in rebuilt_book.rglob("*") if p.is_file()
    )
    assert rebuilt_rel == expected_rel
    assert len(rebuilt_rel) == 359

    for rel in expected_rel:
        assert (rebuilt_book / rel).read_bytes() == (BOOK_DIR / rel).read_bytes(), (
            f"Clean-room rebuild mismatch at {rel}"
        )

    # Mutating a compiled file is caught by --check and healed by write=True
    sample = rebuilt_book / "01-book-01" / "01-sec-01-definitions" / "index.rst"
    sample.write_text(sample.read_text(encoding="utf-8") + "\ndrift\n", encoding="utf-8")
    drift_check = assemble_edition(tmp_repo, write=False)
    assert drift_check["ok"] is False
    assert f"{EDITION_SLUG}/01-book-01/01-sec-01-definitions/index.rst" in drift_check["diffs"]

    healed = assemble_edition(tmp_repo, write=True)
    assert healed["ok"] is True
    assert assemble_edition(tmp_repo, write=False)["diffs"] == []
