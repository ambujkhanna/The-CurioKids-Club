# Phase 1 — Visual QC baseline dataset: The CurioKids Club

**Last updated:** 2026-12-24T18:18:13+05:30
**Task:** Phase 1 / Task 1.1 — representative episode sample  
**Status:** Candidate set selected from committed episode manifests; rendered-media acquisition and frame-level baseline inspection are not yet verified.

## Purpose and selection method

This is a fixed, reviewable sample for the upcoming visual-planning and quality-control work. Selection is based on variety of educational visual storytelling demands in the committed native episode manifests. It covers a natural cycle, plant science, space/gravity, animal metamorphosis, and plant growth. The CurioKids visual identity (Leo/Mia dialogue, child-friendly language, and its own illustration/animation style) must remain intact.

| Episode | Topic | Baseline archetype | Why it is included | Source manifest |
|---|---|---|---|---|
| EP012 | Where Does Rain Come From? | Natural cycle / explanatory sequence | Tests evaporation, condensation, clouds, and rain as a connected process. | `episodes/ep012-where-rain-comes-from/episode.json` |
| EP027 | How Do Plants Make Their Food? | Biology / multi-input process | Tests how visuals explain sunlight, water, air, roots, leaves, and photosynthesis. | `episodes/ep027-plants-make-food/episode.json` |
| EP050 | Why Do Astronauts Float in Space? | Space science / misconception correction | Tests gravity, orbit, motion, and an initially counter-intuitive explanation. | `episodes/ep050-why-astronauts-float/episode.json` |
| EP066 | How Does a Caterpillar Become a Butterfly? | Animal lifecycle / transformation | Tests ordered stages, biological change, and whether visuals make the transformation clear. | `episodes/ep066-caterpillar-to-butterfly/episode.json` |
| EP070 | How Does a Seed Grow Into a Tree? | Plant lifecycle / growth sequence | Tests progression from seed to sprout to mature plant and visual continuity. | `episodes/ep070-seed-grows-into-tree/episode.json` |

## Coverage notes

- The committed manifests are present on the base branch and identify all five episodes as `ready`.
- The sample includes distinct visual demands while staying within CurioKids' educational/kids presentation style.
- It does not include a real-person scientist/inventor profile or a statistics-first episode. Add those to a later expanded stress set only when suitable existing episodes and matching renders are available.
- The repository contains a checked-in readable sample video for EP002, but it is not one of the five selected baseline episodes and must not be substituted for their renders.
- This document records episode-manifest selection only. It does not assert that the five selected MP4s have been rendered, downloaded, or visually approved.

## Media and evidence inventory

| Evidence | Current verified state |
|---|---|
| Native episode JSON | Available in the repository for all five selected episodes. |
| Tracked MP4 files for this five-episode set | None identified in the repository tree at selection time. |
| Other tracked sample | `branding/TheCurioKidsClub_EP002_readable_sample.mp4` exists, but is outside this selected set. |
| Frame captures / contact sheets | Not yet collected. |
| Audio, caption timing, safe-area and scene-relevance review | Not yet performed for this fixed sample. |

## Required capture record for each episode

When the matching render artifact becomes available, add its immutable workflow run URL, artifact name, source/content ref, renderer ref, output filename, duration, resolution, language, and capture timestamp. Record frame timestamps reviewed and defects with severity. Keep source manifests and rendered artifacts distinguishable.

## Acceptance criteria for Task 1.1

- [x] Select five distinct CurioKids episodes from committed manifests.
- [x] Cover multiple educational visual-storytelling archetypes and document coverage gaps.
- [x] Record repository-relative source paths and evidence status.
- [ ] Obtain five corresponding MP4 artifacts from the intended renderer/content revisions.
- [ ] Verify artifact-to-manifest identity, duration, resolution, and language.
- [ ] Create consistent frame/contact-sheet captures for later QC tasks.
- [ ] Record baseline observations without changing production output.

## Next action

Use isolated, render-only previews for the selected episodes. Confirm that CurioKids' native visual identity and language variants are preserved, and that each artifact corresponds to the selected manifest revision before Task 1.1 is marked complete.


## Branch synchronization note — 2026-12-24T17:34:00+05:30

The PR branch has been synchronized against the current `main` tree. The five-episode selection and evidence requirements are retained. Render artifacts and frame-level evidence are still outstanding; this is not visual acceptance.


## Render artifact audit — 2026-12-24T17:54:21+05:30

