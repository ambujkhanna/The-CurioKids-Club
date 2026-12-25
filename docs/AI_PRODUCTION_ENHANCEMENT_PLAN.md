# AI Production Enhancement — Detailed Implementation Plan

**Last updated:** 2026-12-25T16:30:00+05:30  
**Status:** Planning baseline — no production code or third-party tools installed by this plan.  
**Applies to:** AInation Studio and The CurioKids Club.  
**Related initiatives:** Existing channel growth roadmaps, visual-engine work, analytics and quality-control tasks.

## 1. Objective

Improve both channels' production quality, reliability, storytelling, diagrams, narration and audience retention by selectively adapting the owner-supplied projects:

- Mimvox — local voice cloning and speech generation.
- MiniMax is excluded by owner decision; no hosted API or paid dependency is planned.
- Diagram Design skill — consistent, technically correct diagrams and geometry validation.
- Everything Claude Code (ECC) — reusable agent/skill/hook/testing patterns.
- ECC Tools Marketplace — optional integration only after checking permissions, pricing and data handling.
- AI Agent Harness topic — discovery list for narrowly scoped harness components, not a dependency to install wholesale.

The plan extends existing pipelines. It does not replace functioning production defaults simply because a new tool exists.

## 2. Operating principles and constraints

1. **Personal-use-first and cost-aware:** prefer local tools, open-source software, existing GitHub Actions and free quotas. No paid plan, paid API call, subscription or purchase without explicit owner approval.
2. **Licensing is evaluated per use, not ownership:** owning a personal YouTube channel does not automatically make every use non-commercial. Mimvox's README says it is free for personal use and requires a one-time commercial licence for paid work. Use it for local/non-commercial evaluation first; before channel production, confirm whether monetization, sponsorships, affiliate revenue or other paid work falls within its commercial-use definition. Do not assume.
3. **Keep channel code proprietary:** the channel repositories are All Rights Reserved. MIT-licensed skills/tools may be adapted only with their copyright and licence notices retained where required. Do not copy source code or assets without checking the exact licence and provenance.
4. **No voice impersonation:** use only voices/recordings the owner has rights and consent to use. Do not clone a child or third party without appropriate informed consent and legal authority. Prefer existing licensed synthetic voices for the kids characters.
5. **No production regressions:** new engines start behind opt-in flags and run in shadow, sample or render-only mode. Existing Kokoro/Chatterbox/Ollama/FFmpeg/Skia and established channel styles remain fallbacks until a candidate passes acceptance.
6. **No automatic publishing changes:** no change to upload visibility, schedule, episode queue, metadata, language policy, Made for Kids setting or credentials without explicit approval.
7. **Privacy and secrets:** no API keys, refresh tokens, recordings, voice models or private episode data in Git. Use GitHub Actions Secrets or local environment variables. Never send private voice data to external APIs without explicit consent.
8. **Evidence-led growth:** use channel analytics baselines and age-matched cohorts. No claims that a visual/model change improves retention until measured.
9. **Portable documentation:** timestamp every meaningful documentation update in IST with UTC where practical; update each repository's progress and conversation log after each meaningful implementation session.
10. **Branch discipline:** implementation and plan changes are proposed through feature branches and PRs; never merge to main without owner approval.

## 3. Tool and licence assessment

| Candidate | Intended role | Initial cost posture | Gate before production |
|---|---|---|---|
| Mimvox | Local voice model/TTS evaluation | Personal-use evaluation; no cloud account | Confirm commercial-use definition for monetized/public channel work; verify hardware, voice consent and output quality |
| MiniMax CLI/MCP | Excluded by owner decision | API unavailable on free tier; not in scope | Do not create account/key or use hosted API unless owner explicitly reopens decision |
| Diagram Design | SVG/HTML diagrams and geometry checks | MIT skill; local execution | Retain licence notice; customize style guide; run supplied self-check/geometry validation |
| ECC | Agent, skill, hook and test patterns | MIT repository | Select individual components; inspect scripts/dependencies and security; do not install entire stack blindly |
| ECC Tools Marketplace | GitHub app/integration | Free and paid features may coexist | Verify current plan, repository permissions, data access and exact pricing before install |
| AI Agent Harness topic | Discover alternative orchestration/evaluation patterns | Varies by project | Inspect each repository's maintenance, licence, dependencies and fit; no automatic dependency |

