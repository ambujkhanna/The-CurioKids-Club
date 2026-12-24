# To-do list (owner + Claude)

**Same file in both repos.** Newest tasks first. Tick a box when done and add the date. Detailed steps are in the linked plans.

## A. Keep the code private, runs stay free (owner chose option 2, 2026-11-23)
Plan: [`docs/PRIVATE_CODE_PLAN.md`](PRIVATE_CODE_PLAN.md)
- [x] `LICENSE` "All rights reserved" notice added (2026-11-23)
- [ ] **Owner:** create private repos `curiokids-core` + `aination-core` (§3.1)
- [ ] **Owner:** copy the history into them, clone them locally (§3.2)
- [ ] **Owner:** fine-grained token (1 year) → secret `CORE_TOKEN`; variable `CORE_REPO`; secret `ARTIFACT_PASSWORD` in both public repos (§3.3–3.4)
- [ ] **Claude:** bundle A for the core repos (private logs, analytics into `data/`, issues to the core repo)
- [ ] **Claude:** bundle B for the public runner repos (workflows check out the core repo)
- [ ] **Owner:** manual test runs pass (dry run, trend dry run, radar, analytics) in both runner repos
- [ ] **Claude + owner:** empty the public repos (keep workflows, README, LICENSE), delete old run logs
- [ ] **Owner:** one full day of scheduled runs OK

## B. Pinterest for The CurioKids Club (owner, 2026-11-23)
Plan: [`docs/PINTEREST_PLAN.md`](PINTEREST_PLAN.md)
- [ ] **Owner:** Pinterest Business account, claim the YouTube channel, 3–5 boards (§1.1–1.3)
- [ ] **Owner:** developer app (App ID + secret), request Standard access (§1.4–1.5)
- [ ] **Claude:** one-time login helper → **owner** saves `PINTEREST_REFRESH_TOKEN` + app secrets (§3)
- [ ] **Claude:** `pinterest_post.py`, wiring in `daily.py` + workflows, tests, docs (§4)
- [ ] **Owner:** backfill test "Post 3 old videos to Pinterest"; then `PINTEREST=on` after Standard access (§5)

## C. Open from earlier
- [ ] **Owner:** first weekly art run by hand (kids repo), tick `HF_TOKEN` on the Kaggle kernel after the first try (`docs/AUTOMATION_KAGGLE.md` §0); then `ART_WEEKLY=on`
- [ ] **Owner:** look at "Audience by country" in the next analytics brief, then decide on Spanish (`ES_SHORTS`) and any other language
- [ ] **Owner:** daily: make API uploads public in YouTube Studio until Google approves the API audit
- [ ] Old branch `feature/modern-visual-engine` (kids): archive tag + delete, or keep
- [ ] Old branches still on GitHub (both repos): `feat/growth-unmapped-review`, `feat/youtube-growth-engine`, `fix/analytics-push-paths` (+ AInation `fix/episode-id-case-insensitive`): delete (all merged)


## D. Channel growth roadmap (approved 2026-11-25)
Plan: [`docs/GROWTH_ROADMAP.md`](GROWTH_ROADMAP.md)

### Shared foundation — both channels
- [ ] **Claude:** baseline latest successful analytics; report metric availability and video/episode metadata coverage.
- [ ] **Claude:** investigate/add eligible impressions and impressions CTR metrics; document API/report limitations.
- [ ] **Claude:** investigate/add Shorts Stayed to watch / Viewed vs. swiped away where available; do not fabricate if API access is unavailable.
- [ ] **Claude:** investigate audience-retention curve availability; document gaps if unavailable.
- [ ] **Claude:** separate Shorts and long-form comparisons and account for publication age.
- [ ] **Claude:** enrich growth brief with topic-pillar, search, retention and subscriber-conversion insights only where supported by data.
- [x] **Claude:** enforce strict channel-fit filtering across search suggestions, Google/YouTube trends, trend angles and viewer requests; reject unrelated finance/market/news/gossip and off-pillar trends. Added regression tests; CI validation pending.
- [ ] **Claude:** add advisory script/content quality checks for opening hook, first frame, purposeful visual progression, payoff and factual/editorial quality.
- [ ] **Claude:** create historical-video opportunity report; suggestions only, no automatic metadata edits.
- [ ] **Claude + owner:** validate sample reports, tests and explicit render-only dry-runs; owner reviews before any production behaviour changes.

### The CurioKids Club-specific tasks
- [ ] **Claude:** evaluate English/Hindi/Spanish performance using language/country data; flag sample-size limitations.
- [ ] **Claude + owner:** compare current separate-language workflow with a small YouTube multi-language-audio feasibility pilot; no migration or language expansion without approval.
- [ ] **Owner:** review Instagram bio/channel link and update it to reflect Leo & Mia's family-learning show.
- [x] **Claude:** add `pipeline/playlist_plan.py` to generate a review-only topic + language playlist assignment from published episode state; unmatched topics go to manual review and videos can appear in multiple playlists. Inventory generation and CI validation pending.
- [ ] **Owner:** review and create/approve the playlist set in YouTube Studio; no live playlist changes until owner review.
- [ ] **Claude:** identify eligible Shorts ↔ long-video matches for Related Video recommendations; owner applies links in Studio.
- [ ] **Claude + owner:** continue 3D storytelling work separately; require mobile-size MP4 visual approval.

