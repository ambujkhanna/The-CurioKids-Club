# The CurioKids Club — End-to-End Channel Improvement Plan

**Created:** 2026-12-09  
**Repository:** `ambujkhanna/The-CurioKids-Club`  
**Baseline:** `main` = `ba87149bb31cf2526b03ee10ea212794085bb042`  
**Planning branch:** `docs/curiokids-end-to-end-plan-2026-12`  
**Purpose:** One ordered, channel-specific plan covering the content, visual storytelling, captions, characters, production quality, growth and operational work discussed with the owner.

> CurioKids is independent from AInation Studio. Do not import AInation's Dad–Teen cast, studio presentation, typography system or professional engineering tone. Preserve CurioKids' Mia, Leo and Dad, its existing playroom/living-room/board identity and child-friendly storytelling.

## 1. Destination: what “achieved” means

### Channel identity
- **Audience:** children and families; educational stories plus entertainment.
- **Characters:** Mia (big sister), Leo (little brother), Dad. Preserve their existing 2D character designs, voices, proportions and personalities.
- **Visual identity:** established CurioKids playroom/living-room/board composition, existing backgrounds and approved HD art; modern, colourful and clear, but not over-detailed or visually noisy.
- **Languages:** retain the established English/Hindi/Spanish library and the owner-approved country/language strategy. Do not add Tamil, Telugu or Bengali. Do not expand languages without audience evidence and owner approval.
- **Production constraints:** free/open-source or already-approved assets and tools; no paid API or per-run generative model. Preserve existing voices, font assets, thumbnail language badges and channel branding unless explicitly approved.

### Definition of done
CurioKids is materially upgraded when:
1. A child can follow a story through visible actions, not just dialogue plus a decorative icon or changing static background.
2. Mia, Leo and Dad participate naturally in the explanation and interact with the teaching objects/board while retaining their current look.
3. A process topic (e.g. seed-to-plant) visibly progresses through meaningful states with continuity and cause/effect; no floating tree, isolated icons or repetitive generic green-field scene.
4. Educational boards and visual scenes are clear, age-appropriate, phone-readable and factually correct.
5. On-screen dialogue captions have friendly varied typography and restrained keyword emphasis synchronized to speech; this is separate from YouTube SRT tracks.
6. Existing English/Hindi/Spanish scripts and old episodes continue to render safely when no new metadata is supplied.
7. A representative MP4 is reviewed frame-by-frame and by full playback before rollout.
8. Production, language routing, upload privacy, episode state, costs and child-audience compliance are not changed accidentally.

## 2. Verified starting point and constraints

### Main branch and current implementation
- Main SHA audited: `ba87149bb31cf2526b03ee10ea212794085bb042`.
- The production pipeline already includes TTS, Skia frame rendering, FFmpeg finishing, QC, YouTube upload, Facebook/Instagram distribution, analytics/growth, topic radar, weekly art and thumbnail tooling.
- `pipeline/episode_engine.py` builds timed frames, renders the existing cast/room/board and registers predefined board/scene builders. It already supports character acting, camera/board composition, background selection and board cue timing.
- `pipeline/scenes.py` includes predefined animated families such as lifecycle, flow, transform, water_cycle and plant_growth. These are useful foundations, but are still template-specific scene builders rather than a general persistent-object story engine.
- `pipeline/visual_planner.py` is a deterministic regex/keyword planner. It currently selects a small number of topic-specific boards (road, water cycle, plant growth, tokenization, flow) or a generic fallback; it does not understand a full narrative or author a multi-beat storyboard.
- `pipeline/script2episode.py` converts the existing dialogue-and-picture-hint format. Manual hints have priority; the planner is an automatic fallback. Existing script format should remain backward compatible.
- `pipeline/finish.py` currently creates ASS captions with fixed Lilita One styling, speaker colour and per-word emphasis. It needs a deliberate phrase-level visual design rather than more aggressive karaoke highlighting.
- `pipeline/subtitles.py` creates YouTube caption tracks (SRT). Do not confuse or replace these with the on-screen dialogue overlay.
- `docs/HD_ART.md` records existing approved backgrounds/picture boards and the user's preference for 2D characters with soft 3D/clay-style backgrounds/art. Kids uses its HD art; AInation's visual identity is different.
- `docs/ANIMATED_SCENES.md` documents current scene types, cue words and icon system. The scene rule says use animation for change/process/journey/cycle and static boards for facts/tips/rules.

