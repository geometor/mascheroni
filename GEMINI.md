# GEOMETOR • `mascheroni`

the Italian geometer whose 1797 La Geometria del Compasso proved that every Euclidean construction can be executed with the compass alone

---

## 1. Repository Identity & Archetype

- **Organization**: `geometor` (`GEOMETOR`)
- **Package**: `geometor.mascheroni` (`src/geometor/mascheroni/`)
- **Archetype**: `codex`
- **Work**: *La Geometria del Compasso* — Lorenzo Mascheroni

---

## 2. Architectural & Editorial Mandates

1. **Python 3.13 & Exact Symbolic Standards**:
   - Every Python module begins with a module docstring followed immediately by `from __future__ import annotations`, built-in generic types (`list`, `dict`, `tuple`, `X | Y`), Google-style docstrings, and an explicit `__all__`.
   - Zero `float` or `sympy.Float` approximations in symbolic geometry constructions.
2. **Digital Scriptorium Codex Discipline (`codex`)**:
   - **Multimodal Scan Vision Over OCR**: Always inspect 300 DPI archival page scans directly via `view_file`; never rely on `pdftotext`, `pypdf`, or embedded OCR text layers for transcription, formulas, or geometric labels.
   - **Strict Content / Code Separation**: Keep `docsrc/geometria_del_compasso/` (`:layout: book`) dedicated to faithful source transcription, translations, scholarly apparatus, and calibrated `.euclid-graphic` SVGs—never embed executable `py_file` scripts inside historical treatise tracks.
   - **Source-First Auditable Folio Pipeline**: Visually vetted per-folio Italian transcriptions (`resources/geometria_del_compasso/folios/<NNNN>.{rst,notes.rst,json}`), canonical `structure_map.json` (181 scans = 162 content + 19 non-content, 15 declarative `.. collection::` containers, 55 leaves), `resources/geometria_del_compasso/{en,summaries,notes,frontmatter}/`, and `resources/folio_reviews.json` compile deterministically into 100% of `docsrc/geometria_del_compasso/` (all 337 files) via `src/geometor/mascheroni/assemble.py` (`publish assemble`).
   - **Git Hygiene**: Never commit `.pdf` files or raw raster scan directories (`resources/**/scans/*.png`) to git.

---

## 3. Verification Commands (Offline Sandbox Safe)

```bash
uv run --no-sync pytest
ruff check src tests demos
publish build
```
