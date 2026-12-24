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