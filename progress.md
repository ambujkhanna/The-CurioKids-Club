## 2026-12-25T15:05:00+05:30 — Christmas run 51762970655 diagnosis and script fix
- Run [51762970655](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/51762970655) checked out `b6a29cf18822eaf489286eff86f1868554e88f15`, used `scripts/what-is-christmas-santa-kindness.txt`, and was dispatched with `LANG_IN=es`.
- It stopped in script validation before rendering: Hindi combined title exceeded the 100-character combined-title limit, and Hindi line 11 contained Latin-script brand words.
- Fixed `TITLE_HI` to a shorter title and transliterated the final Hindi CTA brand name into Devanagari. Script commit: `f68cc51fa90274f86b5865200aaae455360c09a1`.
- Important language limitation: the custom-script converter currently creates `hi.json` from `HI:` lines, but does not create `es.json` or parse Spanish `ES:` lines. Therefore this custom script is currently eligible for English/Hindi, not Spanish; selecting `es` will not produce a Spanish version.
- Next run must use language `hi` to validate/render Hindi, or `en` for English. Spanish requires a separate implementation adding Spanish script content/conversion; do not claim Spanish support for this custom script yet.
- No render or upload occurred in run 51762970655; no publication confirmed.

## 2026-12-25T15:00:00+05:30 — Christmas episode validation fix
- Added required `TITLE_HI` and `DESCRIPTION_HI` metadata to `scripts/what-is-christmas-santa-kindness.txt` after Actions run 51762309491 failed Hindi validation.
- Script fix committed to main: `b2b23d77cd5caf79477fdaef9cda27041489148d`.
- Next: rerun the workflow with script path and language `hi` (and separately `en` / `es` only where supported); confirm successful render and publishing links before marking complete.
- No successful render/upload confirmed yet.

# CurioKids Channel Improvements — Progress

