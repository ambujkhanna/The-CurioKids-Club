# AI Production Enhancement — Execution Handoff

**Prepared:** 2026-12-25T17:00:00+05:30  
**Status:** Ready for task selection; implementation has not started.  
**Applies to:** AInation Studio and The CurioKids Club.  
**Plan:** `docs/AI_PRODUCTION_ENHANCEMENT_PLAN.md`  
**Branch:** `docs/ai-production-enhancement-plan-2026-12-25`

## 1. Purpose and decisions

This is the execution handoff for selecting one discrete work package when capacity is available. It records scope, prerequisites, process, outputs, validation, rollback and restart instructions.

**MiniMax is excluded.** The owner does not want to depend on it because API access is not available on the free tier. Do not create an account, request/store a key, call a hosted endpoint or add a paid/cloud dependency unless the owner explicitly reopens this decision.

**Direction:** local-first, free/open-source where practical, compatible with existing pipelines, no unapproved production changes.

## 2. Known baseline and constraints

### Workstation
- Windows 11 Enterprise build 26100; Dell Pro Max 16 MC16250; x64.
- Intel Core Ultra 7 265H, 16 cores / 16 logical processors; 32 GB RAM.
- Intel Arc 140T. Reported 16 GB graphics memory is not confirmed as dedicated versus shared.
- C: has 618.8 GB free. A second volume shows 8.8 GB free without a drive letter; do not target it until identified.
- Do not assume CUDA. Prefer documented Windows/Intel runtimes and CPU fallback. Do not use MirrorOp Virtual Graphics Adaptor as compute hardware.

### Channel constraints
- AInation: preserve Dad–Teen dialogue identity and practical AI/technology focus.
- CurioKids: preserve Leo/Mia characters, established 3D world, child-appropriate content and current language/publishing policies.
- Keep existing engines/defaults working; new work starts in tests, shadow or render-only mode.
- No automatic publishing, episode queue, schedule, metadata, visibility, credentials, language policy or Made for Kids setting changes.

### Security, privacy and licensing
- No paid API, subscription, purchase or billable endpoint without explicit approval.
- No external upload of private episode material, voice samples or voice models without explicit approval.
- Use only voice assets with rights and appropriate consent; no cloning a child or third party without appropriate informed consent and legal authority.
- Verify exact source revision, licence, dependencies, network access and maintenance before adapting third-party tools.
- Never put secrets, tokens, recordings or model weights in Git/PRs.

## 3. Scope

**Included:** read-only pipeline inventory; licence/dependency/privacy register; baseline sample and acceptance rubric; minimal ECC-inspired harness patterns; Diagram Design adaptation; gated local voice feasibility; local/open-weight model survey; render-only pilots; measured rollout and rollback proposal.

**Excluded unless separately approved:** MiniMax APIs/accounts/keys; paid/cloud generation; large model/driver/system installs during inventory; replacing production engines/defaults; publishing/scheduling/metadata/channel setting changes; unconsented voice cloning or external voice-data transfer; merging PRs or production deployment.

## 4. Work packages ready for selection