### Branches and pending PRs
- PR #29 (open) is documentation-only for kinetic transcript styling. Its CurioKids plan preserves Leo/Mia/Dad, friendly rounded typography, one or two learning-word highlights, spoken timing, safe margins and fallback for old scripts. No renderer implementation is included.
- PR #13 growth/analytics is open and significantly diverged from main (the PR body says 29 commits behind with conflicts); do not merge as-is.
- PR #12 language title badges is open; the owner previously said the language-badge changes were merged, so verify actual main behaviour and branch uniqueness before any cleanup. Do not reapply or overwrite blindly.
- PR #9 growth roadmap is open and may overlap PR #13; reconcile independently.
- `feature/modern-visual-engine` is an older branch flagged for archive/delete decision; inspect unique commits before cleanup.
- Do not assume a CI pass proves visual quality. No current render artifact was inspected in this repository audit.

### Important audience-setting review
- The old roadmap records `MADE_FOR_KIDS=false` as an owner decision made for reach. The channel's child-directed subject matter, child characters and educational entertainment make audience classification a compliance-sensitive decision.
- **Do not silently change the live setting in code or upload metadata.** Add a high-priority owner review of YouTube's current audience guidance and classify each video/channel accurately based on intended audience and content, not growth benefits. If uncertain, seek qualified legal advice. Reach is not a valid reason to misclassify.
- Keep `containsSyntheticMedia: true` default unless owner explicitly decides otherwise after reviewing current platform requirements.
- Uploads remain Private pending the YouTube API audit; owner publishes/schedules in Studio.

## 3. Execution order and phase gates

## Phase 0 — Reconcile strategy and repository source of truth (P0)

- [ ] Treat this plan and the current main code as the active CurioKids execution backlog; mark old roadmap snapshots as historical without deleting project history.
- [ ] Review `docs/PROJECT_ROADMAP_FOR_AI_AGENTS.md`, `docs/CHANNELS_REFERENCE.md`, `TheCurioKidsClub_handoff.md`, `PROGRESS.md`, `docs/TODO.md`, `scripts/README.md`, `SCRIPT_GUIDE_kids.md` and current workflows together. Resolve stale/conflicting claims with verified code.
- [ ] Update `PLAN.md` if present/current, `PROGRESS.md`, handoff, `docs/TODO.md` and `docs/CHANNELS_REFERENCE.md` changelog when milestones are delivered.
- [ ] Inventory current episode libraries, long videos, scripts, languages and approved assets. Classify retain / improve visuals / rewrite / combine / retire. Do not bulk rewrite.
- [ ] Confirm the actual main-branch language badges, topic banners, character styles, background defaults, approved asset manifest and thumbnail outputs before changing them.
- [ ] Owner review: confirm correct Made for Kids audience designation against current YouTube policy; document the decision and ensure all upload paths consistently reflect it. Do not optimize reach by misclassification.
- [ ] Keep English/Hindi/Spanish strategy and country-led language priorities. No additional languages until analytics support them and the owner approves.

**Exit gate:** current verified channel playbook and asset inventory; compliance review explicitly recorded; no live setting changed without owner approval.

## Phase 1 — Define CurioKids storytelling language (P0/P1)

**Creative target:** a story that unfolds through meaningful visual actions inside the existing CurioKids world.

Reference-inspired behaviours:
- Reveal objects progressively; let them remain visible as the explanation grows.
- Use simple black/clean outlines with CurioKids-friendly colour accents where appropriate, but retain the existing channel background and board composition.
- Let characters point, react, ask, demonstrate and interact with objects.
- Draw, highlight, connect, transform, compare and reveal cause/effect.
- Avoid replacing the entire scene with a generic background; the environment is supporting context, not the story itself.
- Do not create elaborate AI images for every frame. Prefer reusable vector/Skia drawings and a small number of approved static assets.

