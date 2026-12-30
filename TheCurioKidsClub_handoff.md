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


| 2026-11-22 02:10 IST (20:40 UTC) | Curio | Built in one go at the owner's request ('finish all, one bundle at the end'): R2+R3 `pipeline/radar.py` + `topic-radar.yml` (YouTube suggestions with kid-subject filter and block-list, competition via Data API when a login/key allows, our own YT_SEARCH terms, comment requests without personal data; weekly issue), R6 `pipeline/selfcheck.py` (faster-whisper on ffmpeg-decoded audio, since PyAV broke faster-whisper's reader; tested 100 % / 19 %) and `pipeline/notify.py` (Telegram/Discord, no-op without secrets) wired into `daily.py` and all daily/weekly workflows (optional install step, failure alert step). Stock: `pin` for reviewed photos, retry on timeouts, TIMEOUT 40 s. R4 left out: captions.insert needs the youtube.force-ssl scope (new login = owner's decision). R5/R7/R8 need owner accounts/decisions. |
| 2026-11-22 03:10 IST (21:40 UTC) | Curio | Owner: fix the hook text overlap on the kids card. With the glass card (and not in long videos) the first board waits until 2.35 s and the hook (finish.py Hook style) is placed at y 440, inside the empty card; `episode_engine.HOOK_CARD` → `build/shots.json` `hook_in_card` → finish.py. Tested on ep081 (frames at 1.0 s and 2.6 s). |
| 2026-11-22 10:20 IST (04:50 UTC) | Curio | Owner asked for a realistic 3D child blinking; made `art_kids_v3` and then the merged `art_v3_both.ipynb` (owner ran it). Kids: 13 of 18 installed in assets/art (kf_*); rejected apple_brown and straw_bent (effect still missing), eyebrows (drop on the eye = wrong fact), brushing and wrinkly (bath-time child images). Picture boards replace one plain icon board in ep081 (Hindi still to come), ep094, ep095, ep082, ep090, ep091, ep109, ep083, ep111, ep112; ep105 skipped (its only icon board is about rice). |
| 2026-11-22 10:45 IST (05:15 UTC) | Curio | Owner: try removing or shortening the 'Welcome to' logo intro so viewers land straight in the content. Advised `SHORT_INTRO=off` (repo variable, Shorts only; the logo stays at the top of the frame all video, and the end card and links card stay), not moving it to the end (two end cards already). AInation daily-short.yml now reads SHORT_INTRO/SHORT_OUTRO too. |
| 2026-11-22 11:30 IST (06:00 UTC) | Curio | Owner: add the title/topic to the intro (the Shorts feed shows no thumbnail), then decided NO intro on Shorts. Shorts workflows: `INTRO: ${{ vars.SHORT_INTRO || 'off' }}`. Standing rule (owner): if an intro is ever used, it must show the topic: `bumpers.topic_from(ep, hindi)` (title without emoji / 'Fun Facts for Kids'; Hindi title for Hindi) drawn big in yellow with a dark outline at the top of the intro instead of 'Welcome to'; `daily.py` passes it to `bumpers.wrap(mp4, LONG, topic)`. Long videos keep their intro (now with the topic). The opening question hook is visible from frame 0 on both channels. |
| 2026-11-22 12:05 IST (06:35 UTC) | Curio | Owner: punchy fonts and colours on the intro slide. The intro topic is drawn like the thumbnails' headline: extruded 3D letters (dark depth + outline), glossy gradient face, -3° tilt, quick bounce-in (readable from frame 0); kids yellow-orange, AInation gold (blue vanished on its dark navy intro); Hindi drawn with depth + outline. Topic trimmed to the main question (`topic_from`: up to the first '?', else before a ':' / ' – ' subtitle). |
| 2026-11-22 12:40 IST (07:10 UTC) | Curio | Owner: add popper/sparkler effects to the kids intro, then 'poppers might not needed, just keep animated blasting sparklers'. Kids intro (`bumpers._blasts`): 7 firework-style sparkler bursts (flash, 60 glowing sparks with trails, gravity, flicker) at the frame edges, drawn BEHIND the title and logo so the words stay clean, plus twinkles around the topic. Poppers/confetti cones removed. Same bumpers.py in both repos (AInation intro unchanged). |
| 2026-11-22 12:40 IST (07:10 UTC) | Curio | Owner: put all variables in one file. New `CONFIGURATION.md` (root, same file in both repos): every repo variable with kids/AInation defaults and values, all secrets (required/optional), Run workflow boxes and schedules, per-episode fields, internal settings, planned-but-not-built variables. |
| 2026-11-22 13:10 IST (07:40 UTC) | Curio | Owner: no Telegram; wants WhatsApp alerts. `notify.py` (both repos) now also sends via the free CallMeBot WhatsApp API when `WHATSAPP_PHONE` + `WHATSAPP_APIKEY` secrets exist (key masked in logs, never breaks a run); workflows pass both secrets; setup in docs/RADAR_AND_ALERTS.md §3 and CONFIGURATION.md. |
| 2026-11-22 15:30 IST (10:00 UTC) | Curio | Owner chose voice pair B and an extra daily Spanish Short. Built R5: Spanish track in daily.py (`--lang es`, own queue rec['es'], cron 21:41 UTC, window 05:30-07:30 IST, `ES_SHORTS`), Kokoro Spanish voices, Spanish captions/boards/hook/thumbnail (¿POR QUÉ? sticker, ESPAÑOL badge), check_es validator, 81 es.json files (English lessons + rhymes/poems skipped). Playlists: English/Hindi -> 'curiokids', Spanish -> 'CurioKids_Spanish' (auto-created). WhatsApp alerts confirmed as text messages. See docs/SPANISH.md. |
| 2026-11-22 17:00 IST (11:30 UTC) | Curio | Owner: icons blinked between two pictures (AInation ep023 'Your preferences' ✅, and the end card's SHARE 📤). Cause: Fluent 3D icons were downloaded separately by each parallel render worker; a throttled worker fell back to the flat icon, and frames alternate between workers. Fix (icons3d.py + episode_engine.py, both repos): `icons3d.prefetch()` downloads every board icon + the end-card icons (UI_ICONS 🔔👍📤👆) once in the main process with retries; workers never download (`ICONS3D_NO_DOWNLOAD`), so every frame uses the same picture. Verified from an empty cache with 4 workers. Also: 'Send a test alert (WhatsApp)' run option; 'curiokids' playlist already exists (owner). |
| 2026-11-22 18:30 IST (13:00 UTC) | Curio | Owner: add Google Trends + YouTube trending to the radar. radar.py (both): `google_trends()` (public RSS, IN/US/MX), `youtube_trending()` (mostPopular charts, Education/Science(+Animals for kids), needs YT_API_KEY), strict channel fit (search term only, GENERIC words excluded, block list), `trend_angles()` = YouTube questions about the trend; weekly report sections + DAILY `--trends-only` check (07:17 IST) that opens a 'Trend alert' issue only for new fitting trends (7-day de-dup). Variables RADAR_TRENDS, RADAR_GEOS. WhatsApp: CallMeBot full; owner skips alerts for now (checks posting daily). |
| 2026-11-22 19:15 IST (13:45 UTC) | Curio | v3 bundles pushed (cadde1e). Owner's PC: repos at C:\Users\Ambuj\Documents\GitHub\The-CurioKids-Club and ...\AInation-studio; bundles downloaded to C:\Users\Ambuj\Downloads\Youtube <date>\. Push commands use Git Bash paths (/c/Users/Ambuj/...), zip path in quotes. Radar: clear message when the upload login can't read YouTube charts (needs YT_API_KEY). |
| 2026-11-22 20:30 IST (15:00 UTC) | Curio | Owner renewed both YT_REFRESH_TOKENs with youtube.force-ssl (OAuth Playground). Built R4: pipeline/subtitles.py (both) - after upload, caption tracks from timing.json (word-timed in the spoken language, line-timed for the other), localized titles/descriptions from es.json/hi.json; SUBS / SUBS_TRACKS; summary line 'Subtitles:'. Docs: SETUP/AUTOMATION_SETUP scope, CONFIGURATION, roadmap. Owner then asked for automatic trend Shorts (script + post, extra to the daily queue) - planning. |
| 2026-11-22 22:30 IST (17:00 UTC) | Curio | Owner: automatic Shorts from top searched topics, extra to the daily queue; choices: both channels, public automatically, 12:00-14:00 IST. Built pipeline/trend_short.py (both): first relevant topic (Google Trends → YouTube trending → radar demand), Wikipedia facts (title must name the subject), Ollama qwen2.5:7b writes scripts/README format, trim + closing line in code, checks = script2episode + block list + numbers-in-source + per-line contradiction check; failed topic → next (max 4). Workflow: Ollama install + model cache, cron kids 06:11 UTC / AInation 06:23 UTC, actions 'Trend Short (auto topic)' + dry run; daily.py keeps trend_topic; radar counts custom titles as covered. AInation TREND_SHORTS defaults off: shared 10k API quota -> needs its own Google Cloud project (docs/TREND_SHORTS.md). Tested locally: supermoon passed; cats-knead dropped by the checker. |
| 2026-11-23 00:30 IST (2026-11-22 19:00 UTC) | Curio | Owner feedback on the trend Short: (1) 'grass' showed 🌿 branch → keyword picture table in script2episode.EMOJI (grass 🌾, nest 🪺, milk 🥛, paw 🐾, hug, love...) + trend_short.fix_pictures + prompt rule; w_grass icon wanted for the next Kaggle run. (2) empty card while waiting for a cue word → BOARD_BRIDGE: a board stays until the next board's first element appears (episode_engine). (3) set slid toward the speaker → CAM_STYLE=steady (kids default): fixed frame, half-strength punch zoom, no wobble; speaker = golden floor spotlight + 3.5% step forward (kit2d.speaking/speaker_glow). Stills approved ('go ahead'). AInation unchanged (owner didn't decide). |
| 2026-11-23 01:30 IST (2026-11-22 20:00 UTC) | Curio | Owner's trend-Short dry run failed: icon '🦸\u200d♂️' (combined/ZWJ emoji). Fix: script2episode.plain_emoji (both repos; every script), trend_short runs the full convert+episode check in its retry loop + plain emoji in fix_pictures + prompt rule. Validated everything on main: kids 99 queued (+hi/es) / 8 long / 31 library / 4 scripts, AInation 47 / 8 / 26 scripts: all OK (TEMPLATE.txt is a template); no ZWJ emoji anywhere; no invalid/qc_failed records. Notes: scripts/README.md, docs/TREND_SHORTS.md troubleshooting. |
| 2026-11-23 02:15 IST (2026-11-22 20:45 UTC) | Curio | Owner asked for an architecture/sequence explainer for non-technical people: docs/HOW_IT_WORKS.md (both repos; 6 Mermaid diagrams checked with the Mermaid library: big picture, daily timeline, topic sources, Short sequence, trend Short flow, learning loop) + a private presentation page (claude.ai artifact). Also: trend facts lookup now scores Wikipedia articles by title match across Simple + English (fixed 'Shipping Forecast' / thin Simple articles). |
| 2026-11-23 03:15 IST (2026-11-22 21:45 UTC) | Curio | Built A (growth brief -> topic picking): pipeline/growth_signal.py (both) scores title words + subject groups from the analytics CSV (engaged views + avg % viewed ranks); radar report column 'Our channel' + section 'What works on our channel', opportunity × (1+boost); trend_short evergreen candidates ranked demand × (1+boost); topic-radar.yml downloads the latest analytics (actions: read). Tested on sample data. Owner: trend Short dry run on GitHub passed; YT refresh tokens updated. |
| 2026-11-23 05:00 IST (2026-11-22 23:30 UTC) | Curio | Shared docs only: AInation now also uses the steady camera; separate Google projects confirmed (AInation trend Shorts on). |
| 2026-11-23 07:15 IST (01:45 UTC) | Curio | Owner: focus B + G, explain E; more languages only if data shows the audience. Built: (1) audience by country in analytics (+ growth brief), and Spanish/trend Shorts now mapped in analytics (were 'unknown'); (2) B weekly Kaggle art run: art_queue.py (missing icons/pictures for the next 7 days + wanted w_grass), tools/kaggle/auto/art_auto.py (FLUX 4-bit + rembg on Kaggle), art_install.py (checks, keeps best of 2, never overwrites), weekly-art.yml (Fri 22:13 UTC when ART_WEEKLY=on; review via Artifacts unless ART_AUTO_COMMIT=on); 'grass' switches to house:w_grass once it exists. Owner added KAGGLE secrets in both repos. (3) G: TREND_CHECK_MODEL for a hybrid (14B writes, 7B checks); 14B timing: ~3 min to write + ~45-80 s per checked line on CPU here. (4) AInation BOARD_BRIDGE. (5) docs/PLATFORMS.md (E: Threads, Pinterest, LinkedIn, Bluesky advice). |
| 2026-11-23 08:30 IST (03:00 UTC) | Curio | Owner chose option 2 (private 'core' repos + public runner repos; runs stay free) as a PLAN to execute later: docs/PRIVATE_CODE_PLAN.md. Also planned: Pinterest for kids (docs/PINTEREST_PLAN.md). Task list: docs/TODO.md. Added LICENSE (All rights reserved) + README notice. 14B trend model tested: slower (7m43s) and not better -> keep 7B (docs). |
| 2026-11-23 09:15 IST (03:45 UTC) | Curio | Owner asked whether the MD files are up to date: added a ▶ CURRENT STATE snapshot at the top of CONVERSATION.md (old 'Open items' section marked superseded) and refreshed docs/HOW_IT_WORKS.md (art run, country data, topic ranking, spotlight) + the presentation page. |

| 2026-11-25 | The CurioKids Club | Owner approved a channel-specific YouTube growth roadmap. Added `docs/GROWTH_ROADMAP.md`; linked it from `docs/GROWTH_ENGINE.md`; added shared analytics/content-intelligence tasks and channel-specific actions to `docs/TODO.md`; recorded status in `PROGRESS.md` and `CONVERSATION.md`. Documentation only on `docs/channel-growth-roadmap-2026-11`; analytics implementation and baseline validation remain pending. No workflow, publishing, schedule, credential or episode-state changes. |

## 2026-12-16 — Publishing schedule change

Owner instruction: all future CurioKids YouTube Shorts and videos should be scheduled for **03:00 IST (UTC+5:30)**. Changes were committed directly to `main`:

- Standard English/Hindi Shorts, Spanish Shorts, automatic trend Shorts and weekly long-form videos now use the fixed 03:00 IST slot.
- Workflows use a 03:00–03:05 window; `pipeline/daily.py` treats the end boundary as exclusive so the only slot is exactly 03:00.
- Weekly long-form rendering moved to Friday 18:00 IST so Saturday's 03:00 publication date is preserved.
- Added regression tests at `tests/test_publish_schedule.py`.
- Updated README, setup/configuration, trend and channel reference docs.
- Existing YouTube scheduled videos were not modified. Manual “publish now” remains an explicit override.
- Pending: run CI/tests and verify the first real scheduled upload appears in YouTube Studio at 03:00 IST.

- CI verification: [publish schedule tests run #1](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49842424719) completed successfully; syntax check and all schedule regression tests passed. The first real scheduled upload remains the final operational check.

| 2026-12-16 | Curio | Wired the detailed YouTube Analytics report writer into the successful collection path; expanded reports with traffic source and device breakdowns; corrected audience-retention metrics to the documented API pair; made retention request limit configurable; clarified country query scope and report availability; added main-flow regression test. Code and docs committed directly to main. Analytics Actions run #118 (49850823947) is pending; verify tests and inspect live artifact before marking complete. Read-only: no upload/schedule/publish/state changes. |

| 2026-12-16 | Curio | Follow-up analytics run #120 succeeded. 23 tests passed; read-only collection returned 75 rows for 2026-11-16..2026-12-13; growth brief 98.7% mapped; detailed JSON/MD included in artifact #17024692698. First live run #118 exposed a combined daily-query HTTP 400; split playback/subscriber/uniques into separate requests and added regression coverage. Artifact #120's actual detailed JSON/MD still needs inspection (data-analysis availability currently limited). No uploads, schedules or AInation changes. |


| 2026-12-16 | Curio | Added optional YouTube Reporting API bulk reach and demographics jobs to analytics collector. Jobs provision/reuse channel reach basic (thumbnail impressions/CTR) and channel demographics reports; daily CSVs are retained and normalized JSON is written. Reporting API is asynchronous: initial run may only create jobs; verify later artifacts after up to 24h. Remaining Studio-only/manual export metrics: Shorts viewed-vs-swiped, audience-online heatmap and new/casual/regular viewer segments. Commit c183d4c includes Pacific-time report-day filtering. |


| 2026-12-16 | Curio | Reviewed Analytics workflow #123 logs: all 23 tests passed, 75 video rows collected for 2026-11-16..2026-12-13 and growth metadata coverage was 98.7%. Reach and demographics Reporting API jobs exist but returned no daily files/rows yet. Added local Studio CSV/JSON importer for Shorts viewed-vs-swiped, viewer segments and audience-online heatmap, integrated via optional \`STUDIO_EXPORT_DIR\`, with regression tests. Latest importer commits still need CI. Actual Studio exports still need to be supplied; raw audience exports should remain local/private. Artifact #123 ZIP was downloaded but detailed content inspection remains pending. No publishing/schedule changes. |


| 2026-12-16 | Curio | Studio importer unit tests passed in Actions run #124 (26 total). Added one more collector-level integration regression test after #124; final Actions run #126 succeeded with 27 tests, including the collector-level Studio import test. Current live Reporting API reach/demographic jobs still have no daily rows. The local importer is code-complete but cannot contain actual channel Studio values until exports are provided. |

| 2026-12-16 | Curio | Integrated collector run #125 succeeded on commit 83554b0; 26 tests passed, live analytics returned 75 rows and growth brief completed. Reach and demographics reports still have zero daily files/rows. Added an additional test for the collector's optional \`--studio-export-dir\` integration; final run #126 was queued at last check. |


| 2026-12-16 | Curio | Final analytics/importer validation run #126 succeeded: 27 tests passed, including the collector-level Studio import integration test. Live collection returned 75 video rows (2026-11-16..2026-12-13), growth brief generated at 98.7% metadata coverage, and artifact #126 (ID 17028510971) was uploaded. Reach/demographics bulk jobs still returned zero report files/rows. No Studio exports were supplied, so viewed-vs-swiped, audience heatmap and new/casual/regular viewer values remain pending actual channel exports. Detailed ZIP content review remains outstanding. |


| 2026-12-24 | Curio | New branch `feature/kids-inventions-mixed-queue`. Audited all 99 existing `episodes/*/episode.json` files against `episodes/state.json`: 28 current catalogue episodes are uploaded, 71 remain ready/unpublished (ep001 is a stale uploaded state record with no current episode file). Added 22 ready episodes ep113–ep134: electricity discovery (careful: not invented), practical light bulb contributors, telephone, Wright brothers, Nikola Tesla, James Watt's steam-engine improvements, A.P.J. Abdul Kalam, handheld mobile phone, AI history (no single inventor), printing press (Asia printing predates Gutenberg), unknown wheel inventor, Louis Braille, Marie Curie, Garrett Morgan/traffic signals, solar panels, bridges, water treatment, seat belts, compass, recycling, GPS and password safety. The main English/Hindi/Spanish Shorts picker and weekly art planner now share `pipeline/episode_queue.py`, a stable seeded FNV-1a shuffle; 121 ready episodes are in the snapshot and 93 are pending English releases (71 existing + 22 new). Added `pipeline/shuffle_episode_queue.py`, `episodes/queue_order.json`, `episodes/QUEUE.md`, updated `TOPICS.md`/`episodes/README.md`, and `tests/test_episode_queue.py`. Implementation commits: `1281cc1`, `89335b4`, `36232e6`, `89869a4`, `76849d0`, `577c69d`, `f77341e`. Still pending: confirm GitHub CI, run `pipeline/validate_episode.py` across all episodes, safe render-only dry run and inspect one new episode. No production publishing was triggered; do not merge until validation/review pass. |


| 2026-12-24 | Curio | CI follow-up: fixed `daily.py` package/script import fallback. Latest tested PR head `cfdbf5e628bd2fbcd2c6fe57b0c090ccfe9aa8da` passed publish-schedule tests, episode/queue validation (all episode JSONs), Python compilation, repository unit tests, visual scene checks, automatic visual planner checks and growth tests. Verified 121 ready episode IDs in the stable FNV-1a snapshot; 28 existing uploads, 71 existing pending and 22 new episodes = 93 pending English releases. PR #54 remains draft/open and unmerged. Only remaining pre-merge check is a safe render-only dry run and human review of a new episode; no production publish was run. |


| 2026-12-24 | Curio | Audited branch folder layout and queue: 121/121 episode JSON files in `episodes/epNNN-slug/episode.json`, no duplicate IDs/misplaced JSON. Queue has 121 unique IDs and matches seeded FNV-1a order exactly; 28 current catalogue uploads, 93 pending. `ep001` is stale state only, no folder. Added explicit UTF-8 encoding to episode JSON loads in `pipeline/episode_engine.py` and `pipeline/tts.py`. CI on earlier implementation commit passed validator, publishing schedule, scene, visual planner and growth checks; these two UTF-8 changes are newer and need CI confirmation. Render-only dry run is still not done, so do not claim actual Noto emoji glyph/audio playback was verified. New 22 episodes currently English only; Hindi/Spanish translations still pending. |


| 2026-12-24 | Curio | Visual follow-up on invention episodes: ep113 now has pinned historical portrait boards for Benjamin Franklin, Alessandro Volta and Michael Faraday; ep114 has Joseph Swan, Thomas Edison and Lewis Latimer. `pipeline/stock.py` allows only explicitly pinned photo boards while `STOCK=off`, preserving the no-general-stock-search rule and avoiding fallback to a random replacement face. Original CC0 SVG illustrations for an LED bulb and carbon filament are committed under `assets/img/cc-0/Custom/CurioKids/`, indexed, and wired into ep114 with project-specific credit handling. Still pending: render-only validation of all portrait downloads/credits and the committed SVG illustrations, then inspect new MP4s and thumbnails. No upload/publish/merge performed. PR #54 remains open and unmerged.


| 2026-12-24 | Curio | Documentation refresh and verification checkpoint: rechecked ep113/ep114 JSON (six pinned portrait boards with source/creator/licence/landing metadata and aligned cues), both original SVG assets, image-index entries, and ep114 references to the LED and carbon-filament artwork. PR #54 remains open/unmerged at 934855ff69888c588b4d6859906c68e683eb4deb. Important operational caveat: Actions run #51546590841 is still in progress; job is named `render-and-upload` and step “Render, QC, upload” is combined, so do not call it render-only. Inspect run inputs, final logs, resulting artifacts/state and any upload outcome before dispatching anything else. Remaining: visually inspect resulting MP4s/thumbnails, verify all portrait files and generated credits, then decide PR readiness. No merge performed by this docs update. |

| 2026-12-24T14:13:28+05:30 | Curio | Documentation governance update: adopted a project-wide rule for timestamped documentation changes. All progress, TODO and handoff updates must use full ISO 8601 timestamps with the +05:30 timezone; retain earlier history as append-only; update task status and its dated note together; fetch latest file SHAs before edits and refetch/reapply on conflicts; keep all three tracking documents aligned in the same commit. This policy was appended to PROGRESS.md, docs/TODO.md and this handoff. Existing history was preserved. |


## 2026-12-24 16:33 IST (11:03 UTC) — CurioKids Visual Quality Upgrade handoff

Owner confirmed PR #57 has been merged and requested a phased plan for the ep049 visual-review findings. The detailed roadmap/task IDs are in root plan.md; status is in progress.md.

### Baseline
- Visual validation run: https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/51571253419
- Artifact: curio-kids-short-222 (Actions retention through 2027-01-07).
- Source branch: modern-visual-engine-latest.
- Source SHA: 2995ab3de7d1740df3ada8a234d9a0d52e51cd62.
- Run completed with render/QC and artifact upload successful. This is not equivalent to human visual approval.

### Findings to fix
1. Ghost/invalid third shape card and incorrect 0-corners placeholder.
2. Unintended empty teaching boards/visual gaps during narration.
3. Repetitive presenter pose and limited interaction with learning objects.
4. Inconsistent mix of 3D classroom, 2D presenter and flat vector teaching graphics.
5. Teaching objects mostly appear as static/revealed cards rather than demonstrating concepts through motion.
6. Recap should assemble from earlier visual elements.
7. CTA should not overlap or compete with the final learning question.

### Execution order
- Phase 0: verify merged main and inventory renderer, scene planner, board schema, asset pipeline and QC.
- Phase 1: fix visual correctness, empty boards, safe areas, collisions and CTA timing.
- Phase 2: establish coherent art direction and reusable scene layouts.
- Phase 3: implement reusable narration-synchronized animation and presenter interaction.
- Phase 4: improve hooks, demonstrations, quiz/pause/reveal and recap storytelling.
- Phase 5: run EN/HI/ES and representative-episode regressions; inspect actual MP4s before rollout.

### Guardrails
- Fix shared engine components rather than hardcoding ep049-only behavior where possible.
- Keep deterministic fallbacks and feature flags while new systems are validated.
- Preserve CurioKids character identity; do not import AInation visual styling.
- No paid APIs/models or publishing/schedule/queue changes without explicit approval.
- Every documentation update must carry an explicit timestamp with timezone and record SHAs, run IDs, artifacts, validation and remaining tasks.

### Current state
Documentation roadmap only; no production code or episode content has been modified. Next engineering task is VQ-00.1: verify the merged main SHA and confirm the PR #57 changes are present on main, then inventory relevant renderer paths.
## Documentation and implementation workflow (2026-12-24T18:18:00+05:30)

- Keep the canonical project plan, progress log and handoff documentation on `main` as the single source of truth. Do not maintain competing copies of these tracking documents on feature branches or in parallel PRs.
- Whenever work progresses (task start, investigation finding, implementation milestone, validation result, blocker, decision or handoff), update the relevant documentation immediately; do not wait for the owner to request a documentation refresh.
- Make documentation-only updates directly on `main`. Keep code, tests, workflow changes and other implementation work on a dedicated task/feature branch and its PR. Do not mix implementation changes into the documentation commit.
- Before every documentation write, fetch the latest `main` version and its current file SHA. Append a clearly timestamped entry using full ISO 8601 with timezone (IST, `+05:30`; include UTC when useful). Preserve historical entries; do not replace them with stale local copies.
- Update the plan/task status, progress log and handoff together when a milestone changes shared project state. Include task ID, timestamp, implementation branch/PR, relevant commit SHA, CI/workflow run and artifact links, validation performed, outstanding checks and next action as applicable.
- If a concurrent PR or main-branch update changes a document, refetch the latest content and reapply the new timestamped entry; never force-push or overwrite another update to resolve a documentation conflict.
- A feature PR may link to the canonical docs on `main`, but should not carry a competing edited copy of those tracking documents. Update documentation on `main` independently of whether the implementation PR is merged; clearly mark implementation as pending/unmerged until verified.


## 2026-12-25T14:48:00+05:30 — CKC-XMAS-001 Christmas episode handoff
- **Script:** [what-is-christmas-santa-kindness.txt](https://github.com/ambujkhanna/The-CurioKids-Club/blob/main/scripts/what-is-christmas-santa-kindness.txt)
- **Commit:** `f248aa0e0c59c31513588a0d3ae64eec894da83f` on `main`.
- **Content:** explains Christmas as a Christian celebration commemorating Jesus' birth while acknowledging varied family traditions; presents Saint Nicholas as a historical inspiration for the Santa Claus tradition; closes on kindness, sharing and helping others.
- **Localization:** English + full Hindi line pairs included. Current custom workflow documentation lists only `en` and `hi`; Russian and Mexican Spanish are not presently available in this workflow. Do not silently label the episode multilingual beyond EN/HI.
- **Execution status:** file committed only. No Actions workflow was dispatched, no dry-run artifact exists, and no publishing was initiated. GitHub connection exposed no workflow-dispatch action in this session.
- **Next operator steps:** in GitHub Actions → Daily Curio Kids Short, run the script path above as EN dry-run; review output; repeat as HI dry-run; only then choose a publishing action. Check the resulting run summary and platform links.
- Timestamp: 2026-12-25T14:48:00+05:30.


## 2026-12-25T16:05:00+05:30 — CKC-XMAS-001 Spanish run handoff
- **Run:** [51767430515](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/51767430515), job `160036605312`.
- **Branch/SHA:** `modern-visual-engine-latest` / `6f83ba0c69baee235c53f66d21fb3c039bc50b8f`.
- **Inputs:** `LANG_IN=es`; `SCRIPT_IN=scripts/scripts/what-is-christmas-santa-kindness.txt`.
- **Failure:** `Episode file invalid - not rendering: ['no es.json (Spanish version) for this episode']`. The script was found and episode ID resolved, but localization validation halted before rendering.
- **Code finding:** `pipeline/script2episode.py` only handles `HI:` dialogue translations and writes `hi.json`; it has no `ES:` parsing or `es.json` generation. This confirms the existing custom-script converter limitation.
- **Outcome:** no render, MP4 artifact, upload or publish. Setup steps passing do not imply video generation.
- **Next:** implement Spanish metadata/dialogue/board localization generation and validation in a dedicated feature branch, add regression tests and update the script guide. Then run Spanish dry-run, inspect the resulting MP4 and only publish after explicit review/approval.


## 2026-12-25T15:43:53+05:30 — Spanish custom-script fix handoff
- **PR:** https://github.com/ambujkhanna/The-CurioKids-Club/pull/69
- **Branch:** `fix/spanish-custom-script-christmas` (pushed; not merged).
- **Code:** `pipeline/script2episode.py` now parses `ES:` and Spanish metadata, writes `es.json`, localizes board labels/cues while retaining board structure/icons, and invokes `check_es()`.
- **Episode:** Christmas/Santa script now includes `TITLE_ES` and 12 Spanish dialogue translations alongside EN/HI.
- **Checks:** GitHub commit status currently pending with no checks reported. Static schema review only; converter execution and render have not yet been verified.
- **Next:** inspect PR checks; fix failures; run Spanish dry-run, verify `es.json` and MP4, review visuals/audio/captions, then publish only through the user's chosen workflow action. Do not merge without explicit approval.


## 2026-12-25T15:44:26+05:30 — Spanish cue matching refinement
- Follow-up correction on PR #69: Spanish board cue tokenization now recognizes full Unicode Spanish words (including accents), rather than relying on an ASCII-only token pattern.
- PR branch head: `73646dcac7beeb71a7aac26bd13c49302c3d396d`. Re-checks for this newest head have not yet appeared; previous `planner-checks` passed and `test` was still running on the preceding head.
- Render/MP4, visual review, upload and publish remain unverified.


## 2026-12-25T15:49:00+05:30 — CurioKids watch-time and discovery handoff
- Canonical plan: [docs/GROWTH_ROADMAP.md](docs/GROWTH_ROADMAP.md), new section “Watch-time, discovery and family-audience growth expansion”.
- Canonical next task: audit the existing script planner/template and pilot an advisory search-intent + retention checklist on one unpublished, child-safe episode.
- Required frameworks: B.O.R.E. and H.V.C.; P.A.S. only for a genuine child-relevant problem; seamless loop only when natural, accurate and still gives a complete ending.
- Discovery: answer natural child/parent questions in the spoken lesson and on-screen text. Water-cycle examples include “Where does rain come from?”, “How does the water cycle work?”, “Water cycle for kids” and “Why does it rain?”. Generate relevant phrases per topic; do not keyword-stuff.
- Add first-frame/silent 3-second clarity, simple open loop, escalating cause/effect visuals, concise factual payoff, phone-size packaging/captions and clean native platform exports.
- Made for Kids guardrail: do not use child-directed comment/pinned-comment/DM prompts, request personal details or push children off-platform. Prefer parent-facing description/profile links or related educational content only where allowed.
- Keep Mia, Leo and Dad; preserve the approved English/Hindi/Spanish strategy. No new language, visual identity change or production setting change is authorized.
- Measure Shorts and long-form separately, by language/topic/age cohort. Do not infer Stayed-to-watch from engaged views or use generic 70% targets as guarantees.
- No implementation, publishing, schedule, metadata, credential or live channel changes were made. Owner approval remains required for production changes.
- Timestamp: 2026-12-25T15:49:00+05:30.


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


## 2026-12-25T17:35:29+05:30 — visual baseline review and growth pilot handoff
- CurioKids Phase 1 PR #68 exact-head CI and five-episode render matrix run 51779035232 passed. MP4/contact-sheet review completed for EP012/027/050/066/070. The EP050/EP070 OCR edge warnings were inspected at full resolution and are false positives (“aaa”/“LOW.”), not clipped text. EP070 Blender story assets are present in its artifact.
- AInation PR #68 exact-head CI and five-episode render matrix run 51779032043 passed. Contact-sheet review completed for EP004/035/049/069/089; technical content is often too small relative to hosts, some opening boards are blank, and EP089 code/proof boards are dense. Detailed playback/audio sync review remains open.
- New task from main: audit the script planner/template and choose one unpublished pilot. Reviewed CurioKids visual_planner.py and script2episode.py; selected EP113 (Who Discovered Electricity?) as the English-first pilot candidate. Current script has a child-directed comment-section CTA; remove it before any pilot render/release.
- Draft PR #72: https://github.com/ambujkhanna/The-CurioKids-Club/pull/72. Advisory audit/tests and topic-specific search-intent/measurement brief added. Growth engine unit-test run 51782066231 passed. PR remains unmerged; no script/queue/metadata/live channel state or publishing behavior changed.
- Next: revise EP113 pilot script on a feature branch, add natural search-intent phrasing and B.O.R.E./H.V.C. structure, render only, inspect at phone size, then prepare matched-cohort measurement plan. Keep all publishing and rollout gates owner-controlled.


## 2026-12-25T17:40:18+05:30 — EP113 pilot script/render handoff
- PR #72 now carries scripts/growth-pilot-ep113-electricity.txt, a PR-triggered render-only preview workflow, and audit JSON output alongside the script-quality audit/tests and pilot brief.
- Updated the shared script template/guide to remove the old comment-section prompt. The pilot uses natural topic phrases in title/description/tags and narration; search phrases remain semantic candidates, not volume-verified rankings.
- Script parser validation passed. Initial render-only run 51782543976 is still in the rendering step; inspect the eventual MP4/contact sheet and QC/audit JSON before acceptance. Final exact-head checks and preview rerun are pending.
- Do not upload, schedule, publish or change the release queue. No merge performed.


## 2026-12-25T18:08:00+05:30 — EP113 preview QC repair and AI enhancement handoff review
- The first EP113 render itself succeeded and uploaded artifact 17847662324, but QC failed because the new pilot branch referenced `pipeline/visual_qc.py` without including it. This is now fixed by adding the same QC module already present in the Phase 1 branch; new exact-head preview run 51786543755 is running.
- New run adds the advisory growth audit and sampled-frame/OCR QC before artifact upload. Await its result and inspect the actual MP4 plus both JSON reports.
- Read merged `docs/AI_PRODUCTION_ENHANCEMENT_PLAN.md` and `docs/AI_PRODUCTION_ENHANCEMENT_HANDOFF.md` from PR #73. Recommended next package, when owner chooses: WP0.1 read-only inventory across both repositories; then WP0.2 licence/dependency/security register and WP0.5 acceptance rubric. No package selected or started.
- Confirmed constraints: MiniMax excluded; local-first/free-first; no paid/cloud use, model downloads/installs, voice-data transfer, production defaults or publishing changes without approval. Intel Arc 140T's reported 16 GB graphics memory still needs dedicated/shared verification.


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
