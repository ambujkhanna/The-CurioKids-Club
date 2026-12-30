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

# CurioKids Channel Improvements Plan

**Active branch:** `feature/language-title-badges-v2` (created from current `main`).

## Active task: language badges
- Every thumbnail language must be labelled: English `ENGLISH`, Hindi `हिन्दी`, Spanish `ESPAÑOL`.
- Badge belongs in the title group beside/below the headline, never in a corner.
- Support portrait/landscape and punch/classic thumbnail rendering.
- Pass language through normal render and thumbnail refresh; cover EN/HI/ES records.
- Validate labels, Python syntax, and actual portrait/landscape output before merge.

## Later task: audience-led multilingual strategy
Use the owner's supplied top-10 country ranking as a market shortlist, then use CurioKids YouTube Studio analytics to select the top 3–4 language opportunities. Consider country views/unique viewers, watch time, retention, viewed-vs-swiped, subscribers, returning viewers, localization quality, voice availability and production cost. Spanish/Mexico is fifth in the supplied country ranking and should be compared with higher-ranked markets rather than retained by default. Do not change the publishing schedule or add languages until controlled pilots support the decision.

## Supplied country shortlist
1. India ~573M — Hindi, English, Tamil, Telugu, Bengali
2. United States ~268M — English, Spanish
3. Indonesia ~155M — Indonesian, Javanese
4. Brazil ~154M — Portuguese
5. Mexico ~89.4M — Spanish
6. Japan ~83.3M — Japanese
7. Germany ~68.8M — German, Turkish
8. Vietnam ~62.1M — Vietnamese
9. Philippines ~59.6M — Filipino/Tagalog, English
10. Turkey ~57.9M — Turkish

No publishing cadence or language rotation change is in scope for the badge task.

---

# CurioKids Visual Quality Upgrade — Roadmap

**Roadmap updated:** 2026-12-24 16:33 IST (UTC+05:30)
**Baseline:** ep049 Shapes; Actions run #51571253419; artifact curio-kids-short-222; source SHA 2995ab3de7d1740df3ada8a234d9a0d52e51cd62.

## Goal and acceptance standard
Improve the shared renderer so narration, presenter, objects, graphics, captions and sound form one coherent educational experience. Automated QC is necessary, not visual approval. Each phase requires tests, a real MP4 from the candidate SHA, phone-size inspection, multilingual regression where applicable, and timestamped evidence.

## Phase 0 — Baseline and inventory
- VQ-00.1 Verify merged main SHA and confirm merged visual-engine changes are present.
- VQ-00.2 Inventory episode schema, visual planner, board builders, Skia/Blender composition, character layers, captions, transitions, CTA and QC.
- VQ-00.3 Capture ep049 MP4 metadata, contact sheet, scene timeline and representative frames; maintain a defect register.
- VQ-00.4 Define safe-area/layout tokens and separate automated checks from human visual acceptance.
**Done when:** baseline is traceable to a commit/run/artifact and every known defect has an identified component or data owner.

## Phase 1 — Visual correctness and layout safety (P0)
- VQ-01.1 Fix the faded/ghost third shape card and incorrect 0-corners/star placeholder; verify source data and renderer fallback.
- VQ-01.2 Validate missing assets, unsupported shape properties, invalid corner counts, empty labels and unresolved visual references.
- VQ-01.3 Prevent unintended empty teaching boards; use a relevant visual, presenter-led beat or designed transition.
- VQ-01.4 Enforce safe bounds for text, objects, captions and board content; detect overflow.
- VQ-01.5 Add deterministic collision/layout rules for cards, labels, presenter, captions and CTA.
- VQ-01.6 Separate the final learning question from subscribe/share CTA timing.
- VQ-01.7 Add regression fixtures/tests for ep049 defects.
**Done when:** known defects do not recur, validators catch malformed/empty/overflowing content, and phone-size review finds no collisions.

## Phase 2 — Composition and coherent art direction (P1)
- VQ-02.1 Define palette, lighting, material language, shadows, depth, typography, card treatment and transitions.
- VQ-02.2 Resolve the mix of 3D classroom, 2D presenter and flat vector graphics; preserve Leo/Mia/Buzz identity unless a character redesign is separately approved.
- VQ-02.3 Make teaching objects the focal point; reduce unused board space and avoid presenter dominance.
- VQ-02.4 Build reusable layouts for introduction, demonstration, comparison, process, quiz and recap.
- VQ-02.5 Support portrait framing and Hindi/Spanish text expansion and glyph shaping.
- VQ-02.6 Record asset provenance/licences; no paid APIs/models without explicit approval.
**Done when:** multiple scene types share a coherent style and remain legible at phone size in EN/HI/ES.

