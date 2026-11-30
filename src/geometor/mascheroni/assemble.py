"""Auditable folio-to-codex assembly pipeline for GEOMETOR Mascheroni.

Compiles the 162 visually verified 1901 Palermo Centenary Italian folio
transcriptions under ``resources/geometria_del_compasso/folios/`` into all 55
Book Codex ``it.rst`` leaves under ``docsrc/geometria_del_compasso/``,
synchronizes all paired archival plates, and injects live GitHub scholar-audit
provenance tables into every leaf's ``notes.rst``.

Usage::

    python -m geometor.mascheroni.assemble --check
    python -m geometor.mascheroni.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        load_structure_map,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_table,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )

__all__ = [
    "EDITION_SLUG",
    "assemble_edition",
    "collect_edition_folios",
    "default_repo_root",
    "inject_provenance_into_notes",
    "main",
]

EDITION_SLUG = "geometria_del_compasso"
PROVENANCE_BEGIN = ".. BEGIN_FOLIO_PROVENANCE"
PROVENANCE_END = ".. END_FOLIO_PROVENANCE"
_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")
_FN_DEF_RE = re.compile(r"^\.\.\s+\[(\*|\d+|#[^\]]*)\]")


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/mascheroni`` repository."""
    return Path(__file__).resolve().parents[3]


def _normalize_unit_id(raw: str) -> str:
    """Strip any leading ``geometria_del_compasso/`` prefix to canonical relative unit ID."""
    cleaned = raw.strip().strip("/")
    prefix = f"{EDITION_SLUG}/"
    return cleaned[len(prefix) :] if cleaned.startswith(prefix) else cleaned


def _split_folio_sequential(
    rec: FolioRecord,
    active_unit: str,
) -> tuple[list[tuple[str, FolioRecord]], str]:
    """Split a multi-unit folio on ``.. unit-break::`` markers, preserving carryover."""
    rec_unit = _normalize_unit_id(rec.unit) if rec.unit else ""
    first_break_idx: int | None = None
    first_break_unit = ""
    for idx, blk in enumerate(rec.body_blocks):
        m = _UNIT_BREAK_RE.match(blk.strip())
        if m:
            first_break_idx = idx
            first_break_unit = _normalize_unit_id(m.group(1))
            break

    if (
        first_break_idx is not None
        and first_break_idx > 0
        and active_unit
        and first_break_unit == rec_unit
    ):
        current_unit = active_unit
    else:
        current_unit = rec_unit or active_unit

    segments: list[tuple[str, list[str]]] = []
    buf: list[str] = []
    for blk in rec.body_blocks:
        m = _UNIT_BREAK_RE.match(blk.strip())
        if m:
            if buf and current_unit:
                segments.append((current_unit, buf))
            current_unit = _normalize_unit_id(m.group(1))
            buf = []
        else:
            buf.append(blk)
    if buf and current_unit:
        segments.append((current_unit, buf))

    if not segments:
        return [], current_unit or active_unit

    if (
        len(segments) == 1
        and segments[0][0] == rec_unit
        and len(segments[0][1]) == len(rec.body_blocks)
    ):
        return [(segments[0][0], rec)], segments[0][0]

    out: list[tuple[str, FolioRecord]] = []
    for seg_unit, seg_blocks in segments:
        seg_text = "\n\n".join(seg_blocks)
        seg_graphics = [
            g
            for g in rec.graphics
            if g.file in seg_text or (g.svg_file and g.svg_file in seg_text)
        ]
        seg_footnotes: list[str] = []
        for fn in rec.footnote_blocks:
            m_fn = _FN_DEF_RE.match(fn.strip())
            if m_fn and f"[{m_fn.group(1)}]_" in seg_text:
                seg_footnotes.append(fn)
        seg_rec = FolioRecord(
            folio_id=rec.folio_id,
            rst_path=rec.rst_path,
            png_path=rec.png_path,
            notes_path=rec.notes_path,
            json_path=rec.json_path,
            page=rec.page,
            book=rec.book,
            section=rec.section,
            title=rec.title,
            language=rec.language,
            status=rec.status,
            unit=seg_unit,
            kind=rec.kind,
            signature=rec.signature,
            frontmatter=rec.frontmatter,
            body_blocks=seg_blocks,
            footnote_blocks=seg_footnotes,
            graphics=seg_graphics,
        )
        out.append((seg_unit, seg_rec))

    return out, out[-1][0]


