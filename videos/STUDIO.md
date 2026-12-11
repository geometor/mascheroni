# GEOMETOR Mascheroni — Media Studio Standards

Project-specific conventions for `photon-platform/studio` 3-phase production across
*La Geometria del Compasso* (`2560x1440` QHD widescreen & `1080x1920` vertical Shorts).

## Visual & SVG Asset Pipeline

- **Vector Plates**: Generated deterministically from exact `geometor.model` compass-only
  constructions via `geometor.explorer.render.write_model_svg`, stored per episode directory
  alongside `script.scr`.
- **Pure Compass Choreography**: Emphasize circle-arc sweeps (`( A B )`, `( E B )`) and
  intersection bursts (`[sfx:circle]`, `[sfx:intersect]`, `[sfx:qed]`), keeping Euclidean
  lines strictly dashed/guide when visualizing demonstration proofs.

## Script & Narrative Conventions

- Every theorem episode follows the 4-act Mascheroni cadence:
  `=== intro ===` -> `=== enunciation ===` -> `=== construction ===` -> `=== demonstration ===`
- Top-level metadata fields: `prop:`, `title:`, `g_id:`, `folio:`, `enunciation:`, `svg:`, `next:`.
- Use exact symbolic selectors (`( A B )`, `/ A T /`, `O`) matching `data-ref` attributes inside the episode SVG.
- Validate scripts before rendering with `photon_platform.studio.script_compiler.load_scenes_or_compile_scr`.

## Archive Target

- Remote Rclone Archive: `gdrive:PHOTON-MEDIA/geometor/mascheroni/`
- Real master `.mp4` / `.wav` assets remain strictly git-ignored under `videos/`.