## Phase 3 — Narration-synchronized animation (P0/P1)
- VQ-03.1 Define scene-event timeline data: cue, start/end, target, action, easing, duration and fallback.
- VQ-03.2 Add reusable motion primitives: enter/exit, reveal, point, highlight, bounce, rotate, scale, trace, transform, assemble/disassemble and camera emphasis.
- VQ-03.3 Animate concepts, not just card reveals: rotate shapes to show sides/corners; move objects into comparisons and recaps.
- VQ-03.4 Add presenter states: point, look toward object, gesture, react, celebrate and invite an answer.
- VQ-03.5 Synchronize events to narration cues/phrase timing and hold key information long enough to understand.
- VQ-03.6 Keep deterministic rendering and static fallbacks; test frame timing, continuity, bounds and performance.
**Done when:** ep049 shows meaningful cue-synchronized movement at 24 fps, not merely sequential static-card reveals.

## Phase 4 — Learning experience and storytelling
- VQ-04.1 Strengthen the first 1–2 seconds with a topic-specific visual hook and recognizable objects.
- VQ-04.2 Use an adaptable show → explain → demonstrate → ask → pause → reveal/feedback → recap structure.
- VQ-04.3 Add count/find/compare/predict/choose activities with adequate answer pauses.
- VQ-04.4 Build recaps from previously introduced objects; improve transitions and visual continuity.
- VQ-04.5 Keep promotional CTA brief and separate from the learning close; add sound effects only when they reinforce actions.
**Done when:** the lesson is understandable with sound muted and narration is supported by meaningful visuals.

## Phase 5 — Regression and controlled rollout
- VQ-05.1 Render ep049 in English, Hindi and Spanish using equivalent lesson content where available.
- VQ-05.2 Run unit tests, episode/asset validation, render/QC and workflows on the exact candidate SHA.
- VQ-05.3 Generate contact sheets and inspect scene boundaries, animation transitions, pacing and audio/visual sync in actual MP4s.
- VQ-05.4 Test representative picture-heavy, icon-heavy, process/science, story and quiz episodes.
- VQ-05.5 Compare render duration, artifact size, failure rate and output consistency against baseline.
- VQ-05.6 Keep feature flags/fallbacks until acceptance; record evidence and explicitly approve rollout.
**Done when:** languages and representative episode types pass and actual videos—not just CI—are visually accepted.

## Execution guardrails
- Start with Phase 0 then Phase 1. Do not begin broad art redesign before correctness defects are fixed.
- Phase 2/3 may overlap only after layout contracts and component ownership are clear.
- Use small PRs for coherent tasks; do not merge on green CI alone.
- Keep scope CurioKids-only; do not change publishing schedules, queues, credentials or production settings in this roadmap.
- Every status update must include timestamp/timezone, commit SHA, workflow run, artifact, validation result and unresolved items.

## Initial task queue
- [ ] VQ-00.1 Verify merged main SHA and branch state.
- [ ] VQ-00.2 Inventory renderer, planner, schema and QC paths.
- [ ] VQ-00.3 Capture ep049 baseline and defect register.
- [ ] VQ-00.4 Define visual acceptance contract and safe-area tokens.
- [ ] VQ-01.1–01.7 Fix known correctness defects and add regression tests.
- [ ] VQ-02.1–02.6 Establish coherent art direction and reusable layouts.
- [ ] VQ-03.1–03.6 Implement narration-linked animation primitives and presenter interaction.
- [ ] VQ-04.1–04.5 Improve lesson storytelling and participation.
- [ ] VQ-05.1–05.6 Complete multilingual/episode regression and controlled rollout.
# Modern Visual Engine — Implementation Plan

**Branch:** `feature/modern-visual-engine`  
**Base:** `main`  
**Goal:** Improve visual variety and production quality while preserving the existing CurioKids renderer, characters, episode format, and publishing workflow.

## Design constraints