def collect_edition_folios(repo_root: Path) -> dict[str, list[FolioRecord]]:
    """Load all transcribed content folios and group them by canonical relative unit ID."""
    edition_dir = repo_root / "resources" / EDITION_SLUG
    smap = load_structure_map(edition_dir)
    mapped = smap.get("folios", {}) if isinstance(smap, dict) else {}
    fdir = edition_dir / "folios"

    grouped: dict[str, list[FolioRecord]] = {}
    active_unit = ""
    for rst_path in sorted(fdir.glob("[0-9][0-9][0-9][0-9].rst")):
        if rst_path.name.endswith(".notes.rst"):
            continue
        fid = rst_path.stem
        rec = parse_folio_rst(rst_path, structure_entry=mapped.get(fid))
        if rec.kind in ("archive_boilerplate", "blank", "bound_with"):
            continue
        segs, active_unit = _split_folio_sequential(rec, active_unit)
        for seg_unit, seg_rec in segs:
            grouped.setdefault(seg_unit, []).append(seg_rec)
    return grouped


def discover_ordered_units(edition_dir: Path) -> list[str]:
    """Return the 55 canonical leaf unit paths from ``structure_map.json``."""
    smap = json.loads((edition_dir / "structure_map.json").read_text(encoding="utf-8"))
    units: list[str] = []
    for sec in smap.get("sections", []):
        for leaf in sec.get("leaves", []):
            rel = leaf["path"].removeprefix(f"{EDITION_SLUG}/").removesuffix("/index")
            units.append(rel)
    return units


