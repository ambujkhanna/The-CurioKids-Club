# Phase 1 — Visual QC baseline dataset: The CurioKids Club

**Last updated:** 2026-12-24T17:34:00+05:30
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