- Leo, Mia, Dad and Buzz remain the established 2D characters.
- Use richer 2D, layered 2.5D and pre-rendered 3D environments/objects around them.
- Keep the current Skia/FFmpeg pipeline as the reliable baseline.
- No paid services, mandatory subscriptions, or external AI API dependencies.
- Do not run full Blender rendering in every GitHub Actions job; prefer reusable pre-rendered transparent assets.
- Preserve compatibility with existing episode JSON. New visual settings must be optional.
- Track asset provenance and the exact licence for each downloaded asset. A source website's general licence summary is not a substitute for the individual asset's terms.

## Asset sources to evaluate

- 3dicons — https://3dicons.co/
- Lummi — https://www.lummi.ai/
- Kenney — https://kenney.nl/
- Pixabay — https://pixabay.com/
- IconScout — https://iconscout.com/ (optional; attribution/plan restrictions need per-asset review)

Use Kenney and 3dicons as initial candidates. Add assets only after recording the exact asset page, download date, licence/version, commercial-use status and attribution requirement. Do not assume every item on a platform has identical rights.

## Architecture and rollout

### Phase 1 — Foundation (this branch, first increment)
- Add an asset manifest format and a small standard-library-only manager/validator.
- Document asset acquisition, licence checks, naming, resolution and attribution.
- Add a modern visual design specification and implementation progress log.
- Keep the new module isolated; do not change the live renderer or upload workflow yet.

### Phase 2 — Modern 2D and 2.5D rendering
- Add topic-specific environments with foreground/midground/background layers, depth/parallax and camera motion.
- Add custom vector scene props (soil cross-sections, roots, leaves and sunlit atmosphere), not just emoji as the primary illustration.
- Improve scene composition, colour themes, typography and transitions.
- Preserve current 2D character drawing and lip-sync.
- Add deterministic, optional visual configuration with legacy defaults.

### Phase 3 — Reusable 3D assets (next priority)
- First build an isolated Blender proof-of-capability for the ep070 seed-growth cutaway: actual 3D soil slab, seed, branching roots, sprout, mature tree, camera, materials and lighting.
- Save the Blender .blend source and render high-resolution transparent PNG stills/layers; validate alpha and vertical-video framing.
- Review and refine the render before adding any assets to the episode pipeline.
- Create/select reusable Blender assets and export transparent PNG sequences/stills.
- Support glTF/GLB as source interchange where useful.
- Composite pre-rendered assets through the existing Skia/FFmpeg flow.
- Record source/licence/attribution metadata for every imported asset.

### Phase 4 — Compositing integration
- Add optional scene asset references and deterministic asset IDs to episode configuration.
- Composite pre-rendered transparent assets through Skia/FFmpeg; retain legacy renderer fallback and emit clear warnings when assets are missing.
- Keep Blender rendering out of routine frame rendering until measured performance justifies a different design.

### Phase 5 — Scene planning and quality gates
- Add optional per-scene visual hints (style, background, objects, layout, motion).
- Keep existing board types valid; missing optional assets should warn and fall back safely.
- Produce contact sheets and visual QC artifacts for review.
- Test representative episodes before changing any default.

## Proposed visual styles

`modern_2d`, `layered_2d`, `isometric`, `3d_objects`, `hybrid_space`, `motion_infographic`, `character_story`.

## Acceptance criteria

- Existing episode JSON continues to render unchanged.
- Existing scheduled publishing workflow is not altered during the pilot.
- 2D character appearance remains consistent.
- New assets are traceable to source and licence evidence.
- Missing assets never silently break a render.
- Render time and memory remain suitable for GitHub Actions.
- A human can inspect a dry-run MP4/contact sheet before any merge to `main`.
- The 3D pilot uses actual 3D geometry/materials/lighting/shadows and is visibly distinct from the current procedural 2D/2.5D artwork.
- Alpha compositing, vertical framing, label-safe areas, deterministic rendering and legacy episode fallback are validated.

## Review / merge policy

All work stays on `feature/modern-visual-engine`. Do not merge to `main` or change the production default until the owner reviews the generated output and explicitly approves merging.

