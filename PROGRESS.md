# The CurioKids Club — Progress


## 2026-11-18T22:04:00+05:30 — Analytics-led growth loop status

- [x] Read-only YouTube Analytics collection verified on feature branch; latest run #18 completed successfully (GitHub Actions run 44341675445).
- [x] Latest artifact generated (artifact 14444286367); includes CSV, Markdown, SQLite and generated growth brief files.
- [x] Channel-specific growth brief generator and unit tests are committed on `feat/youtube-growth-engine`.
- [x] Daily Short workflow updated to retrieve the latest successful analytics artifact and surface its brief in the run summary; this is advisory only.
- [x] Pull request opened: https://github.com/ambujkhanna/The-CurioKids-Club/pull/1
- [ ] Merge blocked: GitHub currently reports PR mergeability as `dirty`; branch is 10 commits ahead and 32 behind `main`. Do not force-merge or overwrite newer main changes.
- [ ] Rebase/sync feature work with current main, resolve conflicts, rerun tests and daily-workflow dry run, then merge only after clean validation.
- Data-quality issue: latest report metadata coverage was 43.8%; repair unknown video/episode mappings before topic-level conclusions.
- Guardrails: no upload credentials, episode queue, publishing settings, schedule, or upload behavior changed. Growth brief does not auto-edit scripts or publish.


## 2026-11-18T22:12:00+05:30 — Latest PR readiness check

- [x] Confirmed `PROGRESS.md`, `CONVERSATION.md`, and `docs/GROWTH_ENGINE.md` are pushed to `feat/youtube-growth-engine`.
- [x] Rechecked PR #1 and branch comparison against `main`.
- [ ] Not ready to merge: PR is open but GitHub reports `mergeable=false`, `mergeable_state=dirty`; branch diverged (13 commits ahead, 32 behind main).
- [ ] Latest analytics workflow run #21 failed at token exchange with Google OAuth `invalid_grant: Token has been expired or revoked`. Artifact upload still ran, but it is not a fresh successful analytics collection.
- Next: user must rotate/reauthorize the CurioKids analytics refresh token and update only `YT_ANALYTICS_REFRESH_TOKEN` in this repo; do not change upload token. Then sync branch with main, resolve conflicts, run tests and daily-workflow validation, and merge only when clean.


## 2026-11-19 19:18 IST — Post-merge verification

- [x] PR #1 merged into `main` on 2026-11-18; merge commit `0c733be795993528955c8b5f51f4cee5d9f5af3d`.
- [x] Confirmed the daily Short workflow on main run #70 succeeded, including the render/QC/upload step.
- [ ] Growth brief was **not loaded** in run #70: the loader looked for `out/analytics/growth_brief.md` at the root, but `gh run download` places artifact contents in a nested directory. Run log explicitly said no brief was available. Fix loader to locate/copy the file recursively and test it.
- [ ] Analytics workflow latest observed run #24 failed with Google OAuth `invalid_grant: Token has been expired or revoked`. Rotate only this repo's `YT_ANALYTICS_REFRESH_TOKEN`; never change upload token.
- [ ] CurioKids daily run #69 also timed out during apt system-package installation; run #70 subsequently succeeded, so treat #69 as transient runner/package-install failure unless repeated.
- [ ] Metadata coverage in last valid analytics report was 43.8%; unknown video/episode mappings need repair.
- [ ] After token rotation and loader fix, run analytics workflow manually, confirm fresh CSV/MD/SQLite/growth brief artifact, then run a daily dry-run and verify the summary includes the brief.
- [ ] No automatic script rewrite/publishing based on analytics: recommendations remain advisory. Upload and scheduling logic unchanged.


## 2026-11-19 19:35 IST — Retry and integration fixes