**Guardrails:** no publishing/visibility/schedule changes, no upload-token changes, no paid SEO dependency, no automatic script/title/thumbnail edits. Respect Made for Kids feature restrictions on CurioKids.
## D. Kids invention expansion + mixed queue (2026-12-24)

Branch: `feature/kids-inventions-mixed-queue`
- [x] Add 22 new kid-friendly episodes (ep113-ep134): inventions, inventors, technology, engineering, environment, safety and everyday knowledge.
- [x] Correct common invention-history misconceptions in scripts (electricity was not invented; bulb/telephone work had multiple contributors; Watt improved an existing steam engine; AI has no single inventor; wheel inventor unknown).
- [x] Replace the ID-block release order with a deterministic mixed queue shared by daily publishing and weekly art planning.
- [x] Add queue regeneration script, live pending queue report and regression tests.
- [x] Confirm CI and run the episode validator across all episode JSON files (all checks passed on latest tested head).
- [ ] Trigger a safe render-only dry run and inspect a new invention episode before merge.
- [ ] Review queue order and merge only after validation; no production publishing was triggered by this branch.


## F. Visual asset verification update (2026-12-24)

Branch: `feature/kids-inventions-mixed-queue` · PR #54 remains open/unmerged.
- [x] Rechecked both episode JSON files: six portrait boards have pinned URLs, creator/source/licence/landing metadata and matching narration cues.
- [x] Rechecked the two original SVG assets and their image-index entries; ep114 references the LED bulb and carbon-filament artwork.
- [ ] Verify the actual downloaded portraits, credits and SVG artwork in the newly rendered MP4s and thumbnails.
- [ ] Confirm the current GitHub Actions run #51546590841 outcome before any further run. Its job is named `render-and-upload` and the combined “Render, QC, upload” step is still running; do not assume this is render-only or trigger another run until its inputs/logs and outcome are checked.
- [ ] After verification, update the visual checklist and decide whether PR #54 is ready. No merge performed by this documentation update.

## E. Invention episode visual corrections (2026-12-24)

Branch: `feature/kids-inventions-mixed-queue`
- [x] Add pinned historical portrait boards for Benjamin Franklin, Alessandro Volta and Michael Faraday in ep113.
- [x] Add pinned historical portrait boards for Joseph Swan, Thomas Edison and Lewis Latimer in ep114.
- [x] Permit only explicitly pinned portrait photos when `STOCK=off`; general stock-photo search remains disabled.
- [x] Add original, purpose-drawn LED bulb and carbon-filament SVG illustrations to the repository and wire them into ep114.
- [ ] Confirm all six portrait downloads and licence/source metadata in a fresh render.
- [ ] Verify the committed LED and carbon-filament SVG illustrations in a fresh rendered MP4.
- [ ] Re-render ep113 and ep114 in dry-run mode, inspect full videos and thumbnails, then decide whether PR #54 is ready.

## G. Documentation timestamps and conflict prevention — 2026-12-24T14:13:28+05:30

## Documentation update policy (adopted 2026-12-24T14:13:28+05:30)

- Every documentation/progress/handoff change must carry an explicit timestamp in ISO 8601 format with timezone (use India Standard Time, `+05:30`, for this project).
- Use the full timestamp format `YYYY-MM-DDTHH:mm:ss+05:30`; do not use a date-only label when recording a work event or status change.
- Treat progress and handoff history as append-only: add a new timestamped entry instead of silently rewriting or deleting earlier history. Correct an earlier entry only when necessary, and record the correction in a new timestamped note.
- For task lists, update the relevant checkbox/status and add a timestamped change note in the same commit. Keep one canonical status per task and link back to the dated history when details are extensive.
- Before editing, fetch the latest branch version and its file SHA. Commit documentation updates against that latest version; if the branch advances or a SHA conflict occurs, refetch and reapply rather than overwriting another update.
- Keep `PROGRESS.md`, `docs/TODO.md` and `TheCurioKidsClub_handoff.md` aligned in the same change: same timestamp, branch/PR, completed work, outstanding verification and publish/merge safety status.


- [x] Policy added consistently to `PROGRESS.md`, `docs/TODO.md` and `TheCurioKidsClub_handoff.md` (2026-12-24T14:13:28+05:30).
## D. More expressive on-screen transcript styling (shared, 2026-12-05)
Reference: owner-provided Un invest Instagram Reel screenshots.
- [ ] **Claude:** design and implement a reusable, topic-aware transcript styling system in both channels: mix complementary font styles, emphasize important keywords with colour/highlight treatments, and reveal or accent phrase-level text in sync with dialogue.
- [ ] Preserve channel-specific branding, character identity, readability, safe margins, and subtitle timing; provide sensible automatic styling when scripts contain no explicit emphasis hints.
- [ ] Add optional script-level emphasis/style hints without making them mandatory; validate fallback behaviour for existing scripts.
- [ ] Render and review dry-run examples from both channels before enabling the new treatment by default.
