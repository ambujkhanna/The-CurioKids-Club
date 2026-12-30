# Visual storyboard audit (Phase 1)

`pipeline/visual_plan_audit.py` is a non-blocking review aid for narration-to-visual alignment.

Run it against episode manifests:

```bash
python pipeline/visual_plan_audit.py episodes/*/episode.json --json-out visual-plan-audit.json
```

It flags process/change narration with no explicit board or only a generic board, overlong labels, dense animated item lists, and missing item lists for item-based scene types. Short conversational questions are excluded to reduce false positives. Cue-driven steps boards and image-backed hero boards are accepted as valid visual responses to process narration.

All findings are warnings. The tool does not rewrite episode JSON, infer topic truth, judge aesthetics, or replace manual review. Review each finding in context before editing a storyboard.

Guidelines are conservative: keep board labels short (24 characters or fewer) and animated sequences to five or fewer visible items unless the scene design justifies more.