| ID | Work package | Dependency | Deliverable | Risk |
|---|---|---|---|---|
| WP0.1 | Read-only pipeline inventory for both repos | Repository access | Component/entry-point map; shared vs channel-specific matrix | Low |
| WP0.2 | Licence/dependency/security register | WP0.1 | Source/revision/licence/runtime/network/security register and go/no-go notes | Low–medium |
| WP0.3 | Baseline sample and measurement plan | Existing sample/analytics access | Comparable sample IDs and baseline worksheet | Low |
| WP0.4 | Safety/privacy boundaries | Owner clarification if ambiguous | Voice/data/secrets checklist | Medium |
| WP0.5 | Acceptance rubric | WP0.3 | Scoring dimensions and pass thresholds | Low |
| WP0.6 | Rollback design | WP0.1 | Feature-flag and revert procedure | Low |
| WP1.1 | Minimal harness architecture | WP0.1, WP0.4 | Stage diagram, contracts and execution boundary | Medium |
| WP1.2 | Structured artifact contracts | WP1.1 | Versioned JSON schemas and fixtures | Medium |
| WP1.3–1.4 | Preflight and independent QC | WP1.2 | Deterministic checks and actionable QC reports | Medium |
| WP1.5 | Regression/evaluation set | WP0.3, WP0.5 | Accepted/rejected corpus and evaluation report | Medium |
| WP1.6–1.7 | Recovery and security hardening | WP1.1–1.5 | Bounded retries/resume and threat review | High |
| WP2.x | Diagram/visual system | WP0.1, WP0.2, WP0.5 | Licensed skill adaptation, schemas, geometry/readability tests, gallery | Medium |
| WP3.x | Local voice feasibility | Licence/hardware gates and consented samples | Small local benchmark and recommendation | Medium–high |
| WP4.x | Local/open-weight model survey | Hardware details | Model/runtime shortlist with disk/RAM/GPU/licence fit | Low–medium |
| WP5.x | Render-only pilots | Relevant phase gates | One reviewed render per channel; no publish | Medium |
| WP6.x | Controlled rollout proposal | Pilot acceptance and owner review | Feature flags, analytics plan, rollback drill | High |
| WP0.7 | Editing-reference inventory | Repository access | Pinned revisions, licence/runtime/security matrix for Edit Kit, ShotCraft, HyperFrames, GSAP and Earshot | Low–medium |
| WP2.9 | Visual edit-decision schema | WP0.1, WP0.2, WP0.5, WP0.7, WP1.2 | Versioned scene/shot/graphic placement/cut/motion/music/SFX cue contract and validation fixtures | Medium |
| WP5.7 | Render-only editing pilot | WP2.9, relevant WP0 gates, WP1.5 | Storyboard, edit decision sheet, cue sheet and reviewed render for each channel; no publish | Medium |

**Potential low-conflict choices:** WP0.1 (read-only inventory) or WP0.5 (acceptance rubric) may be independently selectable if they do not overlap with active work. This is not an assignment; check current task ownership before choosing.

## 5. Execution process

1. Select one package and check active tasks/PRs for file or scope conflicts.
2. Refresh repository state, open PRs, CI status, recent commits and current implementation.
3. Create a timestamped feature branch; do not reuse a stale branch without checking divergence.
4. Write a short task plan: files, acceptance criteria, test commands, risks and rollback.
5. Implement the smallest safe increment; prefer read-only analysis, schemas and tests before runtime changes.
6. Run targeted tests and relevant CI; compare outputs with baseline. Record exact commands/results and do not claim unrun tests.
7. Append timestamped IST notes to the plan, `PROGRESS.md` and `CONVERSATION.md` in both repos after meaningful progress. Fetch latest file contents before sequential updates to avoid overwriting concurrent work.
8. Open/update a PR with scope, evidence, tests, artifacts, risks, rollback and an explicit no-publish/no-default-change statement.
9. Review shared and channel-specific behavior separately. Never merge without owner approval.
10. Handoff completed items, remaining work, blockers and exact next steps.

## 6. Definition of done

- Deliverables exist and are linked from project docs.
- Acceptance criteria have reproducible evidence.
- Existing workflows and channel identities remain intact.
- Licence/provenance, privacy and security boundaries are documented.
- Runtime-affecting changes have failure behavior and rollback.
- Both repositories have timestamped progress/conversation updates.
- PR is ready for owner review; nothing is merged without approval.

## 7. Approval gates

Explicit owner approval is required before installing material dependencies/drivers/model weights, sending private data or voice data outside the local environment, using paid/hosted APIs/accounts/keys/billable quotas, changing production defaults/channel settings/publishing/schedules, running a live rollout, or merging PRs.

Read-only inspection, documentation, schema design and tests with existing fixtures can proceed within the selected package.

## 8. Current handoff status