### Phase 3A — Story-first 3D assets (active)
- Do not use a single wide landscape as the primary teaching visual. Create separate close-up story compositions for each learning beat: seed waking, underground roots, shoot emerging, and growth-stage comparison.
- Keep the background restrained/transparent; allocate most of the portrait frame to the educational object and its action.
- Generate reusable transparent 1080×1920 PNG assets from Blender, with editable `.blend` sources and deterministic filenames.
- Add readable stage labels only where they support the narration; reserve safe areas for captions and 2D characters.
- Review all four assets as a contact sheet and then composite them into the ep070 dry-run before deciding on integration.

### Phase 3B — Existing proof review outcome
- The first Blender proof is genuine 3D geometry, but its single portrait diorama is compositionally weak: the tree canopy and seed are clipped, the key objects are too small, roots are visually disconnected, and the empty backdrop dominates. It is not accepted as the episode visual.
- The next proof is story-led, not background-led. The original wide diorama remains a technical reference only; do not promote it into the episode by default.


### Review gate — story assets (2026-11-20)
- CI generation passed on run `44561243631`, but visual review rejected the first four outputs due to diagonal/cropped typography and clipped growth-stage composition.
- A front-on camera and wider portrait safe framing were committed in `5bae616`. Re-run and inspect before wiring assets into episode scenes.
- Do not treat a successful asset-generation job or the earlier Visual Engine Dry Run as proof that ep070 uses these graphics. Integration and a fresh full-video visual review are still required.



## 2026-11-20 — Integrating Blender story cards into the episode renderer
- The latest front-on portrait renders were inspected. They are still not acceptable as portrait cards: the growth-stage row clips at both sides, while the other assets waste too much vertical space. Reframed the assets for the actual 870×640 theatre board instead of a full 1080×1920 canvas.
- Added an optional `blender` board type to `pipeline/episode_engine.py`. It loads transparent PNGs from `out/blender/story/`, places them inside the existing board frame, and supports narration cue changes between multiple assets. Existing board types remain unchanged.
- Updated ep070 to use the seed visual for the seed-waking explanation, switch from root to shoot visuals on their spoken cues, and use the growth-stage comparison for the years-of-growth explanation.
- Updated the branch-only dry-run workflow to install Blender and render the required assets before the normal episode render. Nothing is published; main and production workflows remain untouched.
- Integration commits: story framing `322d297d38a595c174df7524495ef3402836ee2d`; episode engine `7fd4e3129aaed2e3a7940e1b85577a769b62f664`; episode mapping `58d37e1a3e42898e5ac30ea2076915c460d17aa4`; dry-run workflow `5628e42837086cb1b050265e8030fa92dc7b41dc`.
- Validation is pending on the final workflow run. Do not mark visually accepted until the actual rerendered PNGs and ep070 MP4 are inspected. If the scene-card composition or alpha blending is poor, refine it before merge.

- Follow-up camera-routing fix: Blender board scenes are now explicitly included in the renderer's board-shot routing, preventing narration lines from cutting to a character close-up while the 3D story card is meant to be read. Commit `d249f9454d01069faf5575941193cf1d50370c35`. The next integrated dry run must validate this alongside asset loading/compositing.


## 2026-11-20 — Integration validation finding and fix
- The Blender asset workflow passed on `16b1858`, producing all four story PNGs. The integrated dry-run reached the episode validation stage but failed before rendering because `pipeline/validate_episode.py` did not yet whitelist the new `blender` board type. The error was explicit: lines 3, 5 and 9 had unknown board type `blender`.
- Fixed the episode validator to recognize `blender` and include per-asset cue words in its cue validation. Commit `9a244aae0a7305f2543dd2ff3ebdde12037245b1`.
- The renderer and Blender generator are technically passing their separate checks; integrated MP4 rendering and visual inspection are still pending. A new branch dry run should run automatically from the validator change. No publish or merge has occurred.


## Visual acceptance reset — 2026-11-20

The user reviewed the completed technical pipeline and is not satisfied with the graphic quality. The current outputs do not read as convincing polished 3D; the latest successful dry-run only proves that the renderer can load and composite Blender PNGs. It does not pass visual acceptance.