**Active branch:** `feature/language-title-badges-v2`  
**Base:** `main`  
**Draft PR:** [#12 — Add inline language badges to CurioKids thumbnails](https://github.com/ambujkhanna/The-CurioKids-Club/pull/12)  
**Status:** Implementation is on the clean feature branch; automated execution and visual review remain pending.

## 2026-11-25 — Task A: language badges

### Repository and branch
- Confirmed repository: `ambujkhanna/The-CurioKids-Club`; default branch: `main`.
- Compared old `feature/modern-visual-engine` with `main`: 85 commits ahead and 89 behind. Did not reuse that stale branch.
- Created `feature/language-title-badges-v2` directly from the latest `main`.
- Verified branch comparison: 8 commits ahead, 0 behind at initial sync; later task commits are on this branch only.
- Superseded and closed draft PR #11. No changes from PR #11 were merged.

### Implementation
- Added `pipeline/language_badges.py` with EN/HI/ES labels and a reusable Skia badge renderer. Hindi label uses Devanagari shaping when `deva` is available.
- Updated `pipeline/thumbnail.py` so punch and classic thumbnail paths receive a language badge in the title band for portrait and landscape output.
- Updated `pipeline/daily.py` to pass `THUMB_LANG` during normal render and refresh.
- Removed the old Hindi/Spanish corner-overlay calls.
- Expanded thumbnail refresh enumeration to include English, Hindi and Spanish uploaded records.
- Added `pipeline/tests/test_language_badges.py` for supported labels, unknown-language fallback and environment selection.
- Added `.github/workflows/language-badge-checks.yml` to run the unit tests and compile modified pipeline modules.

### Audience strategy
- Recorded the full supplied top-10 country ranking in `plan.md` as a later milestone.
- Decision rule: use CurioKids Studio analytics to rank the top 3–4 language opportunities. Spanish/Mexico (rank 5 in the supplied country list) is not automatically retained.
- No publishing cadence or language rotation has been changed.

## Validation checklist
- [x] Fresh feature branch created from latest main (0 commits behind)
- [x] Shared EN/HI/ES labels and reusable badge renderer
- [x] Badge integrated in punch and classic portrait/landscape paths
- [x] Language passed through normal rendering and thumbnail refresh
- [x] Old corner-badge calls removed
- [x] Refresh includes EN/HI/ES records
- [x] Unit tests and branch-only validation workflow added
- [ ] CI run passes (no run/status has appeared for the connector-created commits yet)
- [ ] Render portrait EN/HI/ES samples and inspect at phone size
- [ ] Render landscape sample and inspect
- [ ] Confirm headline/badge spacing and Hindi glyph shaping visually
- [ ] Owner review and approval; do not merge automatically

## Next actions
1. Run the branch validation workflow from GitHub Actions after a normal push/synchronize event.
2. Generate and inspect actual portrait/landscape thumbnails; adjust placement if any headline collision occurs.
3. Update this log and PR #12 with final validation evidence.
# Modern Visual Engine — Progress

**Branch:** `feature/modern-visual-engine`  
**Base branch:** `main`  
**Status:** In progress; technical dry-run passed, visual upgrade still requires further work and owner review before merge.

## 2026-11-18

- Created isolated branch `feature/modern-visual-engine` from `main`.
- Inspected the current renderer, episode format and image/illustration handling.
- Confirmed the current pipeline uses Skia for frame rendering, with existing board scenes, diagrams, SVG illustrations and a separate finishing stage.
- Added the implementation plan and asset-source/licensing requirements.
- Added `assets/manifest.json` as an initially empty asset registry.
- Added `assets/README.md` with candidate sources, per-asset licence checks, required metadata and rendering guidance.
- Added `pipeline/asset_manager.py`, a standard-library-only manifest validator; commercial-use approvals require licence evidence and attribution-required assets require a credit line.
- Added unit tests in `pipeline/tests/test_asset_manager.py` for empty manifests, evidence, attribution and duplicate IDs.
- Replaced the subtle garden backdrop with a topic-specific 2D/2.5D garden diorama: gradient sky, sun glow/rays, drifting clouds, layered hills, shaded edge trees, soil strata, visible roots, grass and stones. Other palettes retain a generic fallback. Existing board graphics and Leo/Mia character art remain intact.
- Integrated the visual layer behind existing board content in `pipeline/episode_engine.py`. It is opt-in via episode `visual.style` or `CURIO_VISUAL_STYLE`; absent/unknown styles preserve legacy output. Existing 2D characters are unchanged.
- Added style-resolution unit tests in `pipeline/tests/test_visual_layers.py`.
- Added `.github/workflows/visual-engine-dry-run.yml`, a branch-only push workflow that runs validation/tests and renders `ep070` with the `garden` palette using `--dry-run`; it uploads review artifacts and never publishes.
- First dry-run attempt exposed an unavailable `numpy==2.5.4` pin in the existing requirements file. Updated the feature branch pin to `numpy==2.4.6` (available on the runner index); no change to `main`.
- Dry-run [#44322612970](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44322612970) succeeded technically, but owner review found the initial background too subtle. This follow-up makes the garden environment materially more visible and enables it explicitly in the ep070 pilot. A fresh render is required.

## Validation

- No production workflow or publishing configuration has been changed.
- No third-party assets have been downloaded or added yet; the manifest is intentionally empty.
- Dry-run #7 [completed successfully](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44341007085) at commit `9104c4b51261f7aef74a21d38fcc109f0883e63a`.
- All workflow stages passed: dependency installation, voice-model preparation, asset-manifest validation, unit tests, pilot rendering/QC and review-artifact upload.
- The run produced `CurioKids_ep070.mp4` (1080×1920, 74.176 seconds) and a thumbnail. Artifact: [curiokids-modern-visual-engine-review](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44341007085/artifacts/14443488874).
- I downloaded and inspected sample frames at approximately 8s, 25s and 45s. The garden backdrop is clearly visible and consistent; the characters remain intact. However, the environment still reads as stylised 2D vector art rather than professional 3D. The seed/root teaching scene also lacks a convincing central underground root cross-section; the current thin decorative roots are mostly near the sides. The classroom below remains the old design.
- Dry-run #6 [failed](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44339743954) because the installed `skia-python` did not expose `skia.BlurStyle.kNormal`. The renderer was corrected by replacing that version-specific blur call with layered translucent shadow ellipses. No new dependency was added.
- Dry-run #5 passed; #4 was cancelled as a duplicate. Earlier failed runs were setup/integration issues and are not evidence of a production upload failure.
- No production workflow or publishing configuration has been changed. No third-party assets have been downloaded; `assets/manifest.json` remains an intentionally empty registry.
- This branch is not ready to merge: the technical pipeline passes, but the requested professional 3D visual quality has not yet been achieved and the Blender/pre-rendered asset stage is not implemented.

- Next: implement a real reusable 3D asset workflow (Blender offline render to transparent PNG/sequence, material/lighting presets, reusable GLB/Blend source assets), integrate it behind a per-scene feature flag, and build a proper soil cross-section with centrally visible seed/root/sprout stages. Keep the current Skia path as fallback. Then render and inspect a new pilot before considering merge.

- Follow-up visual polish: introduced radial material shading for tree foliage, multi-lobe leaf clusters, shaded trunk highlights, subtle deterministic soil grain and higher-contrast root edges. Lowered the soil horizon to reduce collisions with the cycle labels. These are still procedural 2D/2.5D materials; a true 3D asset pass using Blender-rendered transparent objects remains planned rather than being misrepresented as complete.

- Dry-run #6 failed in frame rendering: installed skia-python does not expose `skia.BlurStyle.kNormal`. Dependency setup, asset validation and all 9 unit tests passed. Replaced the version-specific blur call with layered translucent shadow ellipses (no new dependency); next push triggers a fresh dry-run.


## Current review snapshot (2026-11-18 22:03 IST)
- Latest branch head at this snapshot: `9104c4b51261f7aef74a21d38fcc109f0883e63a`.
- Latest dry-run #7 passed end-to-end and produced a review MP4; see artifact link above.
- Visual acceptance remains open. Do not merge based on workflow success alone.

## 2026-11-19 — Handoff and remaining work

### User confirmation and target
- User confirmed the current graphics still do not meet the requested professional 3D quality and asked whether the limitation is the AI model or the pipeline. Decision: the primary gap is the content-production/rendering pipeline and its lack of actual 3D assets; no AI model upgrade is justified yet.
- Target direction: professional stylised 3D environments and educational objects, with established 2D Leo/Mia/Buzz characters preserved unless a later explicit design decision changes them. The target is not photorealism; it is polished, dimensional, child-friendly 3D with coherent lighting, materials, shadows, camera composition and animation.
- User asked that this conversation be recorded for continuity and authorised proceeding with remaining tasks.

### Confirmed repository state
- Branch: feature/modern-visual-engine; base: main. Main remains untouched; no PR/merge.
- Latest validated renderer run: [Dry Run #7](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44341007085), success at 9104c4b51261f7aef74a21d38fcc109f0883e63a.
- Review artifact: [CurioKids review artifact](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44341007085/artifacts/14443488874); MP4 is 1080x1920, 74.176 seconds.
- #6 failed due to unsupported skia.BlurStyle.kNormal in runner's skia-python; fixed with layered shadow ellipses. #7 passed.
- Current visual_layers.py garden output is still procedural 2D/2.5D. It is not a real 3D scene. assets/manifest.json is empty. Blender production/integration is not implemented.
- Current dry-run workflow is branch-only, renders ep070 with --dry-run, uploads review artifacts, and does not publish.

### Remaining work — ordered backlog
1. 3D proof of capability (next task): add an isolated Blender scene-generation script that creates a polished stylised 3D seed-germination cutaway (terrain/soil slab, seed, branching roots, sprout, tree, lighting, camera, shadows). Render transparent PNG layers/stills and save the .blend source. Run it in a dedicated branch-only GitHub Actions workflow; do not yet wire it into every video render.
2. Review and iterate the 3D prototype: inspect actual rendered output at 1080x1920 composition; tune materials, geometry, lighting, shadows, camera and typography safe areas until it is visibly better than current 2D scene.
3. Reusable asset pipeline: define deterministic asset IDs, output paths, resolution/scale conventions, alpha handling, metadata and licence/source records. Keep original .blend source and transparent render outputs where useful.
4. Compositing integration: add optional per-scene 3D asset references to episode configuration and composite the pre-rendered PNGs in Skia/FFmpeg. Preserve existing renderer as fallback; missing assets must warn and fall back, never silently break.
5. Pilot episode redesign: build seed → roots → shoot → mature tree scenes with meaningful visual progression; fix overlapping labels and duplicate suns; preserve character identity. Redesign classroom only after the central 3D teaching scene is proven.
6. Motion and performance: add gentle camera moves/parallax or rendered animation sequences; measure artifact size, render time and memory on GitHub Actions.
7. Regression and acceptance: test old episodes with no visual config, test new ep070 path, generate contact sheet and review MP4. Validate output on mobile-size frames and ensure captions/labels remain legible.
8. Merge gate: no merge until all technical checks pass, the actual MP4 meets visual acceptance, asset licences are recorded, legacy compatibility is proven, and user has a clear review opportunity/approval. Do not merge merely because CI is green.

### AI/model and tooling decision
- Do not upgrade the AI model yet. Model may assist with scene descriptions or Blender Python generation, but geometry/material quality is a production asset and pipeline responsibility.
- Use Blender as the free/open-source 3D authoring/rendering tool; render reusable assets offline/on-demand and composite them in the existing Python/Skia/FFmpeg workflow. Avoid full Blender rendering on every frame or every scheduled episode initially.
- No paid model, subscription, API or infrastructure change without explicit discussion.

### Continuity note
- conversation.md is the concise project decision/history log; plan.md is the architecture/acceptance plan; this file is the implementation and validation log. Update all three as material decisions, commits, runs and reviews occur.

## 2026-11-19 — Blender 3D proof implementation started
- Added `pipeline/blender/create_seed_scene.py`: a procedural Blender scene builder with a rounded soil cutaway, soil strata and pebbles, sculpted foliage clusters, shaded trunk/branches, a visible germinating seed, branching root network, young shoot, studio backdrop, orthographic camera and three-point area lighting. It saves an editable `.blend` file and a transparent 1080×1920 RGBA PNG.
- Added `.github/workflows/blender-3d-proof.yml`: branch-only Ubuntu workflow installs Blender, generates the scene, verifies PNG dimensions/alpha and uploads both source and render. It does not publish or change production workflows.
- These are generated 3D meshes and curves, not imported/licensed third-party assets. The scene is an initial proof, not yet visually accepted; inspect and refine the actual render before integration.
- Made Eevee sample configuration version-safe after initial code review.
- Next: inspect the Blender workflow result and actual PNG; refine framing/materials/geometry; then build the reusable asset manifest/export and integrate the 3D render as an optional scene layer with legacy fallback.


## 2026-11-19 — Blender CI headless graphics failure fix
- Investigated failed Blender proof run [#1](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44546473537), job `135638262911`. Blender installed successfully; the scene-generation process aborted before render because the runner could not load `libEGL.so.1` (exit 134). This is a Linux headless graphics runtime dependency, not an AI-model issue or a scene-script logic failure.
- Updated `.github/workflows/blender-3d-proof.yml` to install `libegl1`, `libegl-mesa0`, `libgl1`, `libgl1-mesa-dri`, `libgbm1` and X11 support libraries; set `LIBGL_ALWAYS_SOFTWARE=1` and `EGL_PLATFORM=surfaceless`; limit Blender to two threads.
- Removed the unnecessary Weighted Normal modifier from beveled box objects to avoid Blender's Auto Smooth warnings. These warnings were not the fatal cause.
- Fix commits: workflow `91423760c0cf6a9ced2422de37cd56de778ab2ec`; scene script `50e806f9438458e79a54cd0138c9587c04608b62`.
- The push-triggered Blender workflow must now validate the fix. Do not assume it works until the job completes and the actual PNG/BLEND artifacts are checked.


## 2026-11-19 — Blender proof PNG validation dependency fix
- Blender proof run [#6](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44548393593) successfully installed Blender and generated both the PNG and editable .blend scene. The render completed in 29.46 seconds and produced a 1080×1920 8-bit RGBA PNG.
- The workflow then failed only in its verification step because it imported Pillow (PIL), which is not installed in the runner's system Python. This was a validation-script dependency mistake; Blender rendering itself succeeded.
- Updated .github/workflows/blender-3d-proof.yml at commit b668fa393f6e282ff9e7de3c33189074333ed7b6 to validate the PNG signature, IHDR dimensions, bit depth, RGBA color type and nontrivial file size using Python's standard library. No Pillow dependency or additional install step is required.
- A fresh push-triggered run is required to confirm the workflow passes and uploads the PNG/.blend artifacts. Visual review is still pending; technical PNG metadata checks do not establish that the composition meets the requested quality.


- Follow-up correction: the first Pillow-free verifier commit contained a stray character before its pathlib import, so GitHub could not load the workflow. Corrected in commit 4319bb326937a2d16ccf6134133ec958def290ad. The next push-triggered run is the authoritative validation; prior failures were workflow syntax/verification issues after the successful Blender render.

## 2026-11-19 — First Blender render reviewed; story-first redesign
- Downloaded and inspected the actual `curiokids-blender-3d-proof` artifact from successful run [44559566901](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44559566901), artifact ID `14547556076` (PNG + editable `.blend`). The PNG is 1080×1920 RGBA and the Blender render itself is technically valid.
- Visual review: the render is a single wide diorama squeezed into portrait framing. The mature tree canopy is clipped at the right edge and the seed is partly clipped at the left; the sapling/tree are small; root branches appear disconnected; large unused backdrop space dominates. It does not communicate the seed → roots → shoot → mature plant progression clearly. **Not visually accepted; do not integrate this render into ep070.**
- User direction: focus on educational story objects/graphics and story beats, not a green-field background. Keep the established 2D characters and use close-up 3D story assets around them.
- Added `pipeline/blender/create_story_assets.py` to render four separate transparent portrait assets: `01_seed_wakes.png`, `02_roots_grow.png`, `03_shoot_reaches.png`, and `04_growth_stages.png`. These are procedural Blender geometry/materials authored in-repo; no third-party assets or external services are used.
- Updated `.github/workflows/blender-3d-proof.yml` to generate and upload the four story assets alongside the original proof. Narrowed path filters to Blender source and the workflow itself; edits to `progress.md`/`plan.md` no longer trigger expensive Blender setup/rendering.
- Commit `be6d8503cf30292d55bb0c18c1a82b35f40cadeb`: add story asset generator. Commit `aaf1aafff18b5c9ef63b46f98c46e00a5f751065`: workflow update.
- Validation status: generator and workflow have been committed, but the new workflow run and actual four PNGs have **not yet been validated or visually reviewed**. Do not claim success until Actions completes and the artifact is inspected.
- Next: check the push-triggered workflow, fix any Blender/runtime issues, inspect all four renders at mobile scale, refine composition/labels/geometry, then composite the approved assets into an ep070 dry-run. Keep `main` untouched and update this log after each result.


## 2026-11-20 — Story asset CI passed; visual inspection found framing defects
- Blender proof run [44561243631](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44561243631) completed successfully. Job `render-3d-proof`: all steps passed, including Blender install, original scene render, four story-asset renders, verification and artifact upload.
- Artifact ID `14551633108` (`curiokids-blender-3d-proof`, 9.0 MB; expires 2026-12-03) downloaded and all four story PNGs inspected. The geometry is present, but the camera is still oblique: titles run diagonally and clip at the edges; growth-stage tree is clipped; roots and shoot have excessive framing/background. These outputs are **not yet visually accepted**.
- Follow-up commit `5bae616dee24154a1adca80c8d6ce96ad02cf53c` changes the story camera to a front-on view, increases portrait framing margin and tightens label positions / growth-stage spacing. The resulting workflow run must be checked and PNGs re-inspected before integration.
- Visual Engine Dry Run [44561215383](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44561215383) succeeded, but it ran from commit `be6d850` before story assets were integrated into the episode renderer. It validates the existing dry-run pipeline, not the new 3D graphics in ep070.
- Remaining: inspect latest Blender rerender; improve any object scale / root visibility issues; wire selected story PNGs into ep070 scene timing and narration; render a new full ep070 dry-run; inspect video; run regression tests. `main` remains untouched.



## 2026-11-20 — Blender story assets wired into ep070 (validation pending)
- Re-inspected the second Blender artifact from run `44724430008`. The front-on camera fixed diagonal text, but the images still do not fit the actual theatre board: the portrait format creates large empty areas and the growth stages are clipped. Not accepted in that format.
- Changed story renders to board aspect ratio 870:640 (1080×793 output) so the transparent 3D object renders can occupy the existing theatre board without cropping.
- Added `build_blender` to `pipeline/episode_engine.py`, with transparent image loading, board-sized compositing and per-asset narration cue support.
- Mapped ep070: `01_seed_wakes.png` to seed waking; `02_roots_grow.png` then `03_shoot_reaches.png` on the spoken root/shoot cues; `04_growth_stages.png` to year-after-year growth.
- Updated `.github/workflows/visual-engine-dry-run.yml` to install Blender and render assets before the full dry-run. No publish step was added.
- Commits: `322d297d38a595c174df7524495ef3402836ee2d`, `7fd4e3129aaed2e3a7940e1b85577a769b62f664`, `58d37e1a3e42898e5ac30ea2076915c460d17aa4`, `5628e42837086cb1b050265e8030fa92dc7b41dc`.
- Latest final integration workflow: [run 44731557242](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44731557242) (pending at time of this note). Earlier per-commit runs are not the final integration validation. Await completion, inspect generated PNGs and the actual MP4/contact sheet, then fix any defects. Do not merge until acceptance gates pass.

- Follow-up camera-routing fix: Blender board scenes are now explicitly included in the renderer's board-shot routing, preventing narration lines from cutting to a character close-up while the 3D story card is meant to be read. Commit `d249f9454d01069faf5575941193cf1d50370c35`. The next integrated dry run must validate this alongside asset loading/compositing.


## 2026-11-20 — Integration validation finding and fix
- The Blender asset workflow passed on `16b1858`, producing all four story PNGs. The integrated dry-run reached the episode validation stage but failed before rendering because `pipeline/validate_episode.py` did not yet whitelist the new `blender` board type. The error was explicit: lines 3, 5 and 9 had unknown board type `blender`.
- Fixed the episode validator to recognize `blender` and include per-asset cue words in its cue validation. Commit `9a244aae0a7305f2543dd2ff3ebdde12037245b1`.
- The renderer and Blender generator are technically passing their separate checks; integrated MP4 rendering and visual inspection are still pending. A new branch dry run should run automatically from the validator change. No publish or merge has occurred.


## 2026-11-20 — Integrated render rerun after validator fix
- The follow-up audit found the integrated Visual Engine dry-run 44732204753 failed after the episode validator work with a headless EGL initialization error (`EGL_BAD_MATCH`). The independent Blender proof workflow had passed, so the issue is isolated to the integrated render environment/launch path rather than proof-scene generation.
- Re-ran the failed workflow (attempt 2); it was queued/pending at the latest check.
- The validator whitelist/cue fix also triggered a fresh integrated dry-run, run [44739867903](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44739867903), which was still in progress at the latest check.
- Next: inspect the completed job logs and uploaded MP4/contact sheet; if EGL fails again, compare the Blender launch environment in the proof and integrated workflows and fix the runtime setup. Then inspect the rendered story cards at mobile scale and validate ep070 timing/cue changes. Do not merge to `main` until visual acceptance is explicitly approved. No publishing workflow is involved.


## 2026-11-20 — Skia image-loader API correction
- Integrated Visual Engine dry-run [44739867903](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44739867903) completed with Blender asset generation, asset validation and all 9 unit tests passing, but the episode render failed when loading a transparent PNG: this installed skia-python exposes `skia.Data.MakeFromFileName()`, not `MakeFromFile()`.
- Corrected the loader call in `pipeline/episode_engine.py` on `feature/modern-visual-engine` (commit `2a970167d4169d29cc3e0bf9228376373935247b`). The Fontconfig messages in the log were non-fatal warnings and were not changed.
- A new push-triggered Visual Engine dry-run is required to validate the corrected API, generate the ep070 MP4 and inspect the actual story-card transitions. This remains a branch-only render; no publishing configuration or production workflow was changed. Do not merge until the rendered output is reviewed and accepted.


## 2026-11-20 — Story artwork refinement pass
- Reviewed the actual ep070 MP4 from successful Visual Engine run [44743354267](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44743354267) plus the four Blender story PNGs. The new 3D assets were integrated, but the first pass looked visually sparse at phone size: small/simple plant forms, large empty soil blocks, and weak separation against the garden board.
- Reworked `pipeline/blender/create_story_assets.py` on `feature/modern-visual-engine` to add richer seed split/cotyledons, visible branching roots and water droplets, broader veined leaves, a clearer upright shoot/sun, and more distinct seed→sprout→sapling→tree silhouettes. Removed redundant embedded scene headings so the episode board remains the single source of titles. Changes are in commits `83f4ed885a99aa7273de5cfd0b154da64c4ad047` and `7974daabab02391a9c20b18d173e5562333b68b4`.
- The new push-triggered branch dry-run must validate Blender execution, render the episode, and produce fresh artifacts. Visual acceptance is still pending; no merge or production publishing change.


## 2026-11-20 — CI dependency caching
- Audited `.github/workflows/visual-engine-dry-run.yml`: Python dependency caching was already enabled via `actions/setup-python@v5` with `cache: pip` and `pipeline/requirements.txt` as its dependency key.
- Added an Actions cache for Kokoro model outputs (`kokoro-q8.onnx`, `voices.bin`, `kokoro-dur.onnx`), keyed by the model setup script hash. On a cache hit, `setup_models.py` detects the files and avoids re-downloading model shards; it still ensures Hindi voices are present.
- Added an Actions cache for Ubuntu 24.04 apt `.deb` archives and configured apt to retain downloaded packages after installation. This can reduce repeated system package downloads on cache hits; `apt-get update` and package installation still run to ensure runner correctness.
- Change committed on `feature/modern-visual-engine`: `166ed77a3489bfac5539ddb111148bc74957fc3d`. Cache warm-up/restore effectiveness and size will be verified from the next workflow logs. No production workflow changed.


## 2026-11-20 — Cache safety and GitHub quota guardrails
- User asked to ensure dependency caching does not threaten GitHub storage limits or video generation.
- GitHub documents a default 10 GB Actions cache limit per repository; entries unused for over 7 days are eligible for eviction. Cache storage is distinct from runner execution minutes. Cache eviction/cache misses must be treated as normal fallback conditions, not render failures.
- Strengthened pipeline/setup_models.py: cached Kokoro ONNX weights are SHA-prefix checked; voice archive must open and contain entries; duration ONNX must load. Invalid cached files are removed and rebuilt from source. Cache key hashes this script, so the integrity change naturally creates a fresh model cache key.
- Existing pip cache retained. Apt archive cache is a single fixed-key entry; apt update/install still executes and fetches anything missing. Render/video outputs remain separate 14-day workflow artifacts and are not part of the dependency cache.
- Cache usage cannot be inspected through the available GitHub connector in this session, so no claim is made about current exact cache consumption. Check repository Settings → Actions → Caches and maintain substantial headroom under 10 GB. No publishing workflow changed.


## 2026-11-20 — Visual review: static 3D cards rejected; animation redesign
- User reports that the completed pipeline's graphics are poor and do not convincingly look 3D. Agreed: the latest successful dry-run establishes technical integration only; it does not meet the visual quality bar.
- Reset visual acceptance. The four static Blender PNGs are a prototype, not the finished result. New direction is a continuous 3D germination sequence: seed coat splits; root grows down and branches; shoot pushes up through soil; leaves unfold toward light. Real dimensional geometry, smooth motion, coherent materials/lighting/shadows and tight composition are required.
- Preserve the existing 2D Leo/Mia characters; use the 3D animation as the educational hero visual. Avoid green-field/background-first scenes and static illustration swaps.
- Implementation approach to validate: render a bounded transparent RGBA frame sequence in Blender and composite it into the existing board timeline. First profile a short representative animation before expanding the whole sequence. The actual MP4 must be inspected at phone size; CI success alone is not acceptance. No merge/publish.


## 2026-11-20 — Claude handoff brief added: replace slideshow with continuous germination animation
- Clarified the precise user objection: current implementation only changes one static image to another to explain the seed-to-plant journey. It is not showing the plant growing.
- Decision: reject static-card swapping as the final visual. Build one continuous, coherent 3D scene with actual animated action: seed coat cracks/splits; primary root extends and lateral roots branch; shoot grows, curves and pushes through soil; leaves unfold toward light.
- Preserve Leo/Mia as 2D characters. The 3D plant/soil action is the educational hero. Use a tight, dimensional, phone-readable composition with real geometry, depth, materials, lighting and contact shadows; no decorative green-field focus, clipped parts, huge empty space, or text baked into render.
- Added a detailed Claude handoff in plan.md, including current files/architecture, proposed Blender object/curve animation, RGBA sequence compositing, CI constraints and acceptance criteria.
- No animation implementation, merge or publication is claimed by this documentation update.


## Documentation and implementation workflow (2026-12-24T18:18:00+05:30)

- Keep the canonical project plan, progress log and handoff documentation on `main` as the single source of truth. Do not maintain competing copies of these tracking documents on feature branches or in parallel PRs.
- Whenever work progresses (task start, investigation finding, implementation milestone, validation result, blocker, decision or handoff), update the relevant documentation immediately; do not wait for the owner to request a documentation refresh.
- Make documentation-only updates directly on `main`. Keep code, tests, workflow changes and other implementation work on a dedicated task/feature branch and its PR. Do not mix implementation changes into the documentation commit.
- Before every documentation write, fetch the latest `main` version and its current file SHA. Append a clearly timestamped entry using full ISO 8601 with timezone (IST, `+05:30`; include UTC when useful). Preserve historical entries; do not replace them with stale local copies.
- Update the plan/task status, progress log and handoff together when a milestone changes shared project state. Include task ID, timestamp, implementation branch/PR, relevant commit SHA, CI/workflow run and artifact links, validation performed, outstanding checks and next action as applicable.
- If a concurrent PR or main-branch update changes a document, refetch the latest content and reapply the new timestamped entry; never force-push or overwrite another update to resolve a documentation conflict.
- A feature PR may link to the canonical docs on `main`, but should not carry a competing edited copy of those tracking documents. Update documentation on `main` independently of whether the implementation PR is merged; clearly mark implementation as pending/unmerged until verified.


## 2026-12-25T14:48:00+05:30 — Christmas custom-script episode (CKC-XMAS-001)
- Added the owner-requested Christmas explainer + Santa Claus kindness story at [scripts/what-is-christmas-santa-kindness.txt](https://github.com/ambujkhanna/The-CurioKids-Club/blob/main/scripts/what-is-christmas-santa-kindness.txt).
- Main commit: `f248aa0e0c59c31513588a0d3ae64eec894da83f`. The script follows `SCRIPT_GUIDE_kids.md`: Mia/Leo dialogue, 9–16-line format, visual cues, child-friendly framing, and paired Hindi translations after every English dialogue line.
- Script is committed and ready for a manual workflow run. No render, upload or social post has been performed in this session.
- Language limitation verified from the current workflow guide and channel reference: the custom-script workflow currently documents only `en` and `hi`. Russian and Spanish (Mexico) are not currently exposed as supported language choices for this workflow; do not claim those versions are ready. The wider multilingual rollout remains a separate planned/analytics-led task.
- Next: run Daily Curio Kids Short with script path `scripts/what-is-christmas-santa-kindness.txt`, language `en`, action `Dry run (render only, nothing uploaded)`; inspect the MP4; then run the Hindi version with language `hi` (the file includes complete HI lines). Publishing must be a separate explicit workflow action after review.


## 2026-12-25T16:05:00+05:30 — CKC-XMAS-001 Spanish custom-script run diagnosis
- Inspected [workflow run 51767430515](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/51767430515), job `160036605312`, from branch `modern-visual-engine-latest` at commit `6f83ba0c69baee235c53f66d21fb3c039bc50b8f`. Workflow input was `LANG_IN=es` and script path was `scripts/scripts/what-is-christmas-santa-kindness.txt`.
- Job reached `pipeline/daily.py` and identified episode `s-what-is-christmas-santa-kindness`, then stopped before rendering with exact validation error: `no es.json (Spanish version) for this episode`.
- Root cause confirmed in `pipeline/script2episode.py` on that branch: parser recognizes `HI:` only; converter writes `episode.json` and optional `hi.json`, but does not parse `ES:` or generate `es.json`. Spanish pipeline is therefore not usable for this custom-script input yet.
- All dependency/model setup steps completed, but render/QC/upload did not run; no MP4 artifact was produced and nothing was uploaded.
- Next implementation task: add complete Spanish localization support to the custom-script converter (headers, per-line translations, generated `es.json`, validation, tests and guide), then run Spanish dry-run and inspect the video before any publish. Keep implementation on a feature branch/PR; no merge without owner approval.


## 2026-12-25T15:43:53+05:30 — Spanish custom-script fix pushed (PR #69)
- Added `ES:` parsing plus `TITLE_ES`/`DESCRIPTION_ES`/`COVER_ES` metadata support to `pipeline/script2episode.py`; pasted-script normalization recognizes Spanish keys.
- Converter now generates `custom/<episode-id>/es.json` with translated dialogue and localized board labels/cues, preserves board structure/icons, and runs `validate_episode.check_es()`.
- Added Spanish title and all 12 Spanish dialogue translations to `scripts/what-is-christmas-santa-kindness.txt`.
- Pushed branch `fix/spanish-custom-script-christmas`; PR: https://github.com/ambujkhanna/The-CurioKids-Club/pull/69. No merge performed.
- Static review completed against the existing Spanish JSON schema. GitHub commit status is pending with no checks reported yet; no end-to-end converter run, MP4 render, visual review, upload or publish has been verified. Next: wait for PR checks, fix any failures, then run Spanish dry-run and inspect MP4 before publishing.


## 2026-12-25T15:44:26+05:30 — Spanish cue matching refinement
- Follow-up correction on PR #69: Spanish board cue tokenization now recognizes full Unicode Spanish words (including accents), rather than relying on an ASCII-only token pattern.
- PR branch head: `73646dcac7beeb71a7aac26bd13c49302c3d396d`. Re-checks for this newest head have not yet appeared; previous `planner-checks` passed and `test` was still running on the preceding head.
- Render/MP4, visual review, upload and publish remain unverified.


## 2026-12-25T16:05:00+05:30 — PR #69 runtime failure fixed
- User-reported Spanish dry-run traceback identified a `KeyError: 'es'` in `pipeline/script2episode.py` while building localized board data. Root cause: the comprehension read `l['es']` from generated episode-line objects (`eps`), which contain only English dialogue/board data; Spanish text lives in the parsed source `lines` array.
- Fixed on `fix/spanish-custom-script-christmas`: board localization now uses `lines[i]['es']` for the matching dialogue index while reading the board from `eps[i]`. Commit: `14f117f495814de2adfd2bc5b7ad1e3922c25a5a`.
- This directly addresses the reported traceback. Awaiting fresh GitHub checks and another Spanish dry-run; no successful render, MP4 review, upload or publish is claimed.


## 2026-12-25T16:05:00+05:30 — Spanish KeyError hotfix PR #70
- Important status correction: PR #69 was merged by the repository owner, but the subsequent one-line KeyError correction had been pushed to its branch after the merge and was therefore NOT included in `main`.
- Created a clean hotfix branch from current `main`, applied the corrected board comprehension, and opened PR #70: https://github.com/ambujkhanna/The-CurioKids-Club/pull/70 (commit `f4c5740eb2872d68be3f6764e837985fa0fa667b`).
- PR #70 changes only the failing lookup: use the board from generated `eps[i]` and the Spanish spoken text from parsed `lines[i]['es']`. This removes the reported `KeyError: 'es'` cause.
- PR #70 is open and unmerged. CI and a fresh Spanish dry-run are still required. Do not publish until the render and MP4 are verified.

## 2026-12-25T16:36:00+05:30 — Spanish custom-script upload guard follow-up
- Inspected manual workflow run #242 / Actions run `51774182622` (job `160058736037`). It checked out `main` commit `7c6f332683031cc6e6278dd8e611c9ada504772d`, which includes PR #70. The previous `KeyError: 'es'` did not recur.
- The run used `LANG_IN=es` and `SCRIPT_IN=scripts/what-is-christmas-santa-kindness.txt`, then stopped before rendering at `already uploaded: s-what-is-christmas-santa-kindness`. No MP4 artifact was produced.
- Root cause: the custom-script duplicate guard checked the top-level English upload record for Spanish runs (and only had a special case for Hindi). English being uploaded therefore incorrectly blocked Spanish even though language progress is stored separately under `es`.
- Opened PR #71: https://github.com/ambujkhanna/The-CurioKids-Club/pull/71. It selects the language-specific state record (`en` top-level, `hi` nested, `es` nested) and adds regression tests. Branch `fix/custom-script-spanish-upload-guard`; current head `19d4d383310f76e34245bb9dea1bc755576c57d6`.
- PR #71 is open and unmerged; CI is pending. The failed run did not render or upload anything. English and Hindi uploads remain as they were; Spanish has not yet been rendered/uploaded. After PR checks pass and the owner approves merge, rerun the Spanish workflow with the same script and language `es`.
- No scheduled workflow configuration was changed. Do not claim Spanish completion until the new run produces and verifies an MP4 and the Spanish upload state is confirmed.

## 2026-12-25T16:40:00+05:30 — PR #71 regression-test alignment
- The first PR #71 CI attempt exposed a stale pre-existing test in `tests/test_script2episode_visuals.py`: it unpacked three values from `script2episode.build()`, while the Spanish-enabled builder returns four (`episode, hi, es, problems`).
- Updated that test on the PR branch to unpack all four return values. This is test compatibility with the already-merged Spanish parser; it does not change runtime behavior.
- Latest PR #71 head: `cd9769102de2fbb4dba9fa6a4d5478c454f34b2d`. The language-specific upload guard tests passed in the first unit-test run; full CI for the updated head is pending.
- PR #71 remains open/unmerged. No render, Spanish upload or publish has occurred.

## 2026-12-25T16:42:00+05:30 — PR #71 CI green
- Rechecked the updated PR #71 head `cd9769102de2fbb4dba9fa6a4d5478c454f34b2d`: all four required workflows passed — Language badge checks, Growth engine tests, CurioKids publish schedule tests, and CurioKids episode and queue validation.
- PR #71 remains open and unmerged pending owner approval. After merge, trigger a fresh Spanish workflow run with `SCRIPT_IN=scripts/what-is-christmas-santa-kindness.txt` and `LANG_IN=es`; do not retry the older run because it is pinned to the earlier commit.
- The fix touches only language-specific duplicate-upload state selection and its regression test; schedule configuration is unchanged.
