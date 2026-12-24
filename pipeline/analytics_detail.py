#!/usr/bin/env python3
"""Collect detailed, read-only YouTube channel diagnostics via supported Analytics API reports."""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from pathlib import Path
from typing import Any

from analytics import analytics_service, number

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = ROOT / "out" / "analytics"
DETAIL_METRICS = "views,engagedViews,estimatedMinutesWatched"

REPORTS = {
    "daily": {
        "dimensions": "day",
        "metrics": "views,engagedViews,estimatedMinutesWatched,subscribersGained,subscribersLost",
        "sort": "day",
        "maxResults": 200,
        "description": "Daily channel performance and subscriber movement",
    },
    "traffic_sources": {
        "dimensions": "insightTrafficSourceType",
        "metrics": DETAIL_METRICS,
        "sort": "-views",
        "maxResults": 200,
        "description": "How viewers discovered the channel",
    },
    "devices": {
        "dimensions": "deviceType",
        "metrics": DETAIL_METRICS,
        "sort": "-views",
        "maxResults": 200,
        "description": "Viewing device mix",
    },
    "operating_systems": {
        "dimensions": "operatingSystem",
        "metrics": DETAIL_METRICS,
        "sort": "-views",
        "maxResults": 200,
        "description": "Viewer operating systems",
    },
    "playback_locations": {
        "dimensions": "insightPlaybackLocationType",
        "metrics": DETAIL_METRICS,
        "sort": "-views",
        "maxResults": 200,
        "description": "Where videos were played",
    },
    "subscribed_status": {
        "dimensions": "subscribedStatus",
        "metrics": "views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage",
        "sort": "-views",
        "maxResults": 200,
        "description": "Views from subscribed and unsubscribed viewers",
    },
    "demographics": {
        "dimensions": "ageGroup,gender",
        "metrics": "viewerPercentage",
        "sort": "-viewerPercentage",
        "maxResults": 200,
        "description": "Available age and gender distribution (may be threshold-limited)",
    },
    "sharing_services": {
        "dimensions": "sharingService",
        "metrics": "shares",
        "sort": "-shares",
        "maxResults": 200,
        "description": "Platforms used to share videos",
    },
}


def query_rows(service: Any, start: str, end: str, dimensions: str, metrics: str,
               sort: str | None = None, max_results: int = 200, filters: str | None = None) -> list[dict[str, Any]]:
    kwargs: dict[str, Any] = {
        "ids": "channel==MINE", "startDate": start, "endDate": end,
        "dimensions": dimensions, "metrics": metrics, "maxResults": max_results,
    }
    if sort:
        kwargs["sort"] = sort
    if filters:
        kwargs["filters"] = filters
    response = service.reports().query(**kwargs).execute()
    headers = [item["name"] for item in response.get("columnHeaders", [])]
    return [dict(zip(headers, values)) for values in (response.get("rows") or [])]


def load_video_rows(csv_path: Path) -> list[dict[str, Any]]:
    with csv_path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def collect_retention(service: Any, start: str, end: str, videos: list[dict[str, Any]],
                      limit: int = 12) -> dict[str, Any]:
    """Retention query requires one video ID per request; prioritize videos with enough engaged views."""
    candidates = sorted(
        (r for r in videos if r.get("video_id") and int(number(r.get("engaged_views"))) > 0),
        key=lambda r: (number(r.get("engaged_views")), number(r.get("views"))), reverse=True,
    )[:limit]
    result: dict[str, Any] = {"videos": [], "requested": len(candidates)}
    for video in candidates:
        vid = str(video["video_id"])
        item = {
            "video_id": vid, "title": video.get("title") or vid,
            "content_type": video.get("content_type") or "unknown",
            "language": video.get("language") or "unknown",
        }
        try:
            item["rows"] = query_rows(
                service, start, end, "elapsedVideoTimeRatio",
                "audienceWatchRatio,relativeRetentionPerformance,startedWatching,stoppedWatching,totalSegmentImpressions",
                max_results=200, filters=f"video=={vid}",
            )
            item["status"] = "ok"
        except Exception as exc:
            item["status"] = "unavailable"
            item["error"] = str(exc)[:240]
        result["videos"].append(item)
    result["collected"] = sum(1 for item in result["videos"] if item["status"] == "ok")
    return result


def write_table(rows: list[dict[str, Any]], path: Path) -> None:
    keys: list[str] = []
    for row in rows:
        for key in row:
            if key not in keys:
                keys.append(key)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=keys or ["no_data"])
        writer.writeheader()
        writer.writerows(rows)