**Account/key policy:** No MiniMax account or API key will be used. Local diagram design and local Mimvox evaluation do not require a hosted API. Keys must be stored only in local environment or GitHub Actions Secrets, never in source files, issues, PRs or chat logs.

## 4. Phased implementation roadmap

### Phase 0 — Inventory, baseline and safeguards

**Goal:** Know what the pipelines already do and capture a comparable baseline before changing anything.

- [ ] **P0.1 — Repository and pipeline inventory.** Map current TTS, image, video, diagram, subtitle, render, QC, upload and analytics components in both repositories. Identify shared versus channel-specific code and existing feature flags.
- [ ] **P0.2 — Dependency/licence register.** Record each candidate's source URL, exact revision, licence, commercial-use notes, runtime, dependencies, network access, hardware needs and maintenance status. Treat README claims as preliminary until the actual licence/terms are checked.
- [ ] **P0.3 — Baseline production sample.** Select representative existing Shorts from each channel and record render time, manual interventions, QC results, audio/subtitle quality and current analytics where available.
- [ ] **P0.4 — Safety and privacy review.** Define allowed voice sources, local model storage, secret handling, external data boundaries and artifact retention.
- [ ] **P0.5 — Acceptance rubric.** Define human scoring for factual accuracy, channel fit, hook, pacing, visual clarity, voice naturalness, subtitle sync, technical validity and production cost.
- [ ] **P0.6 — Rollback plan.** Document feature flags, default engines and the exact way to revert a candidate without affecting the scheduled workflow.

**Exit gate:** inventory, baseline sample, licence register, safety rules and rollback documented. No production default changes.

### Phase 1 — Agent harness and quality foundation (ECC-inspired)

**Goal:** Improve repeatability and validation without adding another orchestration platform.

- [ ] **P1.1 — Harness design.** Define small, single-purpose stages: researcher, source verifier, idea scorer, script editor, visual planner, production runner and independent QC reviewer.
- [ ] **P1.2 — Structured contracts.** Specify versioned JSON inputs/outputs, required fields, evidence/source records, error states, retry policy and deterministic artifact paths.
- [ ] **P1.3 — Quality hooks.** Add preflight checks for missing sources, unsupported claims, off-pillar ideas, prohibited phrases, incomplete assets, missing captions and invalid episode metadata.
- [ ] **P1.4 — Independent review.** Ensure the QC stage does not merely repeat the generation prompt; it checks output artifacts and reports pass/fail plus actionable findings.
- [ ] **P1.5 — Regression/evaluation set.** Build representative accepted/rejected ideas, scripts, diagrams, audio and renders for both channels. Track false positives/negatives.
- [ ] **P1.6 — Failure recovery.** Add bounded retries, resumable stage outputs and clear failure artifacts; never retry billable API generation automatically without idempotency/cost controls.
- [ ] **P1.7 — Security review.** Review shell execution, untrusted repository skill instructions, prompt injection, file access, network access and secret exposure before enabling agents in CI.

**Exit gate:** harness tests pass; existing scheduled workflow output remains unchanged in shadow mode; no new paid service required.

### Phase 2 — Diagram and visual storytelling engine

**Goal:** Adapt Diagram Design to make technical and educational visuals accurate, readable and consistent.

- [ ] **P2.1 — Skill adaptation.** Inspect and pin a reviewed revision of Diagram Design. Adapt only required instructions/scripts into the channel-owned codebase; retain MIT notices.
- [ ] **P2.2 — Brand profiles.** Create separate visual profiles: AInation's clean technical/Studio Open look; CurioKids' established colourful 3D classroom/theatre identity. Do not silently apply the skill's default colour palette.
- [ ] **P2.3 — Diagram schema.** Define a reusable intermediate representation for nodes, labels, connectors, groups, direction, layout and accessibility text.
- [ ] **P2.4 — RAG/architecture repair.** Reproduce current overlap/clipping defects as fixtures; implement node bounds, connector routing, label clearance, safe margins and viewport checks.
- [ ] **P2.5 — Geometry validation.** Run self-check and geometry validation on every generated SVG/HTML diagram. Reject overlaps, off-canvas elements, clipped labels, broken connectors and unreadable text.
- [ ] **P2.6 — Mobile readability.** Test diagrams at actual 1080×1920 render size and reduced mobile preview; split dense diagrams rather than shrinking text.
- [ ] **P2.7 — Storyboard progression.** Turn diagram states into purposeful scene progression (problem → components → connection/flow → result); keep each visual on screen long enough for narration.
- [ ] **P2.8 — Sample gallery and review.** Produce a small set of representative diagrams for each channel and obtain owner approval before replacing current templates.

