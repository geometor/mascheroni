=========
changelog
=========

0.2.5 (2026-12-06)
------------------

- **Publication-Grade Title & Track-Language Parity**: Verified all 14 containers and 55 leaves directly against the 300-DPI Palermo 1901 scans (``0013``–``0145`` and printed *Indice* ``0177``), restoring Mascheroni's complete Italian Book I–XII titles verbatim (including missing ``della situazione`` in *Libro Quarto*) and faithful English translations, removing all ``(pp. III–IX)`` / ``(Palermo, 1901)`` page-range citations and invented editorial subtitles across Books I–XII in favor of Mascheroni's authentic continuous article numbering (``§§ 1–5`` through ``§§ 273–280``), emitting Italian ``:nav_title:`` / ``:breadcrumb_title:`` on all 55 ``it.rst`` pages, and moving all scannable topics into ``:excerpt:`` cards and ``.. rubric::`` headers inside ``summary.rst`` and ``notes.rst``.
- **Provenance Colophon & Hygiene**: Upgraded ``src/geometor/mascheroni/assemble.py`` to emit compact ``.. container:: provenance-colophon`` blocks via ``render_provenance_colophon`` and ``skip_leading_headings=True``, preserved clean ``docsrc/sources/`` without ``_stats.rst.inc``, and added ``tests/test_title_parity.py``.
- **Verification**: Passed ``publish assemble --check`` (``diffs=[]``, 55 units), ``publish audit-book --strict`` (``0`` errors/warnings), ``publish folio-links`` (683/683 badges resolved), ``pytest`` (22 passed), ``ruff`` (``0`` issues), and ``publish build --clean`` (``0`` warnings).

0.2.4 (2026-12-03)
------------------

- **100% Source-First Digital Scriptorium Architecture**: Migrated all 55 English leaf tracks (``resources/geometria_del_compasso/en/``), all 70 container and leaf summaries (``resources/geometria_del_compasso/summaries/``), all 55 critical notes prose files (``resources/geometria_del_compasso/notes/``), native title page (``resources/geometria_del_compasso/frontmatter/title-it.rst``), and declarative Italian-track leaf metadata (``structure_map.json``) into canonical source-first folders under ``resources/geometria_del_compasso/`` without altering ``folios/``.
- **Deterministic Full-Codex Assembly & Verification**: Upgraded ``src/geometor/mascheroni/assemble.py`` so ``publish assemble`` deterministically rebuilds all 337 files in ``docsrc/geometria_del_compasso/`` (15 ``.. collection::`` containers, 15 container summaries, ``title-it.rst``, 220 leaf track files, 85 calibrated SVGs including lacuna reconstruction ``0057.g1.svg``, and matted frontispiece ``0013.g1.png``) with exact ``--check`` diff reporting (``0`` diffs) and added clean-room rebuild/idempotence tests in ``tests/test_assemble.py``.

0.2.3 (2026-12-01)
------------------

- **Declarative Collection Container Assembly**: Wired all 15 Book Codex ``.. collection::`` container pages into ``structure_map.json["collections"]`` so ``publish assemble`` deterministically builds every book/chapter container and live ``docsrc/sources/_stats.rst.inc`` coverage stats from source (0 diffs under ``--check``).

0.2.2 (2026-12-01)
------------------

- **changed**: Refine Book Codex collection navigation (removing contrived manual TOCs while preserving authentic historical printed tables of contents), enrich collection cards with curated plain-text ``:excerpt:`` descriptions and representative ``:card_image:`` graphics, and wire Euclid references to canonical ``geometor/euclid`` InterSphinx records via ``publish v0.11.0``.

0.2.1 (2026-11-30)
------------------

- **changed**: Adopted ``photon-platform/publish`` ``v0.9.0`` + ``v0.10.0`` Book Codex standards — retained the frontispiece medallion portrait ``0013.g1.png`` in natural portrait polarity with transparent outer-corner matting (``type: portrait``, ``invert_png: false``), promoted all 84 routine geometric construction figures to interactive vector-only ``.euclid-graphic`` ``.g*.svg`` plates in ``docsrc/`` (preserving all 85 original crops in ``resources/``), updated the book hero card to ``0073.g1.svg`` (``:media_style: vector``), removed all inline ``.. folio::`` directives across the codex in favor of unbroken prose, and moved all 181 source folio links into ``:folios:`` frontmatter rendered in the Book Codex bottom navigation bar.

0.2.0 (2026-11-30)
------------------

- **added**: Complete auditable archival folio layer in ``resources/geometria_del_compasso/`` classifying all 181 300-DPI Palermo Centenary (1901) scans (162 content + 19 non-content) in ``structure_map.json``, with page-by-page visually verified ``<NNNN>.rst`` Italian diplomatic transcriptions, ``<NNNN>.notes.rst`` philological logs, 63 graphic manifests covering 85 crops and paired calibrated plates (preserving the engraved portrait ornament ``0013.g1.png`` and ``0057.g1.svg`` lacuna reconstruction), and ``resources/folio_reviews.json`` (162/162 verified).
- **added**: Deterministic ``src/geometor/mascheroni/assemble.py`` compiler (wired to ``publish assemble``) and ``tests/test_assemble.py`` compiling all 55 Italian ``it.rst`` leaves with cross-folio hyphenation/paragraph healing and injecting GitHub PR provenance tables into all 55 ``notes.rst`` files.
- **added**: Universal ``summary.rst`` coverage across all 15 container nodes; relocated ``/_static/figures/fig_mascheroni_midpoint.svg`` out of primary title pages into ``docsrc/geometria_del_compasso/summary.rst``.
- **removed**: Retired stale ``extracted_text/``, ``extracted_graphics/``, and 3 obsolete empty book directories.

0.1.0 (2026-11-15)
------------------

- Initialize ``geometor.mascheroni`` (codex archetype): the Italian geometer whose 1797 La Geometria del Compasso proved that every Euclidean construction can be executed with the compass alone.
