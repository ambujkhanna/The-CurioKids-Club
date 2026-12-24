#!/usr/bin/env python3
"""Import manually exported YouTube Studio CSV/JSON reports without inventing missing metrics."""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
from pathlib import Path
from typing import Any


def _key(value: Any) -> str:
    return re.sub(r"[^a-z0-9]+", "", str(value or "").strip().lower())


ALIASES = {
    "date": {"date", "day", "วันที่"},
    "video": {"video", "videotitle", "content", "title"},
    "video_id": {"videoid", "contentid"},
    "shown_in_feed": {"showninfeed", "shown", "showninthefeed", "feedshown"},
    "viewed": {"viewed", "chose to view", "chosetoview", "viewedvswipedaway"},
    "swiped_away": {"swipedaway", "swiped", "swipedawaypercentage"},
    "stayed_to_watch": {"stayedtowatch", "stayedtowatchpercentage"},
    "viewed_percentage": {"viewedpercentage", "chosetoviewpercentage", "viewedrate"},
    "swiped_away_percentage": {"swipedawaypercentage", "swipedrate"},
    "new_viewers": {"newviewers", "newviewer"},
    "casual_viewers": {"casualviewers", "casualviewer"},
    "regular_viewers": {"regularviewers", "regularviewer"},
    "returning_viewers": {"returningviewers", "returningviewer"},
    "day_of_week": {"dayofweek", "weekday", "day"},
    "hour": {"hour", "hourofday", "timehour"},
    "activity_score": {"activityscore", "relativeactivity", "viewers", "viewersonline", "watchtime"},
}


def _classify(filename: str, headers: set[str]) -> str | None:
    name = _key(filename)
    if "heatmap" in name or ({"hour"} <= headers and ({"dayofweek", "weekday"} & headers)):
        return "audience_online_heatmap"
    if "short" in name or ({"showninfeed", "swipedaway", "chosetoview", "stayedtowatch"} & headers):
        return "shorts_viewed_vs_swiped"
    if "audience" in name or ({"newviewers", "casualviewers", "regularviewers"} & headers):
        return "viewer_segments"
    return None


def _normalise_row(row: dict[str, Any]) -> dict[str, Any]:
    by_key = {_key(k): v for k, v in row.items() if k is not None}
    result: dict[str, Any] = {}
    for canonical, aliases in ALIASES.items():
        for alias in aliases | {_key(canonical)}:
            if alias in by_key and by_key[alias] not in (None, ""):
                result[canonical] = by_key[alias]
                break
    # Preserve original columns for Studio exports whose labels vary by locale/version.
    for key, value in row.items():
        if key is not None and value not in (None, ""):
            result.setdefault(str(key).strip(), value)
    return result


def _read_csv(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8-sig")
    try:
        dialect = csv.Sniffer().sniff(text[:4096], delimiters=",;\t")
    except csv.Error:
        dialect = csv.excel
    return [_normalise_row(row) for row in csv.DictReader(text.splitlines(), dialect=dialect)]


def import_studio_exports(source_dir: Path, output_dir: Path) -> dict[str, Any]:
    """Read supported Studio CSV/JSON exports and emit auditable JSON/Markdown outputs."""
    source_dir, output_dir = Path(source_dir), Path(output_dir)
    result: dict[str, Any] = {
        "source_directory": str(source_dir), "imported_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "datasets": {}, "files": [], "warnings": [],
    }
    if not source_dir.exists():
        result["warnings"].append("Export directory does not exist; no Studio exports imported.")
    else:
        for path in sorted(source_dir.iterdir()):
            if not path.is_file() or path.name.startswith(".") or path.suffix.lower() not in {".csv", ".json"}:
                continue
            try:
                if path.suffix.lower() == ".csv":
                    rows = _read_csv(path)
                    headers = {_key(k) for row in rows for k in row.keys()}
                    dataset = _classify(path.stem, headers)
                    payload: Any = rows
                else:
                    payload = json.loads(path.read_text(encoding="utf-8-sig"))
                    sample = payload if isinstance(payload, list) else payload.get("rows", []) if isinstance(payload, dict) else []
                    headers = {_key(k) for row in sample[:5] if isinstance(row, dict) for k in row}
                    dataset = _classify(path.stem, headers)
                    if dataset is None and isinstance(payload, dict):
                        candidate = _key(payload.get("dataset") or payload.get("report_type"))
                        dataset = {
                            "shortsviewedvsswiped": "shorts_viewed_vs_swiped",
                            "viewerssegments": "viewer_segments",
                            "audienceonlineheatmap": "audience_online_heatmap",
                        }.get(candidate)
                if not dataset:
                    result["warnings"].append(f"{path.name}: could not identify report type; file skipped.")
                    continue
                if dataset in result["datasets"]:
                    result["warnings"].append(f"{path.name}: duplicate {dataset} export; appended rows where possible.")
                    existing = result["datasets"][dataset]["data"]
                    if isinstance(existing, list) and isinstance(payload, list):
                        existing.extend(payload)
                    elif isinstance(existing, list) and isinstance(payload, dict) and isinstance(payload.get("rows"), list):
                        existing.extend(payload["rows"])
                    else:
                        result["datasets"][dataset]["additional_files"].append(path.name)
                else:
                    result["datasets"][dataset] = {
                        "data": payload, "source_file": path.name, "additional_files": [],
                    }
                result["files"].append(path.name)
            except (OSError, UnicodeError, csv.Error, json.JSONDecodeError, AttributeError, TypeError) as exc:
                result["warnings"].append(f"{path.name}: import failed: {exc}")
    output_dir.mkdir(parents=True, exist_ok=True)
    json_path = output_dir / "studio_exports.json"
    json_path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Imported YouTube Studio exports", "", f"Source directory: `{source_dir}`", "",
             f"Files imported: {len(result['files'])}", "", "| Dataset | Rows/items | Source |", "|---|---:|---|"]
    for name, item in result["datasets"].items():
        data = item["data"]
        count = len(data) if isinstance(data, list) else len(data.get("rows", [])) if isinstance(data, dict) and isinstance(data.get("rows"), list) else 1
        lines.append(f"| {name} | {count} | {item['source_file']} |")
    if not result["datasets"]:
        lines += ["", "No supported Studio exports were found."]
    if result["warnings"]:
        lines += ["", "## Warnings", ""] + [f"- {warning}" for warning in result["warnings"]]
    lines += ["", "Values are copied from the supplied export. Missing metrics are not calculated or inferred.", ""]
    md_path = output_dir / "studio_exports.md"
    md_path.write_text("\n".join(lines), encoding="utf-8")
    result["output_files"] = [str(json_path), str(md_path)]
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", required=True)
    parser.add_argument("--output-dir", default="out/analytics")
    args = parser.parse_args(argv)
    result = import_studio_exports(Path(args.input_dir), Path(args.output_dir))
    print(f"Imported {len(result['files'])} Studio export file(s); warnings: {len(result['warnings'])}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