**Exit gate:** all fixture checks pass; no overlap/clipping on approved sample set; both channel styles preserved; render-only test approved.

### Phase 3 — Voice and audio benchmark (Mimvox)

**Goal:** Determine whether Mimvox offers a practical improvement over existing Kokoro/Chatterbox voices.

- [ ] **P3.1 — Licence/use confirmation.** Review Mimvox's current README, actual licence and commercial-use page. Confirm whether the intended channel use is personal/non-commercial or paid/monetized work. If unclear, ask the maintainer; do not infer.
- [ ] **P3.2 — Hardware compatibility.** Record Windows version, CPU, RAM, GPU/VRAM and available disk. Check model size, supported OS and training/inference requirements before installation.
- [ ] **P3.3 — Local-only setup.** Install on the owner's machine only after compatibility and licence checks. Keep recordings, trained weights and outputs outside Git and CI artifacts.
- [ ] **P3.4 — Consented voice sample.** Use only the owner's own voice or another explicitly authorized adult voice for the initial test. Do not use a child's or character actor's voice without documented appropriate consent.
- [ ] **P3.5 — Matched benchmark.** Generate identical English and, where relevant, Hindi/Spanish test lines using current Kokoro/Chatterbox and Mimvox. Compare pronunciation, naturalness, emotion, pacing, stability, latency, memory and setup effort.
- [ ] **P3.6 — Audio QC.** Check clipping, silence, loudness, noise, pronunciation and subtitle timing; listen to full outputs, not only short samples.
- [ ] **P3.7 — Decision report.** Recommend keep/reject/limited use. Production integration remains blocked until licence/use and owner approval are clear.

**Exit gate:** reproducible benchmark, licence decision and owner-approved voice samples. Existing voices remain default until approved.

### Phase 4 — Local/open-weight capability survey (MiniMax excluded)

**Goal:** Identify practical local alternatives and existing tools for any remaining image, video, speech, transcription or vision gaps.

- [ ] **P4.1 — Capability map.** Map existing local tools and candidate open-weight models to documented pipeline gaps.
- [ ] **P4.2 — Licence/runtime review.** Verify model and runtime licences, Windows/Intel compatibility, dependencies, disk/RAM/GPU requirements and network behavior.
- [ ] **P4.3 — Small local benchmark.** Only after hardware and licence gates, benchmark a small representative sample with CPU fallback.
- [ ] **P4.4 — Decision report.** Recommend keep/reject/limited use based on quality, reliability, resources and maintenance burden.

**MiniMax hosted API/account/key/billable usage is excluded by owner decision. Revisit only if the owner explicitly changes that decision.**

### Phase 5 — Channel-specific production pilots

**Goal:** Validate changes on real scripts without risking automatic publishing.

- [ ] **P5.1 — AInation pilot.** Create one AI explainer using a strong search-intent hook, evidence-backed script, clean architecture diagram or screen demo, purposeful visual progression and existing Dad–Teen format.
- [ ] **P5.2 — CurioKids pilot.** Create one age-appropriate science Short using the established Leo/Mia roles, coherent 3D visual language and process-led educational visuals. Preserve current language policy.
- [ ] **P5.3 — Render-only integration.** Run pilots through the existing renderer with upload/publish disabled. Preserve episode state and upload credentials.
- [ ] **P5.4 — Technical QC.** Validate dimensions, frame rate, duration, audio, captions, safe areas, blank/frozen frames, missing assets and file integrity.
- [ ] **P5.5 — Editorial QC.** Review facts, sources, channel fit, opening frame, clarity, pacing, payoff, accessibility, rights and visual consistency.
- [ ] **P5.6 — Owner review.** Present MP4s, stills, QC reports, model/voice provenance and cost breakdown. No publishing until approved.

**Exit gate:** one approved render-only pilot per channel and no regressions in existing production.

### Phase 6 — Controlled rollout and growth measurement

**Goal:** Roll out only proven improvements and determine whether they help viewers.

