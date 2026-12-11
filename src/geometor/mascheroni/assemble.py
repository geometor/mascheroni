"""Source-first auditable folio-to-codex assembly pipeline for GEOMETOR Mascheroni.

Deterministically compiles 100% of ``docsrc/geometria_del_compasso/`` from the
canonical source-first tree under ``resources/geometria_del_compasso/``:

- ``structure_map.json`` — declarative ``.. collection::`` containers (15) and
  ordered leaf metadata (55 units, 181 scans = 162 content + 19 non-content)
- ``folios/`` — 181 300-DPI scans, 162 visually vetted 1901 Palermo Centenary
  Italian diplomatic ``<NNNN>.rst`` transcriptions, ``<NNNN>.notes.rst`` logs,
  63 graphic manifests, 85 crops, and 85 calibrated ``.euclid-graphic`` SVGs
- ``en/`` — 55 English-track leaf sources (``<section>/<leaf>.rst``)
- ``summaries/`` — 70 summary sources (book root ``index.rst``, 14 section
  container ``<section>/index.rst``, and 55 leaf ``<section>/<leaf>.rst``)
- ``notes/`` — 55 critical notes prose sources (``<section>/<leaf>.rst``)
  augmented at assembly time with compact GitHub archival provenance colophons
- ``frontmatter/`` — standalone native book frontmatter (``title-it.rst``)

Usage::

    python -m geometor.mascheroni.assemble --check
    python -m geometor.mascheroni.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        load_structure_map,
        matte_dark_portrait,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        load_structure_map,
        matte_dark_portrait,
        migrate_inline_folios_to_frontmatter,
        parse_folio_rst,
        render_provenance_colophon,
        strip_superseded_png_pictures,
        sync_unit_graphics,
    )

__all__ = [
    "EDITION_SLUG",
    "PROVENANCE_BEGIN",
    "PROVENANCE_END",
    "assemble_edition",
    "collect_edition_folios",
    "compile_unit_italian",
    "compile_unit_notes",
    "default_repo_root",
    "discover_leaf_specs",
    "discover_ordered_units",
    "inject_provenance_into_notes",
    "main",
]

EDITION_SLUG = "geometria_del_compasso"
PROVENANCE_BEGIN = ".. BEGIN_FOLIO_PROVENANCE"
PROVENANCE_END = ".. END_FOLIO_PROVENANCE"
_UNIT_BREAK_RE = re.compile(r"^\.\.\s+unit-break::\s*(\S+)\s*$")
_FN_DEF_RE = re.compile(r"^\.\.\s+\[(\*|\d+|#[^\]]*)\]")
_SVG_PICTURE_RE = re.compile(r"^\.\.\s+picture::\s+(\S+\.svg)\s*$", re.MULTILINE)
_TRACKED_FOLIOS_HEADING_RE = re.compile(
    r"\n*Tracked Archival Folios\n-{3,}\n+(?=----|\.\.\s+BEGIN_FOLIO_PROVENANCE|\Z)"
)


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


def discover_leaf_specs(edition_dir: Path) -> list[tuple[str, dict[str, Any]]]:
    """Return ordered ``(rel_unit, leaf_spec)`` pairs from ``structure_map.json``."""
    smap = json.loads((edition_dir / "structure_map.json").read_text(encoding="utf-8"))
    specs: list[tuple[str, dict[str, Any]]] = []
    for sec in smap.get("sections", []):
        for idx, leaf in enumerate(sec.get("leaves", []), start=1):
            rel = leaf["path"].removeprefix(f"{EDITION_SLUG}/").removesuffix("/index")
            enriched = dict(leaf)
            enriched.setdefault("order", idx)
            specs.append((rel, enriched))
    return specs


def discover_ordered_units(edition_dir: Path) -> list[str]:
    """Return the 55 canonical leaf unit paths from ``structure_map.json``."""
    return [rel for rel, _ in discover_leaf_specs(edition_dir)]


def _clean_aux_track(raw_text: str) -> str:
    """Normalize auxiliary RST tracks (summaries, notes prose) without inline folios."""
    cleaned = migrate_inline_folios_to_frontmatter(raw_text)
    cleaned = _TRACKED_FOLIOS_HEADING_RE.sub("\n\n", cleaned)
    return cleaned


def compile_unit_italian(
    folios: list[FolioRecord],
    leaf_spec: dict[str, Any],
    rel_unit: str,
) -> str:
    """Compile a leaf's Italian ``it.rst`` purely from vetted folios and ``structure_map.json``."""
    heading = str(leaf_spec.get("title_it") or leaf_spec.get("title") or rel_unit)
    subtitle_it = str(leaf_spec.get("subtitle_it") or "")
    order_raw = leaf_spec.get("order")
    order_val = (
        int(order_raw)
        if isinstance(order_raw, int) or (isinstance(order_raw, str) and order_raw.isdigit())
        else None
    )
    canonical_id = str(leaf_spec.get("canonical_id") or "")

    compiled = assemble_unit_folios(
        folios,
        edition_slug="",
        heading=heading,
        subtitle=subtitle_it,
        canonical_id=canonical_id,
        order=order_val,
        track_type="it",
        rst_class="",
        anchor="",
        skip_leading_headings=True,
    )

    nav_title_it = str(leaf_spec.get("nav_title_it") or heading)
    breadcrumb_title_it = str(leaf_spec.get("breadcrumb_title_it") or nav_title_it)
    meta_fields = {
        "title": heading,
        "nav_title": nav_title_it,
        "breadcrumb_title": breadcrumb_title_it,
        "page": str(leaf_spec.get("page") or ""),
        "tracks": str(
            leaf_spec.get("tracks")
            or "English: index | Italian: it | Summary: summary | Notes: notes"
        ),
    }
    head_meta, rest = compiled.split("\n\n", 1)
    extra_meta = [
        f":{key}: {val}"
        for key, val in meta_fields.items()
        if val and f":{key}:" not in head_meta
    ]
    if extra_meta:
        compiled = head_meta + "\n" + "\n".join(extra_meta) + "\n\n" + rest

    anchors = [str(a) for a in (leaf_spec.get("anchors_it") or []) if str(a).strip()]
    if anchors:
        anchor_block = "\n".join(f".. _{a}:" for a in anchors)
        underline = "=" * max(3, len(heading))
        target_head = f"{heading}\n{underline}"
        compiled = compiled.replace(target_head, f"{anchor_block}\n\n{target_head}", 1)
    return compiled


