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


## E. Shared channel growth audit (2026-11-25)
Plan and audit: [`docs/GROWTH_ROADMAP.md`](GROWTH_ROADMAP.md) · [`docs/GROWTH_AUDIT_2026-11-25.md`](GROWTH_AUDIT_2026-11-25.md)

- [x] Create a fresh growth branch from current `main` in both repos and sync latest `main` history; neither feature branch is behind.
- [x] Implement strict channel-fit topic filtering, review-only playlist suggestions and regression tests.
- [x] Implement country/language reports with engaged views, subscriber metrics, returned-row share denominator and custom-English grouping.
- [x] Implement topic-level performance by channel taxonomy and format, including engaged views, average viewed and subscriber conversion; unmatched titles stay manual review.
- [x] Implement primary-language market reports from actual channel country data; CurioKids retains English/Hindi/Spanish, India is Hindi-only (no Tamil/Telugu/Bengali), and AInation remains English-only.
- [x] Generate conservative Short-to-long Related Video candidates using title/topic similarity and same-language matching; candidates are review-only and never update YouTube automatically.
- [x] Implement publish timestamp persistence, 7/14/28-day age-matched cohorts for top 20 videos and bounded retention curves for top 10 videos.
- [x] Implement YouTube Reporting API Reach Basic collector, per-video CTR summary and long-form packaging integration. **Blocked pending owner action:** enable YouTube Reporting API in Google Cloud project 702229494667 (current response: HTTP 403 SERVICE_DISABLED).
- [x] Generate and inspect latest analytics artifacts: CurioKids run 45659908250; AInation run 45659918354. Both include country reports, market opportunities, topic performance, age cohorts, retention curves, related-video candidates and review-only playlist plans.
- [x] Verify playlist suggestions: CurioKids 66 assignments / 2 manual topic reviews; AInation 79 / 1.
- [x] Latest growth/analytics unit tests passed after related-video language guard: CurioKids run 45659932438; AInation run 45659941356.
- [x] Editorially triaged Related Video candidates; same-lesson recommendations and weaker matches are recorded in the 2026-11-30 follow-up below. No live links were changed.
- [x] Audited playlist suggestions (CurioKids: 66 assignments / 2 manual reviews; AInation: 79 / 1) and found two brand-name false positives. Regression guards are in place; regenerate the old CSV before any playlist action.
- [ ] **Owner validation:** verify state-file publish dates against actual YouTube publish dates for the top videos before relying on age-cohort comparisons.
- [ ] **Owner review:** check both Instagram bios, channel links and link-in-bio CTAs against the current channel promises; no profile changes have been made.
- [ ] **Editorial experiment:** plan a controlled first-frame/hook test for each channel and review retention after a comparable cohort; no scripts or published videos have been modified.
- [ ] **Owner validation:** run CurioKids Daily Short with the explicit `Dry run (render only, nothing uploaded)` action and visually inspect English/Hindi/Spanish thumbnail language badges.
- [ ] **Owner validation:** run AInation Daily Short using `Trend Short dry run (auto topic)` (explicit dry-run path; no upload) or select a current unpublished test script. EP020 is already uploaded and is no longer a suitable pending-episode target.

**Guardrails:** no upload-token changes, no publishing/visibility/schedule changes, no live playlist or metadata edits, and no automatic script changes.


## 2026-11-27 — Branch sync and validation refresh

- [x] Synced latest `main` into this feature branch (main → feature only); feature branch is now 0 commits behind `main`.
- [x] Growth-engine unit tests passed on the post-sync commit.
- [ ] Owner render-only checks remain pending. The AInation EP020 instruction is superseded: EP020 is already uploaded; use the explicit `Trend Short dry run (auto topic)` action or an unpublished test script instead.
- [ ] Reach Basic still requires owner enablement of YouTube Reporting API in Google Cloud project 702229494667; no API settings were changed here.


## 2026-11-30 — Editorial triage and reliability follow-up

- [x] Reviewed the previous Related Video candidates. CurioKids: recommend the English Short “Where Does Rain Come From?” → “The Water Cycle: Where Rain Comes From” (same lesson). AInation: recommend “How to Spot a Deepfake” → the matching deepfake long-form video, and “Why AI Makes Things Up” → the matching AI-hallucinations long-form video. Keep “Can AI Recognise a Fake Voice?” as a weaker related-topic candidate for owner review, not an automatic match. No YouTube Related Video setting was changed.
- [x] Audited playlist suggestions and found two false positives: CurioKids “Samsung Galaxy S26 Ultra” was classified as Space & Universe; AInation “Redeem Code in Microsoft Rewards” was classified as AI Coding & Building. Added brand-phrase exclusions and regression tests to pipeline/playlist_plan.py and tests/test_playlist_plan.py.
- [ ] Regenerate playlist_plan.csv on the next feature-branch analytics run before considering any playlist action; the old CSV still contains the two false positives. Keep Evolution vs Revolution and Children's Day videos in manual topic review unless a clear taxonomy fit is agreed.
- [ ] Owner validation: compare episode-state publish timestamps with YouTube's actual publishedAt values for the top videos. The report uses state metadata for age cohorts; do not treat cohort comparisons as definitive until reconciled.
- [ ] Owner review: inspect both Instagram bios, channel links and link-in-bio CTAs. No profile changes have been made.
- [x] Drafted a channel-specific matched-age first-frame/hook experiment plan in docs/HOOK_EXPERIMENT_PLAN_2026-11-30.md. [ ] Owner to run the experiments using new, unpublished episodes and Studio Stayed-to-watch data.
- [ ] Owner validation: run the explicit render-only workflow actions and inspect outputs. CurioKids: en, hi, es. AInation: use Trend Short dry run (auto topic) or an unpublished test script; EP020 is already uploaded.
- [ ] Owner action: enable YouTube Reporting API in Google Cloud project 702229494667. The last confirmed collector response was HTTP 403 SERVICE_DISABLED; current analytics artifacts still contain no Reach Basic thumbnail-impression/CTR rows.
- [ ] Reliability fix: review and merge the separate one-file radar syntax-fix PRs to main after checks. The feature branch already has the corrected multiline string; do not merge the growth feature PR as part of this fix.

