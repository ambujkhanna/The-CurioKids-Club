import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
import analytics


class AnalyticsTests(unittest.TestCase):
    def test_default_period_is_28_days_ending_three_days_ago(self):
        start, end = analytics.default_period(dt.date(2026, 11, 10))
        self.assertEqual(end, dt.date(2026, 11, 7))
        self.assertEqual((end - start).days, 27)

    def test_reversed_period_is_rejected(self):
        with self.assertRaises(ValueError):
            analytics.validate_period("2026-11-08", "2026-11-07")

    def test_report_rows_are_normalized(self):
        response = {
            "columnHeaders": [
                {"name": "video"}, {"name": "views"}, {"name": "engagedViews"},
                {"name": "averageViewPercentage"}, {"name": "likes"},
            ],
            "rows": [["abc123", 120, 80, 67.5, 9], ["", 3, 2, 50, 1]],
        }
        rows = analytics.parse_report_rows(response)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["video_id"], "abc123")
        self.assertEqual(rows[0]["views"], 120)
        self.assertEqual(rows[0]["engaged_views"], 80)
        self.assertEqual(rows[0]["average_view_percentage"], 67.5)
        self.assertEqual(rows[0]["likes"], 9)

    def test_snapshot_is_persisted_and_exports_are_created(self):
        import sqlite3
        import tempfile
        from pathlib import Path

        row = {
            "video_id": "video123", "views": 100, "engaged_views": 70,
            "estimated_minutes_watched": 12.5, "average_view_duration": 7.5,
            "average_view_percentage": 62.0, "likes": 8, "comments": 1,
            "shares": 2, "subscribers_gained": 1, "subscribers_lost": 0,
        }
        metadata = {"video123": {
            "episode_id": "ep001", "title": "Test episode", "content_type": "short",
            "language": "default", "video_url": "https://youtu.be/video123",
        }}
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            db = sqlite3.connect(root / "analytics.sqlite3")
            try:
                analytics.initialise_db(db)
                analytics.store_snapshot(db, "test-channel", "2026-10-01", "2026-10-28", [row], metadata)
                saved = db.execute("SELECT title, views FROM video_snapshots").fetchone()
                self.assertEqual(saved, ("Test episode", 100))
                csv_path, md_path = analytics.export_outputs(
                    db, root / "reports", "test-channel", "2026-10-01", "2026-10-28"
                )
                self.assertTrue(csv_path.exists())
                self.assertTrue(md_path.exists())
                self.assertIn("Test episode", md_path.read_text(encoding="utf-8"))
            finally:
                db.close()


    def test_build_age_cohorts_only_emits_complete_windows(self):
        start = dt.date(2026, 1, 1)
        daily = []
        for i in range(28):
            day = start + dt.timedelta(days=i)
            daily.append({"day": day.isoformat(), "views": 10, "engaged_views": 6,
                          "minutes": 2.5, "avg_duration": 15, "avg_viewed_pct": 50,
                          "subs_gained": 1})
        cohorts = analytics.build_age_cohorts(daily, "2026-01-01T10:00:00+05:30", "2026-01-20")
        self.assertEqual([x["age_days"] for x in cohorts], [7, 14])
        self.assertEqual(cohorts[0]["views"], 70)
        self.assertEqual(cohorts[0]["engaged_view_rate_pct"], 60.0)
        full = analytics.build_age_cohorts(daily, "2026-01-01", "2026-01-28")
        self.assertEqual([x["age_days"] for x in full], [7, 14, 28])
        self.assertEqual(full[-1]["views"], 280)

    def test_parse_daily_rows_uses_header_names(self):
        response = {
            "columnHeaders": [{"name": "day"}, {"name": "views"}, {"name": "engagedViews"},
                              {"name": "averageViewPercentage"}],
            "rows": [["2026-01-01", 20, 12, 60]],
        }
        rows = analytics.parse_daily_rows(response)
        self.assertEqual(rows[0]["views"], 20)
        self.assertEqual(rows[0]["engaged_views"], 12)
        self.assertEqual(rows[0]["avg_viewed_pct"], 60)

    def test_snapshot_schema_migrates_published_at_columns(self):
        import sqlite3
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            db = sqlite3.connect(Path(folder) / "old.sqlite3")
            try:
                db.execute("""CREATE TABLE video_snapshots (
                    channel_key TEXT, period_start TEXT, period_end TEXT, video_id TEXT,
                    episode_id TEXT, title TEXT, content_type TEXT, language TEXT, video_url TEXT,
                    views INTEGER, engaged_views INTEGER, estimated_minutes_watched REAL,
                    average_view_duration REAL, average_view_percentage REAL, likes INTEGER,
                    comments INTEGER, shares INTEGER, subscribers_gained INTEGER, subscribers_lost INTEGER,
                    collected_at_utc TEXT)""")
                analytics.initialise_db(db)
                cols = {x[1] for x in db.execute("PRAGMA table_info(video_snapshots)")}
                self.assertIn("published_at", cols)
                self.assertIn("published_at_source", cols)
            finally:
                db.close()


    def test_primary_market_report_obeys_channel_language_policy(self):
        import json
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            payload = {
                "All videos": [
                    {"country": "IN", "views": 100, "engaged_views": 70, "minutes": 50,
                     "avg_viewed_pct": 60, "subscribers_gained": 2},
                    {"country": "US", "views": 80, "engaged_views": 50, "minutes": 40,
                     "avg_viewed_pct": 55, "subscribers_gained": 1},
                    {"country": "ID", "views": 30, "engaged_views": 20, "minutes": 15,
                     "avg_viewed_pct": 50, "subscribers_gained": 0},
                ],
                "Hindi versions": [{"country": "IN", "views": 60, "engaged_views": 45,
                                    "minutes": 30, "avg_viewed_pct": 65, "subscribers_gained": 2}],
                "English (main) videos": [{"country": "US", "views": 70, "engaged_views": 45,
                                           "minutes": 35, "avg_viewed_pct": 58, "subscribers_gained": 1}],
            }
            (root / "audience_countries.json").write_text(json.dumps(payload), encoding="utf-8")
            analytics.market_opportunity_report(root, "curiokids-club")
            kids = json.loads((root / "market_opportunities.json").read_text(encoding="utf-8"))
            india = next(x for x in kids if x["country_code"] == "IN")
            indonesia = next(x for x in kids if x["country_code"] == "ID")
            self.assertEqual(india["primary_market_language"], "Hindi")
            self.assertEqual(india["localized_views"], 60)
            self.assertEqual(india["localized_avg_viewed_pct"], 65.0)
            self.assertIsNone(indonesia["localized_views"])
            analytics.market_opportunity_report(root, "aination-studio")
            ai = json.loads((root / "market_opportunities.json").read_text(encoding="utf-8"))
            india_ai = next(x for x in ai if x["country_code"] == "IN")
            self.assertEqual(india_ai["planned_production_language"], "English (current AInation policy)")
            self.assertEqual(india_ai["primary_market_language"], "Hindi")
            us_ai = next(x for x in ai if x["country_code"] == "US")
            self.assertEqual(us_ai["evidence_note"], "English-language performance (AInation; no localization)")

    def test_metadata_uses_publish_date_and_upload_fallback(self):
        import json
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            state = root / "episodes"
            state.mkdir()
            (state / "state.json").write_text(json.dumps({"episodes": {
                "ep001": {"video_id": "vid1", "publish_at_ist": "2026-11-01T10:00:00+05:30"},
                "ep002": {"video_id": "vid2", "uploaded_at": "2026-11-02T10:00:00+05:30"},
            }}), encoding="utf-8")
            meta = analytics.metadata_from_state(root)
            self.assertEqual(meta["vid1"]["published_at"], "2026-11-01T10:00:00+05:30")
            self.assertEqual(meta["vid1"]["published_at_source"], "publish_at_ist")
            self.assertEqual(meta["vid2"]["published_at_source"], "uploaded_at_fallback")

    def test_country_report_includes_engaged_and_subscriber_metrics(self):
        class Query:
            def query(self, **kwargs):
                self.kwargs = kwargs
                return self
            def execute(self):
                return {
                    "columnHeaders": [
                        {"name": "country"}, {"name": "views"}, {"name": "engagedViews"},
                        {"name": "estimatedMinutesWatched"}, {"name": "averageViewDuration"},
                        {"name": "averageViewPercentage"}, {"name": "subscribersGained"},
                        {"name": "subscribersLost"},
                    ],
                    "rows": [["IN", 100, 70, 50, 5, 60, 4, 1]],
                }
        query = Query()
        class Service:
            def reports(self):
                return query

        rows = analytics.fetch_countries(Service(), "2026-10-01", "2026-10-28")
        self.assertEqual(query.kwargs["maxResults"], 200)
        self.assertEqual(rows[0]["engaged_views"], 70)
        self.assertEqual(rows[0]["engaged_view_rate_pct"], 70.0)
        self.assertEqual(rows[0]["subscribers_gained"], 4)
        self.assertEqual(rows[0]["subs_per_1k_views"], 40.0)

    def test_audience_report_includes_custom_script_english_group(self):
        from unittest.mock import patch
        import tempfile
        from pathlib import Path

        calls = []
        def fake_fetch(service, start, end, ids=None, top=15):
            calls.append(ids)
            return []
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(analytics, "fetch_countries", side_effect=fake_fetch):
                analytics.audience_report(None, "2026-10-01", "2026-10-28",
                    {"script-video": {"language": "script"}}, Path(folder))
            report = (Path(folder) / "audience_countries.md").read_text(encoding="utf-8")
        self.assertIn(["script-video"], calls)
        self.assertIn("English custom/script videos", report)
    def test_retention_query_is_scoped_to_one_video(self):
        class Request:
            def __init__(self, kwargs): self.kwargs = kwargs
            def execute(self):
                return {"columnHeaders":[{"name":"elapsedVideoTimeRatio"},{"name":"audienceWatchRatio"}],
                        "rows":[[0.0,1.0],[0.5,0.62]]}
        class Reports:
            def query(self, **kwargs):
                self.kwargs = kwargs
                return Request(kwargs)
        class Service:
            def __init__(self): self._reports = Reports()
            def reports(self): return self._reports
        service = Service()
        rows = analytics.fetch_retention(service, "2026-10-01", "2026-10-28",
                                         [{"video_id":"abc123","views":100}], limit=1)
        self.assertEqual(len(rows["abc123"]), 2)
        self.assertEqual(service._reports.kwargs["filters"], "video==abc123")
        self.assertEqual(service._reports.kwargs["dimensions"], "elapsedVideoTimeRatio")
        self.assertEqual(service._reports.kwargs["metrics"], "audienceWatchRatio,relativeRetentionPerformance")


    def test_daily_reports_split_playback_subscribers_and_uniques(self):
        from unittest.mock import patch
        calls = []
        def fake_query(service, start, end, dimensions, metrics, **kwargs):
            calls.append(metrics)
            return [{"day": "2026-10-01", metrics.split(",")[0]: 7}]
        with patch.object(analytics, "query_rows", side_effect=fake_query):
            playback = analytics.fetch_daily_trends(object(), "2026-10-01", "2026-10-28")
            subs = analytics.fetch_daily_subscriptions(object(), "2026-10-01", "2026-10-28")
            uniques = analytics.fetch_daily_unique_viewers(object(), "2026-10-01", "2026-10-28")
        self.assertEqual(len(playback), 1)
        self.assertEqual(subs[0]["subscribersGained"], 7)
        self.assertEqual(uniques[0]["uniques"], 7)
        self.assertEqual(len(calls), 3)
        self.assertNotIn("uniques", calls[0])
        self.assertNotIn("subscribersGained", calls[0])


    def test_detailed_reports_write_machine_and_human_readable_files(self):
        import tempfile
        from pathlib import Path
        class Request:
            def __init__(self, kwargs): self.kwargs = kwargs
            def execute(self):
                dims = self.kwargs["dimensions"].split(",")
                headers = [{"name": d} for d in dims] + [{"name":"views"},{"name":"engagedViews"},
                    {"name":"estimatedMinutesWatched"},{"name":"averageViewDuration"},
                    {"name":"averageViewPercentage"},{"name":"likes"},{"name":"comments"},
                    {"name":"shares"},{"name":"subscribersGained"},{"name":"subscribersLost"},
                    {"name":"uniques"},{"name":"audienceWatchRatio"},{"name":"relativeRetentionPerformance"},
                    {"name":"startedWatching"},{"name":"stoppedWatching"},{"name":"totalSegmentImpressions"}]
                row = ["2026-10-01" if d == "day" else ("SHORTS" if d == "creatorContentType" else
                       ("SUBSCRIBED" if d == "subscribedStatus" else 0.0)) for d in dims]
                row += [100,70,12.5,7.5,62.0,8,1,2,1,0,80,1.0,0.7,1,0,100]
                return {"columnHeaders":headers,"rows":[row]}
        class Reports:
            def query(self, **kwargs): return Request(kwargs)
        class Service:
            def reports(self): return Reports()
        with tempfile.TemporaryDirectory() as folder:
            paths = analytics.write_detailed_reports(Service(), "2026-10-01", "2026-10-28",
                [{"video_id":"abc123","title":"Test Short","views":100}], Path(folder), retention_limit=1)
            self.assertTrue(all(p.exists() for p in paths))
            report = Path(folder, "detailed_analytics.md").read_text(encoding="utf-8")
            self.assertIn("Daily channel trends", report)
            self.assertIn("Audience-retention curves", report)
            self.assertIn("Shorts feed 'viewed vs. swiped away'", report)


    def test_main_imports_studio_exports_when_directory_is_configured(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(analytics, "analytics_service", return_value=object()), \
                 patch.object(analytics, "fetch_video_report", return_value=[]), \
                 patch.object(analytics, "metadata_from_state", return_value={}), \
                 patch.object(analytics, "audience_report", return_value=Path(folder, "audience.md")), \
                 patch.object(analytics, "write_detailed_reports", return_value=[]), \
                 patch("studio_exports.import_studio_exports", return_value={"files":["shorts.csv"],"warnings":[]}) as importer:
                result = analytics.main([
                    "--start-date", "2026-10-01", "--end-date", "2026-10-28",
                    "--output-dir", folder, "--studio-export-dir", folder,
                ])
            self.assertEqual(result, 0)
            importer.assert_called_once_with(Path(folder), Path(folder))


    def test_main_invokes_detailed_reports_and_honours_retention_limit(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch

        row = {
            "video_id": "video123", "views": 100, "engaged_views": 70,
            "estimated_minutes_watched": 12.5, "average_view_duration": 7.5,
            "average_view_percentage": 62.0, "likes": 8, "comments": 1,
            "shares": 2, "subscribers_gained": 1, "subscribers_lost": 0,
        }
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(analytics, "analytics_service", return_value=object()), \
                 patch.object(analytics, "fetch_video_report", return_value=[row]), \
                 patch.object(analytics, "metadata_from_state", return_value={"video123": {"title": "Mapped test title", "language": "es"}}), \
                 patch.object(analytics, "audience_report", return_value=Path(folder, "audience_countries.md")), \
                 patch.object(analytics, "write_detailed_reports", return_value=[Path(folder, "detailed_analytics.md")]) as detailed:
                result = analytics.main([
                    "--start-date", "2026-10-01", "--end-date", "2026-10-28",
                    "--output-dir", folder, "--retention-limit", "3",
                ])
            self.assertEqual(result, 0)
            detailed.assert_called_once()
            self.assertEqual(detailed.call_args.kwargs["retention_limit"], 3)
            self.assertEqual(detailed.call_args.args[3][0]["title"], "Mapped test title")
            self.assertEqual(detailed.call_args.args[3][0]["language"], "es")


if __name__ == "__main__":
    unittest.main()