def compile_unit_notes(
    notes_prose: str,
    folios: list[FolioRecord],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
) -> str:
    """Compile a leaf's ``notes.rst`` from source prose and compact GitHub provenance colophon."""
    cleaned_prose = _clean_aux_track(notes_prose)
    colophon_rst = render_provenance_colophon(
        folios,
        repo_root=repo_root,
        gh_org="geometor",
        gh_repo="mascheroni",
        gh_branch="main",
        unit_rel_docsrc=unit_rel_docsrc,
    ).strip()
    block = f"{PROVENANCE_BEGIN}\n\n{colophon_rst}\n\n{PROVENANCE_END}\n"
    if PROVENANCE_BEGIN in cleaned_prose and PROVENANCE_END in cleaned_prose:
        pattern = re.compile(
            re.escape(PROVENANCE_BEGIN) + r".*?" + re.escape(PROVENANCE_END) + r"\n?",
            re.DOTALL,
        )
        return pattern.sub(block, cleaned_prose, count=1)
    sep = "\n\n----\n\n" if cleaned_prose.strip() else ""
    return cleaned_prose.rstrip() + sep + block


def inject_provenance_into_notes(
    notes_path: Path,
    folios: list[FolioRecord],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
    write: bool = True,
) -> str:
    """Insert or refresh the GitHub scholar-audit provenance table in ``notes_path``."""
    existing = notes_path.read_text(encoding="utf-8") if notes_path.is_file() else ""
    updated = compile_unit_notes(
        existing,
        folios,
        repo_root=repo_root,
        unit_rel_docsrc=unit_rel_docsrc,
    )
    if write:
        notes_path.parent.mkdir(parents=True, exist_ok=True)
        notes_path.write_text(updated, encoding="utf-8")
    return updated


def _sync_text_file(
    target_path: Path,
    rendered: str,
    *,
    book_dir: Path,
    write: bool,
    diffs: list[str],
) -> bool:
    """Compare and optionally write ``rendered`` text to ``target_path``, recording check diffs."""
    existing = target_path.read_text(encoding="utf-8") if target_path.is_file() else None
    changed = existing != rendered
    if changed:
        if write:
            target_path.parent.mkdir(parents=True, exist_ok=True)
            target_path.write_text(rendered, encoding="utf-8")
        else:
            rel = target_path.relative_to(book_dir).as_posix()
            diffs.append(f"{EDITION_SLUG}/{rel}")
    return changed


def _expected_png_bytes(src_png: Path, *, kind: str, invert_png: bool) -> bytes:
    """Compute the deterministic compiled PNG bytes for a curated archival artwork plate."""
    if not invert_png and kind != "portrait":
        return src_png.read_bytes()
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_dst = Path(tmpdir) / src_png.name
        if invert_png:
            invert_archival_plate(src_png, tmp_dst)
        elif kind == "portrait":
            matte_dark_portrait(src_png, tmp_dst)
        else:
            shutil.copy2(src_png, tmp_dst)
        return tmp_dst.read_bytes()


