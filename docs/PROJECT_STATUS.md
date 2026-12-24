# CurioKids — Canonical Project Status

**Last updated:** 2026-12-24T18:18:13+05:30
**Source of truth:** this file on `main`.

## Documentation and branch policy

- Keep one canonical progress/status record on `main` in this file. Do not maintain competing copies of the same progress log in feature branches or PRs.
- Whenever work progresses, update this file on `main` immediately with an ISO-8601 timestamp including the local offset, evidence, current state, next action and owner/dependency.
- Keep implementation, tests and workflow changes on their dedicated feature branches and PRs. PR descriptions link to this canonical status file rather than copying its progress history.
- Before every documentation update, refresh from current `main`; append a timestamped entry and never overwrite another contributor's updates.
- Do not merge PRs or publish videos without explicit owner approval.

## Phase 1 — visual-quality baseline

**Current task:** Phase 1 Task 1.1 — baseline dataset and render evidence.

**Selected episodes:** EP012, EP027, EP050, EP066, EP070.

**Verified:** All five selected episode manifests are present on `main` and marked `ready`. Existing artifact inspection has not established matching MP4 evidence for this sample.

**Outstanding:** obtain one matching render per selected episode; verify episode ID, manifest/content revision, renderer revision, language, duration and resolution; extract representative frames/contact sheets; complete frame-level observations. Task 1.1 is not complete until these checks are recorded.

## Current PRs and validation

- PR #60 is a documentation-only baseline PR; its baseline dataset is being published directly to main under this policy, after which the duplicate documentation PR can be closed.
- Latest language badge checks observed passed (run 51587988372). This does not validate video output.

## Render workflow

Use the CurioKids render-only dry-run path on scratch branch work/phase1-baseline-render-only, never main, and select Dry run (render only, nothing uploaded). The connected GitHub integration cannot dispatch workflow_dispatch runs; owner manual dispatch is required.

## Timestamped activity

### 2026-12-24T18:18:13+05:30
- Adopted the single-source documentation policy requested by the project owner.
- Established this canonical status file on `main`; implementation and test work remains in feature branches/PRs.
- Baseline evidence remains incomplete; no merge or publishing action performed.


## 2026-12-24T18:18:47+05:30 — PR consolidation and merge-readiness review

- Published the baseline dataset to `main` at `docs/visual-qc/BASELINE_DATASET.md`; this canonical status file remains the only ongoing progress log on `main`.
- Closed the documentation-only baseline PR (#60) as superseded by the direct main-branch documentation update. No implementation changes were discarded.
- CurioKids PR #60 is closed because the baseline documentation is now on main. Language badge checks passed (51587988372), but that workflow does not validate rendered video output.
- Baseline MP4s and frame-level review remain outstanding for all ten selected episodes. Phase 1 Task 1.1 is not complete, so Phase 1 implementation is not ready for final merge/acceptance.
- No PR was merged and no publishing workflow was run.