- [x] Detailed phased plan exists.
- [x] MiniMax excluded by owner decision.
- [x] Hardware/storage details recorded; C: has 618.8 GB free.
- [x] Planning updates are present in both PR branches.
- [ ] Verify Arc 140T dedicated/shared memory before GPU-heavy model sizing.
- [ ] Owner selects an available work package after overlap check.
- [ ] No implementation package assigned or started by this handoff.

No downloads, installations, production code/settings changes, publishing actions or merges were performed for this handoff.

## 9. Resume prompt

> Pick up the AI Production Enhancement handoff. First check which work packages are free and do not overlap with my active tasks. Recommend the smallest useful package, wait for my selection if there is a conflict, then implement it on a timestamped feature branch. Update the plan, PROGRESS.md and CONVERSATION.md as you work. Run relevant tests, open/update the PR, and do not merge or change production defaults without my approval.


## 10. Additional video-editing, shot-design, motion and audio references — 2026-12-25T23:06:00+05:30

Owner-requested repositories added for research:

1. **Herk Edit Kit:** https://github.com/nateherkai/herk-edit-kit — agent editing workflows, transcript-driven cuts, storytelling, B-roll, captions, motion graphics, music and sound effects.
2. **ShotCraft / video-shotcraft:** https://github.com/Vincentwei1021/video-shotcraft — shot recipe library, storyboards, Remotion motion design, beat-synced cuts and sound design.
3. **HyperFrames:** https://github.com/heygen-com/hyperframes — programmatic video composition and rendering.
4. **GSAP:** https://github.com/greensock/GSAP — timeline-based animation, sequencing and easing.
5. **Earshot:** https://github.com/Leonxlnx/earshot — local sound-effect creation/selection and audio analysis; not a music composer or speech generator.

### How these references should inform the pipeline
The goal is a visual/audio edit planner that decides **what appears, where, when and why**—not merely a renderer that places assets. Each scene should have an editable decision record covering narration interval, viewer takeaway, shot type, graphic/B-roll, screen position and scale, motion, cut/transition rationale, duration, music beat/cue, SFX cue, source/licence and fallback. Semantic clarity takes priority over beat-matching; music must not overpower narration. Generate storyboard/contact sheets and audio cue sheets for review before rendering.

### New work packages
- **WP0.7 — Editing-reference inventory:** inspect and pin revisions; verify licences, dependencies, OS/runtime compatibility, model/network requirements and feature coverage. Read-only; no installs.
- **WP2.9 — Visual edit-decision schema:** define and validate shot, overlay placement, transition, motion, music and SFX cues.
- **WP5.7 — Render-only editing pilot:** one representative sample per channel with storyboard, edit decision sheet, cue sheet, final render and human review. No publish.

Treat all five as candidate references only. Do not install, copy wholesale, change renderers, download models/assets, incur costs or enable production behavior until the relevant review and approval gates are satisfied. Preserve AInation's technical style and CurioKids' established 3D/child-appropriate identity.


## 11. Integrated task sequence — 2026-12-25T23:12:00+05:30

- **First:** WP0.7 in Phase 0. Inspect source, pin revisions and verify licence, maintenance, OS/runtime, dependencies, network/model requirements and feature fit. Read-only; no installs.
- **Then:** Phase 1 harness/contracts/QC, so generated edit instructions have structured, testable outputs.
- **Next:** WP2.9 in Phase 2. Define and validate narration-to-shot mapping, graphic/B-roll placement, screen position/scale, motion, cut/transition rationale, timing, music/beat cues and SFX cues.
- **In parallel when gates allow:** Phase 3 local voice feasibility and Phase 4 local/open-weight survey. MiniMax hosted API remains excluded.
- **After schema and gates:** WP5.7 in Phase 5. Produce render-only pilots for AInation and CurioKids with storyboard/contact sheet, edit decision sheet, audio cue sheet, final render and human review. No publishing.
- **Last:** Phase 6 controlled rollout proposal after pilot acceptance and owner review.

This sequence replaces treating WP0.7, WP2.9 and WP5.7 as unsequenced add-ons. Preserve the two channel identities and all existing approval gates.