def _extract_existing_leaf_preamble(
    rst_path: Path,
) -> tuple[dict[str, str], list[str], str]:
    """Read existing frontmatter fields, Sphinx anchors, and level-1 heading."""
    txt = rst_path.read_text(encoding="utf-8")
    meta: dict[str, str] = {}
    for line in txt.splitlines():
        if not line.strip():
            break
        m = re.match(r"^:([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if m:
            meta[m.group(1)] = m.group(2).strip()
    anchors = re.findall(r"(?m)^\.\.\s+_([^:]+):", txt)
    m_head = re.search(r"(?m)^([^\n]+)\n={3,}$", txt)
    heading = m_head.group(1).strip() if m_head else rst_path.parent.name
    return meta, anchors, heading


def inject_provenance_into_notes(
    notes_path: Path,
    folios: list[FolioRecord],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
    write: bool = True,
) -> str:
    """Insert or refresh the GitHub scholar-audit provenance table in ``notes_path``."""
    table_rst = render_provenance_table(
        folios,
        repo_root=repo_root,
        gh_org="geometor",
        gh_repo="mascheroni",
        gh_branch="main",
        unit_rel_docsrc=unit_rel_docsrc,
    ).strip()
    block = f"{PROVENANCE_BEGIN}\n\n{table_rst}\n\n{PROVENANCE_END}\n"
    existing = notes_path.read_text(encoding="utf-8") if notes_path.is_file() else ""
    if PROVENANCE_BEGIN in existing and PROVENANCE_END in existing:
        pattern = re.compile(
            re.escape(PROVENANCE_BEGIN) + r".*?" + re.escape(PROVENANCE_END) + r"\n?",
            re.DOTALL,
        )
        updated = pattern.sub(block, existing, count=1)
    else:
        sep = "\n\n----\n\n" if existing.strip() else ""
        updated = existing.rstrip() + sep + block
    if write:
        notes_path.write_text(updated, encoding="utf-8")
    return updated


def assemble_edition(
    repo_root: Path | None = None,
    *,
    write: bool = True,
) -> dict[str, Any]:
    """Audit and compile all 55 Italian leaves of *La Geometria del Compasso*."""
    root = (repo_root or default_repo_root()).resolve()
    edition_dir = root / "resources" / EDITION_SLUG
    book_dir = root / "docsrc" / EDITION_SLUG
    audit = audit_edition_structure(edition_dir)
    grouped = collect_edition_folios(root)
    ordered_units = discover_ordered_units(edition_dir)

    units_report: list[dict[str, Any]] = []
    for rel_unit in ordered_units:
        unit_dir = book_dir / rel_unit
        it_path = unit_dir / "it.rst"
        notes_path = unit_dir / "notes.rst"
        folios = grouped.get(rel_unit, [])
        if not folios:
            raise ValueError(f"No transcribed folios found for unit {rel_unit}")

        meta, anchors, heading = _extract_existing_leaf_preamble(it_path)
        order_val = int(meta["order"]) if meta.get("order", "").isdigit() else None
        canonical_id = meta.get("canonical_id", "")

        compiled = assemble_unit_folios(
            folios,
            edition_slug="",
            heading=heading,
            canonical_id=canonical_id,
            order=order_val,
            track_type="it",
            rst_class="",
            anchor="",
            skip_leading_headings=False,
        )

        extra_meta: list[str] = []
        for key in ("title", "nav_title", "breadcrumb_title", "page", "tracks"):
            if key in meta and f":{key}:" not in compiled.split("\n\n", 1)[0]:
                extra_meta.append(f":{key}: {meta[key]}")
        if extra_meta:
            head_meta, rest = compiled.split("\n\n", 1)
            compiled = head_meta + "\n" + "\n".join(extra_meta) + "\n\n" + rest

        if anchors:
            anchor_block = "\n".join(f".. _{a}:" for a in anchors)
            underline = "=" * max(3, len(heading))
            target_head = f"{heading}\n{underline}"
            compiled = compiled.replace(target_head, f"{anchor_block}\n\n{target_head}", 1)

        if write:
            it_path.write_text(compiled, encoding="utf-8")
            en_path = unit_dir / "index.rst"
            if en_path.is_file():
                en_txt = en_path.read_text(encoding="utf-8")
                en_txt = strip_superseded_png_pictures(en_txt, folios)
                en_txt = migrate_inline_folios_to_frontmatter(
                    en_txt,
                    explicit_folios=[r.folio_id for r in folios],
                )
                en_path.write_text(en_txt, encoding="utf-8")
            for aux_name in ("summary.rst", "notes.rst"):
                aux_path = unit_dir / aux_name
                if aux_path.is_file():
                    aux_txt = aux_path.read_text(encoding="utf-8")
                    aux_txt = migrate_inline_folios_to_frontmatter(aux_txt)
                    aux_txt = re.sub(
                        r"\n*Tracked Archival Folios\n-{3,}\n+"
                        r"(?=----|\.\.\s+BEGIN_FOLIO_PROVENANCE|\Z)",
                        "\n\n",
                        aux_txt,
                    )
                    aux_path.write_text(aux_txt, encoding="utf-8")

        synced = (
            sync_unit_graphics(
                folios,
                unit_dir,
                invert_art_pngs=True,
                prune_superseded_pngs=True,
            )
            if write
            else {"copied": [], "missing_png": [], "missing_svg": []}
        )
        inject_provenance_into_notes(
            notes_path,
            folios,
            repo_root=root,
            unit_rel_docsrc=f"{EDITION_SLUG}/{rel_unit}",
            write=write,
        )
        units_report.append(
            {
                "unit_id": rel_unit,
                "folios": [r.folio_id for r in folios],
                "synced_graphics": synced["copied"],
            }
        )

    if write:
        # Migrate any inline .. folio:: blocks on book root, title-it, and section containers
        for extra_rst in sorted(book_dir.rglob("*.rst")):
            txt = extra_rst.read_text(encoding="utf-8")
            if ".. folio::" in txt:
                migrated = migrate_inline_folios_to_frontmatter(txt)
                extra_rst.write_text(migrated, encoding="utf-8")

    return {"edition": EDITION_SLUG, "audit": audit, "units": units_report}


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for the GEOMETOR Mascheroni auditable folio assembler."""
    parser = argparse.ArgumentParser(
        description="GEOMETOR Mascheroni auditable folio-to-codex assembler"
    )
    parser.add_argument(
        "--repo",
        type=Path,
        default=default_repo_root(),
        help="Path to mascheroni repository root",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and assembly without writing files",
    )
    args = parser.parse_args(argv)

    report = assemble_edition(args.repo, write=not args.check)
    audit = report["audit"]
    mode = "DRY-RUN" if args.check else "ASSEMBLED"
    print(
        f"[{mode}] {report['edition']}: {audit['content_folios']}/{audit['total_scans']}"
        f" content folios, graphics={audit['total_graphics']},"
        f" units={len(report['units'])}, audit_ok={audit['ok']}"
    )
    return 0 if audit["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
