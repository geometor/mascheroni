"""Publication-grade primary-source title parity & heading hygiene regression tests."""

from __future__ import annotations

import json
import re
from pathlib import Path

from geometor.mascheroni.assemble import collect_edition_folios, discover_leaf_specs

REPO_ROOT = Path(__file__).resolve().parents[1]
EDITION_DIR = REPO_ROOT / "resources" / "geometria_del_compasso"
CODEX_DIR = REPO_ROOT / "docsrc" / "geometria_del_compasso"

EXPECTED_CONTAINERS: dict[str, tuple[str, str]] = {
    "00-preface": (
        "Preface & Dedication to Bonaparte",
        "Prefazione e dedica a Bonaparte",
    ),
    "01-book-01": ("Book I: Preliminary", "Libro Primo: Preliminare"),
    "02-book-02": (
        "Book II: Of the Division of the Circumference and of Circular Arcs",
        "Libro Secondo: Della divisione della circonferenza e degli archi del cerchio",
    ),
    "03-book-03": (
        "Book III: Of the Multiplication and Division of Distances in a Straight Line",
        "Libro Terzo: Della moltiplicazione e divisione delle distanze in linea retta",
    ),
    "04-book-04": (
        "Book IV: Of the Addition and Subtraction of Distances; "
        "of the Position of Perpendiculars and Parallels",
        "Libro Quarto: Dell'addizione e sottrazione delle distanze; "
        "della situazione delle perpendicolari e delle parallele",
    ),
    "05-book-05": (
        "Book V: Of Proportional Distances",
        "Libro Quinto: Delle distanze proporzionali",
    ),
    "06-book-06": ("Book VI: Of Roots", "Libro Sesto: Delle radici"),
    "07-book-07": (
        "Book VII: Of the Intersection of Straight Lines with Circular Arcs and with One Another",
        "Libro Settimo: Della intersezione delle rette cogli archi di cerchio e tra loro",
    ),
    "08-book-08": (
        "Book VIII: Of the Construction, Multiplication, and Division of Angles "
        "and of Trigonometric Lines",
        "Libro Ottavo: Della costruzione, moltiplicazione e divisione degli angoli "
        "e delle linee trigonometriche",
    ),
    "09-book-09": (
        "Book IX: Of Similar Figures and Regular Polygons",
        "Libro Nono: Delle figure simili e dei poligoni regolari",
    ),
    "10-book-10": ("Book X: Of Centers", "Libro Decimo: Dei centri"),
    "11-book-11": ("Book XI: Miscellaneous Problems", "Libro Undecimo: Problemi varj"),
    "12-book-12": (
        "Book XII: Problems by Approximation",
        "Libro Duodecimo: Problemi per approssimazione",
    ),
    "13-index": ("Index", "Indice"),
}

EXPECTED_FRONT_BACK_LEAVES: dict[str, tuple[str, str]] = {
    "00-preface/01-portrait-title": ("Portrait & Title Page", "Ritratto e frontespizio"),
    "00-preface/02-fazzari-biography": (
        "Lorenzo Mascheroni and His Mathematical Works (I)",
        "Lorenzo Mascheroni e le sue opere matematiche (I)",
    ),
    "00-preface/03-fazzari-critical-note": (
        "Lorenzo Mascheroni and His Mathematical Works (II)",
        "Lorenzo Mascheroni e le sue opere matematiche (II)",
    ),
    "00-preface/04-dedication-bonaparte": (
        "To Bonaparte the Italic",
        "A Bonaparte l'italico",
    ),
    "00-preface/05-mascheroni-preface-i": ("Preface (I)", "Prefazione (I)"),
    "00-preface/06-mascheroni-preface-ii": ("Preface (II)", "Prefazione (II)"),
    "13-index/01-indice": ("Index", "Indice"),
}

_ARTICLE_RANGE_RE = re.compile(r"^§§?\s+\d+(?:–\d+)?$")
_ARTICLE_START_RE = re.compile(r"^\*{0,2}(\d+)\.\*{0,2}\s+")
_FORBIDDEN_TITLE_PATTERNS = re.compile(
    r"(\bpp?\.\s*[IVX0-9]|\bFig\.\s*\d|:math:|√|∛|½|\(1901\)|\(Palermo,\s*1901\))",
    re.IGNORECASE,
)
_ENGLISH_NAV_WORDS_RE = re.compile(
    r"\b(Portrait|Title|Page|Biography|Preface|Dedication|Archival|Problem|Principles|Notation|Division|Roots|Intersection|Angles|Polygons|Centers|Ovals|Kepler|Platonic|Equations|Sphere|Cube)\b"
)
_LACUNA_UNITS = frozenset(
    {
        "02-book-02/05-sec-45-golden-arc",
        "03-book-03/01-sec-64-doubling",
        "03-book-03/02-sec-66-bisection",
    }
)