- [x] Clarified prior token history: the analytics tokens did work in the successful feature-branch runs (#18). Subsequent analytics runs #21–#26 repeatedly failed at Google OAuth refresh with `invalid_grant`; this is a new observed failure, not evidence the original setup was wrong. The precise cause (revoked/invalidated token, token limit, consent/client mismatch) is not established from GitHub logs alone.
- [x] Fixed daily growth-brief loader to search recursively inside downloaded artifact subfolders, then copy Markdown/JSON to a stable path. Commit on main: `739c3143a00cea7339234d24a462895320fe280d`.
- [x] Analytics workflow now triggers on main changes as well as the legacy feature branch. Commit: `48b83bcad29f006d9305c1e9d85e89201604077c`.
- [x] Increased system package installation timeout from 15 to 30 minutes. Commit: `ff5230d601bb08c37458c97945a59fb62274f2e5`.
- [ ] Retry analytics run #26 still failed with `invalid_grant`; a fresh analytics-only refresh token is still needed. Do not change `YT_REFRESH_TOKEN`.
- [ ] Validate loader end-to-end after fresh analytics artifact exists. Daily production workflow was not manually dispatched; no video was published as part of this retry.
- Previous report metadata coverage: 43.8%; repair unmapped episode/video IDs.


## 2026-11-19 Analytics token recovery

- The user replaced the `YT_ANALYTICS_REFRESH_TOKEN` GitHub Actions secret in this repository. The upload secret `YT_REFRESH_TOKEN` was not changed.
- Retried the failed YouTube Analytics workflow (run attempt 2). Google OAuth refresh succeeded; analytics collection, channel-specific growth brief generation, and artifact upload all succeeded.
- Verified 7 analytics/growth unit tests passed in the workflow.
- Successful run: https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/44546121847 (artifact youtube-analytics-29).
- Remaining validation: confirm the next scheduled daily video workflow downloads the analytics artifact and displays the growth brief in its Actions summary. No daily video workflow was manually dispatched and no video was published as part of this recovery.


## 2026-11-19 21:30 IST — Current-main audit and CI resilience

- Re-fetched current files from `main` before changes; did not use feature-branch copies.
- Confirmed the Daily Short workflow already has the recursive analytics-artifact loader and a safe manual action, `Dry run (render only, nothing uploaded)`. It is not yet verified end-to-end in a post-fix run.
- Extended the Weekly Long Video workflow's system-package installation timeout from 15 to 30 minutes, matching the already-updated Short workflow. Commit: `cc245c9307c7d2719103c8e67420c353ae6786ca`.
- Current state file contains 17 distinct Short video IDs plus separate long-video state. Historical analytics metadata coverage remains 43.8%; do not guess mappings for videos absent from state.
- No workflow was dispatched in this change; no video was rendered, uploaded, published, or rescheduled. Upload credentials and episode state were untouched.
- Next: run the Short workflow with its explicit dry-run action and confirm the Actions summary includes the growth brief; separately decide whether the Long workflow should also surface the brief.

## 2026-11-19 — Growth report unmapped-video review

- Downloaded and inspected the latest successful analytics artifacts. CurioKids report: 18 rows, 16 mapped (88.9%); two unknown IDs remain: `r_GUBf5Flho` (68 views) and `5iwnr-Y9hqc` (32 views).
- Added an explicit unmapped-video review list to the growth brief JSON and Markdown. Unknown IDs are linked for manual inspection and are never assigned to episodes automatically.
- Added regression test coverage and a lightweight pull-request unit-test workflow.
- PR #2: https://github.com/ambujkhanna/The-CurioKids-Club/pull/2
- Validation/merge: waiting for GitHub Actions PR checks. Daily render-only dry-run remains unverified; no video was uploaded or published.


## 2026-11-19 — Growth review PR #2 merged

- [x] Inspected the latest analytics artifact: 18 rows, 16 mapped (88.9%); unknown IDs `r_GUBf5Flho` (68 views) and `5iwnr-Y9hqc` (32 views).
- [x] Growth brief now exports unmapped video IDs/views in JSON and a linked Markdown review table; no speculative episode mapping is performed.
- [x] Added regression test and PR-only unit-test workflow. PR #2 merged: https://github.com/ambujkhanna/The-CurioKids-Club/pull/2 (merge commit `ce8ec46dfe2b56328aa9ce0a72b4b3808b2f274a`); three PR test runs succeeded.
- [ ] Fresh analytics collection is blocked again: main push run `44561529784` failed with Google OAuth `invalid_grant`. Analytics tests passed; collection failed before growth brief generation. Upload token was not changed.
- [ ] Daily workflow's latest observed run `44413916460` completed, but its analytics loader reported no growth brief available at that time. A new post-analytics-success run is needed to confirm summary display.
- [ ] AInation and CurioKids daily dry-run validation remains pending; no production workflow was dispatched as part of this work.


## 2026-11-19 — Analytics trigger noise reduction

- [x] Merged PR #3: https://github.com/ambujkhanna/The-CurioKids-Club/pull/3 (merge commit `b067f31668b2217f01a304900a8b4122e0bc42fa`).
- Analytics push collection now runs only for analytics code/dependencies/tests, episode metadata state and the analytics workflow itself; documentation-only commits no longer trigger an OAuth refresh.
- Scheduled and manual analytics triggers remain enabled. Daily publishing workflows are unchanged.


## 2026-11-19 — Follow-up audit: current workflow status

- [x] Re-fetched current main versions of all three tracking documents and the Daily Short / analytics workflows before this update.
- [x] Confirmed PR #3's path filter is active; documentation-only commits will not trigger analytics collection. The latest analytics push runs after the merge still failed (CurioKids run 44562221268; AInation run 44562248765) and the earlier OAuth failure pattern remains unresolved. Do not change YT_REFRESH_TOKEN.
- [ ] AInation Daily Short workflow dispatch 44562499073 is currently in progress. GitHub's run summary does not expose the selected action input, so this audit cannot safely classify it as dry-run versus publish. Its job is still at the bounded system-package installation step; analytics brief loading and render/upload have not yet run. Do not infer that it is a safe dry-run.
- [ ] CurioKids daily post-fix dry-run remains unverified; no new CurioKids daily workflow dispatch was found in the latest 10 runs.
- [ ] Need a fresh valid YT_ANALYTICS_REFRESH_TOKEN in each repository, then a successful analytics collection followed by safe daily dry-run(s) to prove the growth brief appears in the Actions summary.
- Guardrails unchanged: no assistant-initiated video upload, publish, schedule change, episode-state edit or upload-token change.


## 2026-11-20 — Current operational status

- [x] Rechecked current workflow runs and logs. Daily scheduled run 44578898591 completed successfully and uploaded Short https://www.youtube.com/shorts/dcNLkD2l3p8 for scheduled publication on 20 Nov 2026 at 17:55 IST. The next scheduled run 44631536769 also completed successfully; its log correctly reported “Nothing due right now” because the alternate-day/time-window logic did not select a video. No duplicate upload occurred in that run.
- [x] The daily workflow's read-only growth-brief loader step completed successfully in run 44631536769. The brief is from the last successful analytics artifact, however, and is stale until fresh collection succeeds.
- [ ] Latest scheduled analytics run 44606697918 failed with Google OAuth `invalid_grant` (“Token has been expired or revoked”). Reauthorize and replace only `YT_ANALYTICS_REFRESH_TOKEN`; leave `YT_REFRESH_TOKEN` unchanged.
- [ ] A manual dry-run validation is still pending. The available GitHub integration does not expose workflow dispatch; use Actions → Daily Curio Kids Short → Run workflow → action `Dry run (render only, nothing uploaded)` to validate without publishing.
- Guardrails unchanged: no automatic script rewriting; no upload token, publishing logic, schedule or episode state changed by this audit.


## 2026-11-20 — Analytics refresh-token validation

- [x] User clarified that yesterday's update may have replaced the short-lived access token rather than the refresh token. User has now updated `YT_ANALYTICS_REFRESH_TOKEN` in both repositories.
- [x] Retried the previously failed analytics workflow jobs using the current repository secrets. CurioKids run 44606697918 completed successfully; AInation run 44603311245 completed successfully.
- [x] In both runs, OAuth collection, channel-specific growth brief generation, and report/database artifact upload succeeded. Analytics unit tests also passed. This validates the current analytics refresh tokens in both repositories.
- [ ] Safe Daily Short dry-run remains a separate pending validation; do not use the default scheduled/publish action.
- Upload credential `YT_REFRESH_TOKEN` was not changed. No video was uploaded or published by these analytics retries.


## 2026-11-20 — Follow-up audit and Visual Engine validation

- [x] Confirmed latest CurioKids analytics run 44739181837 completed successfully after the refresh-token update.
- [x] Re-ran AInation's newer push-triggered analytics failure 44724594920 (attempt 2); it completed successfully with the current `YT_ANALYTICS_REFRESH_TOKEN`. Both channels' latest analytics refresh-token configurations are therefore validated.
- [x] Investigated Visual Engine dry-run 44732204753. Blender proof-of-capability succeeded, while the integrated episode dry-run failed during headless EGL initialization (`EGL_BAD_MATCH`), not episode validation. Re-ran it; attempt 2 is queued/pending.
- [ ] New Visual Engine integrated dry-run 44739867903, triggered by the episode-validator fix on `feature/modern-visual-engine`, is still in progress. Inspect its final MP4/contact-sheet artifact and visually review before accepting.
- [ ] Safe Daily Short dry-run remains pending in both repositories; the GitHub integration used here does not expose workflow dispatch. Do not use the scheduled/publish default.
- [ ] Visual Engine remains feature-branch-only; no merge to `main` or production default change without owner visual approval.


## 2026-11-25 — Shared channel growth audit

- [x] Compared the previous roadmap branch with current `main`: it was diverged and behind (CurioKids by 5 commits; AInation by 3). Created fresh branch `feat/shared-growth-audit-2026-11` from each current `main`; did not force-update the old branch.
- [x] Retrieved the latest available successful analytics artifacts (runs 44739181837 and 44724594920; collected 2026-11-20; report window 2026-10-21 to 2026-11-17). Historical baseline: CurioKids 18 rows / 88.9% metadata coverage / 3,004 views / 1,465 engaged views; AInation 21 rows / 90.5% / 919 views / 376 engaged views.
- [x] Audited current published episode-state inventory: 33 video IDs per channel. Current playlist rules preview: CurioKids 66 assignment rows with 2 manual-topic-review videos; AInation 79 rows with 1 manual-topic-review video.
- [x] Identified and improved narrow planner vocabulary; added regression tests for common on-pillar topics. See `docs/GROWTH_AUDIT_2026-11-25.md`.
- [x] Audited API support: country reports are supported; thumbnail impressions/CTR are available through Reporting API Reach reports; retention curves are available through single-video Analytics API queries; Stayed-to-watch is not a standalone targeted API metric and must not be inferred from engaged views.
- [x] Recorded the owner-supplied top-10 country/language opportunity shortlist as a market reference; the top 3–4 opportunities must be ranked separately per channel from actual YouTube analytics. AInation multilingual production remains out of scope.
- [ ] Obtain fresh analytics artifacts including country/language report and playlist plan; manual workflow dispatch is required.
- [x] Improve planner taxonomy and add regression tests; remaining manual review is 2 CurioKids videos and 1 AInation video.
- [ ] Fix country report language grouping/share denominator and add supported country metrics.
- [ ] Prototype Reporting API Reach Basic and bounded retention collection; preserve publication timestamps for age-matched cohorts.
- [ ] Run PR CI and explicit render-only Daily Short dry-runs in both repositories (AInation EP020). No scheduled/publishing action.

**Safety:** no upload token was touched; no live playlist, video metadata, queue, schedule or publishing behaviour changed. Historical analytics are not presented as current. Work is scoped to shared analytics and recommendations.


## 2026-11-25 — Shared growth CI validation update

- [x] CurioKids growth-engine PR unit tests passed: run 45653482421.
- [x] AInation growth-engine PR unit tests passed after normalizing topic-filter input case: run 45653499001.
- [x] Expanded playlist planner vocabulary and added regression tests for on-pillar topic titles. Current preview leaves 2 CurioKids items and 1 AInation item for manual review.
- [ ] Fresh analytics collection and artifact inspection remain pending.
- [ ] Explicit render-only Daily Short dry-run remains pending in both repos; AInation regression path should use EP020.
- No PR merged. No publishing workflow dispatched. No upload credential or live channel state changed.


## 2026-11-25 — Country report enrichment implemented

- [x] Extended the read-only country report with engaged views, engaged views/views, subscribers gained/lost, subscribers gained per 1,000 views, average view duration and average viewed percentage.
- [x] Added the `script` and `en` language groups so custom English/script uploads are not omitted from the language report.
- [x] Increased country result retrieval to 200 rows and labelled the percentage as share of reported country views; anonymized/unavailable rows may still affect full-global coverage.
- [x] Added unit tests for country aggregation and the custom-script language group. CI rerun pending.
- No OAuth scope or secret changed. No YouTube write API used.


## 2026-11-25 — Country report tests passed

- [x] CurioKids country-report and growth-engine unit tests passed: run 45654199219.
- [x] AInation country-report and growth-engine unit tests passed: run 45654217704.
- [ ] Live analytics artifact verification remains pending; country reporting still requires a manual analytics workflow run on this feature branch.


## 2026-11-25 — Main sync and post-sync validation

- [x] Synced the latest CurioKids `main` history into `feat/shared-growth-audit-2026-11`, including the merged thumbnail language-badge implementation (PR #16; merge commit `49ddf4d3862fe9fbcab24647b859d9913ed78e46`). The branch is now 0 commits behind `main`.
- [x] Post-sync growth-engine CI passed: GitHub Actions run 45655541204; the `unit-tests` job and its analytics/growth unit-test step completed successfully.
- [ ] Render-only Daily Curio Kids Short validation remains pending. The workflow has an explicit `Dry run (render only, nothing uploaded)` option, but this GitHub connection has no workflow-dispatch action. Do not use the scheduled/publish default.
- [ ] Fresh analytics workflow and artifact verification remain pending for both channels.
- No video was rendered or uploaded in this validation; no publishing, playlist or metadata changes were made.


## 2026-11-25 — Primary-language market focus clarified

- Owner direction: target one primary language per country; do not produce secondary/regional-language variants by default.
- India: Hindi only. Explicitly do not create Tamil, Telugu or Bengali videos.
- United States: English; Indonesia: Indonesian; Brazil: Portuguese; Mexico: Spanish; Japan: Japanese; Germany: German; Vietnam: Vietnamese; Philippines: Filipino/Tagalog; Turkey: Turkish.
- CurioKids retains its existing English/Hindi/Spanish library; any additional language requires owner approval and channel analytics evidence.
- AInation remains English-only; multilingual production is outside current scope.
- Updated growth roadmap, country/language audit, TODO and progress tracking. Analytics can still report audiences in other languages; reporting does not imply production approval.


## 2026-11-25 — Analytics and measurement implementation

- [x] Added publish timestamp fields to analytics metadata and SQLite with backward-compatible schema migration; use episode publish time first and upload time only as fallback.
- [x] Added 7/14/28-day cumulative age-matched cohorts for top 20 videos using per-video daily Analytics API data; incomplete windows are omitted.
- [x] Added bounded retention curve collection for top 10 videos (one query per video).
- [x] Added YouTube Reporting API Reach Basic collector for thumbnail impressions and CTR; workflow ensures the daily report job exists and downloads available reports.
- [x] Added primary-language market report based on actual country views, clearly separating localized-language evidence from all-language country totals. India Hindi only; AInation English-only.
- [x] Added unit tests for new cohort, market-policy, publish-date and Reach API parsing logic. CurioKids run 45656948802 and AInation run 45656964107 passed.
- [ ] Inspect fresh analytics artifacts and verify whether the OAuth token and Reach Reporting job produce live data.
- [ ] Run CurioKids render-only Daily Short and verify language badges visually.
- [ ] Run AInation Daily Short render-only using EP020.
- No upload token, publishing state, live playlists, public metadata, queues or schedules were changed.


## 2026-11-25 — First live analytics artifact review

- [x] CurioKids read-only analytics workflow completed and artifact verified: run 45657091511; period 2026-10-26 to 2026-11-22; 25 per-video rows, 3,247 views, 1,559 engaged views.
- [x] AInation read-only analytics workflow completed and artifact verified: run 45657143932; same period; 28 per-video rows, 1,100 views, 443 engaged views.
- [x] Country reports and review-only playlist plans generated for both channels.
- [x] Retention curves collected for top 10 videos per channel (961 CurioKids points; 900 AInation points; no per-video query errors).
- [x] Age-matched cohort reports generated (16 CurioKids rows/12 videos; 21 AInation rows/15 videos; no query errors).
- [ ] Reach Basic report is blocked because YouTube Reporting API is disabled in Google Cloud project 702229494667 (HTTP 403 SERVICE_DISABLED). Owner must enable API; workflow will create the job and collect reports after propagation (first report may take up to 24 hours).
- [ ] Review corrected market report output after latest re-run; prior 0.0% localized average-viewed values are invalid and should not be used.
- [ ] Owner render-only visual checks remain pending in both production workflows.


## 2026-11-25 — Corrected market report and artifact validation

- [x] Regenerated and inspected corrected market-opportunity outputs: CurioKids run 45657535212; AInation run 45657556902.
- [x] Verified localized average-viewed values (CurioKids US English 56.3%, India Hindi 13.3%; AInation English-only US 35.2%, Philippines 41.0%, Indonesia 45.6%). Earlier 0.0% values were a calculation defect and are superseded.
- [x] Verified playlist plan counts: CurioKids 66 assignments / 2 manual reviews; AInation 79 / 1.
- [x] Verified retention and age-cohort artifacts: 10 curves per channel; 961/900 retention points; 16/21 cohort rows; no per-video errors.
- [ ] Enable YouTube Reporting API in Google Cloud project 702229494667; Reach Basic collector currently receives HTTP 403 SERVICE_DISABLED.
- [ ] Owner visual validation: CurioKids render-only run and AInation EP020 render-only run.


## 2026-11-25 — Topic-performance and reach integration

- [x] Exposed the channel-specific playlist taxonomy classifier for growth reporting.
- [x] Added non-exclusive topic-by-format performance summaries to growth briefs; unmatched titles are left for manual review.
- [x] Added Reach Basic per-video summary CSV and optional long-form thumbnail impressions/CTR enrichment in the growth brief.
- [x] Updated analytics workflows to enrich the growth brief after the Reach collector step.
- [x] Latest tests passed: CurioKids run 45658446499; AInation run 45658455277.
- [x] Latest analytics workflows completed: CurioKids run 45658430722; AInation run 45658440732. Topic reports verified; long-form CTR remains blocked by disabled YouTube Reporting API.
- [ ] Owner enable YouTube Reporting API in project 702229494667; rerun/allow the daily report to populate CTR.


## 2026-11-25 — Same-language Related Video recommendations

- [x] Added conservative Short-to-long candidate generation with topic and title evidence plus a same-language guard.
- [x] Verified artifacts: CurioKids has 1 candidate; AInation has 3 candidates. All are review-only; no Related Video settings changed.
- [x] Latest CI passed: CurioKids run 45659932438; AInation run 45659941356.
- [x] Latest analytics workflows passed: CurioKids run 45659908250; AInation run 45659918354.
- [ ] Owner to review Related Video candidates and playlist assignment CSVs.
- [ ] Owner to verify publish timestamps, review Instagram profile CTAs, and run controlled hook/first-frame experiments.


## 2026-11-27 — Main sync and post-sync validation

- [x] Merged latest `main` into `feat/shared-growth-audit-2026-11` via a temporary sync PR targeting the feature branch only.
- [x] Feature branch is 0 commits behind `main`; CurioKids feature branch is 99 commits ahead, AInation is 90 commits ahead.
- [x] Post-sync growth-engine unit tests passed: CurioKids run 45964613356; AInation run 45964621665.
- [x] Confirmed AInation EP020 is already uploaded (video ID `AFd6R1UiNRA`); updated the pending dry-run instruction to use the explicit Trend Short dry-run path or an unpublished test script.
- [ ] Render-only visual inspection remains owner-triggered; the connected GitHub integration does not expose a workflow-dispatch operation.
- [ ] Reach Basic remains blocked until the owner enables YouTube Reporting API in Google Cloud project 702229494667.
- No feature work was merged into `main`; no upload, publishing, playlist, public metadata, queue or schedule settings were changed by this sync.


## 2026-11-30 — Analytics review, topic-classifier guard and radar incident

- [x] Inspected latest scheduled analytics artifacts (reporting window 2026-10-30 through 2026-11-26). CurioKids: 3,636 views / 1,764 engaged views; AInation: 1,277 views / 519 engaged views. Reports still have no Reach Basic CTR rows.
- [x] Editorially triaged prior Related Video suggestions: strong same-lesson recommendations identified for CurioKids rain/water-cycle and AInation deepfake / AI-hallucination videos; fake-voice candidate remains weaker and needs owner confirmation. No live Related Video links changed.
- [x] Found and guarded two playlist-classifier false positives (Samsung Galaxy → Space & Universe; Microsoft Rewards redeem code → AI Coding & Building); added regression tests in both feature branches. Old generated playlist CSVs are stale until regenerated.
- [x] Both feature-branch growth test workflows passed after classifier updates: CurioKids run 46349121594; AInation run 46349135190.
- [x] Investigated 2026-11-29 scheduled failures: both Topic Radar jobs failed with SyntaxError: unterminated string literal in pipeline/radar.py line 49; both Trend Short render jobs failed importing the same module. Regular CurioKids daily render succeeded on 2026-11-30.
- [x] Prepared isolated main-targeted fixes and regression tests: CurioKids PR #18; AInation PR #13. The fix-branch growth-test checks passed (CurioKids 46348978069; AInation 46348979884). These PRs remain unmerged pending owner approval; no main branch or publishing settings were changed.
- [ ] Merge the isolated radar fixes after owner approval; then verify the next scheduled Topic Radar and Trend Short runs.
- [ ] Complete owner-only render-only checks, YouTube Reporting API enablement, publish-date reconciliation, Instagram CTA review and controlled hook experiments.

- [x] Added channel-specific first-frame/hook experiment plans in docs/HOOK_EXPERIMENT_PLAN_2026-11-30.md; execution remains pending owner scheduling and Studio metric capture.

- [x] Re-synced latest production episode and long-video state from main into the growth feature branch via CurioKids PR #19 / AInation PR #14. Both feature branches are now 0 commits behind main (CurioKids 109 ahead; AInation 100 ahead). No growth code was merged into main.
## 2026-11-25 — Channel growth roadmap approved and documented

- [x] Reviewed current `main` growth-engine code and documentation before planning.
- [x] Created channel-specific `docs/GROWTH_ROADMAP.md` with priorities, experiments, measures, acceptance gates and safety boundaries.
- [x] Updated `docs/GROWTH_ENGINE.md` to link the roadmap and record the delivery sequence.
- [x] Updated `docs/TODO.md` with shared implementation tasks and channel-specific owner/assistant actions.
- [x] Recorded this decision in `CONVERSATION.md` and the channel handoff.
- [ ] Analytics metric gap investigation and implementation (next engineering phase; not started in this documentation-only change).
- [ ] Baseline report, sample-data tests and safe render-only dry-run validation.

**Important:** this is a documentation/planning change only. No analytics code, credentials, episode state, workflow, publishing schedule, video metadata or production behaviour was changed. No video was uploaded or published. Work is on branch `docs/channel-growth-roadmap-2026-11`; owner hand-push convention remains in force.


## 2026-11-25 — Topic relevance and language playlist decision

- [x] Confirmed one YouTube video can be included in multiple playlists; topic and language organisation are complementary, not mutually exclusive.
- [x] Updated the growth roadmap and TODO to plan topic + language playlist mapping without duplicate uploads.
- [x] Added a strict editorial topic-fit gate: search trends are discovery signals only; reject unrelated finance/market news (including gold-price movement topics), general news, gossip and other off-pillar subjects.
- [ ] Build the concrete playlist-to-video mapping from the current published video inventory; owner review required before creating or changing live playlists in YouTube Studio.
- [ ] Implement and test the topic-fit gate in the topic discovery/recommendation pipeline so off-channel trends cannot enter the suggested backlog.
- No live playlist, video metadata, episode queue, publishing schedule, credential or workflow was changed. All documentation updates are on `docs/channel-growth-roadmap-2026-11`; `main` remains untouched.


## 2026-11-25 — Growth implementation pass

- [x] Added a strict editorial channel-fit gate to the topic radar. Search suggestions, Google/YouTube trend candidates, suggested trend angles and viewer comment requests must fit the channel vocabulary; unrelated finance/market terms are explicitly blocked, including gold-price and stock-market topics.
- [x] Added regression tests for unrelated gold/stock/crypto topics and positive channel-fit examples.
- [x] Added `pipeline/playlist_plan.py` to create a review-only topic + language playlist mapping from published episode state. Videos can appear in both dimensions; unknown topic classifications are sent to manual review rather than guessed.
- [x] Added playlist planner tests and expanded the growth test workflow path filters.
- [ ] Run and inspect CI results; fix any failures before marking implementation validated.
- [ ] Generate the actual playlist assignment report from current published episode state and reconcile gaps against YouTube Analytics inventory.
- [ ] Continue analytics enhancements (reach metrics, audience-retention report, format/age comparisons and historical opportunity report) after confirming the exact API/report support and safe credentials.
- No YouTube write API was called. No live playlists, video metadata, upload state, schedules, credentials or publishing workflows were changed. All changes remain on `docs/channel-growth-roadmap-2026-11`.

- [x] Wired the review-only playlist planner into the read-only analytics workflow so the generated CSV/Markdown mapping is included in the analytics artifact after the next scheduled or manually approved analytics run.
- [x] Restored the accidental default-branch workflow edits; verified the original workflow blob is back on `main`. Intended workflow integration exists only on the roadmap branch.
## 2026-12-04 19:10 IST (13:40 UTC) — CurioKids topic-specific visual scene upgrade
- Started `feature/topic-specific-visual-scenes` from current `main`.
- Ported reusable progressive token visual and topic-specific animated road scene to the CurioKids scene engine, preserving the children's visual style, Leo/Mia cast, clay backgrounds, and existing 3D/house icon rendering.
- Registered both scene types and item limits in the episode validator; documented usage and authoring guidance.
- These are reusable scene types for future episodes, not an automatic semantic visual planner yet. Next: validate all episodes, render at least one CurioKids preview, inspect visuals and fix issues before opening/merging a PR.


## 2026-12-04 — Automatic visual planner
- Added deterministic topic-aware scene selection to custom-script conversion; manual hints retain priority.
- Initial scene families: road/traffic and driving hazards, water cycle, plant growth, tokenization, input-process-output flows; conservative picture fallback otherwise.
- Rules-based first version; pending syntax/episode validation and representative planner tests. No render is claimed yet.


## 2026-12-16 — Unified CurioKids publishing time

- [x] Changed future CurioKids YouTube Shorts and weekly long-form uploads to schedule for **03:00 IST (UTC+5:30)**.
- [x] Applied the same fixed slot to English, Hindi, Spanish and automatic trend Shorts.
- [x] Updated workflow environment configuration and scheduler defaults. The five-minute window `03:00-03:05` is treated as a single fixed 03:00 slot.
- [x] Moved the weekly long-video render to Friday 18:00 IST so its Saturday publication remains at 03:00 IST.
- [x] Updated README, setup, configuration, trend and channel-reference documentation.
- [x] Added regression tests in `tests/test_publish_schedule.py` for language consistency, exact 03:00 scheduling and next-day rollover.
- [x] CI passed: [publish schedule tests run #1](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49842424719) — scheduler syntax check and all fixed-03:00 regression tests succeeded.
- [ ] First real scheduled upload verification remains pending.
- Existing YouTube scheduled videos are unchanged. Manual “publish now” remains an explicit override.


## 2026-12-16 — Expanded CurioKids analytics diagnostics

- [x] Extended the existing read-only YouTube Analytics collector rather than creating a second pipeline.
- [x] Added daily channel trend report, YouTube creator-content-type comparison, subscribed vs. unsubscribed viewer breakdown and per-video audience-retention curves.
- [x] Retention queries are bounded to the top 20 videos by views by default (ANALYTICS_RETENTION_VIDEO_LIMIT), because the API requires one video per retention request.
- [x] Added detailed_analytics.json and detailed_analytics.md; the Markdown growth brief now includes country and detailed diagnostics when present.
- [x] Documented API/reporting limitations: thumbnail impressions/CTR, Shorts viewed-vs-swiped-away, new-vs-returning viewers and audience-online heatmap are not represented as if they were available from these targeted API calls.
- [ ] Validate the expanded workflow run after the latest commits; inspect report outputs and confirm optional report errors are handled without breaking core collection.
- [ ] If long-term history is required, replace best-effort Actions cache with durable storage or retain downloaded artifacts outside the 90-day GitHub Actions retention window.


## 2026-12-16 — Detailed analytics pipeline wiring and report expansion

- [x] Confirmed a concrete defect on `main`: detailed-report functions existed but `main()` never called `write_detailed_reports()`, so the advertised JSON/Markdown diagnostics were not included in the collection artifact.
- [x] Wired detailed report generation into every successful core collection. Optional diagnostics remain isolated: a failure is logged and does not discard the core CSV/SQLite collection.
- [x] Added traffic-source and device-type breakdowns; retained daily trends, content-type, subscribed-status, country/language and per-video retention reports.
- [x] Corrected the retention query to use the documented `audienceWatchRatio` and `relativeRetentionPerformance` metrics only. The previous extra retention metric names were not part of the documented audience-retention query.
- [x] Made the retention limit configurable through `--retention-limit` / `ANALYTICS_RETENTION_VIDEO_LIMIT` (workflow default: 20).
- [x] Added report-availability status so a successful empty dataset is not confused with an API error. Clarified that country-report video-ID scope is not the same as per-video rows with views.
- [x] Added tests for the actual `main()` report-generation call, retention-limit propagation and retention metric names.
- [x] Updated `docs/ANALYTICS.md` with the report contents, scope caveats and official API references.
- [ ] GitHub Actions validation pending: analytics workflow run #118 (run ID `49850823947`) was created by the code push. Inspect test and collection results before declaring the fix validated.
- [ ] After successful collection, inspect the new artifact to confirm `detailed_analytics.json` and `detailed_analytics.md` contain live API results and record any unavailable report combinations. Do not infer CTR, Shorts viewed-vs-swiped, new-vs-returning or audience-online data.
- Guardrails: read-only analytics only; no uploads, schedules, publishing behaviour, episode state or AInation changes.


### 2026-12-16 follow-up — live API compatibility finding

- [x] Inspected the first live detailed artifact (#118). The collector now produced JSON/Markdown, and live traffic-source, device, subscribed-status, content-type and all 20 requested retention curves were returned.
- [x] Found one remaining issue from live data: the combined daily trend query was rejected by YouTube Analytics with HTTP 400, while other independent reports succeeded.
- [x] Split daily playback, subscriber changes and unique-viewer metrics into separate API requests; this isolates unsupported metric combinations instead of losing all daily data.
- [x] Added a regression test for the split requests and enriched retention rows with episode metadata titles when available.
- [ ] Follow-up workflow run triggered by the latest code/test push; verify daily datasets and inspect the next artifact before marking daily trends validated.


### 2026-12-16 — Follow-up live validation completed

- [x] Analytics workflow run #120 succeeded: https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49851171649
- [x] All 23 repository tests passed, including the new daily-metric split test and main-flow integration test.
- [x] Live collection succeeded for 2026-11-16 through 2026-12-13: 75 per-video rows; growth brief built with 98.7% metadata mapping coverage.
- [x] Detailed JSON and Markdown were written and included in artifact `youtube-analytics-120` (artifact ID `17024692698`, 90-day retention): https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49851171649/artifacts/17024692698
- [ ] Inspect the contents of artifact #120 to confirm daily playback, subscriber and unique-viewer datasets are populated and check report-level availability. The first artifact #118 had all 20 requested retention curves, plus traffic source/device/subscribed-status/content-type reports; its combined daily query failed and was split in this follow-up.
- Data analysis is currently unavailable, so a deeper numerical interpretation of the latest ZIP is not complete yet. Do not claim the #120 report contents were inspected until that review is performed.


## 2026-12-16 — Remaining analytics coverage: Reporting API bulk reports

- [x] Added optional YouTube Reporting API client using the existing least-privilege `yt-analytics.readonly` scope.
- [x] Added persistent job provisioning/reuse for `channel_reach_basic_a1` (per-video/day thumbnail impressions + CTR) and `channel_demographics_a1` (age/gender distribution).
- [x] Added daily report retrieval, raw CSV retention and normalized JSON output in `reporting_bulk_analytics.json`.
- [x] Added Pacific Time report-day filtering because Reporting API daily periods are Pacific-time based.
- [ ] Enable YouTube Reporting API in the Google Cloud project if it is not already enabled; first report can take up to 24 hours after job creation.
- [ ] Verify live bulk reports in the next successful workflow artifact; initial job creation is not evidence that data has arrived.
- [ ] Shorts viewed-vs-swiped-away, audience-online heatmap, and new/casual/regular viewer segments still require Studio exports; do not infer these from other metrics.
- Guardrails: read-only; no publishing, schedule, upload or AInation changes.


### 2026-12-16 — Studio export importer and live run #123 review

- [x] Inspected run #123 logs: all 23 tests passed; live collector returned 75 video rows for 2026-11-16 through 2026-12-13; growth brief reported 98.7% metadata mapping coverage.
- [x] Confirmed both Reporting API jobs exist, but run #123 had **0 reach report files / 0 reach rows and 0 demographic report files / 0 demographic rows**. No impression, CTR or demographic values are yet validated.
- [x] Added a local CSV/JSON importer for Shorts viewed-vs-swiped, new/casual/regular viewer segments and audience-online heatmap exports; preserves source labels, records warnings and does not infer missing values.
- [x] Integrated optional \`STUDIO_EXPORT_DIR\` into the standard collector and added importer regression tests.
- [ ] Run CI on these latest importer commits and verify the new tests.
- [ ] Inspect downloaded artifact #123 contents when data-analysis capability is available; logs show successful artifact creation and report-generation counts, but no detailed row-by-row artifact review is recorded.
- [ ] Obtain actual Studio exports from the channel owner; import and validate them. Heatmap needs structured tabular data or JSON if Studio does not offer a downloadable table.
- [ ] Recheck Reporting API output after the first daily report generation window; current run only proves job availability, not report data availability.
- Read-only guardrail remains: no uploads, publishing, schedule changes, or AInation work.


- [x] Studio importer unit tests passed in Actions run #124: 26 tests total, including CSV alias handling, viewer segments, heatmap rows and missing-folder behavior.
- [x] Added a collector-level regression test for passing \`--studio-export-dir\` through to the importer.
- [x] Final integrated Actions run #126 succeeded: 27 tests passed, including the collector-level Studio import test.

- [x] Integrated collector run #125 completed successfully on commit \`83554b0\`; its test step passed (26 tests), live collection returned 75 video rows, and growth brief built. Reporting API still returned 0 reach and 0 demographic rows.
- [ ] Final run #126 includes the additional collector-level Studio import test; queued behind #125 at last check.


### Final validation — 2026-12-16

- [x] Latest Actions run #126 succeeded: https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49858565453
- [x] All 27 tests passed, including the end-to-end optional Studio export import path.
- [x] Live collection completed for 2026-11-16 through 2026-12-13: 75 per-video rows; growth brief generated with 98.7% metadata coverage.
- [x] Artifact #126 uploaded (ID \`17028510971\`, 90-day retention): https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49858565453/artifacts/17028510971
- [ ] Reporting API reach and demographics jobs are provisioned but still returned 0 daily reports/rows in run #126. Wait for YouTube's report generation and check later scheduled runs.
- [ ] Actual Shorts viewed-vs-swiped, audience-online heatmap and new/casual/regular viewer values require the channel owner's Studio exports. The importer is implemented and tested; no real Studio export files were supplied in this run.
- [ ] Detailed ZIP contents for artifact #126 still need a separate content-level review. Workflow logs validate successful collection and file upload, not every report value.


## 2026-12-24 — CurioKids inventions expansion and mixed release queue

- [x] Audited the current catalogue and state: 99 existing episode JSON files; 28 current episode files are marked uploaded; 71 existing ready episodes remain pending. The legacy ep001 upload record has no current episode file and is not counted as a current catalogue item.
- [x] Added 22 new ready episodes, ep113–ep134, across inventions/inventors (electricity, practical light bulb, telephone, powered airplane, Nikola Tesla, James Watt, A.P.J. Abdul Kalam, mobile phone, AI, printing press, wheel, Louis Braille, Marie Curie, traffic signals) and useful everyday topics (solar panels, bridges, clean water, seat belts, compass, recycling, GPS, password safety).
- [x] Scripts use careful attribution: electricity is a natural phenomenon; several people contributed to practical bulbs and telephones; Watt improved steam engines; Kalam worked with teams; AI has no single inventor; printing existed earlier in Asia; the wheel's inventor is unknown.
- [x] Added a deterministic seeded mixed order for all 121 ready episodes. Current snapshot leaves 93 pending English episodes (71 existing + 22 new) and intersperses new IDs throughout the old catalogue.
- [x] Wired the same sorter into `pipeline/daily.py` and `pipeline/art_queue.py`; category and long-form queues retain their prior ordering. Added `pipeline/shuffle_episode_queue.py`, `episodes/QUEUE.md`, and `tests/test_episode_queue.py`.
- [ ] CI status not yet checked after the final queue commit; run the full episode validator and tests.
- [ ] Render-only dry run and human review of a new episode remain pending. No upload or production workflow was manually dispatched.
- Branch: `feature/kids-inventions-mixed-queue`; latest implementation commit before this documentation update: `f77341e85af6b208b82acd2f9f68cdf4e27f7cce`.


- [x] Added `.github/workflows/episode-validation.yml` for episode JSON validation, Python compilation and repository unit tests. Replaced joined emoji that the validator rejects, and aligned the queue regression test with the FNV-1a implementation.
- [x] Opened draft PR #54 for review; no merge or production publish.


## 2026-12-24 — CI and queue validation follow-up

- [x] Fixed `pipeline/daily.py` import so it works both as a package import in unit tests and as a directly executed script.
- [x] GitHub Actions passed on PR #54 latest tested head `cfdbf5e`: publish schedule tests, episode/queue validation (all episode JSON files), Python compilation, repository unit tests, visual scene checks, automatic visual planner checks and growth tests.
- [x] Verified the 121-entry queue snapshot matches the FNV-1a sorter and the live catalogue; 93 episodes remain pending (71 existing + 22 new).
- [ ] Safe render-only dry run for a new episode and human review remain pending. No video was rendered or uploaded by this task.
- Draft PR #54 remains open and unmerged: https://github.com/ambujkhanna/The-CurioKids-Club/pull/54


## 2026-12-24 — Folder, queue and UTF-8 safety audit

- [x] Audited branch tree: all 121 episode JSON files are exactly under `episodes/epNNN-slug/episode.json`; no misplaced files or duplicate IDs.
- [x] Verified `queue_order.json` contains all 121 catalogue IDs exactly once and matches the deterministic FNV-1a sort; 28 current-catalogue episodes are uploaded and 93 remain pending. `ep001` is a stale uploaded state record without a current episode folder and is excluded from the queue.
- [x] Hardened `pipeline/episode_engine.py` and `pipeline/tts.py` to open episode JSON with explicit UTF-8 encoding.
- [x] Earlier tested implementation commit passed the episode validator, publishing schedule tests, visual scene checks, automatic visual planner checks and growth tests. The latest UTF-8 hardening commits still need fresh CI confirmation.
- [ ] Safe render-only dry run and visual/audio review remain pending; CI does not prove final emoji glyph rendering or spoken-audio quality.
- [ ] New episodes currently have English JSON only; add `hi.json` and `es.json` before they can enter Hindi/Spanish release queues.


## 2026-12-24 — Invention episode visual corrections

- [x] Added pinned Wikimedia Commons historical portraits to ep113 (Franklin, Volta, Faraday) and ep114 (Swan, Edison, Latimer), with per-image source, creator and public-domain metadata in the episode JSON.
- [x] Changed `pipeline/stock.py` so `STOCK=off` still permits only explicitly pinned `photo` boards; unpinned/general photo search remains off. A failed pinned portrait does not silently substitute a different search result.
- [x] Added original SVG illustrations for a recognisable LED bulb and an incandescent carbon-filament cutaway under `assets/img/cc-0/Custom/CurioKids/`; indexed them and added correct attribution handling in `pipeline/images.py`.
- [ ] Portrait source downloads, visual rendering and metadata credits still require a fresh render-only run.
- [ ] Confirm the new SVG illustrations render correctly through Skia in a fresh dry-run MP4.
- [ ] No upload, publish, merge or production workflow was triggered.


## 2026-12-24 — Documentation and visual verification status refresh

- [x] Rechecked ep113 and ep114 episode JSON on `feature/kids-inventions-mixed-queue`: six portrait boards include pinned source URLs, creator, licence, landing page and captions; cue checks passed.
- [x] Rechecked the original LED-bulb and carbon-filament SVG files and the `assets/IMAGE_INDEX.txt` entries; ep114 references both illustrations.
- [x] Confirmed PR #54 remains open and unmerged at `934855ff69888c588b4d6859906c68e683eb4deb`.
- [ ] Current Actions run #51546590841 is still in progress. Its job is `render-and-upload` and its step is explicitly “Render, QC, upload”; it is not safe to describe it as render-only. Inspect the workflow inputs and final logs/outcome before deciding whether another run is needed.
- [ ] Inspect actual MP4s and thumbnails to confirm the portraits and SVG artwork rendered, and verify attribution in the generated description.
- No merge was performed in this documentation refresh. Do not trigger another render/upload until run #51546590841 is understood.

### Documentation timestamp and conflict-prevention policy — 2026-12-24T14:13:28+05:30

## Documentation update policy (adopted 2026-12-24T14:13:28+05:30)

- Every documentation/progress/handoff change must carry an explicit timestamp in ISO 8601 format with timezone (use India Standard Time, `+05:30`, for this project).
- Use the full timestamp format `YYYY-MM-DDTHH:mm:ss+05:30`; do not use a date-only label when recording a work event or status change.
- Treat progress and handoff history as append-only: add a new timestamped entry instead of silently rewriting or deleting earlier history. Correct an earlier entry only when necessary, and record the correction in a new timestamped note.
- For task lists, update the relevant checkbox/status and add a timestamped change note in the same commit. Keep one canonical status per task and link back to the dated history when details are extensive.
- Before editing, fetch the latest branch version and its file SHA. Commit documentation updates against that latest version; if the branch advances or a SHA conflict occurs, refetch and reapply rather than overwriting another update.
- Keep `PROGRESS.md`, `docs/TODO.md` and `TheCurioKidsClub_handoff.md` aligned in the same change: same timestamp, branch/PR, completed work, outstanding verification and publish/merge safety status.


- [x] Added the timestamped documentation policy to all three project tracking documents.
- [x] Preserved prior dated history; this update is appended and does not rewrite earlier progress entries.


## 2026-12-25T15:49:00+05:30 — CurioKids growth roadmap expanded: watch time + discovery
- Added a CurioKids-specific workstream for natural child/parent search intent, B.O.R.E., H.V.C., context-appropriate P.A.S. and truthful seamless loops; first-frame clarity, simple learning loops, cause-and-effect visuals, mobile packaging, native cross-platform distribution and matched-cohort measurement.
- Added explicit Made for Kids/child-safety guardrails: no child-directed comment/pinned-comment/DM prompts or personal-data requests; use appropriate parent-facing and related-learning CTAs only where permitted.
- Next task is an advisory script-planner audit and one unpublished, child-safe pilot. Existing Mia/Leo/Dad identity and approved language strategy remain unchanged.
- Planning/documentation only. No code, scripts, episodes, workflow, upload, schedule, credentials, metadata or live channel state changed. No implementation or performance outcome is claimed.
- Timestamp: 2026-12-25T15:49:00+05:30.


## 2026-12-25T17:35:29+05:30 — Phase 1 baseline review + CurioKids growth pilot kickoff
- AInation consolidated PR #68 exact-head CI passed; render matrix run 51779032043 completed all five selected renders (EP004/035/049/069/089). Actual MP4s and contact sheets were inspected. Preliminary visual issues: blank/underused opening boards, host/room competing with technical teaching content, and undersized/dense technical diagrams. Baseline remains open for detailed playback/audio/sync review.
- CurioKids consolidated PR #68 exact-head CI passed; matrix run 51779035232 completed all five selected renders (EP012/027/050/066/070). All five MP4s and contact sheets were inspected. QC warnings on EP050/EP070 were traced to OCR strings “aaa” and “LOW.”; full-resolution frames show these are false-positive detections, not edge-clipped text. EP066 QC passes.
- Started the new main-branch growth task. Audited pipeline/visual_planner.py, pipeline/script2episode.py, scripts/TEMPLATE.txt and scripts/README.md; selected unpublished/rendered EP113 as the pilot candidate. Found an existing child-directed comment-section prompt that must be removed in the pilot.
- Draft PR #72 adds advisory script audit + tests + EP113 search-intent/retention brief. Growth unit tests passed in run 51782066231. Search terms are semantic candidates, not demand-ranked. No script/episode was rewritten, no queue or live state changed, no publishing action performed.
- PR #68 remains unmerged; PR #72 remains draft/unmerged. No production changes.


## 2026-12-25T17:40:18+05:30 — EP113 pilot script and render-only preview added
- PR #72 now includes the revised pilot script, child-safe shared template/guide, a PR-triggered render-only workflow, and the advisory audit output in the artifact. The final payoff line explicitly resolves the opening “who discovered electricity?” question.
- Pilot script validation passed in the initial preview run. Advisory audit unit tests passed; latest Growth engine unit tests and episode/queue validation passed. A second exact-head CI set is running after the final template/payoff changes.
- Render-only preview run 51782543976 is still executing its render step; no MP4/QC artifact is available for inspection yet. A subsequent exact-head run is queued after the workflow/audit integration update.
- No production episode manifest, language route, queue, state, metadata, credentials or live channel settings were changed. No upload or publishing action.


## 2026-12-25T16:30:00+05:30 — AI production enhancement plan
- [x] Created `docs/AI_PRODUCTION_ENHANCEMENT_PLAN.md` on branch `docs/ai-production-enhancement-plan-2026-12-25`.
- [x] Added six implementation phases: baseline/licensing, ECC-inspired harness, Diagram Design, Mimvox voice benchmark, optional MiniMax API benchmark, channel pilots and measured rollout.
- [x] Recorded personal-use vs commercial-use licensing check, consent/privacy rules, cost gates, feature flags, no-publish guardrails and owner approval requirements.
- [ ] Review and approve the plan PR before implementation begins.
- **No production code, dependencies, API keys, paid services, voice models, schedules or publishing settings were changed.**


## 2026-12-25 — Owner implementation inputs recorded
- [x] Channel monetization recorded as **No** (owner-confirmed current status); tool licences still require individual verification and re-check if channel status changes.
- [x] Workstation recorded: Dell Pro Max 16 MC16250, Windows 11 Enterprise build 26100, x64 Intel processor (~2.2 GHz), BIOS 1.11.0 (2025-12-24).
- [ ] Exact CPU SKU, RAM, GPU model/VRAM and free model-drive space still required before local model selection or installation.
- [x] Preference recorded as **local-first**; MiniMax cloud account/API key/endpoints and billable tests deferred unless explicitly re-authorized.
- [x] Execution order clarified: Phase 0 inventory → Phase 1 local harness → Phase 2 diagram/visual work → Phase 3 gated local voice feasibility → Phase 4 local/open-weight survey only → render-only pilots.
- No production code, dependencies, model downloads, credentials, cloud API calls, publishing settings or channel defaults changed.


## 2026-12-25 — Hardware details received
- [x] CPU confirmed: Intel Core Ultra 7 265H, 16 cores / 16 logical processors.
- [x] System RAM confirmed: 32.0 GB.
- [x] GPU identified: Intel Arc 140T; reported 16 GB is pending dedicated/shared-memory verification. MirrorOp Virtual Graphics Adaptor is not the target compute GPU.
- [ ] Confirm free disk space on the intended model drive and verify GPU memory details before model selection.
- [x] Local-model planning can now focus on small/quantized models, CPU fallback and Windows/Intel-supported runtimes; do not assume CUDA support.
- No model downloads, driver changes, code changes, API calls or production settings changed.


## 2026-12-25 — MiniMax decision and disk inventory
- [x] Owner explicitly chose to avoid MiniMax because API access is not available on the free tier. Removed the MiniMax API benchmark from the implementation roadmap; no account, key, cloud call, or paid endpoint will be used unless the owner reopens the decision.
- [x] Intended model drive identified: C: has 618.8 GB free.
- [x] Secondary volume reports 8.8 GB free with no drive letter; it is not the selected model-storage volume.
- [ ] Verify whether Intel Arc 140T's reported 16 GB is dedicated or shared graphics memory before GPU model sizing.
- [ ] Proceed with a cautious local model/runtime shortlist; check model size, license, Windows/Intel support, and CPU fallback before any download or installation.
- No downloads, installs, API calls, code changes, driver changes, or production settings changed.


## 2026-12-25T17:00:00+05:30 — Execution handoff prepared
- [x] Added `docs/AI_PRODUCTION_ENHANCEMENT_HANDOFF.md` with selectable work packages, dependencies, deliverables, process, validation, rollback, approval gates and resume prompt.
- [x] Initiative is ready for task selection; no implementation package has been assigned or started.
- [x] MiniMax remains excluded by owner decision; local-first/free tooling and no paid/cloud dependency remain the constraints.
- [x] C: storage recorded with 618.8 GB free; secondary volume reports 8.8 GB free without a drive letter.
- [ ] Owner selects an available package after active-task overlap check; verify Arc 140T dedicated/shared memory before GPU-heavy model sizing.
- No downloads, installations, production changes, publishing actions or merges.


## 2026-12-25T18:08:00+05:30 — EP113 QC repair and new AI plan review
- EP113 first render completed, but QC failed due to missing `pipeline/visual_qc.py` in the growth branch. Added the exact module from the CurioKids Phase 1 implementation (commit d76eb1ea8babbb3260d1514bc0967a9005fd687b).
- Fresh preview run 51786543755 is in progress and now includes script audit, sampled-frame/OCR QC and artifact upload. MP4/audit/QC inspection remains pending.
- Reviewed newly merged AI Production Enhancement plan #73. Recommended WP0.1 read-only pipeline inventory first, then WP0.2 licence/dependency/security register and WP0.5 acceptance rubric. This work package has not been selected or started.
- MiniMax excluded; local-first/free-first. No model downloads, installs, paid/cloud calls, production defaults or publishing changes.


## 2026-12-25T23:07:00+05:30 — latest validation and EP113 visual review

- Confirmed the repaired CurioKids EP113 preview run 51786543755 completed successfully. All workflow steps passed: script validation, render, advisory growth audit, sampled-frame/OCR QC and artifact upload. Artifact 17849431318 contains the MP4, thumbnail, visual-QC JSON and growth-audit JSON.
- Independently inspected the downloaded MP4 metadata: 1080x1920, 24 fps, 48 kHz stereo audio, approximately 67.46 seconds. Technical QC reports pass, 34 sampled frames, zero errors/warnings and no OCR edge-text boxes.
- Human contact-sheet review found a release-blocking issue: the generated closing card still displays “Drop a topic in the comments!” despite removal of the child-directed comment prompt from the shared script template/guide. The advisory audit did not catch this renderer-generated end card. Trace and remove/replace this renderer-level prompt, add a regression test, then rerender and inspect the final frame. Do not accept or publish this pilot yet.
- Audit JSON reports 132 spoken words, opening question/topic cue, visual beats and cause/effect candidates; it also flags an open-loop review. It is heuristic only and does not prove retention, search demand, factual accuracy or narration sync. Full playback/audio-sync and factual/editorial review remain open.
- Confirmed AInation PR #68 baseline matrix run 51779032043 and CurioKids PR #68 baseline matrix run 51779035232 both completed successfully; all five render jobs in each matrix passed. This is render/QC evidence, not final human acceptance. Known AInation mobile-readability issues (small/dense EP049/EP069/EP089 boards) still need fixes/review.
- PR #68 in both repositories and CurioKids PR #72 remain open/unmerged. The separate AI Production Enhancement plan remains reviewed only; no work package selected or started. No upload, schedule, publishing or production-default change.


## 2026-12-25T23:12:00+05:30 — Video editing work integrated into phased sequence
- Updated `docs/AI_PRODUCTION_ENHANCEMENT_PLAN.md` and `docs/AI_PRODUCTION_ENHANCEMENT_HANDOFF.md` on `main`.
- Sequenced WP0.7 (editing-reference inventory) in Phase 0; WP2.9 (visual edit-decision schema) in Phase 2; WP5.7 (render-only editing pilots) in Phase 5.
- Replaced the stale MiniMax API phase with a local/open-weight capability survey; MiniMax hosted API/account/key/billable usage remains excluded.
- No code, dependencies, model downloads, renderer defaults, publishing settings or production workflows changed.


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


## 2026-12-29T23:07:00+05:30 — owner review: CurioKids EP113 render needs visual rework

- Latest PR #72 preview run 52573759053 completed successfully on head `992041a678176d2877fc2b1d013d562c394b8ffa`; render job 162676114292 uploaded artifact 18169085115. Earlier refresh run 52573579004 was on head `effaf2b545d2953fd45496ba47ef14ca3cb6d0e4`.
- Owner reviewed the output and reported three release-blocking defects: long text touches/clips at screen edges; inventor photos are absent; visual difference from older videos is not noticeable. Do not accept this output as a successful visual upgrade.
- Diagnosis: current preview uses the custom text script + `script2episode.py`, which rebuilds the episode from emoji/label hints. It does not carry over the pinned Franklin/Volta/Faraday photo boards from the merged catalogue EP113 episode. QC's sampled OCR (2s frame sampling / 8s OCR) cannot establish no clipping; the report explicitly disclaims text-clipping, aesthetics, topic relevance, factual accuracy and narration-sync validation.
- Next: fix safe-area text layout with regression tests; wire pinned portraits into this exact preview path (with provenance/credit checks); implement a substantial but child-appropriate visual refresh; render same-topic before/after samples; then complete full visual, phone-size, editorial and audio-sync review.
- PR #72 and PR #68 remain draft/unmerged. No upload, schedule, publishing or production-default changes. PR #54 is already merged on 2026-12-24; older TODO text saying it remains open is stale.


## 2026-12-29T23:30:00+05:30 — CurioKids EP113 implementation checkpoint

Implemented on the PR #72 feature branch: structured PHOTO directive with pin/cue validation; Franklin, Volta and Faraday portrait metadata in the pilot script; width-bounded board text wrapping; unit tests; preview workflow path-filter updates. The normal dry-run pipeline prefetches pinned photos even with general STOCK search disabled. Exact-head CI and render evidence are pending. AInation #35 remains open for its separate 16:9, RAG layout, process-animation and actual Remotion comparison gates. No PR merge or publishing.


## 2026-12-29T23:53:00+05:30 — CurioKids code validation

PR #72 head `a932c5d295fb9c1935a528d412122cba8d25223c` passes all five code/validation workflows. Fresh EP113 render-only preview run 52578833988 is in progress; output inspection remains required before claiming portraits or text layout fixed.


## 2026-12-30T00:08:00+05:30 — EP113 process-led visual upgrade

PR #72 branch now supports cue-validated structured scene directives. The electricity script includes an animated 3-step magnet/current/light flow board, and the preview enables the existing topic-aware sunrise palette. Exact-head tests and a new render are pending. Previous render run 52578833988 predates these additions and is superseded.


## 2026-12-29T23:39:00+05:30 — timestamp correction

The latest CurioKids progress checkpoint stamped `2026-12-30T00:08+05:30` was dated one day too late. Its content remains valid; the correct local timestamp is approximately 2026-12-29T23:39+05:30.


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