def _sync_unit_assets(
    folios: list[FolioRecord],
    compiled_it: str,
    folios_dir: Path,
    unit_dir: Path,
    *,
    book_dir: Path,
    write: bool,
    diffs: list[str],
) -> list[str]:
    """Sync or verify all calibrated SVGs (including lacuna SVGs) and curated archival plates."""
    synced_names: list[str] = []
    handled_svgs: set[str] = set()

    if write:
        synced = sync_unit_graphics(
            folios,
            unit_dir,
            invert_art_pngs=True,
            prune_superseded_pngs=True,
        )
        synced_names.extend(synced["copied"])
        for rec in folios:
            for gfx in rec.graphics:
                if gfx.svg_file:
                    handled_svgs.add(gfx.svg_file)
    else:
        for rec in folios:
            if not rec.json_path:
                continue
            src_dir = rec.json_path.parent
            for gfx in rec.graphics:
                if gfx.svg_file:
                    handled_svgs.add(gfx.svg_file)
                    src_svg = src_dir / gfx.svg_file
                    dst_svg = unit_dir / gfx.svg_file
                    if src_svg.is_file():
                        if not dst_svg.is_file() or dst_svg.read_bytes() != src_svg.read_bytes():
                            rel = dst_svg.relative_to(book_dir).as_posix()
                            diffs.append(f"{EDITION_SLUG}/{rel}")
                src_png = src_dir / gfx.file
                dst_png = unit_dir / gfx.file
                if gfx.publish_png and src_png.is_file():
                    expected = _expected_png_bytes(
                        src_png,
                        kind=gfx.kind,
                        invert_png=gfx.invert_png,
                    )
                    if not dst_png.is_file() or dst_png.read_bytes() != expected:
                        rel = dst_png.relative_to(book_dir).as_posix()
                        diffs.append(f"{EDITION_SLUG}/{rel}")
                elif not gfx.publish_png and dst_png.is_file():
                    rel = dst_png.relative_to(book_dir).as_posix()
                    diffs.append(f"{EDITION_SLUG}/{rel}")

    # Sync standalone calibrated SVGs referenced in prose (e.g. 0057.g1.svg lacuna figure)
    for ref_svg in _SVG_PICTURE_RE.findall(compiled_it):
        svg_name = Path(ref_svg).name
        if svg_name in handled_svgs:
            continue
        src_svg = folios_dir / svg_name
        if not src_svg.is_file():
            continue
        handled_svgs.add(svg_name)
        dst_svg = unit_dir / svg_name
        src_bytes = src_svg.read_bytes()
        if not dst_svg.is_file() or dst_svg.read_bytes() != src_bytes:
            if write:
                unit_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src_svg, dst_svg)
            else:
                rel = dst_svg.relative_to(book_dir).as_posix()
                diffs.append(f"{EDITION_SLUG}/{rel}")
        if write:
            synced_names.append(svg_name)

    return synced_names


