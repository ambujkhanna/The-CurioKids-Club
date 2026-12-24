# YouTube Analytics collection

This repository includes a read-only collector at `pipeline/analytics.py`.

## Collected metrics

Per-video views, engaged views, estimated minutes watched, average view duration, average view percentage, likes, comments, shares, and subscribers gained/lost from the video's watch page. Video IDs are joined to local episode state for title, episode ID, language and format.

## One-time authorization

Add a new GitHub Actions secret named `YT_ANALYTICS_REFRESH_TOKEN`. It must be a refresh token authorized for the correct channel/Brand Account with scope:

```
https://www.googleapis.com/auth/yt-analytics.readonly
```

The collector requests the least-privilege YouTube Analytics read-only scope (`yt-analytics.readonly`). Enable **YouTube Analytics API** in the Google Cloud project. The workflow uses existing `YT_CLIENT_ID` and `YT_CLIENT_SECRET`; alternatively configure `YT_ANALYTICS_CLIENT_ID` and `YT_ANALYTICS_CLIENT_SECRET`. Do not replace or reuse the upload refresh token. Never put credentials in source files or artifacts.

## Run locally

```bash
export YT_ANALYTICS_CLIENT_ID="..."
export YT_ANALYTICS_CLIENT_SECRET="..."
export YT_ANALYTICS_REFRESH_TOKEN="..."
python pipeline/analytics.py
python pipeline/analytics.py --start-date 2026-10-01 --end-date 2026-10-28
```

The default period is 28 days ending three days ago to allow for YouTube reporting latency. The workflow installs only the lightweight dependencies in `pipeline/analytics-requirements.txt`, not the full video-rendering stack. Outputs are written to `out/analytics/`:

- `analytics.sqlite3`: local SQLite store, upserted by channel/date range/video.
- CSV export for analysis.
- Markdown top-video report.

Repeated local runs using the same database preserve prior reporting windows. GitHub Actions uses the Actions cache as best-effort continuity and uploads each run's SQLite/CSV/Markdown outputs as a 90-day artifact. The cache is not a permanent database; download and retain the SQLite artifact for long-term history.

## GitHub Actions

Run **YouTube Analytics — collect report** from Actions. It also runs daily. Optional manual inputs override the date range. If `YT_ANALYTICS_REFRESH_TOKEN` is absent, the workflow exits cleanly without calling Google.

This workflow is read-only: it does not upload, edit, schedule or publish videos and does not modify episode state.

## Interpretation

- Review **engaged views** and average view percentage alongside public views for Shorts.
- Compare videos at similar ages and formats; don't compare a new upload with a 28-day-old upload.
- The targeted Analytics API report itself does not include thumbnail impressions or CTR; the separate Reach Basic Reporting API collector provides those metrics when that API is enabled.
- Thumbnail impressions and CTR are now collected separately through the asynchronous YouTube Reporting API bulk reach job; check `reporting_bulk_analytics.json` and its report availability notes.
- Analytics reporting has a processing delay; recent dates can be incomplete.
- Correlation is not proof of causation. Treat topic, hook, format and thumbnail changes as experiments.

## References