- [ ] **P6.1 — Feature flags.** Add per-channel, per-capability opt-in flags with safe defaults off.
- [ ] **P6.2 — Canary period.** Run a small approved sample before broad use. Compare production failures, manual interventions and costs.
- [ ] **P6.3 — Analytics baseline.** Use latest valid reports; compare Shorts with Shorts and long-form with long-form at comparable publication ages.
- [ ] **P6.4 — Retention experiments.** Test hook/first-frame, visual progression and demonstration-first structure as separate experiments; do not change several variables and claim causation.
- [ ] **P6.5 — Search-intent coverage.** Add natural beginner questions and related search phrases to research/script/description where relevant (e.g. “What is MCP?”, “Why use MCP?”, “MCP for beginners”, “MCP server with AI”). Avoid keyword stuffing or unrelated terms.
- [ ] **P6.6 — Review-only recommendations.** Growth reports may recommend follow-ups, titles, playlists or related videos; no automatic published metadata changes.
- [ ] **P6.7 — Rollback drill.** Verify disabling a provider returns to existing engines without corrupting episode state or delaying scheduled jobs.
- [ ] **P6.8 — Final review.** Summarize quality, reliability, time saved, analytics evidence, API spend, open risks and recommended next phase.

**Exit gate:** owner approves any production rollout after reviewing pilots, tests, analytics and cost report.

## 5. Channel-specific adaptation

### AInation Studio
- Preserve the established Dad–Teen dialogue and practical AI/technology promise.
- Prioritize diagram design, screen-recording clarity, technical accuracy, sources and demonstrations.
- Use MiniMax only for a proven visual/audio gap; deterministic diagrams and screen capture remain preferred when clearer.
- Search-intent phrases must answer real viewer questions and fit the AI/technology topic.

### The CurioKids Club
- Preserve Leo/Mia character roles, the established playroom/theatre world, 3D-first visual identity and current language policy.
- Prioritize age-appropriate explanations, factual science, coherent process animation and calm, readable visuals.
- Do not replace established character voices with cloned voices unless rights/consent and quality are established.
- Respect existing Made for Kids configuration and platform feature restrictions; this initiative does not change audience settings.

## 6. Required deliverables

For each completed task, provide:
- Timestamped implementation note and decision record.
- Source/revision and licence register updates.
- Tests, fixtures and validation results.
- Before/after stills or render samples where visual changes are involved.
- Cost/API usage report for any external service.
- Rollback instructions and feature-flag defaults.
- PR link and explicit list of files changed.

## 7. Owner inputs that may be needed later

No credentials are required to complete the planning, repository inventory, diagram-skill review or local benchmark design.

Potential future owner actions, only when the relevant task is ready:
1. Share Windows hardware details (Windows version, CPU, RAM, GPU model/VRAM, free disk) for Mimvox feasibility.
2. Confirm whether either channel is monetized, sponsored, uses affiliate links or is intended to earn revenue before deciding Mimvox licence eligibility.
4. Approve any external upload of voice recordings or other private media (default: no external upload).

## 8. Task sequencing and priority

Recommended order: **Phase 0 (including WP0.7) → Phase 1 → Phase 2 (including WP2.9) → Phase 3 (gated local voice) and Phase 4 (local/open-weight survey, independently gated) → Phase 5 (including WP5.7 render-only editing pilots) → Phase 6**.

WP0.7 is an early read-only prerequisite: inventory Edit Kit, ShotCraft, HyperFrames, GSAP and Earshot before choosing any integration. WP2.9 belongs in the visual/storytelling phase and defines the edit decision sheet and cue contracts before renderer integration. WP5.7 belongs in render-only pilots after the schema and licence checks pass. Phase 3 voice feasibility and Phase 4 local model survey can proceed independently once their own gates are met. No hosted API dependency is planned.

## 9. Status log

- 2026-12-25T16:30:00+05:30 — Initial detailed plan created for both channel repositories. Candidate tools reviewed at a high level. No production code, credentials, model installations, paid calls or publishing settings changed.


## 10. Owner inputs and execution adjustment — 2026-12-25

The owner supplied the following implementation inputs:

- **Channel monetization:** No. Record both channels as currently non-monetized based on the owner's statement. This supports prioritizing non-commercial/local evaluation, but does not override a tool's licence text or cover any future change in sponsorship, affiliate activity, revenue, or intended commercial use. Re-check the applicable licence before production deployment and whenever channel status changes.
- **Workstation:** Windows 11 Enterprise, version 10.0.26100 (build 26100); Dell Pro Max 16 MC16250; x64; Intel processor reported at approximately 2.2 GHz; BIOS Dell 1.11.0 dated 2025-12-24. Exact CPU SKU, installed RAM, GPU model/VRAM, and available disk space remain unknown.
- **Model preference:** Local-first. Do not create a MiniMax account, request an API key, call a cloud endpoint, or incur API charges as part of the current plan.