- Rechecked all five selected episode manifests on `main`: EP012, EP027, EP050, EP066 and EP070 are present and `status=ready`.
- Inspected downloaded CurioKids workflow ZIP contents and media metadata. Artifact 17726814431 (run 51485932994) contains EP013 Spanish video (82.709 s, 1080×1920) and an EP012 Spanish thumbnail only; artifact 17751938203 (run 51546590841) contains EP113 (60.821 s, 1080×1920); artifact 17760026834 (run 51564049543) contains EP105 (74.154 s, 1080×1920); artifact 17763780179 (run 51571253419) contains EP049 (77.909 s, 1080×1920). None is a matching render for the five selected baseline episodes.
- CurioKids language-badge CI run 51581465576 completed successfully. This validates that workflow only; it is not a baseline-video render.
- Safe render path: use Actions → **Daily Curio Kids Short** → Run workflow, select branch `work/phase1-baseline-render-only`, action **Dry run (render only, nothing uploaded)**, and supply one episode ID per run: `ep012`, `ep027`, `ep050`, `ep066`, `ep070`. This scratch branch was created from current `main`; the workflow's state-save step writes only to that scratch branch. Do not select `main`. The renderer's `--dry-run` path returns before upload; no publish action is intended.
- The connected GitHub actions integration does not expose workflow dispatch, so these five manual dispatches must be started by the repository owner. No render was dispatched from this session.
- PR #58 remains the canonical baseline PR. Its current comparison against `main` is 2 commits ahead / 0 behind and three documentation files. Duplicate PR #60 was closed without merging.
- Task 1.1 remains open until matching MP4s, artifact-to-manifest identity and frame captures are verified.


## 2026-12-24T18:15:28+05:30 — Current merge-readiness checkpoint (PR #60)

- PR state: open; GitHub currently reports `mergeable=true`; branch is 0 commits behind `main`.
- CI: Language badge checks run 51585049753 passed; job test passed.
- Overall initiative status: **not complete / not yet approved for merge as a completed baseline**. The five selected episode MP4s per channel, artifact-to-manifest verification, frame/contact-sheet extraction and documented visual observations are still outstanding.
- Remaining merge gates: (1) obtain the ten isolated preview renders using the documented safe workflow inputs; (2) verify all ten artifacts match the intended episode and current source revisions; (3) extract and review representative frames for relevance, scene variety, text legibility, character/person presence, transitions and narration alignment; (4) record findings and any required fixes in this repository's docs with a fresh timestamp; (5) run required CI and review the final PR diff.
- Estimate: after the ten renders are available, allow approximately 1–2 working days for artifact inspection, frame review, fixes and regression checks. If a substantive renderer defect is found, add time based on its scope. No fixed calendar merge date is promised before render evidence exists.
- No merge, production publish, live-channel change or credential change has been performed. Owner approval remains required.


## 2026-12-24T18:15:28+05:30 — Current merge-readiness checkpoint (PR #60)

- PR state: open; GitHub currently reports `mergeable=true`; branch is 0 commits behind `main`.
- CI: Language badge checks run 51585049753 passed; job test passed.
- Overall initiative status: **not complete / not yet approved for merge as a completed baseline**. The five selected episode MP4s per channel, artifact-to-manifest verification, frame/contact-sheet extraction and documented visual observations are still outstanding.
- Remaining merge gates: (1) obtain the ten isolated preview renders using the documented safe workflow inputs; (2) verify all ten artifacts match the intended episode and current source revisions; (3) extract and review representative frames for relevance, scene variety, text legibility, character/person presence, transitions and narration alignment; (4) record findings and any required fixes in this repository's docs with a fresh timestamp; (5) run required CI and review the final PR diff.
- Estimate: after the ten renders are available, allow approximately 1–2 working days for artifact inspection, frame review, fixes and regression checks. If a substantive renderer defect is found, add time based on its scope. No fixed calendar merge date is promised before render evidence exists.
- No merge, production publish, live-channel change or credential change has been performed. Owner approval remains required.


## 2026-12-24T18:16:05+05:30 — Current merge-readiness checkpoint (PR #60)