- [x] Re-synced production episode/long-video state from main on 2026-11-30 (main → feature only). Feature branch is 0 commits behind main; CurioKids PR #19 and AInation PR #14 were merged into the feature branches only.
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


## 2026-12-25T15:49:00+05:30 — Next growth task: watch time + discovery (CurioKids)
Plan: [docs/GROWTH_ROADMAP.md](GROWTH_ROADMAP.md), section “Watch-time, discovery and family-audience growth expansion”.
- [x] **Completed audit/selection:** reviewed pipeline/visual_planner.py, pipeline/script2episode.py, the script template/guide and episode state. Selected unpublished EP113 “Who Discovered Electricity?” as the English-first pilot; preserve English/Hindi/Spanish and Made for Kids requirements. Advisory implementation is in PR #72.
- [ ] Build topic-specific search-intent briefs and weave natural child/parent questions into narration and on-screen text (e.g. “Where does rain come from?”, “How does the water cycle work?”, “Water cycle for kids”, “Why does it rain?”). No generic keyword stuffing.
- [ ] Add advisory B.O.R.E. and H.V.C. script checks; use P.A.S. only for genuine child-relevant problems and seamless loops only when the ending remains clear and truthful.
- [ ] Add first-frame/silent 3-second clarity, simple open loop, cause-and-effect visual beats, concise payoff and age-suitability checks.
- [ ] Review phone-size title/thumbnail/topic/language badge readability, captions/audio and purposeful visual changes; keep Mia, Leo and Dad identity intact.
- [ ] Prepare clean, watermark-free native exports and review-only cross-platform distribution guidance. Do not add comment/pinned-comment prompts or child-directed engagement requests; respect Made for Kids feature limits.
- [ ] Extend analytics recommendations with language/topic/format/age-matched retention and CTR where available; do not infer unavailable Stayed-to-watch metrics.
- [ ] Run one controlled pilot and document baseline, hypothesis, sample size, observation window and outcome before rollout.
- [ ] Update progress and handoff at each milestone. No publishing, schedule, metadata, credentials or live channel changes without approval.


## 2026-12-25T17:35:29+05:30 — growth-task audit and pilot selection
- [x] Audited the deterministic regex-based visual planner and the script-to-episode converter; manual hints take precedence over automatic board planning, and neither currently audits full narrative retention/search intent.
- [x] Selected EP113 “Who Discovered Electricity?” (rendered/ready; no English publication URL in repository state) as the unpublished pilot candidate. The episode script currently contains a child-directed comment-section request; the pilot must remove it.
- [ ] Remaining growth work stays open: natural topic-specific search intent, B.O.R.E./H.V.C. checks, first-frame clarity, cause/effect visuals, packaging, platform-safe exports and matched-cohort measurement.
- Draft PR #72 adds an advisory audit, tests and the EP113 brief; latest Growth engine unit-test run 51782066231 passed. No episode content or live state was changed.


## 2026-12-25T17:40:18+05:30 — pilot script and render-only workflow
- Added an English-first EP113 electricity pilot script with natural child/parent search-intent phrasing, progressive lightning → battery → magnetic induction → generator visuals, a clear factual payoff and one parent-facing CTA.
- Removed the comment-section instruction from scripts/TEMPLATE.txt and scripts/README.md; no child-directed comment/DM/personal-detail request is part of the new pilot.
- Added a PR-only render workflow. Script validation passed; render is running with Kokoro and no publishing credentials. The audit/MP4/QC artifact review is pending.


## 2026-12-25T18:08:00+05:30 — preview QC repair and AI plan review
- [x] Diagnosed first EP113 preview failure: render passed, but post-render QC invoked a module absent from the isolated PR #72 branch.
- [x] Added the matching Phase 1 sampled-frame/OCR QC module to the pilot branch; exact-head preview run 51786543755 is running with script audit + media QC.
- [ ] Inspect the new MP4, audit JSON and QC JSON after run completion; do not accept on render success alone.
- [x] Read merged AI Production Enhancement plan and handoff. Suggested WP0.1 read-only inventory as the first separate package, followed by WP0.2 licence/security register and WP0.5 acceptance rubric. Waiting for owner to select it; no implementation started.


## 2026-12-25T23:07:00+05:30 — latest validation and EP113 visual review