- [YouTube Analytics API — reports.query](https://developers.google.com/youtube/analytics/reference/reports/query)
- [YouTube Analytics API — metrics](https://developers.google.com/youtube/analytics/metrics)
- [YouTube Analytics API — sample requests](https://developers.google.com/youtube/analytics/sample-requests)


## Audience by country (added 2026-11-23 06:30 IST (01:00 UTC))

Every analytics run also asks YouTube where the views come from (`dimensions=country`), for the whole channel and for each language version (English/main, Hindi, Spanish, trend Shorts). The result (`audience_countries.md/.json`) is added to the growth brief, so it shows in every daily run's summary. Use it to decide whether a language version is worth keeping or adding (owner, 2026-11-23: "is the audience really coming from these locations?").
Also fixed the same day: Spanish versions (`es`) and script/trend Shorts (`custom/`) are now matched to their episodes (they were "unknown" before).


## Extended reports (2026-11-25)

The analytics collector now additionally produces:

- `audience_countries.md/.json`: country distribution for all videos and each published language group.
- `market_opportunities.md/.json`: target-country view ranking using the owner's primary-language policy. It separates localized-language evidence from all-language country totals. India is Hindi only; Tamil, Telugu and Bengali are excluded. CurioKids retains its existing English/Hindi/Spanish versions; AInation remains English-only.
- `age_matched_cohorts.md/.json`: cumulative 7/14/28-day performance windows from state-file publish dates (upload timestamp fallback), for the top 20 videos with complete windows. State timestamps should be checked against actual YouTube publish dates before drawing conclusions.
- `retention_curves.md/.json`: bounded audience retention curves for the top 10 videos, one Analytics API query per video.
- `reach_basic_daily.csv` and `reach_basic.md`: thumbnail impressions and CTR from YouTube Reporting API Reach Basic.

The workflow creates the Reach Basic reporting job if it does not exist. YouTube may take up to 24 hours to generate the first report. Reach CTR applies to eligible thumbnail surfaces and is not a Shorts-feed swipe metric. The analytics workflow uses the read-only Analytics OAuth token only; it does not touch upload credentials.

To run the Reach collector manually after authorisation: `python pipeline/reach_reporting.py --ensure-job --output-dir out/analytics`. Normal workflow runs also ensure the job exists and collect reports when available.


## Reporting API enablement blocker

The Reach Basic collector is implemented and tested, but the first workflow run returned HTTP 403 SERVICE_DISABLED for Google Cloud project 702229494667. Enable **YouTube Reporting API** in the same Google Cloud project used by the analytics OAuth client: https://console.developers.google.com/apis/api/youtubereporting.googleapis.com/overview?project=702229494667. No new OAuth scope is needed; the existing read-only scope is supported. After enabling, allow propagation and rerun the analytics workflow. The workflow creates the Reach Basic daily job if absent; the first report may take up to 24 hours.


## Topic and packaging insights

The growth brief groups video performance by channel-specific topic taxonomy and format (Shorts/long-form). Metrics include video count, views, engaged views, engaged-view rate, weighted average viewed percentage and subscribers per 1,000 views. Topic matches are non-exclusive; unmatched titles remain manual review. When Reach Basic data is available, the brief also shows long-form thumbnail impressions and CTR by video. Do not use thumbnail CTR as a Shorts-feed swipe metric.


## Related Video candidate artifact

The growth brief includes review-only Short-to-long-form candidates. Matching requires same normalized spoken language, shared channel topic tags and sufficient title evidence. This is a shortlist, not an automatic recommendation to link every pair. Confirm that both videos teach the same lesson before adding a Related Video in Studio. No YouTube write API call is made.
## Detailed channel diagnostics (expanded 2026-12-16)

Every scheduled or manually dispatched collection now also attempts to generate:

- `detailed_analytics.json`: machine-readable report payloads and per-report error messages.
- `detailed_analytics.md`: daily trends, YouTube content-type comparisons, subscribed vs. unsubscribed viewing, and audience-retention curves.
- Retention curves are requested for the top 20 videos by views (configurable with `ANALYTICS_RETENTION_VIDEO_LIMIT`). The retention API requires one video ID per request, so this is deliberately bounded to avoid unbounded daily API calls.
- A failed optional breakdown is recorded as unavailable and does not discard the core per-video CSV, SQLite snapshot, country report, or growth brief.

The workflow artifact contains all generated files and remains available for 90 days. The Actions cache remains best-effort; it is not a permanent analytics warehouse. Download and retain artifacts or configure a durable external store before relying on multi-year trend history.

### Metrics the targeted Analytics API does not provide in this report

Do not infer these from views or other metrics:

- Thumbnail impressions and thumbnail CTR: now requested via the YouTube Reporting API bulk reach report; first data may take 24 hours after job provisioning.
- Shorts-feed viewed-vs-swiped-away: not exposed by the targeted reports implemented here.
- New vs. returning viewers and the audience-online heatmap: not equivalent to subscribed vs. unsubscribed status. Use YouTube Studio exports for these metrics.

Retention data can be unavailable for individual videos because of eligibility, privacy thresholds, or reporting latency. The report records the reason when the API returns an error. A missing value is not zero.


## Detailed analytics report contents (verified 2026-12-16)

The collector now invokes the detailed-report writer as part of every successful collection. The report attempts these independent datasets:

- Daily channel trends: views, engaged views, watch time, average view duration/percentage, likes, comments, shares, subscriber gains/losses and unique viewers where the API supports the combination.
- YouTube content type by day (Shorts, on-demand video, live, etc.) using playback metrics.
- Subscribed vs. unsubscribed viewing. This is **not** a new-vs-returning viewer report.
- Traffic-source type and playback device type.
- Audience-retention curves for the top N videos by views. The API requires a separate query for each video; the configured limit defaults to 20. Retention uses the documented `audienceWatchRatio` and `relativeRetentionPerformance` metrics with `elapsedVideoTimeRatio`.
- Per-language country breakdowns and the channel-wide country breakdown.

The detailed Markdown report starts with a dataset-availability table. It distinguishes an API error from a successful query that returned no rows. Per-video retention errors are recorded against the affected video. Optional report failures do not invalidate the core per-video CSV/SQLite collection.

Country headings now state whether the query was channel-wide or filtered to a specific number of metadata video IDs. The count is a filter scope, **not** a count of videos with views in the period; do not compare it directly with the number of per-video result rows.

The collector deliberately does not fabricate CTR, Shorts-feed viewed-vs-swiped-away, new-vs-returning viewers, or audience-online heatmap values. Use the appropriate YouTube Studio export or supported bulk report for those measures. API support varies by report/metric combination and YouTube may suppress low-volume rows.

Official references:
- https://developers.google.com/youtube/analytics/channel_reports
- https://developers.google.com/youtube/analytics/metrics
- https://developers.google.com/youtube/analytics/sample-requests
- https://developers.google.com/youtube/reporting/


### Daily report compatibility adjustment (2026-12-16)

The first live detailed-report run exposed one unsupported combined daily-metrics request (HTTP 400). The daily report is now split into three independent queries: playback metrics, subscriber gains/losses, and unique viewers. This keeps one rejected metric combination from suppressing the other daily datasets. Retention report titles are now enriched from episode metadata where a mapping exists.


## Bulk reach and audience reports (added 2026-12-16)

The collector now also provisions and reads two YouTube Reporting API daily bulk jobs using the existing `yt-analytics.readonly` OAuth grant:

- `channel_reach_basic_a1`: per-video/day thumbnail impressions and impressions click-through rate.
- `channel_demographics_a1`: age-group/gender view-percentage distribution.

Outputs are written to `reporting_bulk_analytics.json` and the raw daily CSVs under `reporting_bulk/`. The first run creates the jobs; YouTube says the first daily report may take up to 24 hours to become available. Later scheduled runs retrieve the reports for the requested date range. Bulk report periods are based on Pacific Time, so the importer filters the report start date in `America/Los_Angeles` before accepting a daily file. The Reporting API is asynchronous; an empty report list immediately after job creation is expected and is not a zero-value result.

Enable **YouTube Reporting API** in the same Google Cloud project as YouTube Analytics API. This is optional: if the service is disabled or the account cannot access a report, the core Analytics collection still succeeds and the reason is logged. Bulk reports are retained by YouTube for a limited period; the workflow artifact retains downloaded copies for 90 days.

Still requiring a YouTube Studio Advanced Mode export (not fabricated by the pipeline):
- Shorts feed **shown in feed / viewed vs. swiped away** (Studio labels may vary, e.g. “How many chose to view” / “Stayed to watch”).
- Audience-online heatmap (“When your viewers are on YouTube”).
- New, casual and regular viewer counts/segments where Studio presents them.

Use Studio → Analytics/Insights → the relevant Shorts or Audience report → Advanced Mode/See more → Export current view. Keep the export date range and selected metrics with the file. The official Studio export flow is documented in [Advanced Mode help](https://support.google.com/youtube/answer/9717005).

Official bulk-report documentation:
- [YouTube Reporting API overview](https://developers.google.com/youtube/reporting)
- [Channel reports (reach and demographics)](https://developers.google.com/youtube/reporting/v1/reports/channel_reports)
- [Reporting API jobs.create](https://developers.google.com/youtube/reporting/v1/reference/rest/v1/jobs/create)
- [Reporting API jobs.reports.list](https://developers.google.com/youtube/reporting/v1/reference/rest/v1/jobs.reports/list)


## Studio export import (added 2026-12-16)

A local/manual importer now accepts Studio CSV or JSON exports without committing channel analytics to the repository. Place exports in a local folder, then run:

\`\`\`bash
python pipeline/studio_exports.py --input-dir /path/to/youtube-studio-exports --output-dir out/analytics
\`\`\`

Or include them in the normal collector run:

\`\`\`bash
STUDIO_EXPORT_DIR=/path/to/youtube-studio-exports python pipeline/analytics.py
\`\`\`

Recognized datasets:
- Shorts viewed-vs-swiped: filename containing \`short\` or headers such as \`Shown in feed\`, \`Chose to view\`, \`Swiped away\`, or \`Stayed to watch\`.
- Viewer segments: filename containing \`audience\` or columns for \`New viewers\`, \`Casual viewers\`, \`Regular viewers\` (and returning viewers when present).
- Audience-online heatmap: filename containing \`heatmap\`, or tabular columns for day-of-week and hour. If Studio only presents the heatmap as a visual rather than an exportable table, it must be supplied as structured JSON; the importer does not use OCR or invent hourly values.

For a JSON heatmap, use an object such as:

\`\`\`json
{"dataset":"audience_online_heatmap","rows":[{"day_of_week":"Monday","hour":8,"activity_score":0.8}]}
\`\`\`

The importer writes \`studio_exports.json\` and \`studio_exports.md\`, preserves original column labels alongside normalized fields, records source filenames and warnings, and never calculates missing values. CSV exports can differ by Studio language/version; unrecognized files are reported rather than silently treated as valid data. Keep exports in a private local folder; do not commit raw audience data to the repository.

### Live status after workflow #123

Workflow #123 completed successfully, all 23 tests present at that revision passed, and the collector returned 75 per-video rows for 2026-11-16 through 2026-12-13 with 98.7% metadata coverage. Both Reporting API jobs were found, but **zero daily reach reports and zero demographic reports were available** in that run. Job existence is not data validation; check a later artifact after YouTube has generated the first daily files. This confirms the importer/job plumbing ran, not that impressions, CTR or demographics are populated.

The Studio export importer and its regression tests were added after run #123. They require a new Actions run for CI confirmation.


### Latest validation — run #126 (2026-12-16)

- GitHub Actions: [run #126](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49858565453) succeeded.
- All 27 tests passed, including the new optional Studio export collector integration test.
- Live YouTube collection returned 75 per-video rows for 2026-11-16 through 2026-12-13; the growth brief reported 98.7% metadata mapping coverage.
- Artifact: [youtube-analytics-126](https://github.com/ambujkhanna/The-CurioKids-Club/actions/runs/49858565453/artifacts/17028510971).
- The Reporting API jobs exist, but this run still returned no daily reach or demographics reports (0 files/rows for each). This is not a zero-value metric; it means the asynchronous reports are not available yet.
- No Studio exports were provided to this run. The importer is implemented and tested, but the actual Shorts viewed-vs-swiped, audience-online heatmap and new/casual/regular viewer values remain unpopulated until channel exports are supplied.