Tasks:
- [ ] Define a CurioKids visual storyboard schema separate from AInation's professional technical diagram style.
- [ ] Model beats, persistent object IDs, anchors/coordinates, layers, object state, character interactions, cue words/timing and action sequences.
- [ ] Support child-friendly actions: appear/draw, grow, open, split, move, connect, highlight, transform, compare, react, hide/reveal and repeat.
- [ ] Preserve character/board/background geometry and keep all visual action inside approved safe areas.
- [ ] Define age-appropriate motion: clear anticipation and reveal, smooth pacing, no flashing, no excessive bouncing or rapid cuts.
- [ ] Define how a character points to an object or reacts without covering labels, faces or the teaching action.
- [ ] Add storyboard validation for missing cue words, duplicate IDs, off-board coordinates, overlap, object jumps and timing gaps.
- [ ] Use actual script meaning to select actions; avoid relying only on keyword matches.
- [ ] Keep the deterministic planner as a safe fallback, but introduce richer manual/storyboard authoring before attempting a general semantic AI planner.

**Exit gate:** one storyboard for a complete seed-to-plant explanation is approved before implementation expands.

## Phase 2 — CurioKids visual storytelling engine (P1)

Build in small vertical slices using the current Skia renderer and scene system:
- [ ] Audit existing `plant_growth`, `lifecycle`, `flow`, `transform`, `water_cycle`, diagrams and 3D icon builders; reuse what works rather than duplicate.
- [ ] Improve scene primitives to support persistent objects and incremental state changes instead of swapping one hero icon for another.
- [ ] Add vector/Skia assets for soil cross-section, seed coat, root, shoot, leaves, water, sunlight, pot/ground and surrounding environment.
- [ ] Implement clear ground/soil anchoring; the plant must grow from the soil, roots below ground and stem/leaves above. No floating trees or ungrounded objects.
- [ ] Make each stage add to the same plant: seed planted → water absorbed → seed coat opens → root grows downward → shoot emerges upward → leaves unfold → young plant. Keep prior structures visible.
- [ ] Add character participation: Leo plants/waters or asks; Mia observes/explains/points; Dad supports the reveal. Character roles remain flexible and script-appropriate.
- [ ] Add purposeful supporting scene elements (pot/soil, sun, water, hand/tool, nearby objects) rather than a generic background alone.
- [ ] Ensure every spoken beat maps to a visible change or meaningful character action; remove repetitive static holds.
- [ ] Use existing HD art only when it accurately depicts the narrated fact. Reject generated art that misses the required effect, includes fake text, wrong anatomy or misleading details.
- [ ] Add a small number of reusable scene families after the seed-to-plant POC: physical transformation, build-up, day/night, weather/cycle, body process, object journey and compare/reveal.
- [ ] Improve scene error reporting: repeated skipped frames or missing assets must be visible in QC, not hidden behind a successful video render.

**First POC — “Seed to Plant Journey”:**
- [ ] Write a 30–45 second storyboard with Leo, Mia and Dad in the existing set.
- [ ] Show a seed being planted in a visible pot/soil cutaway; no generic field opening.
- [ ] Keep soil surface and underground area fixed throughout the sequence.
- [ ] Animate the seed opening; roots grow downward; shoot grows upward; leaves unfold; sunlight/water support growth.
- [ ] Show cause and effect, with labels only when they clarify the science.
- [ ] Keep the same plant/object identity and position across stages; no floating or sudden replacement.
- [ ] Validate the science: germination requires suitable water, oxygen and temperature; light is generally needed for healthy seedling growth after emergence, not as a universal trigger for germination. Phrase carefully for children's level.
- [ ] Inspect all frames and full video for visual continuity, readability, character overlap, narration sync and pacing.

**Exit gate:** owner approves the actual seed-to-plant MP4. Only then expand scene primitives or change defaults.

## Phase 3 — Kinetic on-screen captions and educational text (P1)

**Goal:** make dialogue and learning keywords expressive without overwhelming the child or obscuring the story.