- Confirmed the repaired CurioKids EP113 preview run 51786543755 completed successfully. All workflow steps passed: script validation, render, advisory growth audit, sampled-frame/OCR QC and artifact upload. Artifact 17849431318 contains the MP4, thumbnail, visual-QC JSON and growth-audit JSON.
- Independently inspected the downloaded MP4 metadata: 1080x1920, 24 fps, 48 kHz stereo audio, approximately 67.46 seconds. Technical QC reports pass, 34 sampled frames, zero errors/warnings and no OCR edge-text boxes.
- Human contact-sheet review found a release-blocking issue: the generated closing card still displays “Drop a topic in the comments!” despite removal of the child-directed comment prompt from the shared script template/guide. The advisory audit did not catch this renderer-generated end card. Trace and remove/replace this renderer-level prompt, add a regression test, then rerender and inspect the final frame. Do not accept or publish this pilot yet.
- Audit JSON reports 132 spoken words, opening question/topic cue, visual beats and cause/effect candidates; it also flags an open-loop review. It is heuristic only and does not prove retention, search demand, factual accuracy or narration sync. Full playback/audio-sync and factual/editorial review remain open.
- Confirmed AInation PR #68 baseline matrix run 51779032043 and CurioKids PR #68 baseline matrix run 51779035232 both completed successfully; all five render jobs in each matrix passed. This is render/QC evidence, not final human acceptance. Known AInation mobile-readability issues (small/dense EP049/EP069/EP089 boards) still need fixes/review.
- PR #68 in both repositories and CurioKids PR #72 remain open/unmerged. The separate AI Production Enhancement plan remains reviewed only; no work package selected or started. No upload, schedule, publishing or production-default change.


## 2026-12-25T23:30:00+05:30 — renderer-level kids CTA fix implemented; fresh validation pending

- Traced the EP113 closing-card comment prompt to `pipeline/cta.py`, not the pilot script: the legacy card, action-bar and pop end-card implementations all called the shared topic bubble without checking the Made-for-Kids flag.
- Updated PR #72 branch so `_topic_bubble(..., kids=True)` is a no-op and all three end-card styles forward their `kids` flag. Added `tests/test_cta_kids_safety.py`, a dependency-free AST regression test checking the guard and all three call sites.
- Commits: renderer fix `f1a2b4a885d73f09f03db8efb35a17409a7cf591`; regression test `5ca17adf7d0043878a915dd6bd4258d17a804afd`; dependency-free test refinement `526a9a574647f1f9c812d9065d794e4b9aab8808`. Updated PR #72 description with the findings and remaining validation gates.
- The AST regression logic was checked independently; however, GitHub currently reports no workflow run or commit status for the latest PR head. Do not treat this as CI validation. Fresh workflow execution and a new EP113 render/contact-sheet review are still required.
- Baseline evidence remains: AInation and CurioKids each rendered all five selected episodes successfully with technical QC. This does not close Phase 1: full playback/audio-sync review, visual readability fixes, and regression validation remain outstanding. AInation EP049/EP069/EP089 mobile card readability remains a known issue.
- No PR merged, no publishing/upload/schedule, no production defaults changed. AI Production Enhancement work packages remain unselected.


## 2026-12-25T23:55:00+05:30 — preview trigger coverage corrected

- Reviewed the EP113 preview workflow path filter and found it only watched the pilot script, audit module and workflow file. The renderer fix/test changes alone would not trigger the preview.
- Expanded `.github/workflows/curiokids-growth-pilot-preview.yml` path filters to include `pipeline/cta.py` and `tests/test_cta_kids_safety.py`, committed as `1f8a3729fca2e0ab6c91fd4679697ac6c813d8ee`, and refreshed PR #72's validation notes.
- Checked GitHub Actions run/status APIs for the latest head: no new workflow run/status is visible yet. The last successful EP113 artifact is pre-fix and is not acceptable as final output. Fresh CI and render remain a hard gate.
- Current phase remains open. Do not send the final manual-review handoff until the latest renderer fix has a passing regression run, a new MP4 without any child-directed comment prompt, and the full review set has been validated.


## 2026-12-26T00:06:20+05:30 — EP113 preview verified; regression test corrected; CI rerunning