### Revised creative direction
- Stop treating four static Blender PNG cards as the finished visual solution. Keep them only as a technical prototype/reference.
- Rebuild the central seed-germination teaching moment as a continuous, clearly staged 3D animation: seed rests in a visible soil cutaway; the seed coat splits; the first root emerges and grows downward with branching; the shoot curves upward and pushes through the soil; cotyledons/leaves unfold and turn toward light.
- Use real 3D geometry, smooth organic motion, convincing scale/material response, soft contact shadows, controlled studio/garden lighting, and a close camera composition. Avoid a giant flat soil block, floating disconnected parts, oversized empty space, decorative background-first layouts, and text baked into the render.
- Preserve Leo/Mia's established 2D character identities. Their dialogue can introduce/react to the 3D animation; the scientific action should carry the scene.
- Use transparent rendered animation frames or a short pre-rendered RGBA sequence and composite it into the existing episode board. Do not attempt to fake motion by swapping static stills. Keep render resolution, frame count, disk size and GitHub Actions runtime bounded; profile a short representative clip first.

### New acceptance gate
A technically successful workflow is not visual acceptance. Inspect the exact generated video at phone size and verify the seed split, root extension/branching, shoot emergence and leaf unfolding are visibly animated, coherent, readable, and continuous. No merge or publish until this gate is passed and the user accepts the visual direction.


## Handoff brief for Claude — ep070 plant-growth visual redesign (2026-11-20)

### Core problem
The current ep070 visual treatment is not an animation of plant growth. It is a slideshow: the renderer displays one static image, then replaces it with another static image to represent the stages of the seed-to-plant journey. Even though the stills were rendered with Blender, the result does not convincingly read as 3D motion. The user explicitly says this is merely changing one image to another image to explain plant generation.

### Decision
Do not continue polishing the static-card sequence as the final solution. Redesign the central educational visual as one continuous, coherent animated scene that demonstrates the biological transformation itself. The sequence must show visible movement and causality, not just stage-to-stage image replacement.

### Desired story/action
1. A seed sits in a cutaway of soil. Establish scale and show the seed in context.
2. The seed coat visibly cracks and opens; the embryo begins to emerge.
3. The primary root grows out of the seed and extends downward over time; smaller lateral roots branch from it.
4. The shoot grows upward from the seed, curves, and pushes through the soil surface.
5. The first leaves/cotyledons unfold visibly and orient toward the light.
6. Hold on the resulting young plant with the seed/root/soil relationship still understandable.

### Visual direction
- Convincing stylized 3D, not flat vector art, not pseudo-3D gradients, and not static 3D renders.
- Real geometry, volume, depth, perspective, physically coherent contact with soil, attractive materials, soft shadows, controlled lighting and smooth organic motion.
- Tight educational composition: the viewer must clearly see both underground root development and above-ground shoot/leaf development. Avoid oversized empty space, clipped objects, detached roots, a huge flat soil slab, or a decorative green-field background.
- No title or labels baked into the Blender render; overlay editable episode typography separately if needed.
- Keep the existing Leo/Mia 2D character identities and visual language. Characters may introduce/react to the 3D sequence; do not redesign them as 3D.
- Use camera framing and lighting that make the seed split, root growth, shoot emergence and leaf unfolding legible on a phone screen.

### Technical direction (proposal, not yet implemented/approved)
- Build a single Blender scene with the seed, soil cutaway, root system, shoot and leaves as separate controllable objects/curves.
- Animate geometry/material visibility or procedural growth over time: seed-coat halves separate; root curve length increases and branches appear/grow; shoot curve length increases and bends toward/through soil surface; leaf meshes unfold/rotate.
- Render a short bounded RGBA image sequence or video with transparent background, then composite it as a continuous timed shot in the existing episode engine. Do not implement this as a list of still PNGs selected by narration cues.
- Profile a short representative clip first (e.g. a few seconds) for render time, output size and compositing compatibility before generating the full sequence.
- Keep Blender generation reproducible and headless-CI compatible; no paid assets or APIs. Reuse procedural geometry/materials where practical.
- Include validation of frame dimensions, alpha channel, frame count, timing and missing-frame detection.

### Acceptance criteria
- A viewer can watch the seed coat split, root extend/branch, shoot emerge and leaves unfold as actual continuous motion.
- The transitions are not just crossfades or swaps between completed stage images.
- The same scene/camera/light/material setup persists through the action, so the growth feels like one coherent event.
- Clearly dimensional 3D appearance at phone size, with legible underground/above-ground relationship and no clipping.
- Rendered sequence composites correctly into ep070 and survives actual MP4 inspection.
- Technical CI success alone is not visual acceptance. Do not merge to main or publish until the user reviews and accepts the visual result.