Tasks:
- [ ] Port the design from PR #29 into this execution plan; implement in the Kids renderer only after storyboard POC is accepted.
- [ ] Preserve friendly rounded CurioKids typography (Fredoka/Lilita One and approved language fonts); keep speaker identity consistent.
- [ ] Use a small family of complementary font styles/weights for speaker dialogue, narration emphasis and board headings.
- [ ] Highlight only one or two learning words per phrase using CurioKids accent colours plus underline/weight/soft marker; never rely on colour alone.
- [ ] Group words into short readable phrases; reveal or accent the phrase at its actual spoken time while keeping the complete sentence readable.
- [ ] Support optional line-level fields such as `text_style`, `highlight` and `emphasis`; explicit hints first, conservative topic-aware selection when absent.
- [ ] Preserve old scripts/episodes with a safe default and no required migration.
- [ ] Keep captions clear of Mia/Leo/Dad faces, board content, key objects, topic banner, language badge and CTA.
- [ ] Respect English, Hindi and Spanish glyph shaping, font coverage, punctuation, line wrapping and phone-safe margins.
- [ ] Avoid rapid karaoke, flashing, excessive all-caps, dense text and distracting motion.
- [ ] Keep YouTube SRT caption tracks in `pipeline/subtitles.py` separate and unchanged.
- [ ] Add tests for parsing, fallback, unmatched words, long phrases, language fonts, speaker changes and timing alignment.
- [ ] Render at least three consistent caption treatments and inspect opening/middle/CTA frames.

**Exit gate:** phrase emphasis is synchronized, legible and approved in English plus Hindi/Spanish representative samples; old episodes remain compatible.

## Phase 4 — Script and episode authoring improvements (P1/P2)

- [ ] Review the current 9–16 line / 110–180 word custom-script constraints and picture hints every 2–3 lines. Preserve existing format, but add optional richer storyboard beats rather than forcing every new story into the old hint syntax.
- [ ] Define a kids story brief: age band, curiosity hook, learning goal, character roles, sequence of actions, factual claims, source notes, reveal/payoff and gentle CTA.
- [ ] Each process/story script must identify what physically changes on screen and when; dialogue-only explanations are not enough.
- [ ] Add source notes for new factual claims (primary/educational sources; date/version when relevant). Older scripts may warn, new scripts should require sources where claims need them.
- [ ] Add a content review checklist: factual correctness, age-appropriate language, no frightening/unsafe imitation, no misleading visual, one clear learning point and satisfying payoff.
- [ ] Build a coherent set of story-led episodes across science/nature, body, animals, space, everyday mechanisms and quizzes; do not generate filler merely to increase library count.
- [ ] Keep language adaptation accurate and culturally natural; do not machine-translate technical or educational terms without review.
- [ ] Preserve the owner’s separate episode/script formats and current publishing queues.

**Exit gate:** new scripts contain story actions, source notes and cues; they validate and render without breaking existing formats.

## Phase 5 — Growth, audience and packaging (P2)

- [ ] Audit PR #13 growth/analytics and PR #9 roadmap separately; PR #13's dated PR body reports divergence/conflicts. Rebase only after identifying unique work.
- [ ] Verify current analytics collection and artifact freshness; distinguish live metrics from stale reports and fixture-based tests.
- [ ] Use country/language performance and topic-format data to decide whether to expand or reduce language output; retain owner-approved language rules.
- [ ] Test hook and packaging changes one at a time; compare viewed-vs-swiped, retention, average view duration and subscribers using matched windows.
- [ ] Review thumbnail title/language badge positioning and topic banner on the actual video; do not change brand placement based only on code tests.
- [ ] Use analytics to guide topics and formats, not to sacrifice child suitability, educational value or accuracy.
- [ ] Keep playlists/related-video suggestions review-only until owner approval.
- [ ] Do not increase upload frequency until the content and visual quality is demonstrably better.

**Exit gate:** a small evidence-led growth experiment is documented with baseline, hypothesis, time window and outcome.

## Phase 6 — Production reliability, cost and safety (P2)