def _parse_frontmatter(path: Path) -> dict[str, str]:
    """Parse leading RST bibliographic fields."""
    meta: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped:
            if meta:
                break
            continue
        if stripped.startswith(":") and ":" in stripped[1:]:
            key, val = stripped[1:].split(":", 1)
            meta[key.strip()] = val.strip()
        else:
            break
    return meta


def _parse_headings(path: Path) -> list[tuple[str, str, int]]:
    """Return ``[(adornment_char, heading_text, underline_len), ...]`` for an RST file."""
    lines = path.read_text(encoding="utf-8").splitlines()
    headings: list[tuple[str, str, int]] = []
    idx = 0
    while idx < len(lines) - 1:
        text = lines[idx].strip()
        under = lines[idx + 1].strip()
        if (
            text
            and not text.startswith((":", "..", "|", "+", "*"))
            and len(under) >= 3
            and len(set(under)) == 1
            and under[0] in "=-~^\"+#*`"
        ):
            headings.append((under[0], text, len(under)))
            idx += 2
            continue
        idx += 1
    return headings


def test_book_container_primary_source_titles() -> None:
    """Verify all 14 Book/frontmatter/index containers match the 1797/1901 witness."""
    smap = json.loads((EDITION_DIR / "structure_map.json").read_text(encoding="utf-8"))
    by_id = {sec["id"]: sec for sec in smap["sections"]}
    assert set(by_id) == set(EXPECTED_CONTAINERS)

    for sec_id, (exp_en, exp_it) in EXPECTED_CONTAINERS.items():
        sec = by_id[sec_id]
        assert sec["title"] == exp_en
        assert sec["title_it"] == exp_it

        idx_path = CODEX_DIR / sec_id / "index.rst"
        meta = _parse_frontmatter(idx_path)
        headings = _parse_headings(idx_path)
        assert meta["title"] == exp_en
        assert [h[1] for h in headings if h[0] == "="] == [exp_en]
        assert f".. rubric:: *{exp_it}*" in idx_path.read_text(encoding="utf-8")

        sum_path = CODEX_DIR / sec_id / "summary.rst"
        sum_meta = _parse_frontmatter(sum_path)
        sum_h1s = [h[1] for h in _parse_headings(sum_path) if h[0] == "="]
        assert sum_meta["title"] == f"{exp_en} — Summary"
        assert sum_h1s == [f"{exp_en} — Summary"]
        assert ".. rubric::" in sum_path.read_text(encoding="utf-8")