### Existing implementation to replace/rework
- pipeline/blender/create_story_assets.py currently generates four static story images: 01_seed_wakes.png, 02_roots_grow.png, 03_shoot_reaches.png, 04_growth_stages.png.
- pipeline/episode_engine.py currently handles board type blender by loading those stills and switching images at cue times.
- episodes/ep070-seed-grows-into-tree/episode.json references those still images through asset/assets entries.
- .github/workflows/visual-engine-dry-run.yml renders those still assets before the episode render.
- This implementation is the slideshow behavior the user is rejecting. Do not mistake its successful workflow run for visual approval.


## Documentation and implementation workflow (2026-12-24T18:18:00+05:30)

- Keep the canonical project plan, progress log and handoff documentation on `main` as the single source of truth. Do not maintain competing copies of these tracking documents on feature branches or in parallel PRs.
- Whenever work progresses (task start, investigation finding, implementation milestone, validation result, blocker, decision or handoff), update the relevant documentation immediately; do not wait for the owner to request a documentation refresh.
- Make documentation-only updates directly on `main`. Keep code, tests, workflow changes and other implementation work on a dedicated task/feature branch and its PR. Do not mix implementation changes into the documentation commit.
- Before every documentation write, fetch the latest `main` version and its current file SHA. Append a clearly timestamped entry using full ISO 8601 with timezone (IST, `+05:30`; include UTC when useful). Preserve historical entries; do not replace them with stale local copies.
- Update the plan/task status, progress log and handoff together when a milestone changes shared project state. Include task ID, timestamp, implementation branch/PR, relevant commit SHA, CI/workflow run and artifact links, validation performed, outstanding checks and next action as applicable.
- If a concurrent PR or main-branch update changes a document, refetch the latest content and reapply the new timestamped entry; never force-push or overwrite another update to resolve a documentation conflict.
- A feature PR may link to the canonical docs on `main`, but should not carry a competing edited copy of those tracking documents. Update documentation on `main` independently of whether the implementation PR is merged; clearly mark implementation as pending/unmerged until verified.


## 2026-12-25T14:48:00+05:30 — CKC-XMAS-001: Christmas custom script
- Added the Christmas/Santa kindness episode script in `scripts/what-is-christmas-santa-kindness.txt` (main commit `f248aa0e0c59c31513588a0d3ae64eec894da83f`).
- EN and HI are included in the same source file using the established per-line `HI:` format.
- Current supported custom workflow language options documented: `en`, `hi`. Russian and Mexican Spanish are not yet supported by the documented custom-script workflow. The top-language expansion remains subject to the separate audience-led localization plan and should not be implied as completed.
- Publishing remains gated on EN/HI dry-run review; no workflow run or upload was started here.


## 2026-12-25T16:05:00+05:30 — CKC-XMAS-001 localization task update
- **Finding:** Spanish custom-script execution is blocked because the converter does not create the required `custom/<episode-id>/es.json`. Run [51767430515](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/51767430515) confirms validation stops before rendering.
- **New implementation task — ES custom-script support (not started):** extend `pipeline/script2episode.py` with Spanish header metadata and per-dialogue `ES:` translations; generate complete `es.json` in the schema expected by `pipeline/daily.py` and `pipeline/validate_episode.py`; include translated title, description, boards/cues and tags where supported; run existing Spanish validator; add converter tests and update script format documentation.
- **Acceptance:** converter produces valid `episode.json` + `es.json`; Spanish dry-run completes render/QC and creates an MP4 artifact; inspect output before any publish. Work on a feature branch/PR; do not merge to `main` without owner approval.


## 2026-12-25T15:43:53+05:30 — CKC-XMAS-001 Spanish fix implementation started
- [x] Add custom-script Spanish metadata/dialogue parsing and `es.json` generation on a feature branch.
- [x] Add Spanish translations to the Christmas script.
- [x] Push implementation PR #69: https://github.com/ambujkhanna/The-CurioKids-Club/pull/69
- [ ] Confirm CI checks and fix any failures.
- [ ] Run Spanish dry-run; verify generated `es.json`, render and MP4 artifact.
- [ ] Inspect video frame-by-frame plus audio/captions; only then proceed with publishing. No merge or publish without owner approval.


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
