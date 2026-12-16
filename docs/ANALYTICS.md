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
- This targeted report does not include thumbnail impressions or CTR.
- Analytics reporting has a processing delay; recent dates can be incomplete.
- Correlation is not proof of causation. Treat topic, hook, format and thumbnail changes as experiments.

## References

- [YouTube Analytics API — reports.query](https://developers.google.com/youtube/analytics/reference/reports/query)
- [YouTube Analytics API — metrics](https://developers.google.com/youtube/analytics/metrics)
- [YouTube Analytics API — sample requests](https://developers.google.com/youtube/analytics/sample-requests)


## Audience by country (added 2026-11-23 06:30 IST (01:00 UTC))

Every analytics run also asks YouTube where the views come from (`dimensions=country`), for the whole channel and for each language version (English/main, Hindi, Spanish, trend Shorts). The result (`audience_countries.md/.json`) is added to the growth brief, so it shows in every daily run's summary. Use it to decide whether a language version is worth keeping or adding (owner, 2026-11-23: "is the audience really coming from these locations?").
Also fixed the same day: Spanish versions (`es`) and script/trend Shorts (`custom/`) are now matched to their episodes (they were "unknown" before).


## Detailed channel diagnostics (expanded 2026-12-16)

Every scheduled or manually dispatched collection now also attempts to generate:

- `detailed_analytics.json`: machine-readable report payloads and per-report error messages.
- `detailed_analytics.md`: daily trends, YouTube content-type comparisons, subscribed vs. unsubscribed viewing, and audience-retention curves.
- Retention curves are requested for the top 20 videos by views (configurable with `ANALYTICS_RETENTION_VIDEO_LIMIT`). The retention API requires one video ID per request, so this is deliberately bounded to avoid unbounded daily API calls.
- A failed optional breakdown is recorded as unavailable and does not discard the core per-video CSV, SQLite snapshot, country report, or growth brief.

The workflow artifact contains all generated files and remains available for 90 days. The Actions cache remains best-effort; it is not a permanent analytics warehouse. Download and retain artifacts or configure a durable external store before relying on multi-year trend history.

### Metrics the targeted Analytics API does not provide in this report

Do not infer these from views or other metrics:

- Thumbnail impressions and thumbnail CTR: require a supported YouTube Reporting API bulk report or a Studio export.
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