def test_leaf_primary_source_title_parity_and_track_purity() -> None:
    """Verify all 55 leaves enforce primary-source title parity across all four tracks."""
    grouped = collect_edition_folios(REPO_ROOT)
    specs = discover_leaf_specs(EDITION_DIR)
    assert len(specs) == 55

    for rel, spec in specs:
        en_path = CODEX_DIR / rel / "index.rst"
        it_path = CODEX_DIR / rel / "it.rst"
        sum_path = CODEX_DIR / rel / "summary.rst"
        notes_path = CODEX_DIR / rel / "notes.rst"

        en_meta = _parse_frontmatter(en_path)
        it_meta = _parse_frontmatter(it_path)
        sum_meta = _parse_frontmatter(sum_path)
        notes_meta = _parse_frontmatter(notes_path)

        en_h1s = [h[1] for h in _parse_headings(en_path) if h[0] == "="]
        it_h1s = [h[1] for h in _parse_headings(it_path) if h[0] == "="]
        sum_h1s = [h[1] for h in _parse_headings(sum_path) if h[0] == "="]
        notes_h1s = [h[1] for h in _parse_headings(notes_path) if h[0] == "="]

        assert len(en_h1s) == 1, f"Expected single H1 in {en_path}: {en_h1s}"
        assert len(it_h1s) == 1, f"Expected single H1 in {it_path}: {it_h1s}"
        assert len(sum_h1s) == 1, f"Expected single H1 in {sum_path}: {sum_h1s}"
        assert len(notes_h1s) == 1, f"Expected single H1 in {notes_path}: {notes_h1s}"

        en_h1, it_h1 = en_h1s[0], it_h1s[0]
        assert en_meta["title"] == en_h1 == spec["title"]
        assert it_meta["title"] == it_h1 == spec["title_it"]
        assert en_meta.get("excerpt"), f"Missing :excerpt: in {en_path}"

        # Zero English words in Italian track titles or nav/breadcrumb metadata
        for key in ("title", "nav_title", "breadcrumb_title"):
            assert not _ENGLISH_NAV_WORDS_RE.search(it_meta[key]), (
                f"English leaked into {it_path} :{key}: {it_meta[key]!r}"
            )

        # Zero forbidden page/figure/math artifacts in H1 across all 4 tracks
        for label, h1 in (
            ("en", en_h1),
            ("it", it_h1),
            ("sum", sum_h1s[0]),
            ("notes", notes_h1s[0]),
        ):
            assert not _FORBIDDEN_TITLE_PATTERNS.search(h1), (
                f"Forbidden artifact in {rel} ({label}) H1: {h1!r}"
            )

        if rel in EXPECTED_FRONT_BACK_LEAVES:
            exp_en, exp_it = EXPECTED_FRONT_BACK_LEAVES[rel]
            assert en_h1 == exp_en
            assert it_h1 == exp_it
        else:
            # Book leaf: pure authentic § / §§ article-range identifier
            assert _ARTICLE_RANGE_RE.fullmatch(en_h1), (
                f"Non-canonical EN leaf H1 in {rel}: {en_h1!r}"
            )
            assert en_h1 == it_h1, (
                f"EN/IT mismatch on article-range leaf {rel}: {en_h1!r} vs {it_h1!r}"
            )

            # Verify article range matches actual numbered articles in folios
            if rel not in _LACUNA_UNITS:
                nums = [
                    int(m.group(1))
                    for rec in grouped[rel]
                    for blk in rec.body_blocks
                    for ln in blk.splitlines()
                    if (m := _ARTICLE_START_RE.match(ln.strip())) and 1 <= int(m.group(1)) <= 280
                ]
                assert nums, f"No numbered articles parsed from folios for {rel}"
                expected_range = (
                    f"§ {nums[0]}"
                    if min(nums) == max(nums)
                    else f"§§ {min(nums)}–{max(nums)}"
                )
                assert en_h1 == expected_range, (
                    f"Article range drift in {rel}: {en_h1!r} != {expected_range!r}"
                )

        # Summary & Notes H1s and topical .. rubric::
        assert sum_meta["title"] == sum_h1s[0] == f"{en_h1} — Summary"
        assert notes_meta["title"] == notes_h1s[0] == f"{en_h1} — Critical Notes"
        assert ".. rubric::" in sum_path.read_text(encoding="utf-8")
        assert ".. rubric::" in notes_path.read_text(encoding="utf-8")

        # Compact provenance colophon in notes.rst (no legacy list-table)
        notes_text = notes_path.read_text(encoding="utf-8")
        assert ".. container:: provenance-colophon" in notes_text
        assert ".. list-table:: Primary-Source Folio Traceability" not in notes_text


def test_rst_heading_underlines_and_preexisting_sources_hygiene() -> None:
    """Verify every RST heading underline is valid, zero ALL-CAPS headings, and clean sources/."""
    for rst_path in sorted(CODEX_DIR.rglob("*.rst")):
        headings = _parse_headings(rst_path)
        for char, text, under_len in headings:
            assert under_len >= len(text), (
                f"Short RST underline ({under_len} < {len(text)}) for {text!r} in {rst_path}"
            )
            assert not (text.isupper() and len(text) > 2), (
                f"ALL-CAPS heading {text!r} ({char}) in {rst_path}"
            )
            if char == "=":
                assert ":math:" not in text, f":math: role in H1 {text!r} in {rst_path}"

    sources_dir = REPO_ROOT / "docsrc" / "sources"
    assert not (sources_dir / "_stats.rst.inc").exists()
    assert "_stats.rst.inc" not in (sources_dir / "index.rst").read_text(encoding="utf-8")