def collect_details(service: Any, start: str, end: str, output_dir: Path,
                    video_csv: Path | None = None) -> dict[str, Any]:
    output_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "reporting_period": {"start": start, "end": end},
        "reports": {}, "limitations": [
            "Thumbnail impressions and impression click-through rate are not available in these targeted query reports; they require the YouTube Reporting API bulk reach report.",
            "Shorts feed 'viewed vs swiped away' is not exposed as a supported metric in the targeted Analytics API reports used here.",
            "Returning/new viewer counts and the Studio 'when your viewers are on YouTube' heatmap are not exposed by these reports.",
            "Demographic and some audience breakdowns may be withheld or partial when YouTube applies privacy thresholds.",
            "Retention curves are requested for the top videos by engaged views only to control API quota; this is not a full-channel retention census.",
        ],
    }
    for name, config in REPORTS.items():
        try:
            rows = query_rows(service, start, end, config["dimensions"], config["metrics"],
                              config.get("sort"), config.get("maxResults", 200))
            report["reports"][name] = {
                "status": "ok", "description": config["description"], "rows": rows,
                "row_count": len(rows),
            }
            write_table(rows, output_dir / f"detail_{name}.csv")
        except Exception as exc:
            report["reports"][name] = {
                "status": "unavailable", "description": config["description"],
                "rows": [], "row_count": 0, "error": str(exc)[:300],
            }

    if video_csv and video_csv.exists():
        try:
            videos = load_video_rows(video_csv)
            report["retention"] = collect_retention(service, start, end, videos)
        except Exception as exc:
            report["retention"] = {"requested": 0, "collected": 0, "videos": [], "error": str(exc)[:300]}
    else:
        report["retention"] = {"requested": 0, "collected": 0, "videos": [], "status": "skipped_no_video_csv"}

    (output_dir / "detailed_analytics.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (output_dir / "retention_curves.json").write_text(
        json.dumps(report["retention"], indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    md = [
        "# Detailed YouTube analytics", "",
        f"**Reporting period:** {start} to {end}", "",
        "This report uses supported YouTube Analytics API targeted reports. An unavailable section is recorded with its API error rather than silently omitted.", "",
    ]
    for name, section in report["reports"].items():
        md += [f"## {section['description']}", ""]
        if section["status"] != "ok":
            md += [f"**Unavailable:** {section.get('error', 'No data returned')}", ""]
            continue
        rows = section["rows"]
        if not rows:
            md += ["No rows returned (this may reflect low volume or YouTube privacy thresholds).", ""]
            continue
        headers = list(rows[0])
        md += ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
        for row in rows[:50]:
            md.append("| " + " | ".join(str(row.get(h, "")).replace("|", "/") for h in headers) + " |")
        md.append("")
    retention = report["retention"]
    md += ["## Video audience-retention curves", "",
           f"- Videos requested: {retention.get('requested', 0)}",
           f"- Curves collected: {retention.get('collected', 0)}",
           "- Each curve contains elapsed-video-time ratios and audience-watch/relative-retention measures where YouTube returns them.", ""]
    for item in retention.get("videos", []):
        md.append(f"- [{item.get('title', item['video_id'])}](https://www.youtube.com/watch?v={item['video_id']}): {item['status']}")
    md += ["", "## API coverage and limitations", ""] + [f"- {x}" for x in report["limitations"]]
    (output_dir / "detailed_analytics.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Detailed analytics: {output_dir / 'detailed_analytics.md'}")
    print(f"Detailed JSON: {output_dir / 'detailed_analytics.json'}")
    print(f"Retention curves: {retention.get('collected', 0)}/{retention.get('requested', 0)}")
    unavailable = [k for k, v in report["reports"].items() if v["status"] != "ok"]
    if unavailable:
        print("Optional report sections unavailable: " + ", ".join(unavailable))
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-date", required=True)
    parser.add_argument("--end-date", required=True)
    parser.add_argument("--output-dir", default=os.environ.get("ANALYTICS_OUTPUT_DIR", str(DEFAULT_OUTPUT)))
    parser.add_argument("--video-csv")
    args = parser.parse_args(argv)
    try:
        from analytics import validate_period
        validate_period(args.start_date, args.end_date)
        service = analytics_service()
        collect_details(service, args.start_date, args.end_date, Path(args.output_dir),
                        Path(args.video_csv) if args.video_csv else None)
        return 0
    except Exception as exc:
        print(f"Detailed analytics failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