def assemble_edition(
    repo_root: Path | None = None,
    *,
    write: bool = True,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Audit and deterministically assemble 100% of *La Geometria del Compasso* from source."""
    root = (repo_root or default_repo_root()).resolve()
    edition_dir = root / "resources" / EDITION_SLUG
    book_dir = root / "docsrc" / EDITION_SLUG
    folios_dir = edition_dir / "folios"
    en_dir = edition_dir / "en"
    summaries_dir = edition_dir / "summaries"
    notes_dir = edition_dir / "notes"
    frontmatter_dir = edition_dir / "frontmatter"

    audit = audit_edition_structure(edition_dir)
    smap = load_structure_map(edition_dir)
    grouped = collect_edition_folios(root)
    leaf_specs = discover_leaf_specs(edition_dir)

    diffs: list[str] = []
    collections: list[dict[str, Any]] = []
    frontmatter_report: list[str] = []
    container_summaries_report: list[str] = []

    if not notes_only:
        collections = assemble_collection_containers(edition_dir, book_dir, write=write)
        if not write:
            for item in collections:
                if item.get("changed"):
                    diffs.append(f"{EDITION_SLUG}/{item['path']}")

        if frontmatter_dir.is_dir():
            for fm_src in sorted(frontmatter_dir.rglob("*.rst")):
                rel_fm = fm_src.relative_to(frontmatter_dir)
                fm_dst = book_dir / rel_fm
                fm_text = migrate_inline_folios_to_frontmatter(fm_src.read_text(encoding="utf-8"))
                _sync_text_file(fm_dst, fm_text, book_dir=book_dir, write=write, diffs=diffs)
                frontmatter_report.append(rel_fm.as_posix())

        for coll in smap.get("collections") or []:
            rel_c = str(coll.get("path") or "").strip().strip("/")
            sum_src = (
                (summaries_dir / rel_c / "index.rst")
                if rel_c
                else (summaries_dir / "index.rst")
            )
            if not sum_src.is_file():
                raise FileNotFoundError(f"Missing container summary source: {sum_src}")
            sum_dst = (book_dir / rel_c / "summary.rst") if rel_c else (book_dir / "summary.rst")
            sum_text = _clean_aux_track(sum_src.read_text(encoding="utf-8"))
            _sync_text_file(sum_dst, sum_text, book_dir=book_dir, write=write, diffs=diffs)
            container_summaries_report.append(sum_dst.relative_to(book_dir).as_posix())

    units_report: list[dict[str, Any]] = []
    for rel_unit, leaf_spec in leaf_specs:
        unit_dir = book_dir / rel_unit
        folios = grouped.get(rel_unit, [])
        if not folios:
            raise ValueError(f"No transcribed folios found for unit {rel_unit}")

        notes_src = notes_dir / f"{rel_unit}.rst"
        if not notes_src.is_file():
            raise FileNotFoundError(f"Missing notes prose source: {notes_src}")
        compiled_notes = compile_unit_notes(
            notes_src.read_text(encoding="utf-8"),
            folios,
            repo_root=root,
            unit_rel_docsrc=f"{EDITION_SLUG}/{rel_unit}",
        )
        _sync_text_file(
            unit_dir / "notes.rst",
            compiled_notes,
            book_dir=book_dir,
            write=write,
            diffs=diffs,
        )

        synced_graphics: list[str] = []
        if not notes_only:
            compiled_it = compile_unit_italian(folios, leaf_spec, rel_unit)
            _sync_text_file(
                unit_dir / "it.rst",
                compiled_it,
                book_dir=book_dir,
                write=write,
                diffs=diffs,
            )

            en_src = en_dir / f"{rel_unit}.rst"
            if not en_src.is_file():
                raise FileNotFoundError(f"Missing English track source: {en_src}")
            compiled_en = strip_superseded_png_pictures(
                en_src.read_text(encoding="utf-8"),
                folios,
            )
            compiled_en = migrate_inline_folios_to_frontmatter(
                compiled_en,
                explicit_folios=[r.folio_id for r in folios],
            )
            _sync_text_file(
                unit_dir / "index.rst",
                compiled_en,
                book_dir=book_dir,
                write=write,
                diffs=diffs,
            )

            sum_src = summaries_dir / f"{rel_unit}.rst"
            if not sum_src.is_file():
                raise FileNotFoundError(f"Missing leaf summary source: {sum_src}")
            compiled_sum = _clean_aux_track(sum_src.read_text(encoding="utf-8"))
            _sync_text_file(
                unit_dir / "summary.rst",
                compiled_sum,
                book_dir=book_dir,
                write=write,
                diffs=diffs,
            )

            synced_graphics = _sync_unit_assets(
                folios,
                compiled_it,
                folios_dir,
                unit_dir,
                book_dir=book_dir,
                write=write,
                diffs=diffs,
            )

        units_report.append(
            {
                "unit_id": rel_unit,
                "folios": [r.folio_id for r in folios],
                "synced_graphics": synced_graphics,
            }
        )

    ok = bool(audit["ok"]) and (write or not diffs)
    return {
        "edition": EDITION_SLUG,
        "ok": ok,
        "audit": audit,
        "collections": collections,
        "collections_count": len(collections),
        "frontmatter": frontmatter_report,
        "container_summaries": container_summaries_report,
        "units": units_report,
        "diffs": diffs,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for the GEOMETOR Mascheroni source-first codex assembler."""
    parser = argparse.ArgumentParser(
        description="GEOMETOR Mascheroni source-first folio-to-codex assembler"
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
        help="Dry-run audit and source-first parity check without writing files",
    )
    parser.add_argument(
        "--notes-only",
        action="store_true",
        help="Compile/check notes.rst and GitHub provenance tables only",
    )
    args = parser.parse_args(argv)

    report = assemble_edition(args.repo, write=not args.check, notes_only=args.notes_only)
    audit = report["audit"]
    mode = "DRY-RUN" if args.check else "ASSEMBLED"
    print(
        f"[{mode}] {report['edition']}: {audit['content_folios']}/{audit['total_scans']}"
        f" content folios, graphics={audit['total_graphics']},"
        f" collections={report['collections_count']},"
        f" units={len(report['units'])}, diffs={len(report['diffs'])},"
        f" audit_ok={audit['ok']}"
    )
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
