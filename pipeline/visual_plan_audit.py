#!/usr/bin/env python3
"""Audit episode storyboards for narration/process-to-visual mismatches.

This is a review aid, not an automatic storyboard rewriter. Findings are warnings
so existing episodes remain valid until an editor chooses to improve them.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PROCESS_CUE = re.compile(
    r"\b(first|then|finally|turns?\s+into|becomes?|grows?\s+into|"
    r"flows?\s+through|moves?\s+through|travels?\s+through|step\s+by\s+step)\b",
    re.IGNORECASE,
)
ANIMATED_TYPES = {
    "body", "cycle", "flow", "journey", "lifecycle", "orbit", "plant_growth",
    "road_scene", "transform", "water_cycle", "tokens", "architecture",
    "rattle", "blender",
}
GENERIC_TYPES = {
    "big", "steps", "summary", "compare", "checklist", "title", "gallery",
    "poem", "tiles", "timeline",
}
ITEM_SCENE_TYPES = {
    "cycle", "flow", "journey", "lifecycle", "orbit", "plant_growth",
    "road_scene", "water_cycle", "tokens",
}


def audit_episode(episode: dict, max_label_chars: int = 24, max_scene_items: int = 5) -> list[dict]:
    findings = []
    for index, line in enumerate(episode.get("lines", [])):
        text = str(line.get("text", ""))
        board = line.get("board") or {}
        board_type = board.get("type")
        # Short questions such as "Then what happens?" are conversational
        # bridges, not explanations that require an animated process scene.
        is_question = text.strip().endswith("?")
        has_process_cue = bool(PROCESS_CUE.search(text)) and not is_question

        if has_process_cue and not board:
            findings.append({
                "line": index + 1, "severity": "warning",
                "code": "process_without_visual",
                "message": "Process/change narration has no explicit board scene.",
            })
        elif has_process_cue and board_type in GENERIC_TYPES:
            items_for_process = board.get("items", []) if isinstance(board, dict) else []
            cue_driven_steps = (
                board_type == "steps" and bool(items_for_process)
                and all(isinstance(item, dict) and item.get("cue") for item in items_for_process)
            )
            relevant_image_hero = (
                board_type == "big" and str(board.get("icon", "")).startswith("img:")
            )
            if not (cue_driven_steps or relevant_image_hero):
                findings.append({
                    "line": index + 1, "severity": "warning",
                    "code": "process_on_generic_board",
                    "message": "Process/change narration uses a generic board instead of a dedicated animated scene.",
                    "board_type": board_type,
                })

        items = board.get("items", []) if isinstance(board, dict) else []
        labels = [str(item.get("label", "")) for item in items if isinstance(item, dict)]
        for label in labels:
            if len(label) > max_label_chars:
                findings.append({
                    "line": index + 1, "severity": "warning",
                    "code": "label_too_long",
                    "message": "Board label exceeds the phone-readability guideline.",
                    "label": label, "characters": len(label),
                })
        if board_type in ITEM_SCENE_TYPES and len(items) > max_scene_items:
            findings.append({
                "line": index + 1, "severity": "warning",
                "code": "scene_too_dense",
                "message": "Animated scene has more items than the recommended maximum.",
                "item_count": len(items),
            })
        if board_type in ITEM_SCENE_TYPES and not items:
            findings.append({
                "line": index + 1, "severity": "warning",
                "code": "scene_missing_items",
                "message": "Scene type expects an items list but none was supplied.",
            })
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episodes", nargs="+", help="episode JSON files")
    parser.add_argument("--json-out", help="write combined audit report to this path")
    parser.add_argument("--fail-on-warning", action="store_true")
    args = parser.parse_args(argv)
    reports = []
    for filename in args.episodes:
        episode = json.loads(Path(filename).read_text(encoding="utf-8"))
        findings = audit_episode(episode)
        reports.append({"file": filename, "episode": episode.get("id"), "findings": findings})
        print(("%s: %d finding(s)" % (filename, len(findings))))
        for finding in findings:
            print("  line %s [%s] %s" % (
                finding["line"], finding["code"], finding["message"]
            ))
    rendered = json.dumps(reports, indent=2, ensure_ascii=False)
    if args.json_out:
        Path(args.json_out).write_text(rendered + "\n", encoding="utf-8")
    return 1 if args.fail_on_warning and any(r["findings"] for r in reports) else 0


if __name__ == "__main__":
    raise SystemExit(main())