- [ ] Review daily Short, long video, weekly art, topic radar and analytics workflows for triggers, permissions, concurrency, timeout, cache/artifact retention and path filters.
- [ ] Verify dry-run truly skips YouTube upload, public/scheduled publishing, Facebook/Instagram posting and persistent state mutation across every action path.
- [ ] Keep uploads Private pending the YouTube API audit; owner handles publication/scheduling in Studio.
- [ ] Never modify OAuth tokens/secrets, publishing settings, episode queues, language rotation or schedules without explicit approval.
- [ ] Never include `state.json`, tokens, credentials, private analytics or generated temporary media in commits/bundles.
- [ ] Keep free tools and approved offline assets; monitor Actions minutes, cache/artifact storage and Kaggle usage.
- [ ] Verify scene failures, missing assets, audio clipping, blank frames, cut text, caption overlap and duration in QC.
- [ ] Run all-episode validation, Python syntax checks, workflow YAML parsing and at least one representative render for visual changes.

**Exit gate:** repeatable safe dry-run evidence with no unintended upload, schedule, state or cost changes.

## Phase 7 — Branch hygiene and long-term maintenance (P3)

- [ ] Keep visual-scene work in one clearly named feature branch and one PR at a time.
- [ ] Reconcile PR #29 styling design with the active implementation branch; close/supersede only after preservation and user approval.
- [ ] Audit PR #12 language badges against main because the owner reported the feature merged; retain only unique unmerged work.
- [ ] Audit PR #9 and #13 growth work for overlap, unique commits and conflicts; never blindly merge.
- [ ] Inspect `feature/modern-visual-engine` and other legacy branches for unique commits before archive/delete.
- [ ] Keep this plan, `PROGRESS.md`, handoff, `docs/TODO.md` and `docs/CHANNELS_REFERENCE.md` changelog updated at every meaningful milestone.
- [ ] Merge only after CI, full library validation, render-only MP4 review and owner approval.

**Exit gate:** no lost unmerged work, one source of truth and a reviewed production baseline.

## 4. Required validation on every code milestone

1. `python -m py_compile pipeline/*.py`.
2. Run all relevant unit tests, visual planner tests, scene tests and caption tests.
3. Run `python pipeline/validate_episode.py` across all episode/library/long content and validate custom scripts.
4. Parse all changed workflow YAML and inspect conditions/permissions.
5. Render actual portrait MP4(s) for visual changes; inspect frame sequences and full playback, not only a contact sheet.
6. Check English and localized glyphs, word timing, audio, safe margins and CTA.
7. Confirm no publishing, schedule, upload credentials, secrets or production state changed.
8. Update progress/handoff/reference changelog with commit, tests, render evidence, user review and unresolved issues.

## 5. Current next actions (do these in order)

1. Resolve the Made for Kids audience-classification review with the owner; do not change the setting without explicit decision.
2. Complete a code-grounded inventory of the current Kids visual scenes, art assets, character/background layers and script-to-scene cue path.
3. Approve the seed-to-plant storyboard with visible physical actions and fixed soil/plant continuity.
4. Implement the smallest reusable scene improvement using the existing Skia engine.
5. Render and inspect the seed-to-plant MP4; iterate until approved.
6. Implement on-screen kinetic captions separately from SRT tracks; test English, Hindi and Spanish.
7. Expand story scene families and upgrade new script authoring with optional storyboard cues.
8. Independently reconcile growth/analytics, language-badge PR and operational workstreams.

## 6. Explicit non-goals / guardrails

- No redesign of Mia, Leo or Dad; no new character style as a shortcut.
- No replacing the playroom/living-room/board or changing backgrounds without owner approval.
- No generic green-field/Blender-style output, floating objects, repetitive icon swaps or decorative icons disconnected from narration.
- No paid APIs, subscriptions or heavy per-run generative model.
- No forced migration of existing episodes or custom scripts.
- No new languages beyond the approved strategy without audience evidence and owner approval.
- No automated public publishing, schedule change, OAuth/secret edit or state mutation as part of a visual test.
- No merging on CI alone; visual approval requires the actual video.
- No mixing AInation's technical diagram style, characters or assets into CurioKids.