### Revised task order

1. Continue Phase 0 with a local hardware/software inventory and baseline capture.
2. Implement Phase 1 harness, contracts, quality checks and regression tests without cloud dependencies.
3. Implement Phase 2 diagram/visual improvements and validate outputs on both channel profiles.
4. Run Phase 3 local voice feasibility only after exact CPU, RAM, GPU/VRAM and disk capacity are known, and after confirming current model licence terms. Prefer a small benchmark before any large model download.
5. Re-scope Phase 4 to a survey of local/open-weight alternatives and existing local tools. MiniMax hosted API evaluation is out of scope unless the owner explicitly changes the local-only preference.
6. Continue render-only pilots and measured rollout only after the relevant phase gates and owner reviews pass.

### Local inventory required before model selection

On the Windows workstation, collect the exact CPU, installed memory, GPU adapters and dedicated/shared GPU memory, and free space on the intended model drive. Suggested read-only PowerShell commands:

```powershell
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors,MaxClockSpeed
Get-CimInstance Win32_ComputerSystem | Select-Object Manufacturer,Model,@{N='RAM_GB';E={[math]::Round($_.TotalPhysicalMemory/1GB,1)}}
Get-CimInstance Win32_VideoController | Select-Object Name,AdapterRAM,DriverVersion
Get-Volume | Select-Object DriveLetter,FileSystemLabel,@{N='Free_GB';E={[math]::Round($_.SizeRemaining/1GB,1)}}
```

Treat GPU AdapterRAM as a preliminary indicator only; verify VRAM using the GPU vendor utility or Windows Task Manager because some adapters report incomplete or shared-memory values. Do not install drivers, download models, change system settings, or run sustained stress tests during inventory.

**No production code, dependencies, model downloads, credentials, API calls, publishing settings, or channel defaults are changed by recording these inputs.**


### Hardware inventory update — 2026-12-25

The owner supplied additional workstation details:

- **CPU:** Intel Core Ultra 7 265H, 16 cores / 16 logical processors, reported base/operating frequency 2.20 GHz.
- **Memory:** 32.0 GB system RAM.
- **Graphics:** Intel Arc 140T GPU; the supplied output reports 16 GB. This is not yet verified as dedicated VRAM and may represent shared graphics memory. A MirrorOp Virtual Graphics Adaptor is also present; do not select it as the compute GPU.
- **Remaining inventory item:** available free space on the intended model drive. Confirm GPU memory type/availability in Task Manager (Performance → GPU) or Intel's graphics utility before model sizing.

**Feasibility guidance:** Proceed with CPU-capable and Intel-graphics-compatible small/quantized model benchmarks only after checking runtime support. Prefer a small download and short inference smoke test. Do not assume CUDA compatibility; prioritize runtimes with documented Intel/Windows support or CPU fallback. Do not download large model weights or change drivers as part of inventory.


### Owner decision and storage inventory — 2026-12-25

- **MiniMax is excluded from the planned implementation.** The owner prefers not to depend on it because API access is not available on the free tier. Do not create a MiniMax account, request/store an API key, call its hosted API, or introduce a paid/cloud dependency. This supersedes earlier references to an optional MiniMax API benchmark; that benchmark is removed from the roadmap. Reconsider only if the owner explicitly asks.
- **Model storage drive:** C: has 618.8 GB free, which is sufficient to begin a cautious local-model evaluation. A separate volume reports 8.8 GB free but has no drive letter in the supplied output; it is not the target model drive.
- Keep downloads small and deliberate. Check individual model sizes, licenses, runtime compatibility, and disk headroom before downloading. Do not install or download anything until the relevant task/approval gate.
- GPU memory reporting (16 GB) remains unverified as dedicated versus shared memory; confirm before selecting GPU-heavy models. CPU fallback remains required.


## Execution handoff

See [AI Production Enhancement Execution Handoff](AI_PRODUCTION_ENHANCEMENT_HANDOFF.md) for selectable work packages, dependencies, process, validation, rollback, approval gates and the resume prompt. Implementation has not started.


## 11. Video editing, shot planning, motion and audio references — 2026-12-25T23:06:00+05:30