- PR is open, GitHub reports mergeable=true, and branch is 0 commits behind main.
- CI: Language badge checks run 51585049753 passed, including the test job.
- Initiative is not complete: the five selected episode MP4s, artifact-to-manifest verification, frame/contact-sheet extraction and visual observations remain outstanding.
- Remaining gates: obtain the five isolated render previews; verify episode and source revision; extract/review frames for relevance, variety, legibility, character/person presence, transitions and narration alignment; document findings and fixes; run final CI and review the diff.
- Estimate after renders are available: approximately 1–2 working days for inspection, fixes and regression checks. A substantive renderer defect may extend this. No fixed merge date before evidence exists.
- No merge, publish, live-channel change or credential change. Owner approval remains required.


## 2026-12-24T18:16:05+05:30 — Current merge-readiness checkpoint (PR #60)

- PR is open, GitHub reports mergeable=true, and branch is 0 commits behind main.
- CI: Language badge checks run 51585049753 passed, including the test job.
- Initiative is not complete: the five selected episode MP4s, artifact-to-manifest verification, frame/contact-sheet extraction and visual observations remain outstanding.
- Remaining gates: obtain the five isolated render previews; verify episode and source revision; extract/review frames for relevance, variety, legibility, character/person presence, transitions and narration alignment; document findings and fixes; run final CI and review the diff.
- Estimate after renders are available: approximately 1–2 working days for inspection, fixes and regression checks. A substantive renderer defect may extend this. No fixed merge date before evidence exists.
- No merge, publish, live-channel change or credential change. Owner approval remains required.


## Media capture and preliminary review — 2026-12-25T15:05:00+05:30

One of the five selected CurioKids episodes now has a matching Spanish-language MP4 artifact from a successful main-branch run:

| Episode | Workflow run / artifact | Source commit / manifest | MP4 evidence |
|---|---|---|---|
| EP012 | [Run #51220986478](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/51220986478), artifact 17617520463 (curio-kids-short-210) | main @ 2639de96709e775d7ec66c97748f20d1ca81280d; Spanish sidecar blob d4e12c110c2e61ac2c8c5d8ff43808ffe03fd1ec; same sidecar content as current main | CurioKids_ep012_es.mp4; 82.026 s; 1080×1920; 24 fps; AAC; Spanish |

### Preliminary visual review

- Reviewed 41 sampled frames at two-second intervals and full-resolution spot checks.
- No near-black or identical adjacent samples were detected in the sampled frames.
- The board progresses through the water-cycle explanation (sun/water, vapour, clouds, rain and condensation) and is generally relevant to the narration. CurioKids' character and kitchen/landscape visual identity is preserved.
- Captions appear readable and within the screen safe area in the inspected frames. Some board cards hold while dialogue continues; later review should judge whether each hold is intentional and long enough to read.
- This verifies the Spanish variant only; the English EP012 render is still outstanding.

### Additional non-baseline sample

CurioKids EP048 Spanish was also inspected as a preliminary sample from [run #51703929931](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/51703929931), artifact 17817810643. It is not one of the five selected baseline episodes and does not count toward the 5-episode target.

### Remaining baseline work

- [x] Verify matching EP012 Spanish render, run ID, source commit, sidecar identity and media metadata.
- [ ] Obtain the English EP012 render and matching EP027, EP050, EP066 and EP070 renders.
- [ ] Commit/reconcile reviewed frame captures and timestamped defect notes into the evidence record.
- [ ] Complete the full five-episode comparison and regression review.

Task 1.1 is now **1/5 episode IDs rendered** (Spanish variant only), not complete.


## Storyboard-plan audit — 2026-12-25T15:21:00+05:30

The latest CI audit of the five selected manifests reports zero warnings under the refined rules. Cue-driven steps boards and relevant image-backed hero art are accepted; short dialogue questions are excluded. This is a structural storyboard check, not a claim that every rendered frame has passed visual review.


## OCR safe-area pilot — 2026-12-25T15:55:00+05:30

A local Tesseract pilot was run on the EP012 Spanish and EP048 Spanish samples using the conservative English OCR configuration as an initial smoke test. No remaining OCR text boxes entered the edge margin in the inspected samples after filtering icon-like detections. Spanish-language OCR should be re-run with the Spanish language pack before relying on language-specific text coverage. This is a sampled warning signal, not proof that all captions or labels are unclipped.


## EP070 render prerequisite — 2026-12-25T16:20:00+05:30

The first render-only matrix attempt failed before video output because EP070's storyboard references four generated Blender PNGs under out/blender/story/. These are created by pipeline/blender/create_story_assets.py; they are not checked in and must be generated on the runner before daily.py --dry-run. Draft PR #68 adds that conditional generation step. EP070 remains unverified until a successful MP4 artifact is inspected.