- Latest render-only preview run 51825064498 (PR #72 head `1f8a3729fca2e0ab6c91fd4679697ac6c813d8ee`) completed successfully. Artifact 17864286164 contains the MP4, thumbnail, sampled-frame/OCR QC JSON and growth-audit JSON.
- MP4 metadata: 1080x1920, 24 fps, 48 kHz stereo, 67.456 seconds. Inspected the end-card sequence at 60/62/64/66 seconds and final frame: the kids-safe “Ask a grown-up to subscribe & like!” CTA is present; no “Drop a topic in the comments!” prompt appears. This validates the current default CurioKids bar style only, not every style.
- The exact-head repository test run exposed a real test defect: the AST test expected three calls to `_topic_bubble`, but there are two. The legacy card is a separate implementation with an inline comment bubble. Hardened that legacy card with `and not kids`, corrected the call-site expectation, and added a regression test for the legacy inline prompt.
- Latest fixes: renderer commit `b70e832feb184aeaff93a791019acc44852dda37`; test commit `d96a60ab5c1c74c1fc5f0b0ac4ab091e76dc64ac`. Fresh episode/queue validation and Growth engine test workflows are queued for the latest head; their results and a new preview render are still required.
- PR #72 remains draft/unmerged. The prior preview artifact is accepted as a visual spot-check for default bar mode, not as final acceptance of all CTA styles. Full playback/audio-sync, factual/editorial review and all Phase 1 completion gates remain open. No merge, upload, schedule or publish action.


## 2026-12-26T00:07:34+05:30 — regression-test matcher corrected; latest validation pending

- First full CI on the new renderer/test commits caught an error in the new AST regression test itself: its selector looked for a direct `kids` name, while the actual guard is represented as `not kids`. The renderer guard is present; the test failed with `StopIteration`, not a renderer/runtime failure.
- Corrected the AST matcher to assert the exact legacy-card condition `u > 1.2 and not kids` in commit `d64e6a086fa311f0518484cb1cba11dcefd4749f`. Awaiting fresh repository CI on this latest head.
- Render-only preview run 51830243424 is still rendering the previous renderer/test head; it must complete QC/upload and a new render must run after the latest test-only commit if workflow trigger coverage does not include it.
- PR #72 remains draft/unmerged. No merge, upload, schedule or publish action.


## 2026-12-26T00:09:36+05:30 — AST test assertion refined; final CI retry pending

- A second CI attempt showed the new regression test still failed because Python `ast.unparse()` normalizes the condition as `u > 1.2 and (not kids)`. Updated the exact AST expectation accordingly in commit `ca395bf507733474abe3a5c69870cef6eaa7af5c`.
- This is test-matcher refinement only; the renderer change `if u > 1.2 and not kids` remains in place. Need fresh latest-head repository CI to pass, plus the in-progress render-only preview to finish and its output to be reviewed.
- PR #72 remains draft/unmerged. No merge, upload, schedule or publish action.


## 2026-12-26T00:10:21+05:30 — latest CurioKids CI green; final pilot preview still queued

- Latest PR #72 head `ca395bf507733474abe3a5c69870cef6eaa7af5c`: Growth engine tests run 51830636205 passed; episode/queue validation run 51830636220 passed; language badge checks run 51830636265 passed.
- The corrected Made-for-Kids regression suite is included in the passing Growth and episode/queue test runs. Earlier failures at commits `d96a60a` and `d64e6a0` were the test's AST matcher, now corrected.
- Fresh render-only preview run 51830636211 is queued with no job started yet. An earlier preview run 51830243424 is still in its render step and has not reached audit/QC/artifact upload. The previous successful artifact is a good visual spot-check for the default bar style, but it predates the final legacy-card guard.
- Keep PR #72 draft/unmerged until the latest-head preview finishes, QC passes, artifact is reviewed, and the owner completes editorial/audio-sync review. No merge, upload, schedule or publish action.


## 2026-12-29T23:07:00+05:30 — owner visual review: EP113 preview rejected for visual acceptance

Run evidence: [52573579004](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52573579004) and [52573759053 / render-preview job 162676114292](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52573759053/job/162676114292). Latest head: `992041a678176d2877fc2b1d013d562c394b8ffa`; artifact: [18169085115](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52573759053/artifacts/18169085115).

**Owner findings — all remain open/blocking:**
- [ ] Long text must wrap/fit inside a defined safe area; no touching edges or clipping. Add long-title, long-caption and multi-line phone-frame regression cases.
- [ ] Show the actual pinned inventor photographs for Benjamin Franklin, Alessandro Volta and Michael Faraday. The current growth-pilot script path rebuilds an episode from emoji/label hints and does not consume the portrait boards already present in the merged catalogue EP113 JSON. Wire the pinned images into this path or render the catalogue episode; verify licence/source credits and visible MP4 frames.
- [ ] Make the visual upgrade unmistakable versus older published videos. Improve purposeful 3D scene composition, lighting/depth/shadows, background detail, meaningful process animation, camera/shot variation and transitions while preserving Leo/Mia and the CurioKids identity.
- [ ] Prepare before/after samples against an older published baseline; compare on a phone-sized frame and document concrete differences.
- [ ] Rerender and perform full timeline/contact-sheet, phone-size, factual/editorial and narration-sync review. Owner re-review required.

**Important QC limitation:** run 52573759053 passed its workflow and OCR sampled checks (0 edge boxes), but samples are every 2 seconds and OCR every 8 seconds at 1% safe margin. The QC report explicitly excludes text-clipping verification, aesthetics, topic relevance, factual accuracy and narration synchronization. Green CI is not visual acceptance.

**Implementation order:** safe text layout → portrait asset wiring → substantive visual redesign → same-topic before/after render → automated + human review. Keep PR #72 and PR #68 draft/unmerged; no publishing, scheduling or production-default changes.

**Correction to older task note:** PR #54 is merged (2026-12-24; merge commit `430e0090688eb30bdb9597652f8623aebc7e857c`), so the older section F wording that says it remains open/unmerged is stale. Its pinned EP113 portrait metadata is in the merged catalogue entry, but the custom growth-pilot render path is not using it.


## 2026-12-29T23:30:00+05:30 — implementation started: visual acceptance blockers

CurioKids EP113, on PR #72 feature branch:
- [x] Add structured pinned-photo directive to script-to-episode conversion, with URL and cue validation.
- [x] Add Franklin, Volta and Faraday pinned portrait data to the pilot script.
- [x] Add measured text wrapping helper and renderer integration to prevent horizontal clipping.
- [x] Add regression tests and expand workflow path filters.
- [ ] Confirm exact-head unit/syntax/episode validation workflows pass.
- [ ] Confirm fresh preview downloads all three pinned photos and shows them in the MP4.
- [ ] Inspect full timeline/contact sheet and phone-size crops for text bounds and image legibility.
- [ ] Complete substantial visual refresh and same-topic before/after comparison; owner review at end.

AInation PR #35:
- [ ] Render and inspect 16:9 captions at phone/desktop scale.
- [ ] Correct RAG diagram overlap/clipping and increase visual hierarchy.
- [ ] Add narration-synchronized process motion beyond static progressive reveals.
- [ ] Run a genuine Remotion render and compare with the Python baseline using the same script/audio.
- [ ] Re-run exact-head CI and provide a consolidated review package.

All items remain unaccepted until their render evidence is reviewed. No merge, publishing, scheduling or production-default change.


## 2026-12-29T23:53:00+05:30 — CurioKids exact-head validation update

- [x] Exact-head unit/syntax/episode validation workflows pass on `a932c5d295fb9c1935a528d412122cba8d25223c` (Growth, visual scene/text-fit, planner, episode/queue and language checks).
- [ ] EP113 render-only run 52578833988 and artifact review pending; confirm pinned portrait fetch and rendered visibility.
- [ ] Phone-size safe-area and full-timeline visual review pending.
- [ ] Substantial before/after visual comparison pending.


## 2026-12-30T00:08:00+05:30 — CurioKids EP113 visual differentiation update

- [x] Add structured cue-validated process-scene directive to the script converter.
- [x] Add a narrated magnet → current → light flow scene to EP113.
- [x] Enable topic-aware sunrise environment for the EP113 render-only pilot.
- [ ] Pass exact-head converter/scene/visual tests.
- [ ] Verify all three inventor portraits download and render in the fresh MP4.
- [ ] Review phone-size safe margins and whether the visual treatment is noticeably stronger than the old videos.
- [ ] Compare before/after samples and record the evidence.


## 2026-12-30T00:31:00+05:30 — final CurioKids render settings

- [x] Ensure `CURIO_VISUAL_STYLE=sunrise` is set in the actual render step.
- [ ] Latest preview run 52581465663 (commit `808653d27f737baa71cd9ea11b8d6ab3c41e37af`) must finish; verify photo download/render logs and output artifact.
- [ ] Confirm text safe margins, photo legibility and process animation from the final MP4.


## 2026-12-29T23:39:00+05:30 — timestamp correction

The latest TODO checkpoints stamped `2026-12-30T00:xx+05:30` were dated one day too late. Their content is valid; treat their local timestamp as 2026-12-29T23:39+05:30 instead.


## 2026-12-29T23:40:00+05:30 — portrait fetch checkpoint

- [x] Confirm logs from superseded run 52578833988 show Franklin and Volta pinned photos downloaded, and Faraday downloaded successfully after an HTTP 429 retry.
- [ ] Confirm all three portraits are visible and legible in the completed latest artifact; the earlier run was canceled before upload.


## 2026-12-29T23:44:00+05:30 — baseline episode review package

The five CurioKids baseline episodes from the earlier Phase 1 preview (EP012, EP027, EP050, EP066, EP070) are still awaiting the owner's manual review. Their prior artifacts came from run 51779035232 and expire 2027-01-01 UTC. After the EP113 visual fixes are validated, rerender these same five episodes on the updated text-fit renderer and include them in the same final review package, rather than asking for a separate review now.


## 2026-12-29T23:47:00+05:30 — EP113 render completed; QC finishing

- Latest render-only run [52581465663](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52581465663) successfully completed the MP4 render and growth-script audit on head `808653d27f737baa71cd9ea11b8d6ab3c41e37af`. The sampled-frame/OCR QC step is still running; artifact upload follows it.
- The rendered output includes the new PHOTO/SCENE route and the sunrise palette in the render-step environment. Final visual acceptance still requires reviewing the completed artifact, not merely the render exit code.


## 2026-12-29T23:50:00+05:30 — manual inspection of EP113 render and follow-up fixes

- Downloaded and inspected the completed artifact from run 52581465663. Video: 74.125s, 1080×1920, 24fps, H.264/AAC. The three inventor portrait boards are visible; the magnet→current→light flow board progresses across all three stages. Growth-script audit passed advisory screening. OCR sampled 10 points and found zero text boxes inside the 1% edge warning margin; report explicitly does not prove clipping-free layout.
- Manual contact-sheet inspection found two remaining visual issues: the title-card word "ELECTRICITY" is broken with an orphan final letter at the 46px minimum, and the playroom environment still resembles the old channel look too closely. The title-board labels now shrink further to 28px to keep the word intact, with a regression test. A topic-specific electricity science-lab backdrop has been added, including a cool daylight window, glassware, copper induction coil, horseshoe magnet, battery, glowing bulb, glossy bench, soft contact shadows and floor reflections.
- The renderer now accepts a render-only `BG` override through `daily.py`; the EP113 workflow sets `BG=science_lab` plus the sunrise board palette. A fresh render is required to validate these changes before final review.


## 2026-12-29T23:52:00+05:30 — second EP113 visual pass queued

- Fixed the title-board orphan-letter issue by allowing title labels to shrink to 28px before wrapping; added a regression test for "ELECTRICITY" staying intact.
- Added the electricity-specific science-lab background and wired the render-only `BG=science_lab` override through both thumbnail and final render subprocesses. The workflow now sets `BG=science_lab` and retains the sunrise board palette.
- Tightened OCR edge-proximity screening to every 2 seconds with a 3% safe margin and a post-check that fails if text boxes enter that margin. This is stricter edge screening, not a substitute for visual review.
- Latest changes are on PR #72; a new exact-head render and scene tests have been triggered. The prior artifact from run 52581465663 is retained as the pre-science-lab reference only.


## 2026-12-29T23:57:00+05:30 — science-lab backdrop validation correction

- The first science-lab preview attempt stopped at script validation because `BACKDROP` accepts only registered image assets; `science_lab` is a renderer mode, not an image asset. Removed the unsupported BACKDROP header and retained the actual render-step `BG=science_lab` override through `daily.py`. The title-fit and science-lab code tests passed on the prior commit; a fresh render has been triggered with the corrected script.


## 2026-12-29T23:59:30+05:30 — science-lab render validation

- Corrected the unsupported `BACKDROP: science_lab` header after the first attempt failed script validation. The script now omits that image-asset field; the render-only environment supplies `BG=science_lab` through the new daily.py override.
- Exact-head checks passed on commit `90a4ba069dda82f4658157b7c75266351b0b16c2`, including text-fit regression, scene engine and episode validation. Fresh render run [52585762678](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52585762678) is now rendering with the science-lab backdrop, intact title labels and 3% OCR edge screening.


## 2026-12-30T00:02:00+05:30 — corrected science-lab render running

- After fixing alpha handling in the glass/floor reflections, latest code head is `06a64c44e3a5cde01a1b9380a4fda75c305945bb`. Scene-engine and episode validation passed; final render-only run [52586502052](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52586502052) has passed dependency/model/script setup and is rendering.
- This is the authoritative EP113 candidate: science-lab backdrop, 28px minimum title fit, pinned inventor photos, three-stage flow board, sunrise board palette, 3% OCR edge screening and no publishing credentials.


## 2026-12-30T00:20:00+05:30 — science-lab render completed; strict OCR QC running

- The corrected science-lab candidate on head `06a64c44e3a5cde01a1b9380a4fda75c305945bb` has completed the render-only MP4 step and the growth-script audit successfully in run [52586502052](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52586502052).
- The final validation step is now running OCR every 2 seconds with a 3% edge margin; artifact upload follows. This is the first complete science-lab candidate, pending QC and manual frame inspection.


## 2026-12-30T00:28:00+05:30 — science-lab priority and flow-cue corrections

- Manual inspection of the first science-lab attempt showed the generated-art background took precedence over the code backdrop, so the output still displayed the old playroom. Moved the `SCIENCE_LAB` branch ahead of the art-background branch and explicitly set `ART=off` for this render-only pilot. Pinned PHOTO assets remain handled by the stock-photo path.
- The same inspection found the flow scene displayed only two of its three stages before the dialogue line ended. Changed the final stage cue from the last word `light` to the earlier, narration-accurate `generator` and added a parser regression test asserting all three items/cues survive.
- The title label now requires a single line (font may shrink to 28px), preventing the orphan "Y" seen in the earlier render. Fresh preview run [52588702591](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52588702591) is running on commit `b751baa1e5a1c17ea2f3497c2dce7ea5f882c852`; visual-scene and growth tests passed on that head.


## 2026-12-30T00:30:00+05:30 — flow-scene regression fixture corrected

- The new three-stage flow parser test initially failed only because its fixture had 7 dialogue lines; the repository's script validator correctly requires 9–16. Added two natural dialogue lines to the test fixture (no production script change). The production render run [52588702591](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52588702591) continues on the preceding code head; the updated test is being revalidated separately.


## 2026-12-30T00:34:00+05:30 — final EP113 candidate rerun and tests

- The flow-scene fixture now meets the script validator's 9-line minimum; the new three-stage flow regression test passes. Growth engine tests, visual scene engine checks, automatic visual planner checks, and episode/queue validation all passed on head `8f209c9b9c1ca63e42fdacca23433d3b0a85c5e7`.
- The authoritative EP113 preview run [52588952338](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52588952338) is now in progress with: science-lab branch prioritized ahead of generated art, `ART=off`, `BG=science_lab`, one-line title label fit, and generator cue for the third flow stage. Do not use artifacts from the superseded science-lab attempt as final.


## 2026-12-30T00:38:00+05:30 — science-lab runtime constant and render override fixed

- The next exact-head render exposed a runtime NameError: `SCIENCE_LAB` was referenced before its module constant was defined, and `daily.py` still hard-coded `BG=kids` in the final episode-engine subprocess (the thumbnail subprocess had already been updated). Both are corrected: `BG_MODE` now defines `SCIENCE_LAB`/KIDS consistently, and the final render subprocess receives the workflow's `BG=science_lab` override.
- New exact-head render [52589468246](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52589468246) is queued on commit `3c65f0bb4e3151ef2e75ee02c4decaca622f63ce`. Prior failed attempt [52588952338](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52588952338) is superseded; no artifact was produced.


## 2026-12-30T00:43:00+05:30 — science-lab Skia gradient API correction

- The first render after fixing the mode constants reached the science-lab branch, then failed because the installed Skia Python binding requires a list of `skia.Point` objects for `GradientShader.MakeLinear`, not separate coordinate tuples. Converted all six science-lab gradients to the supported point-list API. The next exact-head preview is queued; the previous run [52589468246](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52589468246) failed before producing frames/artifacts.


## 2026-12-30T00:47:00+05:30 — science-lab candidate rendering after Skia fix

- Updated all science-lab gradient calls to the installed Skia point-list API. Visual-scene checks, growth tests, episode validation and planner checks passed on head `a6651f21e2ff8127ae1bf8396e67211a878b2fdb`.
- Fresh preview [52589827938](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52589827938) passed dependency/model/script setup and is now in the actual render step. This is the first run with the science-lab mode constant, final-render BG override, ART off, title one-line constraint and earlier generator cue all present together.


## 2026-12-30T00:52:00+05:30 — science-lab canvas-height correction

- The point-list gradient API is now accepted, but the next render reached the science-lab drawing function and exposed an undefined local canvas-height symbol `H`. Added the explicit 1920px portrait canvas height used by the science-lab floor/reflection geometry. The failed run [52589827938](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52589827938) produced no artifact; the latest exact-head run will validate the corrected draw path.


## 2026-12-30T00:58:00+05:30 — science-lab rounded-path API correction

- The science-lab renderer reached frame drawing but failed because the helper `rrp()` returns a Skia Path, while the new code passed it to `Canvas.drawRRect()` (which requires an RRect). Replaced those calls with `drawPath()` for the glass, bench, battery terminal and bench legs. The failed run [52590146571](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52590146571) produced no video artifact; new render is triggered by commit `c020e56a869de4a317e05fc7a991717acb530b14`.


## 2026-12-30T01:03:00+05:30 — final-review baseline workflow added

- Added `.github/workflows/curiokids-final-review-baselines.yml` to PR #72. It rerenders EP012, EP027, EP050, EP066 and EP070 on the updated text-fit renderer, runs OCR every 2 seconds with a 3% edge margin, fails on edge-proximity boxes, and uploads contact sheets plus MP4/QC artifacts. Render-only, free Kokoro, no publishing credentials, no schedule changes.
- Baseline matrix run [52591810578](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52591810578) is queued. The branch update also queued a latest-head EP113 rerender [52591810421](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/52591810421) on commit `b505c26f519709939b4de0b1ec199711feff9860`; this supersedes the older in-progress render on `c020e56`.


## 2026-12-30T18:28:00+05:30 — remaining CurioKids work (not yet complete)

- [ ] Inspect OCR edge detections from EP113 and EP012/EP027/EP066/EP070; identify exact frames/text elements and correct actual clipping/safe-area problems (do not merely relax the 3% gate).
- [ ] Fix contact-sheet FFmpeg tile filter invocation; make report generation/artifact upload robust when QC fails.
- [ ] Rerun EP113 and all five baselines on the same latest head; require zero unintended safe-margin detections or documented false-positive review.
- [ ] Manually inspect complete MP4s: title fit, inventor portraits, science-lab look, stage completeness, captions, audio/narration sync and meaningful visual change vs old channel videos.
- [ ] Review script factual/age appropriateness and CTA; preserve English/Hindi/Spanish strategy; keep PR #72 unmerged until review package is ready.
- [ ] Prepare one consolidated review package with six videos, contact sheets and QC summaries. No publishing/scheduling without explicit approval.

## 2026-12-30 — consolidated CurioKids completion gate

- [ ] Inspect/fix the actual EP113 OCR safe-margin detection; retain strict 3% threshold.
- [ ] Inspect/fix EP012, EP027, EP066 and EP070 safe-margin detections; EP050 remains QC-clean but needs contact sheet.
- [ ] Correct FFmpeg contact-sheet tile-filter invocation and ensure MP4/QC/report artifacts upload even when a QC step fails.
- [ ] Re-render EP113 + EP012/027/050/066/070 from one exact branch head; verify all six artifacts and QC reports.
- [ ] Full timeline/contact-sheet review: text/title safe areas, Franklin/Volta/Faraday portraits, science-lab visual differentiation, staged cause/effect animation, child-safe CTA, factual/story progression, narration/caption/scene sync and audio continuity.
- [ ] Only after all internal gates pass, provide one consolidated manual-review package with direct downloadable MP4s and a short review checklist. Keep PR #72 unmerged until owner approval.


## 2026-12-30T21:02:00+05:30 — repository case-collision cleanup

- [x] Remove duplicate lowercase root `conversation.md` and `progress.md` from `main`, retaining uppercase canonical files.
- [ ] Refresh each open CurioKids PR branch against the cleaned `main`; remove case-only duplicates on each head and verify unique work is preserved.
- [ ] Re-run CI on updated PR heads; do not merge without explicit owner approval.

## 2026-12-30T21:35:00+05:30 — caption layout remediation

- [x] Diagnose PR #72 OCR safe-margin failures from the actual per-frame text boxes; distinguish top wordmark detections from caption text reaching the horizontal frame edges.
- [x] Implement font-measured caption chunking to keep phrase groups inside the available ASS caption width; preserve word timing and word highlighting.
- [x] Add caption layout regression tests and include caption source/test files in both render-only workflow path filters.
- [ ] Wait for updated PR #72 test/render workflows; inspect new contact sheets and OCR JSON for all six outputs. Keep 3% threshold strict.

## 2026-12-30T22:25:00+05:30 — wordmark placement follow-up

- [x] Move the CurioKids top wordmark away from the 3% top frame edge (y=84 → y=120) in shared background and renderer paths.
- [ ] Confirm the new renders have no top-edge logo detections and that the logo does not overlap the opening hook/title.

## 2026-12-30T22:45:00+05:30 — caption implementation follow-up

- [x] Keep caption font measurement aligned with the actual ASS font for both vertical and long-form Doodle variants.
- [ ] Confirm latest PR #72 CI and six-episode OCR outputs after all caption and wordmark changes.


## 2026-12-30T21:49:26+05:30 — PR freshness audit and Phase 1 consolidation

- [x] Verify all refreshed CurioKids PR branches against live `main`: #72, #68 and #59 are 0 commits behind; #64–#67 were also 0 behind before closure.
- [x] Close superseded duplicate PRs #64 (older standalone QC), #65 (standalone storyboard audit), #66 (older OCR/QC implementation) and #67 (earlier baseline-preview branch). Explanatory comments were added; no branch was merged.
- [ ] Keep PR #68 as the consolidated QC + visual-plan-audit reference until its baseline matrix and overlap with #72 are resolved.
- [ ] Keep PR #72 active. Await latest-head EP113 and five-episode baseline render runs 52788836174 and 52788836137; inspect MP4s, contact sheets and OCR reports before acceptance.
- [ ] Await PR #68 baseline matrix run 52788526449. Compare its `pipeline/visual_qc.py` implementation with #72 before deciding whether #68 can be closed or its unique plan-audit code should be ported.
- [ ] Keep PR #59 open for roadmap/handoff review; it is current with main but is not part of the active render gate.
- No merge or publishing action was taken.


## 2026-12-30T21:52:43+05:30 — storyboard audit consolidated into the active CurioKids branch

- [x] Port PR #68's unique storyboard-plan audit module, tests and usage documentation into PR #72.
- [x] Extend PR #72's visual-scene workflow to validate text fit, OCR/video QC and storyboard-plan audit together.
- [x] Close PR #68 as superseded after the port; #64–#67 remain closed as superseded. No merge was performed.
- [ ] Validate the new PR #72 exact-head workflow runs (52790743550, 52790743563, 52790743570, 52790743591, 52790743595, 52790743700).
- [ ] Wait for and inspect EP113 and all five baseline render artifacts from runs 52790743608 and 52790743601.
- [ ] After latest render validation, decide whether PR #72 is ready for owner review; do not merge or publish without approval.


## 2026-12-30T21:54:35+05:30 — roadmap merged and PR #72 synchronized

- [x] Merge CurioKids PR #59 (documentation-only roadmap and handoff) into main.
- [x] Synchronize active PR #72 with the post-merge main commit while preserving its renderer, caption, OCR/QC and storyboard-audit changes.
- [ ] Finish exact-head PR #72 unit/validation workflows and inspect all six render artifacts/contact sheets/OCR reports.
- [ ] Keep AInation PR #11 open until the Reach Basic API limitation and remaining owner-review items are resolved.
- [ ] Keep AInation PR #35 out of automatic rebase/merge; plan selective conflict resolution separately.


## 2026-12-30T23:15:00+05:30 — final baseline contact-sheet review

- [x] Downloaded and inspected contact sheets for EP012, EP027, EP050, EP066 and EP070 from final-review run 52791207876.
- [x] EP012, EP050, EP066 and EP070 pass technical QC: 1080×1920, 24 fps, audio present, no OCR edge boxes.
- [ ] EP027 remains blocked by one OCR edge-box result at 16s (`Cor`, x=22, y=1345, w=443, h=135) against the unchanged 3% safe margin. Manual inspection of the exact 16s frame shows no visible text inside that reported box; the visible captions and board text appear inset. Treat as an OCR false-positive candidate, not as a passed QC result.
- [ ] Investigate the EP027 Tesseract box/coordinate discrepancy and correct the detector or rendering only with evidence; do not reduce the 3% threshold or add a broad allowlist.
- [ ] Re-render EP027 and re-run all five baselines on the final PR #72 head, then inspect exact-head contact sheets and OCR reports again.
- [ ] Manual review package remains gated on all videos from both channels passing internal checks.


## 2026-12-30T23:35:00+05:30 — CurioKids single-PR and OCR precision follow-up

- [x] Keep PR #72 as the only open CurioKids implementation PR; PRs #64–#68 remain closed as superseded, with their intended QC/storyboard changes represented in #72.
- [x] Inspect contact sheets for EP012, EP027, EP050, EP066 and EP070. EP012/050/066/070 pass media/OCR QC; all five render with 1080×1920, 24 fps and audio.
- [x] Investigate EP027's single OCR edge-box finding (16s, reported `Cor` box at x=22/y=1345/w=443/h=135). Manual inspection of the exact artifact frame shows no visible text in that reported region; this is a suspected OCR false-positive/seek mismatch, not a QC pass.
- [x] Update OCR frame extraction to seek accurately after opening the video input; retain the 3% safe-edge threshold and add a regression test for timestamp accuracy.
- [x] Latest visual-scene, growth, planner, queue/episode and schedule checks pass on the accurate-seek change.
- [ ] Inspect the new exact-head five-episode baseline run and confirm whether accurate seeking resolves EP027's false-positive box. Do not weaken the 3% threshold or broadly allowlist text.
- [ ] Inspect EP113 render and all five baseline outputs before owner review. No upload/publish/scheduling changes.


## 2026-12-31T00:20:00+05:30 — EP113 title-banner clipping correction

- [x] Manual review of EP113 render 52801424412 confirmed 74.083s, 1080×1920, 24 fps, audio and no OCR edge boxes.
- [x] Frame review found the scene pill title “HOW A GENERATOR MAKES ELECTRICITY” clipped at the right curtain. Updated the shared pill renderer to measure and shrink long labels to a single safe-width line before drawing; added a regression test using the exact title.
- [x] Latest visual-scene, growth, planner and episode/queue checks pass on the corrected title-fit code (head 877da56).
- [ ] Inspect new EP113 exact-head preview and five-baseline matrix; verify the generator title fits and EP027 no longer produces the uncorroborated OCR edge box after accurate frame seeking.
- [ ] Do not accept the CurioKids pilot until both frame-level defects and all five baseline QC results are clean.
