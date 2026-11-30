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
