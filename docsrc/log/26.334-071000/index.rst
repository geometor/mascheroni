:date: 26.334-071000
:author: phiarchitect
:type: log
:categories: curation
:tags: folio-pipeline, mascheroni, codex, release

Auditable Archival Folio Pipeline & 162-Folio Italian Compilation (v0.2.0)
==========================================================================

.. summary::

   Completed the auditable 4-layer archival folio pipeline for Lorenzo
   Mascheroni's *La Geometria del Compasso* (1797; Palermo Centenary 1901
   edition), visually transcribing all 162 Italian content folios and compiling
   all 55 ``it.rst`` leaves deterministically from ``src/geometor/mascheroni/assemble.py``.

Highlights
----------

- **100% Scan Classification & Multimodal Vision**: Classified all 181 scans
  (162 content + 19 non-content) in ``resources/geometria_del_compasso/structure_map.json``,
  visually transcribed all 162 content folios into ``<NNNN>.rst`` + ``<NNNN>.notes.rst``,
  seeded 63 graphic manifests covering 85 archival crops and paired calibrated
  ``.euclid-graphic`` SVGs (preserving the engraved portrait ornament ``0013.g1.png``
  and ``0057.g1.svg`` lacuna reconstruction), and retired stale OCR/graphics dumps.
- **Deterministic Compilation & Track Purity**: Added ``src/geometor/mascheroni/assemble.py``
  and ``tests/test_assemble.py``, added all 15 container ``summary.rst`` pages,
  relocated ``/_static/figures/fig_mascheroni_midpoint.svg`` into
  ``geometria_del_compasso/summary.rst``, and injected GitHub PR provenance tables
  into all 55 ``notes.rst`` files.

Verification
------------

- ``publish audit-book --strict``: 0 issues, 0 advisories.
- ``publish assemble --check``: 162/181 content folios, 85 graphics, 55 units, ``audit_ok=True``.
- ``publish folio-links``: 181 tracked scans, 683/683 directives, 236/236 badges resolved.
- ``pytest`` (17/17 passed), ``ruff check`` (0 errors), ``publish build --clean`` (0 warnings).
