=========
changelog
=========

0.2.0 (2026-11-30)
------------------

- **added**: Complete auditable archival folio layer in ``resources/geometria_del_compasso/`` classifying all 181 300-DPI Palermo Centenary (1901) scans (162 content + 19 non-content) in ``structure_map.json``, with page-by-page visually verified ``<NNNN>.rst`` Italian diplomatic transcriptions, ``<NNNN>.notes.rst`` philological logs, 63 graphic manifests covering 85 crops and paired calibrated plates (preserving the engraved portrait ornament ``0013.g1.png`` and ``0057.g1.svg`` lacuna reconstruction), and ``resources/folio_reviews.json`` (162/162 verified).
- **added**: Deterministic ``src/geometor/mascheroni/assemble.py`` compiler (wired to ``publish assemble``) and ``tests/test_assemble.py`` compiling all 55 Italian ``it.rst`` leaves with cross-folio hyphenation/paragraph healing and injecting GitHub PR provenance tables into all 55 ``notes.rst`` files.
- **added**: Universal ``summary.rst`` coverage across all 15 container nodes; relocated ``/_static/figures/fig_mascheroni_midpoint.svg`` out of primary title pages into ``docsrc/geometria_del_compasso/summary.rst``.
- **removed**: Retired stale ``extracted_text/``, ``extracted_graphics/``, and 3 obsolete empty book directories.

0.1.0 (2026-11-15)
------------------

- Initialize ``geometor.mascheroni`` (codex archetype): the Italian geometer whose 1797 La Geometria del Compasso proved that every Euclidean construction can be executed with the compass alone.