The owner asked to include these public GitHub projects as research references for improving where graphics appear, shot choice and sequencing, cut points, video editing, motion graphics, beat synchronization, sound effects and audio finishing. They are candidates to inspect and selectively adapt, not approved dependencies or automatic installs.

| Candidate | Repository | Potential contribution | Initial guardrails |
|---|---|---|---|
| Herk Edit Kit | https://github.com/nateherkai/herk-edit-kit | Agentic editing playbooks; transcript/story-driven cuts; B-roll, captions, motion cards, HyperFrames templates, music and SFX workflow | Inspect skills, examples, code, dependency chain and licence; adapt only relevant techniques; preserve channel-specific visual identities |
| video-shotcraft (ShotCraft) | https://github.com/Vincentwei1021/video-shotcraft | Shot recipe cards, visual storyboards, motion previews, Remotion implementation, beat-synced cuts and sound design | Primarily designed for product promos; assess which shot recipes transfer to educational explainers and child-friendly storytelling; do not copy assets blindly |
| HyperFrames | https://github.com/heygen-com/hyperframes | Programmatic video composition/rendering and motion-graphics timeline primitives | Evaluate compatibility with existing renderers and FFmpeg workflow; do not replace production renderer without a measured pilot |
| GSAP | https://github.com/greensock/GSAP | Precise timeline-based motion, easing, sequencing and reusable animation patterns | Verify current licence/terms for intended use and runtime; use only where it improves deterministic graphics and is compatible with the render path |
| Earshot | https://github.com/Leonxlnx/earshot | Local sound-effect creation/selection and audio inspection/fit checks; possible cut-aligned SFX support | It is an SFX/audio-analysis tool, not a music composer or speech generator; inspect model/download requirements, licence, Windows support and CPU cost before use |

### Required research outputs
- Map each tool's capabilities to pipeline stages: script-to-visual planning, storyboard, shot selection, asset placement, cut/transition planning, motion graphics, music/beat grid, SFX, mix/loudness and final QC.
- Define a structured **visual edit decision sheet** per scene: narration/time range, intended viewer takeaway, shot type, graphic/B-roll asset, on-screen position/scale, motion, transition/cut reason, duration, music beat/cue, SFX cue, source/licence and fallback.
- Require the planner to explain *why* a graphic or shot belongs at a specific narration moment; avoid decorative overlays that compete with the message.
- Align cuts to semantic beats first and music beats second; do not force cuts that harm explanation clarity. Music must remain appropriately licensed and balanced under narration.
- Keep all outputs editable and deterministic where practical. Generate a storyboard/contact sheet and audio cue sheet for human review before render.
- Pilot independently on one AInation sample and one CurioKids sample; maintain each channel's established identity and age-appropriate constraints.

### Proposed work-package additions
- **WP0.7 — Editing-reference inventory:** pin reviewed commits, verify licences, maintenance, runtime, OS support, dependencies, network/model downloads and map feature coverage. No installs.
- **WP2.9 — Visual edit-decision schema:** define scene/shot/graphic placement/cut/transition/motion/music/SFX cue contracts and validation fixtures.
- **WP5.7 — Render-only editing pilot:** use approved techniques on representative samples, produce storyboard, edit decision sheet, cue sheet, final render and human-review checklist; no publishing.

No third-party repository was installed, copied into either pipeline, or enabled in production as part of this documentation update.


## 12. Integrated editing work sequence — 2026-12-25T23:12:00+05:30

1. **Phase 0 / WP0.7:** inventory and licence-check the five editing/audio references; no installation.
2. **Phase 1:** establish structured stage contracts and independent QC so the planner can emit verifiable edit instructions.
3. **Phase 2 / WP2.9:** define the visual edit-decision schema (narration ranges, shot, graphic/B-roll, placement, motion, cut reason, duration, music and SFX cues); add validation fixtures and channel-specific examples.
4. **Phase 3 and Phase 4:** run local voice and local/open-weight surveys only after their separate hardware/licence gates; neither blocks the editing schema.
5. **Phase 5 / WP5.7:** run render-only pilots for one sample per channel, with storyboard/contact sheet, edit decision sheet, audio cue sheet, final render and human review.
6. **Phase 6:** propose controlled rollout only after acceptance and owner review.

**Priority adjustment:** WP0.7 is now an early Phase 0 task; WP2.9 is a Phase 2 deliverable; WP5.7 is a Phase 5 pilot. This supersedes the earlier standalone/add-on ordering of these work packages. MiniMax remains excluded.
